# Voortgang lesweek 11 en 12

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

Voor het gesprek met Sam Aerts. Per uitkomst staat de bron. Wat nog niet af is, staat onderaan bij "Nog niet beschikbaar".

## Uitkomsten

| # | Uitkomst | Bron |
|---|---|---|
| 1 | De dataset heeft 150 opnames en 9.198 unieke seconden. Daarvan zijn 3.716 seconden gelabeld, waaronder 139 `buzz` en 111 `flight`. De rest (5.482) heeft geen label. | `notebooks/archief-oude-labels/eda_gecombineerd.ipynb` |
| 2 | Elke seconde stond twee keer in het featurebestand (18.396 rijen). Het script is gerepareerd; het bestand heeft nu 9.198 rijen. De modelscores zijn daardoor niet veranderd. | PR #5 `taak/fix-dubbele-rijen`; `notebooks/archief-oude-labels/xgboost_baseline.ipynb`, onderdeel 9 |
| 3 | Er zijn twee soorten opnames: 138 op 16 kHz (8.094 seconden, alle van 26 mei) en 12 op 384 kHz (1.107 seconden, maart en april). Recorder en opnamedag vallen dus samen. | `docs/notitie-samplerate.md`; `notebooks/archief-oude-labels/samplerate_check.ipynb` |
| 4 | Boven 8 kHz onderscheidt hommelgeluid zich van ruis, maar `buzz` niet van `flight`. Het gaat om weinig seconden (50 buzz en 12 flight), dus dit is een aanwijzing, geen bewijs. Advies: de hoofdpipeline blijft op 16 kHz. | `docs/notitie-samplerate.md` |
| 5 | XGBoost zonder tuning haalt gemiddeld een macro-F1 van 0,47 en de SVM 0,57. De SVM wint in 4 van de 5 folds, maar het verschil is kleiner dan de spreiding tussen de folds. De precision van `buzz` is 0,39 (XGBoost) en 0,41 (SVM), met veel spreiding per fold. XGBoost vindt 15% van de buzz-seconden, de SVM 44%. | `notebooks/archief-oude-labels/xgboost_baseline.ipynb`, onderdelen 7 en 8 |
| 6 | De opzet van de grid search voor XGBoost ligt vast: 288 combinaties (1.440 modelrondes), en een kleinere variant van 48 combinaties. | `docs/grid-search-xgboost.md` |

## Nog niet beschikbaar

- **Feature importance:** het notebook staat in de repo, maar de uitkomsten zijn nog niet samengevat. De stap "features weglaten op basis van de importance" is nog niet gedaan. Bron: `notebooks/archief-oude-labels/feature_importance.ipynb`.
- **Grid search:** nog niet uitgevoerd, dus er zijn nog geen getunede XGBoost-scores.
- **Literatuur over audiofeatures:** nog niet in `main`.

## Open vragen voor Sam

1. Mogen de opnames in Google Drive en Colab, en onder welke voorwaarden (AVG)?
2. Mogen ongelabelde seconden als ruis worden behandeld, of laten we ze weg?
3. Waarom verschillen de 384 kHz-opnames van de 16 kHz-opnames, en met welke recorder wordt straks opgenomen?
4. Bestaan de opnames van 13 april 11:31 en 24 maart 12:04 nog, en hoe is het tijdstip van een label bepaald?
5. Hoort `silence` nog bij de klassen?
6. Hoe is het verschil tussen `buzz` en `flight` vastgesteld, en wie heeft gelabeld?

Zie voor de eerdere antwoorden van Sam het gesprek van 30 oktober.
