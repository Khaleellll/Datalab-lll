# Opzet adviesrapport

De hoofdstukindeling van het adviesrapport voor het lectoraat Smart Sensor Systems (dr. Sam Aerts). Per hoofdstuk staat wat erin komt, wie het schrijft en wie de inhoud aanlevert. De hoofdstukken zelf schrijven we vanaf lesweek 15.

**Bronnen:** plan van aanpak, hoofdstuk 3 (vraag en deelvragen), 4 (doel en norm) en 5 (fasen en producten); `docs/planning.md`; `docs/besluiten-2026-11-20.md`.

## Uitgangspunten

- De volgorde volgt de data science life cycle (planning: elke fase krijgt een plek in het rapport) en de vier deelvragen uit het plan van aanpak.
- De lezer is het lectoraat. Het rapport moet laten zien hoe het model tot stand is gekomen, waarom we keuzes maakten, hoe betrouwbaar het resultaat is en wat het lectoraat hiermee gaat doen. Het sluit af met concrete vervolgstappen.
- Per hoofdstuk schrijft één persoon de tekst. De anderen leveren de resultaten, figuren en uitleg aan in hun eigen notebook of document. De schrijver verwerkt die tot één verhaal.
- De rollen zijn die van `docs/planning.md`. Sinds lesweek 14 is Khaleel teamleider en contactpersoon voor Sam. Tonna doet rapportage en documentatie en Malak literatuur en methode.

## Hoofdstukken

| # | Hoofdstuk | Wat erin komt | Schrijft | Levert aan |
|---|---|---|---|---|
| 1 | **Samenvatting** | Een halve pagina: de vraag, het belangrijkste resultaat, het advies. Geschreven voor iemand die verder niets leest. | Tonna (als laatste) | |
| 2 | **Inleiding** | Context (5G-project, Tomatoworld), de probleemstelling, de centrale vraag met de vier deelvragen, het doel met de norm, de afbakening en een leeswijzer. Grotendeels uit het plan van aanpak, bijgewerkt voor de besluiten van Sam. | Tonna | |
| 3 | **Data** | Wat we hebben: 150 opnames, 9.198 seconden, 3.716 gelabeld. De klassen en hoe we ze samenvoegen, de twee recorders (16 en 384 kHz) en het feit dat recorder en opnamedag samenvallen, de datakwaliteit en de labelcontrole (Cohen's kappa). Beantwoordt deelvraag 1. | Tonna | Khaleel (data en features), Ahmed (labelcontrole en spectrogrammen) |
| 4 | **Methode** | Hoe we werkten: de literatuur over audiofeatures, de feature-extractie (MFCC's, dominante frequentie) met onderbouwde parameters, de modellen en hun keuze, de groepsgewijze evaluatie per opname, de metrics (macro-F1 en waarom niet accuracy), de grid search, de labelcontrole en de validiteit. Dit hoofdstuk moet laten zien hoe de parameters zijn afgestemd. Beantwoordt het "hoe" van deelvraag 2 en 3. | Malak | Khaleel (pipeline), Gamal (modellen en grid search), Ahmed (labelcontrole) |
| 5 | **Resultaten** | Eén lijn per vraag van Sam: eerst hommel tegenover ruis, dan buzz tegenover flight. Onderdelen: features en feature importance; vergelijking van de modellen; resultaten per recorder; clustering; de leercurve (is de data voldoende?); de eindtest op de testset met confusion matrix; foutanalyse door te luisteren; externe validatie op publieke data (alleen als de minimumnorm gehaald is, anders de robuustheid per recorder). Beantwoordt deelvraag 2, 3 en 4. | Tonna zet het hoofdstuk op; elk onderdeel schrijft de eigenaar | Gamal (modellen, eindtest, externe validatie, leercurve, clustering), Khaleel (per recorder, intervallen), Ahmed (foutanalyse) |
| 6 | **Discussie en beperkingen** | Wat de resultaten betekenen en hoe zeker we zijn: spreiding over de folds, weinig `buzz`-seconden, recorder en dag vallen samen, kwaliteit van de labels, het verschil met de literatuur, het model van Sam. | Malak | Ahmed en Khaleel |
| 7 | **Conclusie en advies** | Het antwoord op de centrale vraag en de deelvragen, teruggekoppeld aan de norm en aan Sams besluit over de prioriteit (eerst hommel tegenover ruis). Het advies: is dit model bruikbaar, onder welke voorwaarden, welke recorder, hoeveel en welke nieuwe data. Concrete vervolgstappen voor het lectoraat. | Tonna en Malak | het hele team (reviewt) |
| | **Bibliografie en bijlagen** | Bronnenlijst, datadictionary, besluitenverslag, verwijzing naar de repository en de gedocumenteerde code (README voor de overdracht). | Malak (bronnen), Tonna (bijlagen) | Khaleel (code en README) |

## Planning

| Lesweek | Wat |
|---|---|
| 15 (14-12 t/m 18-12) | Malak: methodehoofdstuk. Tonna: eerste versie datahoofdstuk en het resultatenhoofdstuk opzetten. |
| 16 (04-01 t/m 08-01) | Gamal: eindtest. Ahmed: foutanalyse uitschrijven. Malak: discussie en beperkingen. Tonna: eerste versie factsheet. |
| 17 (11-01 t/m 15-01) | Tonna en Malak: conclusie en advies. Gamal: externe validatie (of robuustheid per recorder). Khaleel: code en README. |
| 18 (18-01 t/m 22-01) | Iedereen reviewt rapport, factsheet en code. Tonna voegt alles samen tot de opleverversie. |

## Wat we nog moeten beslissen

- **De norm.** Het plan van aanpak noemt 90% (streefwaarde 95%) voor buzz tegenover flight. Sam zei op 30 oktober dat hommel tegenover ruis eerst komt en dat een lagere score dan 90% bij buzz tegenover flight niet erg is. Hoofdstuk 7 moet beide teruggeven. Bevestig dit met Sam, via Khaleel.
- **Samenhang met de factsheet.** De factsheet van twee pagina's is een samenvatting van dit rapport. We gebruiken dezelfde hoofdkoppen (vraag, data, methode, resultaten, discussie, conclusie).
- **Hoofdstuk 5 per onderdeel.** Wie een onderdeel van hoofdstuk 5 schrijft, spreken we af bij de planning van lesweek 16, als we weten welke resultaten we hebben.
