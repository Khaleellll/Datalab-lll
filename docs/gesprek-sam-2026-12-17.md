# Gespreksverslag Sam Aerts, 17-12-2026

**Wie:** dr. Sam Aerts (opdrachtgever, lectoraat Smart Sensor Systems), Khaleel, Malak, Tonna en Gamal.
**Hoe:** Teams, ongeveer 30 minuten. Dit gesprek kwam in de plaats van de afspraak van 16-12.
**Waarover:** de nieuwe labels van Sam, onze spectrogrammen en de volgende stappen.

De tijden tussen haakjes verwijzen naar de opname van het gesprek.

## In het kort

- Sam heeft de opnames opnieuw gelabeld. Met deze labels beginnen we opnieuw.
- We gebruiken alleen de opnames waarin labels zitten.
- Sam wil eerst spectrogrammen zien waarin het verschil tussen flight en pollination zichtbaar is.
- Laat het hele proces zien, ook wat niet lukte, en leg het uit in eigen woorden.
- Volgend gesprek: **donderdag 07-01-2027 om 12:00**.

## Wat Sam heeft geleverd

| Wat | Uitleg |
|---|---|
| Nieuwe labels (`bee_labels_new.csv`) | Begin en eind van elk geluid, in plaats van één label per seconde (4:34). Gemaakt met de audiolabeler in MATLAB (1:48). |
| Twee klassen | `flight_buzz` en `pollination_buzz`. Samen zijn ze ook te gebruiken als "buzz" tegenover "geen buzz" (4:04 tot 4:09). |
| MATLAB-scripts | Een pipeline met features en modellen (5:39), en een script voor spectrogrammen (8:25). |
| Een duidelijk voorbeeld | Een opname van internet, dus niet uit de kas. Flight en pollination zijn er goed in te horen en te zien (7:00 tot 7:21). |

De bestanden staan beschreven in `data/README.md`.

## Antwoorden van Sam op onze vragen

| Vraag | Antwoord | Wat het betekent |
|---|---|---|
| Welke hommelsoort zit in de kas? | *Bombus terrestris* (14:01 tot 14:12, 16:29). | De waarden uit onze literatuur gaan over dezelfde soort: buzz rond 310–365 Hz, flight rond 135–200 Hz (`docs/literatuur-audiofeatures.md`). |
| Moeten alle opnames naar dezelfde samplerate? | Alles naar 16 kHz is goed uit te leggen. Of het beter is, weet Sam niet (24:15 tot 24:28). | We blijven alles omzetten naar 16 kHz (`docs/notitie-samplerate.md`). |
| Wat is de kolom `confidence`? | Die is alleen nodig als we zelf nog labels toevoegen (3:32). | We gebruiken de kolom niet. |
| Wil Sam meekijken in Trello en GitHub? | Daar heeft hij geen tijd voor (28:20). | Sam krijgt samenvattingen en ziet de resultaten in de gesprekken. |

## Feedback en advies van Sam

### 1. De nieuwe labels gebruiken (1:48 tot 2:30, 4:52)
- De labels zijn veel nauwkeuriger dan de oude, maar niet 100% zeker. Heeft een model moeite met bepaalde labels? Luister dan of het label klopt.
- Gebruik alleen de opnames waarin labels zitten. De andere voegen alleen extra ruis toe aan het model.
- Werk met stukken korter dan één seconde. Dan krijgen we meer datapunten.
- Sam heeft zelf al modellen gemaakt. Dat lukt redelijk, maar de modellen zijn nog ver van optimaal.

### 2. Spectrogrammen (6:25 tot 6:47, 12:07, 14:22 tot 16:18)
- Sam wil de spectrogrammen nog graag van ons zien. We horen verschil: waar zien we dat terug?
- Onze eigen spectrogrammen zagen er volgens Sam een beetje vreemd uit. Hij vroeg met welke code ze gemaakt zijn. Ons antwoord: met hulp van Claude.
- Zijn MATLAB-script kunnen we omzetten naar Python. Hij wil daarbij helpen (8:25).
- Er zijn veel instellingen. Probeer uit waarmee je het meeste ziet (23:36).

Zo lees je een spectrogram volgens Sam: een hommelgeluid is geen losse frequentie, maar een **grondtoon met harmonischen** (2×, 3×, 4× de grondtoon). De grondtoon kan een beetje verschuiven.

| Opname | Flight | Pollination |
|---|---|---|
| Voorbeeld van internet | grondtoon rond 170–180 Hz | grondtoon rond 370 Hz |
| Onze opname van 24 maart | grondtoon rond 150 Hz | patroon op hogere frequenties dan verwacht (20:52) |

Let op de frequentie en niet op hoe hard het geluid is (7:54).

### 3. Achtergrondgeluid en filters (16:55 tot 19:28, 21:25 tot 22:15)
- In de kas is veel achtergrondgeluid. Een hommel komt er maar soms goed bovenuit.
- Er zijn constante banden te zien, ongeveer bij 100, 300 en 700 Hz. Wie die wegfiltert, haalt ook hommelgeluid weg.
- Malak stelde twee manieren voor: een bandpassfilter van ongeveer 100 tot 2000 Hz, en per frequentie de mediaan over de hele opname aftrekken.
- Sam wil dat we dit uitproberen en de resultaten bespreken, ook als het niet werkt.

### 4. Patronen zonder label (26:26 tot 27:29)
- In de opname van 24 maart zag Sam rond 26–27 seconden een patroon dat niet gelabeld is, en verderop nog een.
- Bij het patroon verderop ligt de grondtoon rond 100 Hz. Dat is misschien te laag voor een hommel en kan een stem zijn.
- Luister dit zelf na.

### 5. Laat het hele proces zien (28:54 tot 29:47)
- Wat hebben we gedaan, wat kwam eruit, wat betekent dat, en is dat wat we verwachtten?
- Wat is de volgende stap, en wat stellen we voor als vervolgonderzoek?
- Vertel ook wat fout ging. Dat een goed model maken moeilijk is, hoort bij het onderzoek.
- Claude gebruiken kan: Sam zegt zelf dat het goede scripts geeft voor MATLAB (20:08). Maar we moeten begrijpen wat we doen, de resultaten zelf controleren en ze zelf uitleggen.
- Laat zien dat we de data begrijpen, en stel vragen als iets niet duidelijk is.

## Afspraken

| Afspraak | Wie |
|---|---|
| Volgend gesprek: **donderdag 07-01-2027 om 12:00** (30:37 tot 31:12). | iedereen |
| Een nieuwe EDA maken met de nieuwe labels (6:08). | Khaleel |
| Spectrogrammen maken zoals Sam, met de labels erin (6:25, 20:18). | Tonna |
| Filters uitproberen en de resultaten bespreken (21:33). | Malak |
| Patronen zonder label naluisteren (27:12). | Ahmed |
| Het hele proces in eigen woorden beschrijven (28:54). | Khaleel |

De namen komen uit onze eigen taakverdeling na het gesprek. Lesweek 15 doen we in de kerstvakantie.

## Na het gesprek: wat we zelf in de nieuwe data zagen (19-12-2026)

Dit heeft Sam niet gezegd. Het komt uit onze eigen controle van de bestanden.

- **Aantallen:** 48 geluiden in 22 opnames.

  | Label | Geluiden | Duur | Opnames |
  |---|---|---|---|
  | `flight_buzz` | 38 | 65 s | 21 |
  | `pollination_buzz` | 10 | 90 s | 6 |

- **Eén lang geluid is 88% van alle pollination.** Het loopt van `20260526_115500` (vanaf 32 s) door in `20260526_115600` (tot 51,6 s). Deze twee opnames houden we samen in train of test, anders ontstaat data leakage.
- **Beste model van Sam:** SVM, macro-F1 0,56, getest per opname. Per klasse: ruis 0,93, pollination 0,43, flight 0,33. Het voorbeeld van internet telt daarin mee.
- **Een bandpass tot 2000 Hz kan pollination weghalen.** Het pollination-geluid van 24 maart (2,7 tot 5,0 s) is juist te zien tussen ongeveer 1500 en 6000 Hz. Test dus ook een hogere bovengrens.

## Open vragen aan Sam

1. Is het lange geluid in `20260526_115500` en `20260526_115600` echt de hele tijd pollination?
2. Mogen we de opnames in Google Drive of Colab zetten? Tot we antwoord hebben, doen we dat niet.
3. Waar zijn de ontbrekende opnames van 24 maart 12:04 en 13 april 11:31? Deze vraag staat nog open sinds 09-12.
4. Welke recorder gaat het lectoraat straks gebruiken: 16 kHz of 384 kHz? Op 09-12 was dat nog niet bekend.
