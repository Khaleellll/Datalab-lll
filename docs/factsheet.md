# Factsheet: hommelgedrag herkennen uit geluid

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

**Concept, eerste tekst voor blok 1 (vraag) en blok 2 (data).** De blokken 0, 3, 4 en 5 volgen later. Indeling: `docs/factsheet-opzet.md`.

## 1. De vraag

Het lectoraat Smart Sensor Systems onderzoekt of het 5G-netwerk in de proefkas van Tomatoworld invloed heeft op hommels. Dan moet je weten hoe actief de hommels zijn op verschillende plekken in de kas. Nu gebeurt dat met de hand: iemand luistert de opnames terug. Dat kost veel tijd en kan niet op meerdere plekken tegelijk.

Onze vraag: **hoe nauwkeurig kan een computermodel aan een geluidsfragment van één seconde horen wat een hommel doet?** Het model beslist in twee stappen:

1. Is er een hommel te horen, of alleen ruis (stemmen, radio, achtergrondgeluid)?
2. Zo ja: is het **trilbestuiving** (`buzz`) of **vliegen** (`flight`)? Alleen trilbestuiving telt als bestuiving; een voorbijvliegende hommel niet.

Wij onderzoeken niet of 5G het gedrag van hommels verandert. Dat blijft het onderzoek van het lectoraat.

## 2. De data

We gebruiken opnames die een masterstudent eerder in de proefkas maakte en zelf labelde. De dataset bestaat uit **150 opnames**, samen **9.198 seconden**. Elke seconde is één fragment.

- **Met label:** 3.716 seconden (40%). Daarvan zijn 139 `buzz`, 111 `flight` en 3.466 ruis. Hommelgeluid is dus zeldzaam: 250 van de 3.716 gelabelde seconden (7%).
- **Zonder label:** 5.482 seconden (60%). Die gebruiken we niet om het model te trainen.
- **Twee recorders:** 138 opnames op 16 kHz, allemaal van één dag (26 mei 2026), en 12 opnames op 384 kHz, van vier dagen in maart en april. Recorder en dag vallen samen, dus we kunnen niet uit elkaar halen of een verschil aan de recorder of aan de dag ligt. We rapporteren daarom altijd per recorder. De 384 kHz-opnames bevatten maar 50 `buzz`- en 12 `flight`-seconden.
- **Betrouwbaarheid van de labels:** de labels zijn door één persoon gezet. We controleren ze met een steekproef die twee van ons los van elkaar labelen.

---

# Voor de review: controle van de cijfers (niet voor de factsheet)

| Cijfer in de tekst | Bron |
|---|---|
| 150 opnames; 138 op 16 kHz, 12 op 384 kHz | `README.md` (bevindingen EDA); `docs/notitie-samplerate.md` |
| 9.198 seconden; 3.716 gelabeld; 5.482 zonder label | `docs/voortgang-sam-week12.md`, uitkomst 1; `notebooks/archief-oude-labels/eda_gecombineerd.ipynb` |
| 139 `buzz` en 111 `flight` | `README.md`; `docs/notitie-samplerate.md` (89 + 50 en 99 + 12) |
| 3.466 ruis | `radio` 1.656 + `voice` 1.509 + `noise` 301 (`docs/notitie-samplerate.md`); 139 + 111 + 3.466 = 3.716 |
| 40% en 60% | 3.716 en 5.482 van 9.198 (40,4% en 59,6%) |
| 250 van 3.716 is 7% | 6,7% afgerond |
| 16 kHz alleen op 26 mei; 384 kHz op vier dagen | `docs/notitie-samplerate.md`, tabel 1 |
| 50 `buzz` en 12 `flight` op 384 kHz | `docs/notitie-samplerate.md`, tabel 2 |
| Onderzoeksvraag en twee stappen | `CLAUDE.md`, doel 1 en 2; plan van aanpak 3.3 |

**Let op:** in `docs/notitie-samplerate.md` staan 8.094 seconden (16 kHz) en 1.107 (384 kHz). Samen is dat 9.201, drie meer dan 9.198. De labeltelling in dezelfde notitie geeft 8.092 en 1.106, samen wel 9.198. Daarom staan de seconden per recorder niet in de factsheet. Khaleel kan nagaan welke kloppen.
