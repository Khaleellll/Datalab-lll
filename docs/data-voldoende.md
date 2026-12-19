# Is de data voldoende?

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

Samenvatting voor Sam Aerts, stand 16-12-2026. Bij elke uitkomst staat de bron. Alle scores komen uit 5-voudige kruisvalidatie, per opname gesplitst; de testset is nog niet gebruikt (lesweek 16).

## Het antwoord in het kort

- **Buzz tegenover flight: nee, nog niet.** De score stijgt nog met meer data en het model leert de trainingsdata uit het hoofd. Meer gelabelde hommeldata helpt hier waarschijnlijk.
- **Hommel tegenover ruis: meer data van dezelfde soort helpt weinig.** De curve is al bijna vlak. Winst moet komen uit betere features, betere labels en het verschil tussen de recorders.
- Geen enkel model haalt tot nu toe de norm van 0,90 uit het plan van aanpak (PR #18). Dat ligt dus niet alleen aan de hoeveelheid data.

## De vraag van Sam

Op 30 oktober vroeg Sam hoe we kunnen zeggen dat 250 gelabelde seconden (`buzz` en `flight`) te weinig zijn, zonder te kwantificeren hoeveel data nodig is en welke nauwkeurigheid dat oplevert (`docs/besluiten-2026-11-20.md`, "Verwachting van Sam"). De leercurve hieronder is ons antwoord.

## Scores tot nu toe

| Wat | Score (macro-F1, gemiddelde ± sd over 5 folds) | Bron |
|---|---|---|
| SVM, drie klassen, 64 features | 0,566 ± 0,153 | PR #18, `notebooks/archief-oude-labels/modellen_vergelijken.ipynb` |
| Logistische regressie, XGBoost, random forest (zonder tuning) | 0,507, 0,470 en 0,380 | idem |
| XGBoost na grid search (288 combinaties), 66 features | 0,543 ± 0,081 (zonder tuning 0,468) | PR #17, `notebooks/archief-oude-labels/grid_search_xgboost.ipynb` |
| SVM, 66 features (met dominante frequentie) | 0,548 ± 0,143 | PR #17 |
| MFCC-varianten (40 MFCC's, fijnere FFT, extra delta's) | verschil met de standaard 0,03 of kleiner | PR #18, `notebooks/archief-oude-labels/modellen_mfcc_varianten.ipynb` |
| Hommel tegenover ruis | rond 0,75 tot 0,78 (SVM en XGBoost) | PR #22, `notebooks/archief-oude-labels/leercurve.ipynb` |

**Per klasse** (PR #17, SVM tegenover getunede XGBoost): precision van `buzz` 0,38 en 0,45, met een enorme spreiding over de folds (sd ongeveer 0,44); recall van `buzz` 0,36 en 0,30; F1 van `flight` ongeveer 0,33 bij beide. Het verschil tussen de modellen valt binnen de spreiding.

**Per recorder** (PR #17, SVM en getunede XGBoost):

| Recorder | Macro-F1 | Opnames, buzz, flight (trainingsset) |
|---|---|---|
| 16 kHz | 0,635 en 0,595 | 59 opnames, 89 buzz, 79 flight |
| 384 kHz | 0,377 en 0,364 | 8 opnames, 31 buzz, 9 flight |

Op 384 kHz wordt `flight` bijna niet herkend. Door het kleine aantal seconden zijn deze scores erg onzeker. Recorder en opnamedag vallen samen (`docs/notitie-samplerate.md`).

## De leercurve

Gamal trainde de SVM en de getunede XGBoost op 20% tot 100% van de trainingsopnames (per opname gekozen, dezelfde folds en testset), zie PR #22.

| Vraag | Uitkomst |
|---|---|
| Buzz of flight | De score stijgt nog: SVM van 0,43 naar 0,60, XGBoost van 0,48 naar 0,57 (van ca. 40 naar ca. 166 hommelseconden). Op de trainingsdata scoort het model 0,96 tot 1,00: een gat van 0,36 tot 0,43. |
| Hommel of ruis | De curve vlakt af rond 0,75 tot 0,78. Van 60% naar 100% komt er 0,01 tot 0,03 bij. |
| Hoeveel data dan? | Ruwe rekensom: bij 0,05 tot 0,07 winst per verdubbeling zou buzz/flight pas bij 16 tot 32 keer zoveel hommeldata op 0,90 komen. Dat is een indicatie, geen voorspelling. |

**Kanttekeningen:** de spreiding over de folds is groot (0,07 tot 0,14); de curve loopt maar tot ca. 166 hommelseconden; en `buzz` zit in weinig opnames (11 trainingsopnames, waarvan twee met samen 76 seconden). Bovendien leunt onze buzz-score op één lang geluid van 26 mei: houden we dat bij elkaar in de splitsing, dan zakt de macro-F1 van 0,57 naar 0,48 (`notebooks/archief-oude-labels/spectrogrammen.ipynb`, branch `taak/spectrogrammen`). Het aantal onafhankelijke `buzz`-gebeurtenissen is dus kleiner dan het aantal seconden doet vermoeden.

## Advies voor het beslismoment

Het plan van aanpak vraagt: is de data voldoende of is extra data nodig? Ons voorstel:

1. **Voor buzz tegenover flight is extra data nodig**, maar liefst **nieuwe opnames** op andere dagen en bij andere planten, met de recorder die het lectoraat straks gebruikt. Meer seconden uit dezelfde opnames helpen minder.
2. **Voor hommel tegenover ruis is meer data niet de eerste stap.** We richten ons eerst op features, de labelcontrole (Cohen's kappa) en de scores per recorder.
3. **Publieke data** kan extra voorbeelden geven (besluit 5, 30 oktober), maar de keuze is aan ons en de labels moeten we eerst controleren.

## Open vragen voor Sam

- Welke recorder gebruikt het lectoraat straks, en komen er nieuwe opnames? (Op 9 december: nog geen idee.)
- Is het lange geluid van 26 mei 11:55:29 tot 11:56:45 echt trilbestuiving?
- Mag het resultaat van deze samenvatting als beslismoment gelden, of wil Sam eerst de labelcontrole zien?
