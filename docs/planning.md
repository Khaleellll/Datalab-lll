# Planning per week

Ieder teamlid werkt 4 uur per week aan het project; Khaleel mag als teamleider meer uren en kaarten hebben. Het project is af op vrijdag 29-01-2027.
We tellen in lesweken. De Done-lijst op Trello heet naar de lesweek: **Done week 11**, **Done week 12**, enzovoort.
Khaleel is teamleider en sinds lesweek 14 de contactpersoon voor Sam. Tonna doet rapportage en documentatie; Malak doet literatuur en methode.
De fasen komen uit het plan van aanpak, hoofdstuk 5. Daar staat de oplevering in lesweek 18; lesweek 19 is de laatste week.
We volgen de data science life cycle: probleem begrijpen, data begrijpen, data voorbereiden, modelleren, evalueren en opleveren. Elke fase krijgt een plek in het rapport.

**Aangepast op 02-12-2026, na het gesprek met de docent:** lesweek 13 draait om feature engineering van de MFCC's en het vergelijken van modellen; lesweek 14 om unsupervised learning (clustering) en de labelkwaliteit. De labelcontrole schuift daarvoor van lesweek 13 naar 14, de grid search naar lesweek 14.

## Lesweken

| Lesweek | Data | Fase |
|---|---|---|
| 11 | 16-11 t/m 20-11-2026 | bord en werkwijze; start feature engineering |
| 12 | 23-11 t/m 27-11-2026 | XGBoost en eerste nieuwe features |
| 13 | 30-11 t/m 04-12-2026 | feature engineering MFCC; modellen vergelijken |
| 14 | 07-12 t/m 11-12-2026 | unsupervised (clustering); labelkwaliteit; grid search |
| 15 | 14-12 t/m 18-12-2026 | modelkeuze |
| – | 21-12-2026 t/m 01-01-2027 | kerstvakantie, geen kaarten |
| 16 | 04-01 t/m 08-01-2027 | eindevaluatie |
| 17 | 11-01 t/m 15-01-2027 | rapport en factsheet |
| 18 | 18-01 t/m 22-01-2027 | oplevering voorbereiden |
| 19 | 25-01 t/m 29-01-2027 | afronden |

## Afspraken voor het modelleren

- Train/test splitsen we altijd per opname (`StratifiedGroupKFold` op `source_file`), ook binnen de grid search.
- De testset gebruiken we één keer, in lesweek 16.
- Grid search mag in Google Colab. Het notebook gaat daarna terug in de repo, zonder outputs en met paden die ook lokaal werken.
- Nieuwe packages, zoals `xgboost`, voegen we toe met `uv add`.

## Lesweek 11 (16-11 t/m 20-11)
- Khaleel: skills `weekplanning` en `start-kaart` bouwen; Trello-bord inrichten.
- Tonna: Sam vragen of de opnames in Google Drive en Colab mogen staan (AVG); open vragen uit het datakwaliteitsrapport opvolgen; eerste besluitenverslag in `docs/`.
- Ahmed: feature importance op de huidige 64 features (permutation importance en mutual information): welke features hebben de meeste invloed op de klasse?
- Gamal: `xgboost` toevoegen met `uv add`; een Colab-notebook opzetten dat de repo en de data laadt.
- Malak: literatuur: welke audiofeatures onderscheiden buzz en flight (grondfrequentie, FFT, spectrogram, andere spectrale features)?

## Lesweek 12 (23-11 t/m 27-11)
- Khaleel: `preprocessdata.py` repareren (geen dubbele rijen) en de features opnieuw maken.
- Gamal: eerste XGBoost-model met groepsgewijze kruisvalidatie, vergeleken met de SVM uit `hommel_classificatie.ipynb`.
- Ahmed: features weglaten op basis van de importance: wordt het model beter of slechter?
- Malak: hyperparameters voor de grid search van XGBoost onderbouwen (welke, en welke waarden).
- Tonna: afspraak met Sam voorbereiden: resultaten van lesweek 11 en 12; opzet van het adviesrapport.

## Lesweek 13 (30-11 t/m 04-12): feature engineering MFCC
- Khaleel: dominante frequentie (FFT, 100–500 Hz); MFCC-extractie met instelbare parameters (`n_mfcc` 20/40, `n_fft` 512/2048, `n_mels` 64/128, delta-std en delta-delta); de nieuwe features controleren.
- Ahmed: MFCC stap voor stap narekenen (FFT, spectrogram, mel, log, DCT) en vergelijken met librosa; uitzoeken waarom de delta-features weinig toevoegen; feature importance op de beste MFCC-variant.
- Gamal: modellen vergelijken (SVM, XGBoost, random forest, logistische regressie) op dezelfde folds, eerst op de huidige features en daarna op de MFCC-varianten; de beste combinatie, ook per recorder.
- Malak: uitleg van de MFCC en onderbouwing van de parameters (voor het methodehoofdstuk); literatuur over clustering van insectengeluid, als voorbereiding op lesweek 14.
- Tonna: factsheet opzetten; besluitenverslag bijwerken; overzicht van ons werk per fase van de data science life cycle.

## Lesweek 14 (07-12 t/m 11-12): unsupervised en labelkwaliteit
- Gamal: clustering op alle seconden, ook de ongelabelde (UMAP met KMeans, GMM of HDBSCAN, op MFCC of mel-spectrogram); grid search XGBoost op de beste featureset.
- Ahmed: steekproef labelcontrole trekken en labelen (beoordelaar 1); Cohen's kappa; clusters vergelijken met de labels (ARI) en met de recorder.
- Malak: codeboek voor de labelcontrole; labelen (beoordelaar 2); methode van de labelcontrole.
- Khaleel: bandenergie in de flight- en buzz-band en hun verhouding; kortere vensters (500 en 250 ms) voor de beste featureset.
- Tonna: resultaten samenvatten voor Sam: is de data voldoende (beslismoment uit het plan)?; factsheet: tekst over de vraag en de data.

## Lesweek 15 (14-12 t/m 18-12)
- Gamal: alle modellen vergelijken en een keuze maken (macro-F1, precision buzz, spreiding over de folds); als lesweek 14 daar aanleiding voor geeft, ook met cluster-features of semi-supervised (label propagation).
- Khaleel: gesprek met Sam op woensdag 16-12 om 15:00; resultaten per recorder (16 kHz en 384 kHz); pipeline opschonen.
- Ahmed: fouten van het gekozen model beluisteren (kwalitatieve foutanalyse).
- Malak: methodehoofdstuk van het adviesrapport.
- Tonna: eerste versie van het datahoofdstuk; resultatenhoofdstuk opzetten.

## Kerstvakantie (21-12-2026 t/m 01-01-2027): geen kaarten

## Lesweek 16 (04-01 t/m 08-01)
- Gamal: eindmodel één keer testen op de testset; confusion matrix en metrics.
- Khaleel: betrouwbaarheidsintervallen en spreiding over de folds.
- Ahmed: foutanalyse van het eindmodel uitschrijven.
- Malak: discussie en beperkingen.
- Tonna: eerste versie van de factsheet.

## Lesweek 17 (11-01 t/m 15-01)
- Khaleel: code documenteren en de README bijwerken voor de overdracht aan het lectoraat.
- Gamal: externe validatie op publieke data, alleen als de minimumnorm gehaald is; anders robuustheid per recorder uitschrijven.
- Ahmed: poster.
- Tonna en Malak: adviesrapport: conclusie en advies.

## Lesweek 18 (18-01 t/m 22-01)
- Iedereen: review van rapport, factsheet en code.
- Gamal en Ahmed: presentatie.
- Tonna: alles samenvoegen tot de opleverversie.

## Lesweek 19 (25-01 t/m 29-01)
- Iedereen: eindpresentatie en individueel portfolio.
- Vrijdag 29-01: alles opgeleverd.
