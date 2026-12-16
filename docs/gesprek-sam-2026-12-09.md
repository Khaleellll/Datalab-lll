# Gespreksverslag Sam Aerts, 09-12-2026

**Wie:** dr. Sam Aerts (opdrachtgever, lectoraat Smart Sensor Systems) en het team; Khaleel presenteerde.
**Hoe:** Teams, ongeveer 30 minuten.
**Waarover:** voortgang na lesweek 13 en open vragen.

De tijden tussen haakjes verwijzen naar de opname van het gesprek.

## Wat we lieten zien

- Hommel tegenover ruis: macro-F1 0,75 (SVM). Buzz, flight en ruis samen: macro-F1 0,55. We gebruiken macro-F1 in plaats van accuracy: een model dat alles ruis noemt, haalt al 93% accuracy (0:17).
- SVM, logistische regressie, random forest en XGBoost vergeleken; de SVM is het beste. XGBoost met grid search (288 combinaties) wordt beter, maar niet beter dan de SVM (2:15, 4:50).
- Nieuwe features: dominante frequentie (100–500 Hz), 40 in plaats van 20 MFCC's en een fijnere FFT. Winst van hooguit 0,03 (2:15).
- In onze data ligt de mediaan van de dominante frequentie voor buzz en flight allebei rond 273 Hz. In de literatuur ligt buzz rond 310–365 Hz en flight rond 135–200 Hz (4:50 tot 11:17).
- Volgende stap: clustering op alle seconden, ook de ongelabelde (2:15).

## Antwoord van Sam op onze vraag

| Vraag | Antwoord | Wat het betekent |
|---|---|---|
| Welke recorder gaat het lectoraat straks gebruiken: 16 kHz of 384 kHz? | Nog geen idee (4:49). | We geven zelf een advies in het adviesrapport. Voor nu blijft de pipeline op 16 kHz (`docs/notitie-samplerate.md`). |

De vraag over de ontbrekende opnames (24 maart 12:04 en 13 april 11:31) is niet aan bod gekomen en blijft open.

## Feedback van Sam

### 1. De mediaan is niet de grondtoon (12:15 tot 15:43, 18:33)
- Ruis is witte ruis: alle frequenties zijn ongeveer even sterk. De mediaan van zo'n spectrum valt altijd in het midden van het bereik. Een mediaan van ruis zegt dus niets.
- Bij buzz en flight ligt een patroon bovenop de ruis. De ruis eromheen trekt de mediaan ook naar het midden. Daarom lijken buzz en flight in onze figuur op elkaar.
- De getallen uit de literatuur (flight 135–200 Hz) gaan over de **grondtoon**, niet over een mediaan. Onze vergelijking met 273 Hz klopt dus niet.
- Kijk naar dominante frequenties. Bij ruis is er geen dominante frequentie.

### 2. Kijk binnen de seconde (16:04 tot 17:42)
- Een buzz vult waarschijnlijk niet de hele seconde. Haal de korte signatuur eruit, in plaats van alle frequenties van de seconde bij elkaar te nemen.
- Een eerste stap in het model kan zijn: **is er in deze seconde een dominante frequentie aanwezig?**
- De dominante frequentie kan tijdens een buzz of flight verschuiven. Dat verloop is juist de signatuur.
- Sam vroeg of onze dominante-frequentiefeature beter onderscheidt dan de mediaan. Ons antwoord: niet veel (17:38).

### 3. Gebruik de literatuur voor de aanpak, niet alleen voor de getallen (17:56 tot 19:18, 24:13 tot 25:36)
- Sam vroeg welke literatuur we hebben vergeleken, en of daarin staat hoe de onderzoekers hun data opnamen en voorbewerkten.
- We hebben de papers nog niet naast onze eigen resultaten gelegd, en de ruwe data nog niet aangepast op basis van de literatuur.
- Als modellen niet zomaar werken, moet de ruwe data misschien eerst beter voorbewerkt worden. Daarover is genoeg te vinden.

### 4. Niet alles op een hoop gooien (19:28 tot 21:22, 24:18, 27:04 tot 27:13)
- Sam vroeg waarom we deze modellen kozen. Ons antwoord: we hebben de gangbare modellen voor tabeldata geprobeerd.
- "Het is niet de bedoeling dat jullie gewoon alles op een hoop gooien en dan hopen op een goed resultaat."
- Hyperparameters tunen is te vroeg. Als de features niet genoeg onderscheid geven, maakt tuning niets uit.

### 5. Terug naar de basis: zelf kijken (25:36 tot 26:45)
- Sam wil zien hoe een buzz en een flight eruitzien in een spectrogram, en of we zelf het verschil kunnen zien.
- Eerst verkennend, kwalitatief werk, daarna pas modellen.
- Een spectrogram kun je zien als een tabel (frequentie × tijd), als tijdreeksen of als afbeelding.

### 6. Clustering (27:59 tot 28:06)
Sam vindt clustering een goed idee: "daar kun je veel uit halen".

## Afspraken

| Afspraak | Wie |
|---|---|
| Volgend gesprek: **woensdag 16-12-2026 om 15:00** (29:08 tot 29:17). | iedereen |
| Sam een bevestiging van de afspraak sturen ("stuur maar een OK"). | Khaleel |
| Bij het volgende gesprek laten we zien wat we met deze feedback gedaan hebben, met spectrogrammen. | team |

## Nagekomen: het model van Sam (11-12-2026)

Sam stuurde Tonna een eigen model: Matlab, random forest, vijf klassen (`buzz`, `flight`, `noise`, `radio`, `voice`). Resultaat: accuracy 95%, macro-F1 0,91.

Wij hebben dat nagerekend met onze features en een random forest:

| Split | Macro-F1 (5 klassen) |
|---|---|
| Willekeurig per seconde, 40% test (zoals Sam, af te leiden uit zijn aantallen per klasse) | 0,63 |
| Per opname (`StratifiedGroupKFold`, zoals wij) | 0,47 |

- Een willekeurige split maakt de score hoger, omdat seconden uit dezelfde opname op elkaar lijken.
- Met dezelfde split blijven onze features ver onder die van Sam. De split alleen verklaart het verschil dus niet. Het kan aan zijn features liggen, aan de instellingen van het model of aan een ander lek in de evaluatie. Dat weten we pas als we zijn script zien.
- Khaleel vraagt Sam welke features hij gebruikte (of zijn script) en hoe hij splitste.

## Wat dit betekent voor lesweek 15

1. **Spectrogrammen bekijken:** buzz, flight en ruis naast elkaar, op dezelfde schaal. Zien we zelf het verschil?
2. **Dominante frequentie per kort stuk:** bijvoorbeeld per 100 ms. Meet ook hoe sterk de piek is: is er een duidelijke toon, of alleen ruis? En hoe verloopt de frequentie over de seconde?
3. **Grondtoon goed schatten** en pas dan vergelijken met de literatuur.
4. **Literatuur toepassen:** hoe namen anderen op, hoe bewerkten ze de data voor (bijvoorbeeld de brom rond 110 Hz eruit filteren), welke features en modellen gebruikten ze, en waarom?
5. **Aanpak van Sam namaken** en eerlijk evalueren, per opname.
6. **Grid search en tuning** wachten tot de features genoeg onderscheid geven.

De verdeling over het team volgt in de weekplanning van lesweek 15. Het besluitenverslag (`docs/besluiten-2026-11-20.md`) werken we bij met het antwoord over de recorder.
