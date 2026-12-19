# Voortgang lesweek 14: is de data voldoende?

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

Voor het gesprek met Sam Aerts op 16-12-2026. Bij elke uitkomst staat de bron. Open vragen staan apart onderaan.

## Antwoord op de vraag van Sam

Sam vroeg hoe we kunnen onderbouwen dat 250 gelabelde hommelseconden te weinig zijn. We hebben het model getraind op 20% tot 100% van de trainingsopnames (per opname gekozen, dezelfde folds en testset als de modelvergelijking) en gekeken of de macro-F1 nog stijgt.

| # | Uitkomst | Bron |
|---|---|---|
| 1 | **Buzz of flight: de score stijgt nog.** SVM van 0,43 naar 0,60 en XGBoost van 0,48 naar 0,57 (van ca. 40 naar ca. 166 hommelseconden in de training). Op de trainingsdata scoort het model 0,96 tot 1,00: het leert de trainingsdata uit het hoofd. Meer gelabelde hommeldata helpt hier waarschijnlijk. | PR #22, `notebooks/archief-oude-labels/leercurve.ipynb` |
| 2 | **Hommel of ruis: de curve vlakt af rond 0,75 tot 0,78.** Van 60% naar 100% komt er nog 0,01 tot 0,03 bij. Meer data van dezelfde soort helpt hier weinig; winst moet komen uit betere features, labelkwaliteit en het verschil tussen de recorders. | PR #22, `notebooks/archief-oude-labels/leercurve.ipynb` |
| 3 | **Hoeveel data dan?** Ruwe rekensom: bij 0,05 tot 0,07 winst per verdubbeling zou buzz/flight pas bij 16 tot 32 keer zoveel hommeldata op 0,90 komen. Dat is een indicatie, geen voorspelling. Meer seconden uit dezelfde opnames helpen minder dan nieuwe opnames op andere dagen en bij andere planten. | PR #22, `notebooks/archief-oude-labels/leercurve.ipynb` |
| 4 | **Zonder labels vormen de seconden geen hommelgroepen.** De sterkste structuur is de recorder (16 kHz tegenover 384 kHz), niet het gedrag. De clusters vallen niet samen met buzz, flight en ruis (ARI 0,07 of lager). Een model kan dus de recorder leren in plaats van het gedrag; scores per recorder blijven nodig. | `notebooks/archief-oude-labels/clustering.ipynb` (branch `taak/clustering`, nog niet in `main`) |

**Kanttekeningen:** de spreiding over de folds is groot (0,07 tot 0,14), en recorder en opnamedag vallen samen (`docs/notitie-samplerate.md`). De curve loopt maar tot ca. 166 hommelseconden, omdat de testset opzij staat.

## Nog niet beschikbaar

- Spectrogrammen van buzz, flight en ruis (`notebooks/archief-oude-labels/spectrogrammen.ipynb`, branch `taak/spectrogrammen`): nog niet samengevat.
- Labelcontrole (Cohen's kappa): nog niet uitgevoerd.

## Open vragen voor Sam

1. Welke features en welk script gebruikte u voor uw random forest (accuracy 95%, macro-F1 0,91), en hoe is de data daarbij gesplitst?
2. Bestaan de opnames van 24 maart 12:04 en 13 april 11:31 nog? Deze vraag is op 9 december niet aan bod gekomen.
3. Hoe is het verschil tussen `buzz` en `flight` vastgesteld, en wie heeft gelabeld?
4. Hoort `silence` nog bij de klassen?

Eerder beantwoord: welke recorder het lectoraat straks gebruikt is nog niet bekend (9 december). Zie `docs/besluiten-2026-11-20.md`.
