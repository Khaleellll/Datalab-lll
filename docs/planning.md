# Planning per week

Ieder teamlid werkt 4 uur per week aan het project; Khaleel mag als teamleider meer uren en kaarten hebben. Het project is af op vrijdag 29-01-2027.
We tellen in lesweken. De Done-lijst op Trello heet naar de lesweek: **Done week 11**, **Done week 12**, enzovoort.
Khaleel is teamleider, beheert de planning en de besluiten, en is sinds lesweek 14 de contactpersoon voor Sam. Tonna doet rapportage en documentatie; Malak doet literatuur en methode.
De fasen komen uit het plan van aanpak, hoofdstuk 5. Daar staat de oplevering in lesweek 18; lesweek 19 is de laatste week.
We volgen de data science life cycle: probleem begrijpen, data begrijpen, data voorbereiden, modelleren, evalueren en opleveren. Elke fase krijgt een plek in het rapport.

**Aangepast op 02-12-2026, na het gesprek met de docent:** lesweek 13 draait om feature engineering van de MFCC's en het vergelijken van modellen; lesweek 14 om unsupervised learning (clustering) en de labelkwaliteit. De labelcontrole schuift daarvoor van lesweek 13 naar 14, de grid search naar lesweek 14.

**Aangepast op 19-12-2026, na het gesprek met Sam van 17-12:** Sam heeft de opnames opnieuw gelabeld. Alles vanaf lesweek 15 draait om de nieuwe labels. Lesweek 15 doen we in de kerstvakantie; dat is met het team afgesproken. Eerst kijken en luisteren, dan pas modellen verbeteren. Wat er vervalt, staat onderaan.

## Lesweken

| Lesweek | Data | Fase |
|---|---|---|
| 11 | 16-11 t/m 20-11-2026 | bord en werkwijze; start feature engineering |
| 12 | 23-11 t/m 27-11-2026 | XGBoost en eerste nieuwe features |
| 13 | 30-11 t/m 04-12-2026 | feature engineering MFCC; modellen vergelijken |
| 14 | 07-12 t/m 11-12-2026 | unsupervised (clustering); labelkwaliteit; grid search |
| 15 | 19-12-2026 t/m 06-01-2027 (kerstvakantie) | opnieuw beginnen met de nieuwe labels: data begrijpen, data voorbereiden, eerste modellen |
| 16 | 07-01 t/m 08-01-2027, start met het gesprek met Sam | feedback verwerken; features en modellen verbeteren |
| 17 | 11-01 t/m 15-01-2027 | modelkeuze en eindevaluatie; hoofdstukken schrijven |
| 18 | 18-01 t/m 22-01-2027 | rapport en factsheet af; oplevering voorbereiden |
| 19 | 25-01 t/m 29-01-2027 | afronden |

## Afspraken voor het modelleren

Deze afspraken gelden vanaf 19-12-2026, voor de nieuwe labels.

- **Data:** alleen de 22 opnames in `bee_labels_new.csv`. Alles zonder label in die opnames is ruis.
- **Vensters:** 0,25 seconde, met stappen van 0,125 seconde. Vensters op de rand van een geluid tellen niet mee.
- **Testen per opname om de beurt:** elke groep opnames is één keer de test, de rest is train. Er is geen aparte testset (besluit 16 in `docs/besluiten-2026-11-20.md`).
- **Opnames waarin één geluid doorloopt, vormen samen één groep** (besluit 17). Zo blijven er 19 groepen over.
- **Keuzes maken we binnen de trainingsopnames:** features, filters en instellingen kiezen we nooit op de opname waarop we testen.
- **Scores:** per klasse en per opname, met macro-F1 als hoofdscore. Altijd ernaast: de score van "alles is ruis", en de uitkomst met en zonder het lange geluid.
- **Hyperparameters zoeken** we pas als de features genoeg verschil laten zien (advies van Sam, 09-12).
- Nieuwe packages voegen we toe met `uv add`.

De resultaten van lesweek 11 t/m 14 zijn gemaakt met de oude labels en een andere splitsing (`StratifiedGroupKFold`). Ze zijn niet te vergelijken met de nieuwe.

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

## Lesweek 15 (19-12 t/m 06-01, kerstvakantie): opnieuw beginnen
- Khaleel: nieuwe data klaarzetten; labels omzetten naar vensters (23-12); EDA van de nieuwe labels; planning en besluiten; datahoofdstuk; het verhaal van ons proces voor Sam.
- Tonna: het spectrogram-script van Sam omzetten naar Python (28-12); spectrogrammen van alle 48 geluiden; beschrijven waar we het verschil zien.
- Malak: filters testen (bandpass, vast achtergrondgeluid aftrekken); opschrijven wat werkte en wat niet.
- Ahmed: de nieuwe labels beluisteren; het lange geluid in stukjes beoordelen; zoeken naar hommels zonder label.
- Gamal: eerste model voor hommel of ruis; flight of pollination met en zonder het lange geluid; vergelijken met Sam.

## Lesweek 16 (07-01 t/m 08-01): feedback van Sam verwerken
Donderdag 07-01 om 12:00: gesprek met Sam. Pas daarna maken we de kaarten definitief.
- Khaleel: gesprek met Sam en het verslag; features toevoegen die in de spectrogrammen het verschil laten zien (grondtoon, harmonischen, sterkte van de piek), met het beste filter van Malak.
- Gamal: de modellen opnieuw trainen met de verbeterde features en vergelijken met de eerste versie.
- Ahmed: fouten van het model beluisteren: gemiste hommels en vals alarm. Zitten de fouten bij de geluiden die we zelf zwak of twijfelachtig vonden?
- Malak: methodehoofdstuk: labels, filters, vensters en de manier van testen.
- Tonna: hoofdstuk resultaten opzetten; factsheet aanpassen aan de nieuwe labels.

## Lesweek 17 (11-01 t/m 15-01): modelkeuze en eindevaluatie
Op vrijdag 15-01 staan het model en de resultaten vast. Daarna veranderen we alleen nog teksten.
- Gamal: één model kiezen en onderbouwen; confusion matrix en scores per klasse en per opname.
- Khaleel: hoe zeker zijn de scores (spreiding over de opnames)?; pipeline opschonen, zodat één commando alles opnieuw maakt.
- Ahmed: foutanalyse uitschrijven; is dit genoeg data (leercurve met de nieuwe labels)?
- Malak: discussie, beperkingen en vervolgonderzoek, ook wat niet werkte.
- Tonna: hoofdstuk resultaten schrijven; resultaten in de factsheet zetten.

## Lesweek 18 (18-01 t/m 22-01): rapport en factsheet af
- Khaleel: code en README klaarmaken voor de overdracht aan het lectoraat; het hele rapport nalezen.
- Tonna en Malak: conclusie en advies, ook over de recorder; alles samenvoegen tot de opleverversie.
- Gamal en Ahmed: poster en presentatie.
- Iedereen: review van rapport, factsheet en code.

## Lesweek 19 (25-01 t/m 29-01)
- Iedereen: eindpresentatie en individueel portfolio.
- Vrijdag 29-01: alles opgeleverd.

## Wat vervalt of verschuift sinds 17-12

| Onderdeel | Wat gebeurt ermee | Waarom |
|---|---|---|
| Eén keer testen op een aparte testset (was lesweek 16) | vervalt | Er zijn te weinig opnames met pollination (besluit 16). |
| Grote grid search voor XGBoost, ook in Colab | wacht | Eerst betere features. Voor Colab wachten we ook nog op antwoord van Sam over de AVG. |
| Steekproef labelcontrole en Cohen's kappa op de oude labels | vervangen | Ahmed beluistert nu de nieuwe labels; het lange geluid beoordelen Ahmed en Khaleel los van elkaar. |
| Clusters als extra features en semi-supervised leren | vervalt | Clustering deden we op de oude labels. Het blijft in het rapport staan als eerder werk. |
| Externe validatie op publieke data | alleen als er tijd over is | Anders wordt het een advies voor vervolgonderzoek. |
| Resultaten per recorder (16 en 384 kHz) vergelijken | alleen beschrijven | Maar één van de 22 opnames is 384 kHz. |
