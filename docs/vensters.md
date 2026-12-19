# Vensters van de nieuwe labels

De nieuwe labels van Sam hebben een begin en eind per geluid. Een model heeft gelijke stukjes nodig. Daarom knippen we de opnames in korte vensters met een label en features.

## Zo maak je de tabel

```bash
uv sync
uv run vensters
```

Dit duurt ongeveer 2 minuten. Nodig: `data/new-data/bee_labels_new.csv` en de WAV-bestanden in `data/raw_data/`. Het resultaat staat in `data/processed_data/vensters_250ms_125ms.csv`.

Andere vensters? Bijvoorbeeld `uv run vensters --win 0.5 --hop 0.25`. Die komen in een eigen bestand.

**Controle:** aan het eind moet er staan: `10177 windows, 22 recordings, 19 groups`.

| Label | Vensters | Opnames | Groepen |
|---|---|---|---|
| `noise` | 9.024 | 22 | 19 |
| `flight_buzz` | 448 | 21 | 19 |
| `pollination_buzz` | 705 | 6 | 4 |

## Hoe een venster zijn label krijgt

Een venster duurt 0,25 seconde. Elke 0,125 seconde begint een nieuw venster, dus ze overlappen.

- **Helemaal binnen een gelabeld geluid:** het label van dat geluid.
- **Meer dan 0,25 seconde van elk geluid af:** `noise`.
- **Op de rand van een geluid:** telt niet mee en staat niet in de tabel (313 vensters).

Dit zijn dezelfde regels als in het script van Sam. Alle 10.177 vensters hebben hetzelfde label als in zijn resultaten.

## Kolommen

| Kolom | Betekenis |
|---|---|
| `source_file` | de opname |
| `group` | **gebruik deze voor train en test**, zie hieronder |
| `recorder_hz` | 16000 of 384000; alles is omgezet naar 16 kHz |
| `start_s`, `end_s` | begin en eind van het venster in de opname |
| `label` | `noise`, `flight_buzz` of `pollination_buzz` |
| `event` | nummer van het geluid: de rij in `bee_labels_new.csv`, vanaf 1. 0 is ruis. |
| `mfcc_...` t/m `dominant_freq_100_500_rel` | 46 features die we eerder ook gebruikten, zonder de delta's |
| `sam_...` | 28 features uit het script van Sam, omgezet naar Python |

`source_file` t/m `event` zijn geen features. Geef ze dus niet aan het model.

Van de `sam_`-features horen `sam_snr_...`, `sam_sacf_...`, `sam_rough_...` en dezelfde namen met `sam_d_` bij zijn set "auditory" (18 features). Daarmee haalde hij zijn beste score. De andere 10 zijn zijn set "compact".

## Splits altijd op `group`

Bij drie paren opnames van 26 mei loopt een geluid door van de ene opname in de volgende. Die opnames hebben dezelfde groep:

- `100900` + `101000`
- `103500` + `103600`
- `115500` + `115600`

Splits je op `source_file`, dan zit een deel van zo'n geluid in train en de rest in test. Het model herkent dan het geluid in plaats van het gedrag.

```python
import pandas as pd
from sklearn.model_selection import LeaveOneGroupOut

df = pd.read_csv("../data/processed_data/vensters_250ms_125ms.csv")
y = df["label"]
X = df.filter(like="sam_")

for train, test in LeaveOneGroupOut().split(X, y, groups=df["group"]):
    ...
```

Dat dit veel uitmaakt, blijkt uit een snelle controle met een SVM op de set "auditory":

| Splitsing | Macro-F1 | F1 ruis | F1 flight | F1 pollination |
|---|---|---|---|---|
| per opname, zoals Sam | 0,56 | 0,90 | 0,34 | 0,45 |
| per groep, zoals wij | 0,43 | 0,91 | 0,29 | 0,08 |

Dit is alleen een controle van de tabel, geen eindresultaat. De modellen maakt Gamal.

## Let op

- **Het lange geluid** is `event` 43 en 44. Dat zijn 634 van de 705 vensters met pollination. Zonder: `df[~df["event"].isin([43, 44])]`.
- **Vier geluiden staan niet in de tabel** (`event` 16, 21, 23 en 31). Ze zijn zo kort dat er geen heel venster in past.
- **Veel vensters is niet hetzelfde als veel voorbeelden.** De vensters overlappen en komen uit maar 44 geluiden. Noem daarom altijd ook het aantal geluiden en opnames.
- **De klassen zijn scheef verdeeld:** 89% is ruis. Kijk dus niet alleen naar de accuracy.
