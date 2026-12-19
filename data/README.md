# data/

Deze map staat **niet** in git. Een deel van de opnames bevat stemmen (AVG). Alleen dit bestand wordt gecommit.

**Nieuw sinds 17-12-2026:** Sam heeft de opnames opnieuw gelabeld. Gebruik vanaf nu de labels in `new-data/`. De WAV-bestanden zijn hetzelfde gebleven, dus die hoef je niet opnieuw te downloaden.

## Zo zet je de mappen neer

Download de data uit Teams en zet de mappen zo neer:

```
data/
├── README.md                         # dit bestand
├── raw_data/                         # 150 WAV-opnames (YYYYMMDD_HHMMSS.WAV), ca. 1 GB
├── new-data/                         # NIEUW: labels en resultaten van Sam
│   ├── bee_labels_new.csv            # de nieuwe labels: deze gebruiken we
│   └── ...                           # zie de tabel hieronder
├── duidelijk-voorbeeld/              # NIEUW
│   └── 080109-002.mp3                # voorbeeld van flight en pollination
├── raw_labels/
│   └── buzzdetection_labels.csv      # OUDE labels, alleen nog als archief
└── processed_data/                   # gemaakt door src/preprocessdata.py, met de oude labels
```

De mapnamen moeten precies zo heten, want de code zoekt op deze plekken.

**Controle:** draai dit in de hoofdmap van de repo. Er moet `48 22 True` uitkomen: 48 geluiden, 22 opnames, en alle opnames zijn gevonden.

```bash
uv run python -c "import pandas as pd, pathlib; d = pd.read_csv('data/new-data/bee_labels_new.csv'); print(len(d), d.file.nunique(), all(pathlib.Path('data/raw_data', f).exists() for f in d.file))"
```

`git status` mag niets uit `data/` tonen, behalve dit bestand.

## De nieuwe labels: `bee_labels_new.csv`

Elke rij is één geluid, met een begin en een eind. Vroeger was elke rij één hele seconde.

| Kolom | Betekenis |
|---|---|
| `file` | de WAV in `raw_data/` |
| `start_s`, `end_s` | begin en eind van het geluid, in seconden vanaf het begin van de opname |
| `label` | `flight_buzz` (vliegen) of `pollination_buzz` (trilbestuiving) |
| `confidence` | overal `user`: met de hand gelabeld |

| Label | Geluiden | Totale duur | Opnames |
|---|---|---|---|
| `flight_buzz` | 38 | 65 s | 21 |
| `pollination_buzz` | 10 | 90 s | 6 |

**Zo gebruik je ze:**

- **Gebruik alleen de 22 opnames die in dit bestand staan.** In de andere opnames kan ook hommelgeluid zitten, dus die zijn geen ruis.
- Alles zonder label in deze 22 opnames telt als ruis.
- **Houd deze drie paren altijd samen in train of in test.** In elk paar loopt een geluid van de ene opname door in de andere:
  - `20260526_115500` en `20260526_115600`: één lang geluid, 88% van alle `pollination_buzz`
  - `20260526_100900` en `20260526_101000`: `flight_buzz`
  - `20260526_103500` en `20260526_103600`: `flight_buzz`
- De labels zijn beter dan de oude, maar volgens Sam niet 100% zeker. Twijfel je? Luister naar de WAV en schrijf het op. Pas het labelbestand niet zelf aan.

## De andere bestanden in `new-data/`

| Bestand | Inhoud |
|---|---|
| `bee_ml_pipeline.m` | MATLAB-code van Sam: features, modellen en testen per opname |
| `spectogram_from_wav.m` | MATLAB-code van Sam voor een spectrogram |
| `labels_mat_to_csv.m` | zet de labels uit MATLAB om naar `bee_labels_new.csv` |
| `bee_ml_cv_results.csv` | scores van alle modellen van Sam |
| `bee_ml_class_scores.csv`, `bee_ml_per_file.csv` | scores van zijn beste model, per klasse en per opname |
| `bee_ml_window_predictions.csv` | voorspelling van zijn beste model per venster van 0,25 s |
| `bee_features_cache.mat`, `bee_model.mat` | features en model van Sam, alleen te openen in MATLAB |
| `test_labeling/` | één opname met labels in MATLAB-formaat |

In de resultaten van Sam zit ook het voorbeeld `080109-002` mee. Onze scores zijn daarom niet precies met de zijne te vergelijken.

## Het duidelijke voorbeeld

`080109-002.mp3` komt van internet en niet uit de kas. Je hoort er flight (rond 180 Hz) en pollination (rond 370 Hz) duidelijk in. Gebruik het om te leren luisteren en om spectrogrammen mee te vergelijken, **niet** om een model te trainen of te testen.

## De oude labels

`raw_labels/buzzdetection_labels.csv` bewaren we, omdat onze eerste resultaten ermee gemaakt zijn. Train er geen nieuwe modellen mee. `src/preprocessdata.py` en de notebooks van voor 17-12-2026 gebruiken dit bestand nog.
