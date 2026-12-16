# Opzet factsheet

De factsheet voor het lectoraat Smart Sensor Systems. De definitieve tekst en de resultaten volgen in lesweek 16. Bronnen: plan van aanpak (hoofdstuk 3, 4 en bijlage A), `docs/planning.md`.

## Doelgroep

Dr. Sam Aerts en het Horti-Sensor cluster: onderzoekers en data scientists die het 5G-onderzoek in de proefkas van Tomatoworld doen. Ze kennen het project, maar hebben het rapport niet gelezen. Ze willen weten of ze microfoons kunnen gebruiken om hommelgedrag te volgen. Het bewijs staat in het adviesrapport.

## Wat de lezer moet onthouden

1. **Het antwoord:** kan een model hommelgeluid van ruis onderscheiden, en daarbinnen `buzz` van `flight`, en hoe goed?
2. **Hoe zeker dat is:** op welke test de score berust en wat de grenzen zijn (twee recorders, weinig `buzz`).
3. **Wat het lectoraat nu moet doen:** welke recorder, welke extra opnames.

## Omvang

Sam vroeg om een factsheet van **twee pagina's** (plan van aanpak, bijlage A); de kaart zegt één pagina. We maken twee A4's, waarvan **pagina 1 op zichzelf genoeg is**: wie alleen die pagina leest, heeft de drie boodschappen. Pagina 2 onderbouwt. Als Sam één pagina bedoelt, houden we pagina 1. Khaleel bevestigt dit bij Sam.

## Blokken, op volgorde

| # | Blok | Pag. | Inhoud |
|---|---|---|---|
| 0 | **Kernboodschap** | 1 | Titel, team, datum, en in twee of drie zinnen het antwoord en het advies. |
| 1 | **Vraag** | 1 | Hommelgedrag is nu alleen met de hand vast te stellen, terwijl het 5G-onderzoek meerdere meetplekken nodig heeft. De centrale vraag in één zin; wij onderzoeken niet of 5G het gedrag verandert. |
| 2 | **Data** | 1 | 150 opnames, 9.198 seconden, 3.716 gelabeld; klassen `buzz`, `flight`, `ruis`; twee recorders (16 en 384 kHz) die samenvallen met de opnamedag; de betrouwbaarheid van de labels. |
| 3 | **Aanpak** | 1 | Twee stappen (hommel of ruis, dan `buzz` of `flight`). Geluidskenmerken per seconde, vier modellen vergeleken, getest per opname zodat seconden uit één opname nooit in train en test zitten. Score: macro-F1. |
| 4 | **Resultaat** | 2 | Eindscore per stap op de testset, confusion matrix, scores per recorder, één of twee figuren (bijvoorbeeld leercurve, spectrogram). Daaronder hoe zeker we zijn. |
| 5 | **Advies** | 2 | Is het model bruikbaar en onder welke voorwaarden; welke recorder; welke extra opnames; vervolgstappen. |

## Afspraken

- Taal voor iemand zonder machine learning: één figuur per boodschap, macro-F1 in één zin uitgelegd.
- Dezelfde getallen en hoofdkoppen als het adviesrapport (`docs/adviesrapport-opzet.md`).
- Geen opnames of citaten met stemmen (AVG), alleen grafieken en spectrogrammen.
- Tonna schrijft; blokken 1 en 2 in lesweek 14, blokken 3 tot en met 5 in lesweek 16, met resultaten van Gamal, Khaleel en Ahmed. Review in lesweek 18.
