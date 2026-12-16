# Besluitenverslag

Besluiten van de opdrachtgever, dr. Sam Aerts (lectoraat Smart Sensor Systems), zodat het team en `/weekplanning` ze kunnen teruglezen. 

Bron van de besluiten hieronder: het gesprek met Sam van 30-10-2026. De tijden tussen haakjes verwijzen naar de opname van dat gesprek.

## Besluiten

| # | Datum | Besluit | Door | Wat het betekent voor het project |
|---|---|---|---|---|
| 1 | 30-10-2026 | Seconden zonder label mogen we negeren. Er is voldoende gelabelde data. Sam vermoedt dat die seconden ruis of achtergrond zijn, maar weet het niet zeker (1:44, 2:09). | Sam Aerts | We trainen op de 3.716 gelabelde seconden. De ongelabelde seconden gebruiken we niet om te trainen. Wel mogen we het model erop loslaten en de seconden die als `buzz` of `flight` uitkomen beluisteren, als controle (5:58). |
| 2 | 30-10-2026 | We mogen ons richten op de 16 kHz-opnames, tenzij er andere informatie bij de 384 kHz-opnames blijkt (17:17). | Sam Aerts | De hoofdpipeline blijft op 16 kHz (zie `docs/notitie-samplerate.md`). |
| 3 | 30-10-2026 | Alles wat geen `flight` of `buzz` is, is ruis. Dat geldt ook voor `(derek)` (de naam van een onderzoeker) en `background voices` (16:21, 16:27). | Sam Aerts | We gebruiken drie klassen: `buzz`, `flight` en `ruis` (= `radio`, `voice`, `noise`). |
| 4 | 30-10-2026 | De eerste prioriteit is hommel (`buzz` of `flight`) tegenover ruis, met een zo hoog mogelijke score. Sam noemde 95% als voorbeeld en vraagt geen 100%. Het onderscheid tussen `buzz` en `flight` komt daarna; een lagere score dan 90% is daar niet erg. Een af en toe verkeerd gelabelde seconde is geen probleem (14:45, 15:37). | Sam Aerts | We beoordelen hommel tegenover ruis en `buzz` tegenover `flight` apart. |
| 5 | 30-10-2026 | Publieke data is beschikbaar en zelf labelen hoeft niet. Of we publieke data gebruiken, beslissen wij. We testen zelf of de datasets samen bruikbaar zijn. Als labels waarschijnlijk niet kloppen, mogen we ze omdraaien en kijken of het model beter wordt (10:37, 11:03, 11:51). | Sam Aerts | Gamals taak over externe validatie op publieke data blijft staan. Elke afwijking van de labels beschrijven we in het rapport. |
| 6 | 30-10-2026 | Communicatie loopt per mail, met de bestanden, voorstellen of vragen. Komt er binnen 3 dagen geen antwoord, dan sturen we een bericht via Teams. (13:06). | Sam Aerts | Khaleel is de contactpersoon (sinds lesweek 14; daarvoor Tonna). Bij de volgende bespreking laten we figuren van de resultaten zien (8:52). |

## Verwachting van Sam

Sam vroeg meerdere keren hoe we kunnen zeggen dat 250 gelabelde seconden te weinig zijn, zonder te kwantificeren hoeveel data nodig is en welke nauwkeurigheid dat oplevert (4:14 tot 5:13, 7:00). Dit onderbouwen we in lesweek 14 (kaart "resultaten samenvatten voor Sam").

## Nog open

| Vraag | Status |
|---|---|
| **Mogen de opnames (met stemmen) in Google Drive en Colab, en onder welke voorwaarden (AVG)?** Colab is nodig voor de grid search van XGBoost: 288 combinaties, samen 1.440 modelrondes. | **nog open** |
| Mogen ongelabelde seconden als ruis worden behandeld, of laten we ze weg? | nog open (bevestigen) |
| Waarom verschillen de 384 kHz-opnames van de 16 kHz-opnames, en met welke recorder wordt straks opgenomen? | nog open |
| Bestaan de opnames van 13 april 11:31 en 24 maart 12:04 nog, en hoe is het tijdstip van een label bepaald? | nog open |
| Hoort `silence` nog bij de klassen? | nog open |
| Hoe is het verschil tussen `buzz` en `flight` vastgesteld? | nog open |

Antwoorden uit het volgende gesprek met Sam vullen we hier aan.
