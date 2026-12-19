# Labelcontrole: codeboek en methode

> **Let op:** deze resultaten zijn gemaakt met de oude labels (van voor 17-12-2026).

**Auteur:** Malak Alshehabi
**Reviewer:** Tonna Tekle
**Voor:** Ahmed (beoordelaar 1), Malak (beoordelaar 2) en het methodehoofdstuk van het adviesrapport

Dit document heeft twee delen. Deel 1 is het codeboek: per label hoe het klinkt, waar je op let en wat je kiest als je twijfelt. Ahmed en ik labelen allebei met dit codeboek. Als we elk op onze eigen manier labelen, meet Cohen's kappa niet hoe goed de labels zijn, maar hoe verschillend wij werken.

Deel 2 is de methode: hoe de steekproef wordt getrokken, hoe we labelen en hoe we Cohen's kappa uitrekenen en beoordelen.

De steekproef trekken en de kappa uitrekenen doet Ahmed. Die vallen hier dus buiten, net als de uitkomst van de kappa.

# Deel 1: codeboek

## Welke labels

We gebruiken dezelfde vijf labels als in het oorspronkelijke labelbestand: `buzz`, `flight`, `radio`, `voice` en `noise` (README). Dan kunnen we onze labels direct naast de oude leggen. `silence` gebruiken we niet, want dat komt in het labelbestand niet voor (README).

## `buzz`: trilbestuiving

- **Toonhoogte:** een duidelijke, hoge zoemtoon. Bij *Bombus terrestris* ligt de grondtoon rond 310 tot 365 Hz (Pritchard & Vallejo-Marín, 2020; Morgan et al., 2016). Op een piano is dat ongeveer de Es boven de middelste C (311 Hz, eigen berekening).
- **Vergeleken met flight:** ongeveer een octaaf hoger. De grondtoon is 1,8 tot 2,3 keer zo hoog als bij vliegen (`docs/literatuur-audiofeatures.md`, deel 1).
- **Verloop:** kort en vlak. De toon blijft even hoog, want de hommel zit stil op de bloem. Een buzz duurt gemiddeld ongeveer 0,75 seconde (Vallejo-Marín & Lundgren, 2026) en bestaat vaak uit een paar korte stootjes achter elkaar (De Luca & Vallejo-Marín, 2022).
- **Begin en einde:** begint en stopt vrij plotseling.
- **Volume:** vaak zachter dan vlieggeluid (Morgan et al., 2016).
- **Spectrogram:** korte, scherpe horizontale strepen. De onderste ligt rond 300 tot 400 Hz, met boventonen op 2 en 3 keer die frequentie.

In de README staat dat een buzz een "lage" trilling is. Volgens de literatuur is een buzz juist hoger dan vlieggeluid (`docs/literatuur-audiofeatures.md`). Ga dus uit van de literatuur.

## `flight`: vliegen

- **Toonhoogte:** een lagere bromtoon. De vleugelslag ligt rond 135 tot 200 Hz (Pritchard & Vallejo-Marín, 2020; Morgan et al., 2016). Op een piano is dat ongeveer de Cis een octaaf onder de middelste C (139 Hz, eigen berekening).
- **Verloop:** het geluid wordt harder en weer zachter, en de toon kan een beetje schuiven, omdat de hommel naar de microfoon toe of ervan weg vliegt. Dat is mijn eigen inschatting.
- **Duur:** vaak langer en gelijkmatiger dan een buzz.
- **Spectrogram:** een lagere streep met boventonen, die langzaam sterker en weer zwakker wordt.

## `voice`: stemmen

Mensen die in de kas praten (README). Je verstaat woorden, of je hoort duidelijk een stem. Het klinkt natuurlijk en onregelmatig, met pauzes.

Volgens Sam horen de opmerkingen `(derek)` (de naam van een onderzoeker) en `background voices` bij ruis (`docs/besluiten-2026-11-20.md`, besluit 3). Wij labelen die als `voice`.

## `radio`: radio of storing

Radio of achtergrondstoring (README). Muziek, of een stem die door een speaker klinkt: blikkerig, gelijkmatig en vaak een tijd lang achter elkaar. Ook een vaste ruis of storing van een apparaat valt hieronder.

## `noise`: ander geluid

Algemene ruis (README), zoals treinen (plan van aanpak, tabel 8), machines, klikken of tikken.

Een seconde met alleen zacht achtergrondgeluid, zonder hommel, stem of radio, label je ook als `noise`. We hebben geen label `silence`.

## Als je twijfelt

Elke seconde krijgt één label. Loop deze regels van boven naar beneden af:

| # | Wat hoor je? | Wat kies je? | Waarom? |
|---|---|---|---|
| 1 | Een hommel én ander geluid, bijvoorbeeld buzz met radio op de achtergrond | Het hommellabel (`buzz` of `flight`), als je de hommel duidelijk hoort | Hommel of ruis is de eerste prioriteit (besluit 4). De rest is achtergrond. |
| 2 | Buzz én flight in dezelfde seconde, bijvoorbeeld als de hommel landt of wegvliegt | Wat het grootste deel van de seconde duurt | Dan maakt de volgorde niet uit |
| 3 | Buzz en flight duren ongeveer even lang | `buzz`, en schrijf `buzz+flight` als opmerking | Zo kiezen we allebei hetzelfde, en kunnen we deze gevallen later terugvinden |
| 4 | Je weet niet zeker of je een hommel hoort, omdat hij heel zacht of ver weg is | Wat jij het meest waarschijnlijk vindt, met zekerheid `twijfel` | Dan kunnen we de kappa met en zonder twijfelgevallen uitrekenen |
| 5 | Een hoge, onrustige zoem, terwijl de hommel niet op een bloem lijkt te zitten. Misschien een afweerbuzz, die ligt rond 236 Hz (Pritchard & Vallejo-Marín, 2020) | Wat jij het meest waarschijnlijk vindt, met als opmerking `afweer?` | Een afweerbuzz is geen bestuiving. Zo kunnen we zien of het vaak voorkomt (open vraag in `docs/literatuur-audiofeatures.md`). |
| 6 | Stem en radio door elkaar | Wat het grootste deel van de seconde duurt | Voor het model is het allebei ruis (besluit 3), dus het maakt weinig uit |

Regel 3 en 5 zijn een voorstel van mij. Ahmed en ik spreken ze af voordat we gaan labelen.

## Zo label je

1. Gebruik een koptelefoon en zit op een rustige plek.
2. Luister elke seconde minstens twee keer. Je mag ook de 2 seconden ervoor en erna beluisteren, zodat je hoort wat er gebeurt, maar je labelt alleen de seconde zelf.
3. Kijk ook naar het spectrogram als dat helpt. Sam vroeg op 9 december of we buzz zelf in een spectrogram kunnen herkennen.
4. Schrijf per seconde op: het `label`, de `zekerheid` (`zeker` of `twijfel`) en eventueel een `opmerking`.
5. Kijk niet naar het oorspronkelijke label en niet naar de labels van de ander.

# Deel 2: methode van de labelcontrole

## Waarom we dit doen

De labels zijn door één persoon gezet en nooit eerder gecontroleerd (plan van aanpak, tabel 8). Sam vroeg ons ook om niet alleen naar getallen te kijken, maar echt naar de fragmenten te luisteren (plan van aanpak, paragraaf 6.1). Met de labelcontrole meten we hoe betrouwbaar de labels zijn, in plaats van dat gewoon aan te nemen. Dit is ook doel 4 in `CLAUDE.md`.

## De steekproef

Zoals in het plan van aanpak staat (paragraaf 6.1), kiezen we per klasse (`buzz`, `flight` en ruis) willekeurig 30 seconden. Dat zijn er samen 90.

De gelabelde seconden komen van 24 maart, 13 april en 26 mei (plan van aanpak). We nemen uit elke dag seconden, zodat de controle niet van één opname of één recorder afhangt. Er zijn wel maar 12 flight-seconden op 384 kHz (`docs/notitie-samplerate.md`), dus niet elke dag heeft evenveel van elke klasse.

Ahmed trekt de steekproef in een notebook met een vaste `random_state`, zodat iedereen dezelfde seconden krijgt. Mijn advies is om de steekproef alleen uit de trainingsset te trekken. Dan blijft de testset tot lesweek 16 echt onaangeroerd (`docs/planning.md`).

## Het labelen

- Ahmed (beoordelaar 1) en ik (beoordelaar 2) labelen elke seconde.
- We doen het allebei apart. We zien het oorspronkelijke label niet en ook niet wat de ander kiest.
- De seconden komen in een willekeurige volgorde, zodat je niet weet welke klasse er komt.
- We gebruiken allebei het codeboek uit deel 1.
- De labels zetten we in `data/labelcontrole/`. Die map gaat niet in git, net als de rest van `data/` (`CLAUDE.md`, teamregels).

## Cohen's kappa

Cohen's kappa (κ) meet hoe goed twee beoordelaars het eens zijn. Het houdt er rekening mee dat je soms ook gewoon toevallig hetzelfde kiest (Cohen, 1960):

> κ = (p_o − p_e) / (1 − p_e)

- p_o is het deel van de seconden waarbij de twee hetzelfde label geven.
- p_e is het deel waarbij je hetzelfde label zou verwachten als iedereen gewoon gokt, met zijn eigen verdeling van labels.
- Een kappa van 1 betekent dat je het altijd eens bent. Een kappa van 0 is niet beter dan gokken.

**Welke vergelijkingen we maken:**

| Vergelijking | Wat het zegt |
|---|---|
| Ahmed met Malak | Labelen wij hetzelfde? Als dit al laag is, is het codeboek niet duidelijk genoeg. |
| Ahmed met het oorspronkelijke label | Hoe betrouwbaar zijn de labels die er al zijn? |
| Malak met het oorspronkelijke label | Hetzelfde, als controle. |

We rekenen de kappa op drie niveaus uit, omdat elk niveau bij een ander doel hoort (`CLAUDE.md`, doel 1 en 2):

1. **Hommel of ruis** (2 klassen), voor doel 1.
2. **Buzz, flight of ruis** (3 klassen), de klassen van ons model.
3. **Alle vijf de labels**, alleen ter informatie. Of iets `radio`, `voice` of `noise` is, maakt voor het model niet uit.

Naast de kappa geven we ook het percentage waarin we het eens zijn (plan van aanpak, paragraaf 6.1), een confusion matrix om te zien welke labels door elkaar worden gehaald, en de kappa met en zonder de seconden met `twijfel`. Uitrekenen kan met `sklearn.metrics.cohen_kappa_score`.

**Om rekening mee te houden:**

- Met 90 seconden is de kappa nog onzeker. Een betrouwbaarheidsinterval, bijvoorbeeld met bootstrap, laat zien hoe onzeker.
- In de steekproef zit van elke klasse evenveel (30, 30 en 30), terwijl in de echte data 93% ruis is. Het percentage overeenstemming uit de steekproef geldt dus niet voor alle data. Hoe goed de labels per klasse zijn, kun je er wel uit halen.

## Wanneer is de kappa goed genoeg?

In paragraaf 6.4 van het plan van aanpak staat geen norm voor de kappa. Daarom stel ik er hier een voor, op basis van de literatuur:

| κ | Volgens Landis & Koch (1977) | Volgens McHugh (2012) |
|---|---|---|
| 0,41 – 0,60 | matig | zwak |
| 0,61 – 0,80 | substantieel | matig |
| 0,81 – 1,00 | (bijna) perfect | sterk tot bijna perfect |

McHugh (2012) vindt de oude indeling te ruim voor onderzoek in de zorg, omdat een kappa van 0,41 dan al goed genoeg zou zijn. Zij legt de grens voor een sterke overeenstemming bij 0,80.

**Mijn voorstel:**

- Minimaal 0,61 voor buzz, flight of ruis. Dat is substantieel volgens Landis en Koch (1977).
- Het liefst 0,80 of hoger. Dat is sterk volgens McHugh (2012).
- Is de kappa tussen ons en het oorspronkelijke label lager dan 0,61? Dan bespreken we met Sam of en hoe we de labels gebruiken. Dat is het beslismoment uit de risicotabel van het plan van aanpak: "Labelcontrole in sprint 1 als beslismoment; bij problemen direct overleg met de opdrachtgever".

Het team moet deze norm nog samen vaststellen.

## Nog checken (voor de reviewer)

- De kaart zegt dat de norm voor de kappa in paragraaf 6.4 van het plan van aanpak staat, maar daar staat hij niet. Is het team het eens met mijn voorstel?
- Regel 3 en 5 bij twijfel nog afspreken met Ahmed.
- Trekken we de steekproef uit de trainingsset of uit alle data? Nog afstemmen met Ahmed.

## Bronnen

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104

De Luca, P. A., & Vallejo-Marín, M. (2022). Blooms and buzzing bees: Bridging buzz pollination and biotremology. In P. S. M. Hill, V. Mazzoni, N. Stritih-Peljhan, M. Virant-Doberlet, & A. Wessel (Eds.), *Biotremology: Physiology, ecology, and evolution* (pp. 261–292). Springer. https://doi.org/10.1007/978-3-030-97419-0_11

Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics, 33*(1), 159–174. https://doi.org/10.2307/2529310

McHugh, M. L. (2012). Interrater reliability: The kappa statistic. *Biochemia Medica, 22*(3), 276–282. https://doi.org/10.11613/BM.2012.031

Morgan, T., Whitehorn, P., Lye, G. C., & Vallejo-Marín, M. (2016). Floral sonication is an innate behaviour in bumblebees that can be fine-tuned with experience in manipulating flowers. *Journal of Insect Behavior, 29*(2), 233–241. https://doi.org/10.1007/s10905-016-9553-5

Pritchard, D. J., & Vallejo-Marín, M. (2020). Floral vibrations by buzz-pollinating bees achieve higher frequency, velocity and acceleration than flight and defence vibrations. *Journal of Experimental Biology, 223*(11), jeb220541. https://doi.org/10.1242/jeb.220541

Vallejo-Marín, M., & Lundgren, A. (2026). Gradual pollen release in a buzz-pollinated plant: Investigating pollen presentation theory under bee visitation. *Functional Ecology, 40*(2), 476–485. https://doi.org/10.1111/1365-2435.70189
