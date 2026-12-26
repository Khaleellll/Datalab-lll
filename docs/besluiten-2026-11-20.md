# Besluitenverslag

Besluiten van de opdrachtgever, dr. Sam Aerts (lectoraat Smart Sensor Systems), en van het team, zodat het team en `/weekplanning` ze kunnen teruglezen.

**Bijgewerkt op 19-12-2026** met de gesprekken van 09-12 en 17-12. Oude besluiten blijven staan. Geldt een besluit niet meer, dan staat dat erbij.

De tijden tussen haakjes verwijzen naar de opname van het gesprek op die datum. De verslagen staan in `docs/gesprek-sam-2026-12-09.md` en `docs/gesprek-sam-2026-12-17.md`.

## Besluiten van 30-10-2026

| # | Datum | Besluit | Door | Wat het betekent voor het project |
|---|---|---|---|---|
| 1 | 30-10-2026 | **Vervangen door besluit 10 en 11.** Seconden zonder label mogen we negeren. Er is voldoende gelabelde data. Sam vermoedt dat die seconden ruis of achtergrond zijn, maar weet het niet zeker (1:44, 2:09). | Sam Aerts | We trainen op de 3.716 gelabelde seconden. De ongelabelde seconden gebruiken we niet om te trainen. Wel mogen we het model erop loslaten en de seconden die als `buzz` of `flight` uitkomen beluisteren, als controle (5:58). |
| 2 | 30-10-2026 | **Geldt nog, zie ook besluit 13.** We mogen ons richten op de 16 kHz-opnames, tenzij er andere informatie bij de 384 kHz-opnames blijkt (17:17). | Sam Aerts | De hoofdpipeline blijft op 16 kHz (zie `docs/notitie-samplerate.md`). |
| 3 | 30-10-2026 | **Aangepast door besluit 9 en 11.** Alles wat geen `flight` of `buzz` is, is ruis. Dat geldt ook voor `(derek)` (de naam van een onderzoeker) en `background voices` (16:21, 16:27). | Sam Aerts | We gebruiken drie klassen: `buzz`, `flight` en `ruis` (= `radio`, `voice`, `noise`). |
| 4 | 30-10-2026 | **Geldt nog.** De eerste prioriteit is hommel (`buzz` of `flight`) tegenover ruis, met een zo hoog mogelijke score. Sam noemde 95% als voorbeeld en vraagt geen 100%. Het onderscheid tussen `buzz` en `flight` komt daarna; een lagere score dan 90% is daar niet erg. Een af en toe verkeerd gelabelde seconde is geen probleem (14:45, 15:37). | Sam Aerts | We beoordelen hommel tegenover ruis en `buzz` tegenover `flight` apart. |
| 5 | 30-10-2026 | **Labels omdraaien doen we niet meer, zie besluit 9.** Publieke data is beschikbaar en zelf labelen hoeft niet. Of we publieke data gebruiken, beslissen wij. We testen zelf of de datasets samen bruikbaar zijn. Als labels waarschijnlijk niet kloppen, mogen we ze omdraaien en kijken of het model beter wordt (10:37, 11:03, 11:51). | Sam Aerts | Gamals taak over externe validatie op publieke data blijft staan. Elke afwijking van de labels beschrijven we in het rapport. |
| 6 | 30-10-2026 | **Geldt nog.** Communicatie loopt per mail, met de bestanden, voorstellen of vragen. Komt er binnen 3 dagen geen antwoord, dan sturen we een bericht via Teams. (13:06). | Sam Aerts | Khaleel is de contactpersoon (sinds lesweek 14; daarvoor Tonna). Bij de volgende bespreking laten we figuren van de resultaten zien (8:52). |

## Besluiten en advies van 09-12-2026

| # | Datum | Besluit of advies | Door | Wat het betekent voor het project |
|---|---|---|---|---|
| 7 | 09-12-2026 | Eerst zelf kijken in spectrogrammen, dan pas modellen. Hyperparameters zoeken is te vroeg zolang de features niet genoeg verschil laten zien (21:22, 25:36). | Sam Aerts | De grid search wacht. Spectrogrammen gaan voor. |
| 8 | 09-12-2026 | Vergelijk de grondtoon met de literatuur, niet de mediaan van de frequentie (12:15 tot 15:43). | Sam Aerts | We schatten de grondtoon per kort venster. De vergelijking met 273 Hz gebruiken we niet meer. |

## Besluiten en advies van 17-12-2026

| # | Datum | Besluit of advies | Door | Wat het betekent voor het project |
|---|---|---|---|---|
| 9 | 17-12-2026 | Sam levert nieuwe labels met een begin en eind per geluid: `flight_buzz` en `pollination_buzz`. Ze zijn veel nauwkeuriger dan de oude, maar niet 100% zeker (1:48, 4:04, 4:34). | Sam Aerts | We beginnen opnieuw met deze labels. De oude gebruiken we niet meer om te trainen. Twijfel over een label schrijven we op; we passen het labelbestand niet zelf aan. |
| 10 | 17-12-2026 | Gebruik alleen de opnames waarin labels zitten (2:30). | Sam Aerts | We werken met 22 van de 150 opnames. |
| 11 | 17-12-2026 | In die opnames is alles zonder label ruis. Dit staat in het script van Sam (`bee_ml_pipeline.m`), niet in het gesprek. | Sam Aerts | Ook stilte, radio en stemmen vallen onder ruis. Ahmed controleert of er nog hommels zonder label in zitten. |
| 12 | 17-12-2026 | Werk met stukken korter dan één seconde (4:52). | Sam Aerts | We nemen vensters van 0,25 seconde, net als het script van Sam. |
| 13 | 17-12-2026 | Alles omzetten naar 16 kHz is goed uit te leggen. Of het beter is, weet Sam niet (24:15 tot 24:28). | Sam Aerts | We blijven alles omzetten naar 16 kHz. |
| 14 | 17-12-2026 | Probeer filters uit en bespreek de resultaten, ook als het niet werkt (21:33). | Sam Aerts | Malak test een bandpass en het aftrekken van vast achtergrondgeluid. |
| 15 | 17-12-2026 | Beschrijf het hele proces zelf, ook wat fout ging en wat we voorstellen voor vervolgonderzoek (28:54 tot 29:47). | Sam Aerts | Khaleel schrijft het verhaal voor 07-01. Sam krijgt samenvattingen; voor Trello en GitHub heeft hij geen tijd (28:20). |

## Besluiten van het team

| # | Datum | Besluit | Door | Waarom |
|---|---|---|---|---|
| 16 | 19-12-2026 | **We testen per opname om de beurt. Er komt geen aparte testset.** Elke groep opnames is één keer de test en de rest is train. | Khaleel | Pollination zit maar in 6 opnames, en 88% ervan is één lang geluid. In een aparte testset zou bijna alle of bijna geen pollination zitten. Sam test ook per opname, dus onze scores zijn zo beter te vergelijken met die van hem. |
| 17 | 19-12-2026 | **Loopt een geluid door in de volgende opname, dan blijven die opnames samen in train of test.** Dat geldt voor drie paren van 26 mei: `100900` + `101000`, `103500` + `103600` en `115500` + `115600`. | Khaleel | Anders kent het model een deel van het testgeluid al (data leakage). Van de 22 opnames blijven zo 19 groepen over, waarvan 4 met pollination. |
| 18 | 19-12-2026 | Het oude werk bewaren we in een archiefmap, met de opmerking dat het op de oude labels is gemaakt. | Khaleel | Sam wil het hele proces zien. |
| 19 | 19-12-2026 | Lesweek 15 doen we in de kerstvakantie. | team | Door de nieuwe labels beginnen we opnieuw, en het project is af op 29-01-2027. |

**Nadeel van besluit 16:** we houden geen data over die we nooit hebben gezien. Kiezen we steeds wat op deze 22 opnames het beste werkt, dan vallen de scores te hoog uit. Daarom maken we keuzes alleen binnen de trainingsopnames, en noemen we dit in het rapport als beperking.

## Verwachting van Sam

Sam vroeg meerdere keren hoe we kunnen zeggen dat 250 gelabelde seconden te weinig zijn, zonder te kwantificeren hoeveel data nodig is en welke nauwkeurigheid dat oplevert (4:14 tot 5:13, 7:00). Voor de oude labels staat het antwoord in `docs/data-voldoende.md`. Voor de nieuwe labels doen we dit opnieuw in lesweek 17.

## Nog open

| Vraag aan Sam | Status |
|---|---|
| **Mogen de opnames (met stemmen) in Google Drive en Colab, en onder welke voorwaarden (AVG)?** | nog open. Tot we antwoord hebben, doen we het niet. |
| Is het lange geluid in `20260526_115500` en `20260526_115600` echt de hele tijd pollination? | nieuw, vragen op 07-01 |
| Bestaan de opnames van 13 april 11:31 en 24 maart 12:04 nog? | nog open |
| Met welke recorder wordt straks opgenomen: 16 kHz of 384 kHz? | Sam weet het nog niet (09-12, 4:49). We geven zelf een advies in het rapport. |

## Beantwoord

| Vraag | Antwoord |
|---|---|
| Mogen ongelabelde seconden als ruis worden behandeld? | Ja, maar alleen in de 22 opnames met nieuwe labels (besluit 10 en 11). |
| Hoort `silence` nog bij de klassen? | Nee, niet apart. Stilte en ruis zijn bij Sam één klasse (besluit 11). |
| Hoe is het verschil tussen `buzz` en `flight` vastgesteld? | Voor de nieuwe labels: Sam heeft met de hand gelabeld in MATLAB (1:48). In het duidelijke voorbeeld ligt de grondtoon van flight rond 170–180 Hz en die van pollination rond 370 Hz (15:05 tot 16:18). |
| Hoe is het tijdstip van een oud label bepaald? | Niet meer nodig: de nieuwe labels hebben een precies begin en eind. |
| Welke hommelsoort zit in de kas? | *Bombus terrestris* (17-12, 14:01 tot 14:12). |

Antwoorden uit het volgende gesprek met Sam (07-01-2027 om 12:00) vullen we hier aan.
