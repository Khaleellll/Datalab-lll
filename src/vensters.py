"""
Turn the new labels (begin and end per sound) into a table of short windows.

    uv run vensters

Every row is one window of one recording, with a label (noise, flight_buzz or
pollination_buzz), a group for the train/test split, and features. Windows on
the edge of a sound are left out. See docs/vensters.md.
"""

import argparse
import os
from dataclasses import dataclass
from datetime import timedelta

import librosa
import numpy as np
import pandas as pd
import soundfile as sf
from scipy.signal import butter, sosfiltfilt

from preprocessdata import (
    OUTPUT_DIR,
    RAW_DATA_DIR,
    SAMPLE_RATE,
    dominant_frequency,
    parse_wav_start,
    power_spectrum,
    recording_background,
)

LABELS_CSV = os.path.join("data", "new-data", "bee_labels_new.csv")
NOISE = "noise"

# A sound that stops this close to the end of a recording and starts again this
# close to the start of the next one counts as one sound (seconds in between).
MAX_GAP = 1.0

N_MFCC = 20
MFCC_N_FFT = 512
MFCC_HOP = 256
N_MELS = 64


@dataclass(frozen=True)
class WindowConfig:
    """Window settings in seconds. The defaults are those of Sam's pipeline."""

    win: float = 0.25
    hop: float = 0.125
    guard: float = 0.25  # distance to a labelled sound within which nothing counts as noise

    def __post_init__(self):
        if self.win <= 0 or self.hop <= 0 or self.guard < 0:
            raise ValueError("win and hop must be positive, guard cannot be negative")

    def output_csv(self):
        name = f"vensters_{self.win * 1000:.0f}ms_{self.hop * 1000:.0f}ms"
        if self.guard != WindowConfig.guard:
            name += f"_guard{self.guard * 1000:.0f}ms"
        return os.path.join(OUTPUT_DIR, name + ".csv")


# ============================================================
# LABELS AND GROUPS
# ============================================================


def load_events(csv_path=LABELS_CSV):
    """Read the labelled sounds; `event` numbers them 1..n in file order."""
    events = pd.read_csv(csv_path)
    if (events["end_s"] <= events["start_s"]).any():
        raise ValueError("a label ends before it starts")
    events.insert(0, "event", np.arange(1, len(events) + 1))
    return events


def make_groups(events, durations, max_gap=MAX_GAP):
    """
    Return {recording: group}. Recordings share a group when a labelled sound
    runs on from one into the next; splitting those would put the same sound in
    train and in test. A group is named after its first recording.
    """
    files = sorted(events["file"].unique(), key=parse_wav_start)
    groups = {files[0]: os.path.splitext(files[0])[0]}
    for prev, cur in zip(files, files[1:]):
        last_end = parse_wav_start(prev) + timedelta(
            seconds=float(events.loc[events["file"] == prev, "end_s"].max())
        )
        first_start = parse_wav_start(cur) + timedelta(
            seconds=float(events.loc[events["file"] == cur, "start_s"].min())
        )
        # The recordings themselves must also follow each other directly.
        prev_stop = parse_wav_start(prev) + timedelta(seconds=durations[prev])
        adjacent = abs((parse_wav_start(cur) - prev_stop).total_seconds()) <= max_gap
        runs_on = adjacent and (first_start - last_end).total_seconds() <= max_gap
        groups[cur] = groups[prev] if runs_on else os.path.splitext(cur)[0]
    return groups


def label_windows(starts, events, cfg):
    """
    Label the windows of one recording. Returns (labels, event numbers).

    - completely inside a labelled sound: the label of that sound;
    - more than `guard` away from every sound: noise;
    - everything else (the edge of a sound): None, not used.
    """
    stops = starts + cfg.win
    labels = np.full(len(starts), None, dtype=object)
    numbers = np.zeros(len(starts), dtype=int)  # 0 = no sound
    near = np.zeros(len(starts), dtype=bool)
    for e in events.itertuples():
        inside = (starts >= e.start_s - 1e-6) & (stops <= e.end_s + 1e-6)
        labels[inside] = e.label
        numbers[inside] = e.event
        near |= (stops > e.start_s - cfg.guard) & (starts < e.end_s + cfg.guard)
    labels[~near] = NOISE
    return labels, numbers


# ============================================================
# FEATURES: OUR OWN
# ============================================================


def own_features(chunk, sr, background):
    """The features we used before (MFCC, zcr, rms, spectrum), for one window."""
    mfcc = librosa.feature.mfcc(
        y=chunk, sr=sr, n_mfcc=N_MFCC, n_fft=MFCC_N_FFT, hop_length=MFCC_HOP, n_mels=N_MELS
    )
    spectral = dict(y=chunk, sr=sr, n_fft=MFCC_N_FFT, hop_length=MFCC_HOP)
    row = {}
    for j in range(N_MFCC):
        row[f"mfcc_{j + 1}_mean"] = float(mfcc[j].mean())
        row[f"mfcc_{j + 1}_std"] = float(mfcc[j].std())
    row["zcr_mean"] = float(librosa.feature.zero_crossing_rate(chunk, hop_length=MFCC_HOP).mean())
    row["rms_mean"] = float(librosa.feature.rms(y=chunk, hop_length=MFCC_HOP).mean())
    row["spectral_centroid_mean"] = float(librosa.feature.spectral_centroid(**spectral).mean())
    row["spectral_rolloff_mean"] = float(librosa.feature.spectral_rolloff(**spectral).mean())
    power = power_spectrum(chunk)
    row["dominant_freq_100_500"] = dominant_frequency(power, sr)
    row["dominant_freq_100_500_rel"] = dominant_frequency(power, sr, background=background)
    return row


# ============================================================
# FEATURES: PORTED FROM SAM'S MATLAB PIPELINE (bee_ml_pipeline.m)
# ============================================================
# These are his feature sets 'compact' and 'auditory'; his best model used
# 'auditory'. The column names are his, with the prefix 'sam_'. They are computed
# on the whole recording, because several are relative to that recording or to
# the seconds around the window. Labels are never used.

BAND_EDGES = [20, 50, 100, 150, 200, 300, 400, 600, 800, 1000, 1500, 2000, 3000, 4000, 5500]
SNR_GROUPS = [(80, 250), (250, 600), (600, 1500), (1500, 3000), (3000, 5000)]


def _db(power):
    return 10 * np.log10(power + 1e-12)


def _moving(values, size, func):
    """Centred moving window over the last axis that shrinks at the ends."""
    frame = pd.DataFrame(np.atleast_2d(values).T).rolling(size, center=True, min_periods=1)
    return func(frame).to_numpy().T.reshape(np.shape(values))


def _autocorrelation(frames):
    n = frames.shape[1]
    spectrum = np.abs(np.fft.rfft(frames, 2 * n, axis=1)) ** 2
    return np.fft.irfft(spectrum, 2 * n, axis=1)[:, :n]


def _cepstral_peak(log_spectrum, df, f0_range):
    """Strength of a harmonic series with a fundamental in `f0_range`."""
    n = log_spectrum.shape[1]
    n_fft = n * 8
    cepstrum = np.abs(np.fft.rfft(log_spectrum * np.hanning(n), n_fft, axis=1))
    quefrency = np.arange(cepstrum.shape[1]) / (n_fft * df)
    peak = (quefrency >= 1 / f0_range[1]) & (quefrency <= 1 / f0_range[0])
    rest = (quefrency > 1 / f0_range[0]) & (quefrency < 0.04)
    return cepstrum[:, peak].max(axis=1) / np.maximum(np.median(cepstrum[:, rest], axis=1), 1e-9)


def _mel_filterbank(freqs, n_bands, f_low, f_high):
    def to_mel(f):
        return 2595 * np.log10(1 + f / 700)

    points = 700 * (10 ** (np.linspace(to_mel(f_low), to_mel(f_high), n_bands + 2) / 2595) - 1)
    bank = [
        np.clip(np.minimum((freqs - a) / (b - a), (c - freqs) / (c - b)), 0, None)
        for a, b, c in zip(points, points[1:], points[2:])
    ]
    return np.array(bank)


def sam_compact(x, sr, index):
    """Sam's 'compact' set: spectral tilt and shape, and how periodic the sound is."""
    n = index.shape[1]
    n_fft = 2 * sr
    freqs = np.arange(n_fft // 2 + 1) * sr / n_fft
    power = np.abs(np.fft.rfft(x[index] * np.hanning(n), n_fft, axis=1)) ** 2
    out = {}

    # Band levels above the recording's own 10th percentile.
    band = {}
    for low, high in zip(BAND_EDGES, BAND_EDGES[1:]):
        level = _db(power[:, (freqs >= low) & (freqs < high)].mean(axis=1))
        band[low] = level - np.percentile(level, 10)
    out["sam_tilt_hi"] = (band[3000] + band[4000]) / 2 - sum(band[k] for k in (100, 150, 200, 300)) / 4
    out["sam_tilt_mid"] = (band[600] + band[800]) / 2 - (band[50] + band[100]) / 2
    out["sam_tilt_low"] = (band[100] + band[150] + band[200]) / 3 - (band[20] + band[50]) / 2

    mel = np.log(power @ _mel_filterbank(freqs, 26, 100, 5500).T + 1e-10)
    mfcc2 = mel @ np.cos(np.pi * 2 * (2 * np.arange(26) + 1) / 52)
    out["sam_mfcc2"] = mfcc2 - np.median(mfcc2)

    use = (freqs >= 50) & (freqs <= 5500)
    share = power[:, use] / power[:, use].sum(axis=1, keepdims=True)
    out["sam_flatness"] = 10 * np.log10(np.exp(np.log(share + 1e-12).mean(axis=1)) / share.mean(axis=1))
    out["sam_centroid"] = share @ freqs[use]

    filtered = sosfiltfilt(butter(4, [100, 2000], btype="bandpass", fs=sr, output="sos"), x)
    ac = _autocorrelation(filtered[index])
    ac = ac / (ac[:, :1] + 1e-12)
    out["sam_harm"] = ac[:, round(sr / 520) : round(sr / 110) + 1].max(axis=1)

    df = freqs[1]
    log_spec = _db(power[:, (freqs >= 250) & (freqs <= 4000)])
    log_spec = log_spec - _moving(log_spec, round(600 / df), lambda r: r.mean())
    out["sam_cep_pol"] = _cepstral_peak(log_spec, df, (250, 520))
    out["sam_cep_fl"] = _cepstral_peak(log_spec, df, (120, 230))

    low_spec = _db(power[:, (freqs >= 100) & (freqs <= 1500)])
    out["sam_peak_prom"] = (low_spec - _moving(low_spec, 121, lambda r: r.median())).max(axis=1)
    return out


def sam_auditory(x, sr, index, hop_s):
    """
    Sam's 'auditory' set, modelled on the ear: level above the local floor in five
    frequency groups, pitch strength for flight and pollination, roughness, and
    each of these compared with the seconds around the window (d_*).
    """
    n = index.shape[1]
    n_channels = 32

    def to_erb(f):
        return 21.4 * np.log10(1 + 0.00437 * f)

    centres = (10 ** (np.linspace(to_erb(80), to_erb(5000), n_channels) / 21.4) - 1) / 0.00437
    spectrum = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / sr)
    mod_freqs = np.fft.rfftfreq(4 * n, 1 / sr)

    def lags(f_low, f_high):
        return slice(round(sr / f_high), round(sr / f_low) + 1)

    level = np.zeros((n_channels, len(index)))
    pitch = np.zeros((len(index), round(sr / 110) + 1))
    rough_low, rough_high = np.zeros(len(index)), np.zeros(len(index))
    for k, fc in enumerate(centres):
        width = 1.019 * 24.7 * (4.37 * fc / 1000 + 1)
        channel = np.fft.irfft(spectrum * (1 + ((freqs - fc) / width) ** 2) ** -2, len(x))[index]
        level[k] = _db((channel**2).mean(axis=1))
        rectified = np.maximum(channel, 0)
        rectified -= rectified.mean(axis=1, keepdims=True)
        ac = _autocorrelation(rectified)
        pitch += ac[:, : pitch.shape[1]] / (ac[:, :1] + 1e-12)
        if fc > 1000:
            envelope = np.abs(rectified)
            envelope -= envelope.mean(axis=1, keepdims=True)
            mod = np.abs(np.fft.rfft(envelope, 4 * n, axis=1)) ** 2
            total = mod[:, (mod_freqs >= 5) & (mod_freqs <= 200)].sum(axis=1) + 1e-12
            rough_low += mod[:, (mod_freqs >= 15) & (mod_freqs < 60)].sum(axis=1) / total
            rough_high += mod[:, (mod_freqs >= 60) & (mod_freqs <= 200)].sum(axis=1) / total
    pitch /= n_channels
    n_high = (centres > 1000).sum()

    floor_size = 2 * (round(6 / hop_s) // 2) + 1  # about 6 seconds
    level -= _moving(level, floor_size, lambda r: r.quantile(0.10))

    out = {}
    for low, high in SNR_GROUPS:
        last = high == SNR_GROUPS[-1][1]
        members = (centres >= low) & ((centres <= high + 1e-6) if last else (centres < high))
        out[f"snr_{low}_{high}"] = level[members].mean(axis=0)
    out["sacf_fl"] = pitch[:, lags(120, 230)].max(axis=1)
    out["sacf_pol"] = pitch[:, lags(250, 520)].max(axis=1)
    out["rough_15_60"] = rough_low / n_high
    out["rough_60_200"] = rough_high / n_high

    contrast_size = 2 * (round(3 / hop_s) // 2) + 1  # about 3 seconds
    for name in list(out):
        out[f"d_{name}"] = out[name] - _moving(out[name], contrast_size, lambda r: r.median())
    return {f"sam_{name}": values for name, values in out.items()}


# ============================================================
# MAIN
# ============================================================


def recording_windows(wav_path, events, cfg):
    """All usable windows of one recording, with label, sound number and features."""
    y, sr = librosa.load(wav_path, sr=SAMPLE_RATE, mono=True)
    n, hop = round(cfg.win * sr), round(cfg.hop * sr)
    first = np.arange(0, len(y) - n + 1, hop)
    index = first[:, None] + np.arange(n)
    starts = first / sr

    labels, numbers = label_windows(starts, events, cfg)

    x = y.astype(float) - y.mean()
    x /= x.std() + 1e-12
    sam = {**sam_compact(x, sr, index), **sam_auditory(x, sr, index, cfg.hop)}

    keep = np.flatnonzero(labels != None)  # noqa: E711 (elementwise on an object array)
    background = recording_background(y, sr)
    own = pd.DataFrame([own_features(y[index[i]], sr, background) for i in keep])
    meta = pd.DataFrame(
        {
            "source_file": os.path.basename(wav_path),
            "start_s": starts[keep],
            "end_s": starts[keep] + cfg.win,
            "label": labels[keep],
            "event": numbers[keep],
        }
    )
    return pd.concat([meta, own, pd.DataFrame(sam).iloc[keep].reset_index(drop=True)], axis=1)


def build_windows(cfg=WindowConfig()):
    """Make the window table for every recording in the label file."""
    events = load_events()
    files = sorted(events["file"].unique())
    paths = {f: os.path.join(RAW_DATA_DIR, f) for f in files}
    missing = [f for f in files if not os.path.exists(paths[f])]
    if missing:
        raise FileNotFoundError(f"missing in {RAW_DATA_DIR}: {', '.join(missing)}")

    info = {f: sf.info(paths[f]) for f in files}
    groups = make_groups(events, {f: info[f].duration for f in files})

    tables = []
    for i, f in enumerate(files, 1):
        print(f"[{i}/{len(files)}] {f}")
        table = recording_windows(paths[f], events[events["file"] == f], cfg)
        table.insert(1, "group", groups[f])
        table.insert(2, "recorder_hz", info[f].samplerate)
        tables.append(table)
    df = pd.concat(tables, ignore_index=True)

    if df.duplicated(["source_file", "start_s"]).any():
        raise ValueError("duplicate windows; CSV not written")
    if df.isna().any().any():
        raise ValueError(f"missing values in: {list(df.columns[df.isna().any()])}; CSV not written")
    return df, events


def report(df, events):
    """Print the counts to check the table with."""
    print(f"\n{len(df)} windows, {df['source_file'].nunique()} recordings, {df['group'].nunique()} groups")
    print(df.groupby("label").agg(
        windows=("label", "size"),
        recordings=("source_file", "nunique"),
        groups=("group", "nunique"),
    ).to_string())
    for group, part in df.groupby("group"):
        if part["source_file"].nunique() > 1:
            print(f"one group: {' + '.join(part['source_file'].unique())}")
    unused = events[~events["event"].isin(df["event"])]
    if len(unused):
        print(f"\n{len(unused)} sounds have no window that fits completely inside them, so they are not in the table:")
        for e in unused.itertuples():
            print(f"  {e.event}: {e.file} {e.start_s:.2f}-{e.end_s:.2f} s  {e.label}")


def parse_args(argv=None):
    default = WindowConfig()
    parser = argparse.ArgumentParser(
        description="Make the window table from data/new-data/bee_labels_new.csv and the WAV files.",
    )
    parser.add_argument("--win", type=float, default=default.win, help="window length in seconds")
    parser.add_argument("--hop", type=float, default=default.hop, help="step between windows in seconds")
    parser.add_argument("--guard", type=float, default=default.guard,
                        help="seconds around a sound that do not count as noise")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    cfg = WindowConfig(args.win, args.hop, args.guard)
    df, events = build_windows(cfg)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(cfg.output_csv(), index=False)
    report(df, events)
    print(f"\nSaved to: {cfg.output_csv()}")


if __name__ == "__main__":
    main()
