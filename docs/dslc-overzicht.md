# Overzicht per fase van de data science life cycle

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

Stand: 16-12-2026. Dit is het geraamte voor het adviesrapport: per fase wat we deden, waarom, waar het staat en wat nog ontbreekt. De hoofdstukindeling staat in `docs/adviesrapport-opzet.md`.

**Waar het staat:** een PR-nummer of bestand zonder teken staat in `main`. Met een **\*** staat het nog niet in `main`: dan staat de branch erbij, en het PR-nummer als we dat kennen. De fasen volgen `docs/planning.md`; we gaan soms terug naar een eerdere fase.

| Fase | Rapporthoofdstuk | Stand |
|---|---|---|
| 1. Probleem begrijpen | 2 Inleiding | grotendeels af |
| 2. Data begrijpen | 3 Data | bijna af; labelcontrole loopt |
| 3. Data voorbereiden | 4 Methode | af, met verbeterpunten |
| 4. Modelleren | 4 Methode, 5 Resultaten | modelkeuze volgt in lesweek 15 |
| 5. Evalueren | 5 Resultaten, 6 Discussie | eindtest nog niet gedaan |
| 6. Opleveren | 7 Conclusie en advies | opzetten gestart |

## 1. Probleem begrijpen

- **Wat we deden:** kennismakingsgesprek met Sam (22 september), plan van aanpak met vraag, deelvragen en norm, en daarna gesprekken met besluiten (30 oktober, 9 december). Literatuur over de frequenties van buzz en flight.
- **Waarom:** we moeten weten wat het lectoraat wil beslissen voordat we modelleren, en wanneer het model goed genoeg is.
- **Waar:** `docs/Plan_van_Aanpak_DataLab_III_Hommelgeluid_versie3.docx`; `docs/besluiten-2026-11-20.md` (PR #15); `docs/literatuur-audiofeatures.md` \* (`taak/literatuur-audiofeatures`, PR #9); `docs/gesprek-sam-2026-12-09.md` \* (`taak/gesprek-sam-0912`).
- **Ontbreekt:** bevestiging van de norm (90% of 95%, en voor welke stap); antwoord op de AVG-vraag over Drive en Colab; antwoord over `silence` en over de twee ontbrekende opnames.

## 2. Data begrijpen

- **Wat we deden:** exploratieve analyse (150 opnames, 9.198 seconden, 3.716 gelabeld); datakwaliteit; de twee recorders (16 en 384 kHz) die samenvallen met de opnamedag; spectrogrammen van buzz, flight en ruis; clustering op alle seconden; een steekproef voor de labelcontrole.
- **Waarom:** de data is niet door ons verzameld en de labels zijn door één persoon gezet. Eerst moeten we weten of ze bruikbaar zijn.
- **Waar:** `notebooks/archief-oude-labels/eda_gecombineerd.ipynb`; `docs/Datakwaliteit hommelopnames.pdf`; `notebooks/archief-oude-labels/samplerate_check.ipynb` en `docs/notitie-samplerate.md` (PR #7); `notebooks/archief-oude-labels/spectrogrammen.ipynb` \* (`taak/spectrogrammen`); `notebooks/archief-oude-labels/clustering.ipynb` \* (PR #23); `docs/labelcontrole-codeboek.md` \* (PR #30); `notebooks/archief-oude-labels/labelcontrole_steekproef.ipynb` \* (`taak/labelcontrole-steekproef`).
- **Wat we vonden:** de sterkste structuur is de recorder, niet het gedrag (clustering). In slechts ongeveer 9% van de buzz- en 8% van de flight-seconden is een hommel duidelijk te zien in het spectrogram. De buzz-score leunt voor een groot deel op één lang geluid.
- **Ontbreekt:** Cohen's kappa (beide beoordelaars moeten nog labelen); antwoord van Sam over het lange buzz-geluid van 26 mei; het gebruik van de ongelabelde seconden als zoekfilter.

## 3. Data voorbereiden

- **Wat we deden:** het script gerepareerd (elke seconde stond twee keer in het bestand); klassen samengevoegd tot `buzz`, `flight` en `ruis`; nieuwe features (dominante frequentie, 40 MFCC's, vier MFCC-varianten); feature importance en features weglaten; delta-features onderzocht; testset opzij gezet en splitsen per opname.
- **Waarom:** seconden uit één opname lijken op elkaar, dus willekeurig splitsen maakt de score te goed. Nieuwe features moesten het verschil tussen buzz en flight vergroten.
- **Waar:** `src/preprocessdata.py` (PR #5 en #16); `notebooks/archief-oude-labels/feature_importance.ipynb` (PR #6); `notebooks/archief-oude-labels/features_fft_check.ipynb` (PR #19), de controle van de nieuwe features; `notebooks/archief-oude-labels/features_weglaten.ipynb` \*; `notebooks/delta_features.ipynb` \* (`taak/mfcc-stap-voor-stap`); `notebooks/feature_importance_mfcc40.ipynb` \* (`taak/feature-importance-mfcc`); `notebooks/archief-oude-labels/mfcc_stap_voor_stap.ipynb` \* (`taak/mfcc-narekenen`); `docs/mfcc-uitleg.md` \* (`taak/mfcc-theorie`).
- **Wat we vonden:** de extra features en MFCC-varianten leveren hooguit 0,03 macro-F1 op. Het weglaten van 13 zwakke features (vooral delta's) kost vrijwel niets (macro-F1 0,564 tegenover 0,566).
- **Ontbreekt:** voorbewerking van het geluid volgens de literatuur (bijvoorbeeld de brom rond 110 Hz eruit filteren), zoals Sam voorstelde; kortere vensters en bandenergie (Khaleel); een duidelijke keuze van de definitieve featureset.

## 4. Modelleren

- **Wat we deden:** een baseline en vier modellen (SVM, logistische regressie, random forest, XGBoost) vergeleken op dezelfde folds; een grid search voor XGBoost (288 combinaties); de modellen ook op de MFCC-varianten.
- **Waarom:** we weten niet vooraf welk model past, en de vergelijking moet eerlijk zijn: dezelfde folds, groepen per opname, macro-F1.
- **Waar:** `notebooks/archief-oude-labels/xgboost_baseline.ipynb` (PR #4); `notebooks/colab_start.ipynb` (PR #3); `docs/grid-search-xgboost.md` (PR #10); `notebooks/archief-oude-labels/grid_search_xgboost.ipynb` \* (PR #17); `notebooks/archief-oude-labels/modellen_vergelijken.ipynb` en `notebooks/archief-oude-labels/modellen_mfcc_varianten.ipynb` \* (PR #18); `notebooks/hommel_classificatie.ipynb` \* (`taak/hommel-classificatie`).
- **Wat we vonden:** de SVM is het beste (macro-F1 ongeveer 0,55 tot 0,57 met drie klassen); de getunede XGBoost komt er niet overheen.
- **Ontbreekt:** de definitieve keuze van het model (lesweek 15); de keuze tussen twee stappen en drie klassen tegelijk; een vervolg op Sams opmerking dat tunen te vroeg is zolang de features te weinig onderscheid geven.

## 5. Evalueren

- **Wat we deden:** scores per fold en per recorder; een leercurve (hoeveel data is genoeg); clustering en spectrogrammen als controle; de buzz-score gecontroleerd met een splitsing per geluid.
- **Waarom:** de score moet eerlijk zijn voordat we er een advies op baseren.
- **Waar:** `notebooks/archief-oude-labels/leercurve.ipynb` \* (PR #22); `notebooks/archief-oude-labels/spectrogrammen.ipynb` \* (hoofdstuk 6); `docs/voortgang-sam-week14.md` \* (`taak/voortgang-sam-week14`).
- **Wat we vonden:** hommel tegenover ruis vlakt af rond 0,75 tot 0,78; buzz tegenover flight stijgt nog met meer data. Houden we het lange geluid bij elkaar, dan zakt de macro-F1 van 0,57 naar 0,48.
- **Ontbreekt:** de eenmalige test op de testset (lesweek 16); confusion matrix en betrouwbaarheidsintervallen; foutanalyse door te luisteren (Ahmed); Cohen's kappa; externe validatie op publieke data (alleen als de norm gehaald wordt).

## 6. Opleveren

- **Wat we deden:** de opzet van het adviesrapport en de factsheet; een voortgangsverslag voor Sam; werkwijze en planning vastgelegd.
- **Waarom:** de oplevering is op 29 januari; de opzet legt vast wie wat schrijft.
- **Waar:** `docs/adviesrapport-opzet.md` \* en `docs/factsheet-opzet.md` \* (`taak/factsheet`); `docs/planning.md`; `docs/werkwijze-git.md` (PR #1).
- **Ontbreekt:** de hoofdstukken zelf; factsheet; poster en presentatie; code documenteren en de README bijwerken voor de overdracht aan het lectoraat; het adviesrapport met concrete vervolgstappen.
