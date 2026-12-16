import argparse
import os
from dataclasses import dataclass
import numpy as np
import pandas as pd
import librosa
from datetime import datetime, timedelta

# ============================================================
# CONFIG
# ============================================================

RAW_DATA_DIR = os.path.join("data", "raw_data")
LABELS_CSV = os.path.join("data", "raw_labels", "buzzdetection_labels.csv")
OUTPUT_DIR = os.path.join("data", "processed_data")
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "bee_features_per_second.csv")

SAMPLE_RATE = 16000

# MFCC settings (applied per 1-second chunk)
N_MFCC = 20
N_FFT = 512
HOP_LENGTH = 256   # ~16ms hop within each 1-second chunk
N_MELS = 64

# Dominant frequency: a longer FFT frame for a finer frequency resolution.
# 2048 samples at 16 kHz gives ~7.8 Hz per bin, enough to separate the
# fundamental of a buzz (~310-365 Hz) from that of flight (~135-200 Hz)
# (docs/literatuur-audiofeatures.md, part 3).
DOM_FREQ_N_FFT = 2048
DOM_FREQ_HOP = 512
DOM_FREQ_BAND = (100.0, 500.0)  # Hz


@dataclass(frozen=True)
class MfccConfig:
    """
    MFCC settings. The defaults reproduce the original 64 features.

    n_fft sets the frequency resolution: 512 samples at 16 kHz gives 31 Hz per
    bin, 2048 gives 7.8 Hz. n_mfcc can be at most n_mels. With extra_deltas the
    std of the deltas and of the delta-deltas are added per coefficient: the
    mean of a delta over one second is nearly always close to zero.
    """

    n_mfcc: int = N_MFCC
    n_fft: int = N_FFT
    n_mels: int = N_MELS
    extra_deltas: bool = False

    def __post_init__(self):
        if self.n_mfcc > self.n_mels:
            raise ValueError(f"n_mfcc ({self.n_mfcc}) cannot exceed n_mels ({self.n_mels})")

    def output_csv(self):
        """Default settings keep the original file name; a variant gets its own."""
        if self == MfccConfig():
            return OUTPUT_CSV
        name = f"bee_features_mfcc{self.n_mfcc}_nfft{self.n_fft}_nmels{self.n_mels}"
        if self.extra_deltas:
            name += "_deltas"
        return os.path.join(OUTPUT_DIR, name + ".csv")


# The variants built by `uv run preprocess --variants`, to compare models on.
MFCC_VARIANTS = [
    MfccConfig(n_mfcc=20, n_fft=512, n_mels=64, extra_deltas=True),
    MfccConfig(n_mfcc=40, n_fft=512, n_mels=64, extra_deltas=True),
    MfccConfig(n_mfcc=20, n_fft=2048, n_mels=128, extra_deltas=True),
    MfccConfig(n_mfcc=40, n_fft=2048, n_mels=128, extra_deltas=True),
]

# ============================================================
# HELPERS
# ============================================================

WAV_FILENAME_FMT = "%Y%m%d_%H%M%S"


def parse_wav_start(filename):
    """Parse recording start datetime from filename like '20260324_111301.WAV'."""
    stem = os.path.splitext(os.path.basename(filename))[0]
    return datetime.strptime(stem, WAV_FILENAME_FMT)


def parse_label_timestamp(ts_str):
    """
    Parse label timestamps like '2026-03-24 11:13:01:00'.
    The trailing ':00' is a sub-second field; we drop it.
    """
    parts = ts_str.rsplit(":", 1)
    return datetime.strptime(parts[0], "%Y-%m-%d %H:%M:%S")


def find_wav_files(directory):
    """
    Return every WAV file in `directory` exactly once, whatever the case of the
    extension (.WAV or .wav).

    Globbing '*.WAV' and '*.wav' separately counts each file twice on Windows,
    where glob matches case-insensitively; that doubled every row in the CSV.
    """
    return sorted(
        os.path.join(directory, name)
        for name in os.listdir(directory)
        if name.lower().endswith(".wav")
    )


def load_label_lookup(csv_path):
    """Return a dict mapping datetime (to the second) -> label string."""
    df = pd.read_csv(csv_path)
    lookup = {}
    for _, row in df.iterrows():
        try:
            dt = parse_label_timestamp(str(row["start"]).strip())
            lookup[dt] = str(row["label"]).strip()
        except Exception:
            pass
    return lookup


def power_spectrum(audio_chunk):
    """Power spectrum of one chunk, averaged over its frames (DOM_FREQ_N_FFT bins)."""
    spectrum = np.abs(
        librosa.stft(audio_chunk, n_fft=DOM_FREQ_N_FFT, hop_length=DOM_FREQ_HOP)
    ) ** 2
    return spectrum.mean(axis=1)


def dominant_frequency(power, sr, band=DOM_FREQ_BAND, background=None):
    """
    Frequency (Hz) with the most energy within `band`. Returns NaN for silence.

    Bumblebee buzzes have their fundamental around 310-365 Hz and flight around
    135-200 Hz (Pritchard & Vallejo-Marin, 2020; Morgan et al., 2016).

    In our greenhouse recordings the raw peak nearly always sits near 100-120 Hz
    (mains hum and fans), whatever the label. With `background` (the median
    power spectrum of the whole recording) the peak is taken on power divided by
    that background, i.e. where this second differs most from its recording.
    """
    freqs = librosa.fft_frequencies(sr=sr, n_fft=DOM_FREQ_N_FFT)
    in_band = (freqs >= band[0]) & (freqs <= band[1])
    band_power = power[in_band]
    if band_power.sum() == 0:
        return float("nan")
    if background is not None:
        band_power = band_power / (background[in_band] + 1e-12)
    return float(freqs[in_band][np.argmax(band_power)])


def recording_background(y, sr):
    """Median power spectrum over all whole seconds of one recording."""
    n_seconds = len(y) // sr
    if n_seconds == 0:
        return None
    spectra = [power_spectrum(y[i * sr : (i + 1) * sr]) for i in range(n_seconds)]
    return np.median(spectra, axis=0)


def extract_second_features(audio_chunk, sr, background=None, mfcc_cfg=MfccConfig()):
    """
    Extract aggregated features from a 1-second audio chunk.
    Returns a flat dict of feature_name -> value (mean across frames).
    `background` is the recording's median power spectrum (see
    recording_background); without it the relative dominant frequency is NaN.
    `mfcc_cfg` sets the MFCC parameters (see MfccConfig).
    """
    if len(audio_chunk) == 0:
        return None

    # Pad if shorter than expected (last chunk of file)
    expected = sr
    if len(audio_chunk) < expected:
        audio_chunk = np.pad(audio_chunk, (0, expected - len(audio_chunk)))

    mfcc = librosa.feature.mfcc(
        y=audio_chunk,
        sr=sr,
        n_mfcc=mfcc_cfg.n_mfcc,
        n_fft=mfcc_cfg.n_fft,
        hop_length=HOP_LENGTH,
        n_mels=mfcc_cfg.n_mels,
    )
    delta = librosa.feature.delta(mfcc)
    delta2 = librosa.feature.delta(mfcc, order=2) if mfcc_cfg.extra_deltas else None

    zcr = librosa.feature.zero_crossing_rate(audio_chunk, hop_length=HOP_LENGTH)
    rms = librosa.feature.rms(y=audio_chunk, hop_length=HOP_LENGTH)
    spec_centroid = librosa.feature.spectral_centroid(
        y=audio_chunk, sr=sr, n_fft=N_FFT, hop_length=HOP_LENGTH
    )
    spec_rolloff = librosa.feature.spectral_rolloff(
        y=audio_chunk, sr=sr, n_fft=N_FFT, hop_length=HOP_LENGTH
    )

    row = {}
    for j in range(mfcc_cfg.n_mfcc):
        row[f"mfcc_{j+1}_mean"] = float(np.mean(mfcc[j]))
        row[f"mfcc_{j+1}_std"] = float(np.std(mfcc[j]))
        row[f"delta_{j+1}_mean"] = float(np.mean(delta[j]))
        if mfcc_cfg.extra_deltas:
            row[f"delta_{j+1}_std"] = float(np.std(delta[j]))
            row[f"delta2_{j+1}_std"] = float(np.std(delta2[j]))

    row["zcr_mean"] = float(np.mean(zcr))
    row["rms_mean"] = float(np.mean(rms))
    row["spectral_centroid_mean"] = float(np.mean(spec_centroid))
    row["spectral_rolloff_mean"] = float(np.mean(spec_rolloff))
    power = power_spectrum(audio_chunk)
    row["dominant_freq_100_500"] = dominant_frequency(power, sr)
    row["dominant_freq_100_500_rel"] = (
        dominant_frequency(power, sr, background=background)
        if background is not None
        else float("nan")
    )

    return row


# ============================================================
# MAIN
# ============================================================


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Make the per-second features CSV from the WAV files in data/raw_data.",
    )
    parser.add_argument("--n-mfcc", type=int, default=N_MFCC, help="number of MFCC coefficients")
    parser.add_argument("--n-fft", type=int, default=N_FFT, help="FFT frame length for the MFCC")
    parser.add_argument("--n-mels", type=int, default=N_MELS, help="number of mel bands")
    parser.add_argument("--extra-deltas", action="store_true",
                        help="also add the std of the deltas and of the delta-deltas")
    parser.add_argument("--variants", action="store_true",
                        help="build every variant in MFCC_VARIANTS, each in its own CSV")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.variants:
        configs = MFCC_VARIANTS
    else:
        configs = [MfccConfig(args.n_mfcc, args.n_fft, args.n_mels, args.extra_deltas)]
    for cfg in configs:
        print(f"\n=== {cfg} ===")
        build_features(cfg)


def build_features(mfcc_cfg=MfccConfig()):
    """Compute the features for every second of every recording and write the CSV."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_csv = mfcc_cfg.output_csv()

    label_lookup = load_label_lookup(LABELS_CSV)
    print(f"Loaded {len(label_lookup)} labeled seconds from {LABELS_CSV}")

    wav_files = find_wav_files(RAW_DATA_DIR)
    print(f"Found {len(wav_files)} WAV files in {RAW_DATA_DIR}")

    if not wav_files:
        print(f"No WAV files found in {RAW_DATA_DIR}")
        return

    all_rows = []

    for wav_path in wav_files:
        try:
            file_start = parse_wav_start(wav_path)
        except ValueError:
            print(f"  Skipping {wav_path}: filename doesn't match YYYYMMDD_HHMMSS")
            continue

        print(f"Processing {os.path.basename(wav_path)} (start: {file_start})")

        y, sr = librosa.load(wav_path, sr=SAMPLE_RATE, mono=True)
        duration_seconds = int(np.floor(len(y) / sr))
        background = recording_background(y, sr)

        for i in range(duration_seconds):
            chunk_start = file_start + timedelta(seconds=i)
            chunk_end = chunk_start + timedelta(seconds=1)

            label = label_lookup.get(chunk_start, None)

            chunk = y[i * sr : (i + 1) * sr]
            features = extract_second_features(
                chunk, sr, background=background, mfcc_cfg=mfcc_cfg
            )
            if features is None:
                continue

            row = {
                "start": chunk_start.strftime("%Y-%m-%d %H:%M:%S"),
                "end": chunk_end.strftime("%Y-%m-%d %H:%M:%S"),
                "label": label,
                "source_file": os.path.basename(wav_path),
            }
            row.update(features)
            all_rows.append(row)

    if not all_rows:
        print("No rows produced.")
        return

    df = pd.DataFrame(all_rows)

    duplicates = df.duplicated(subset=["source_file", "start"]).sum()
    if duplicates:
        raise ValueError(
            f"{duplicates} duplicate rows on (source_file, start); CSV not written."
        )

    df.to_csv(output_csv, index=False)

    labeled = df["label"].notna().sum()
    print(f"\nDone. Saved to: {output_csv}")
    print(f"Total rows: {len(df)}  |  Labeled: {labeled}  |  Unlabeled: {len(df) - labeled}")
    print(f"Columns: {df.shape[1]}")


if __name__ == "__main__":
    main()
