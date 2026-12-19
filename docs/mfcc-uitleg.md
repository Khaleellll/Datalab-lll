# MFCC: hoe het werkt en welke instellingen we proberen

**Auteur:** Malak Alshehabi
**Reviewer:** Tonna Tekle
**Voor:** het methodehoofdstuk van het adviesrapport

Dit document hoort bij twee kaarten van lesweek 13. In deel 1 leg ik uit hoe een MFCC wordt berekend en waarom MFCC 20 misschien belangrijk is voor hommelgeluid. In deel 2 staat welke MFCC-instellingen we proberen en waarom.

Zelf MFCC's berekenen valt hier buiten. Dat doet Ahmed in `notebooks/delta_features.ipynb`, en de code zit bij Khaleel in `src/preprocessdata.py`.

Als er "eigen berekening" staat, heb ik het uitgerekend met de instellingen uit `src/preprocessdata.py` en de standaardinstellingen van librosa (librosa, z.d.-a; McFee et al., 2015).

# Deel 1: hoe een MFCC wordt berekend

## Wat is een MFCC?

MFCC staat voor *mel-frequency cepstral coefficients*. Het is een korte samenvatting van de vorm van het spectrum van een kort stukje geluid. Davis en Mermelstein (1980) gebruikten het voor spraakherkenning. Daar werkte het beter dan andere methodes, en volgens hen komt dat doordat MFCC's beter passen bij hoe mensen geluid horen. Ook in onderzoek naar bijen en hommels is MFCC de feature die het vaakst gebruikt wordt (Ribeiro et al., 2021).

Je komt in vier stappen van geluid naar MFCC's. Daarvoor knip je het geluid eerst in kleine stukjes.

## Stap 0: het geluid in stukjes knippen

Eén seconde geluid bij 16 kHz bestaat uit 16.000 getallen. De MFCC wordt niet over de hele seconde berekend, maar over korte stukjes die een beetje over elkaar heen liggen. Zo'n stukje heet een frame.

Bij ons is een frame 512 getallen lang, dus 32 ms (`n_fft = 512`). Elke 256 getallen (16 ms) begint er een nieuw frame (`HOP_LENGTH = 256`). Dat zijn 63 frames per seconde (eigen berekening).

Uit elk frame komen 20 MFCC's. Per seconde bewaren we het gemiddelde (`mfcc_j_mean`) en de standaarddeviatie (`mfcc_j_std`).

## Stap 1: FFT

Met de FFT zie je welke frequenties er in een frame zitten, en hoeveel energie elke frequentie heeft. Dat heet het spectrum.

Het spectrum bestaat uit vakjes. Bij een frame van 512 getallen is elk vakje 16.000 / 512 = 31,25 Hz breed (eigen berekening).

## Stap 2: de mel-schaal

Mensen horen verschil tussen lage tonen beter dan tussen hoge tonen. De mel-schaal doet dat na (Davis & Mermelstein, 1980). Het spectrum gaat daarom door een rij filters, de mel-banden. Elke band telt de energie op in een stukje van het spectrum. Lage banden zijn smal en hoge banden zijn breed.

librosa gebruikt standaard een mel-schaal die onder 1.000 Hz gelijkmatig verdeeld is en daarboven steeds breder wordt (librosa, z.d.-b). Wij gebruiken 64 banden van 0 tot 8.000 Hz. Onder 1.000 Hz liggen er 21, ongeveer 46 Hz uit elkaar. Bovenaan liggen de banden ongeveer 356 Hz uit elkaar (eigen berekening).

Na deze stap heb je per frame 64 getallen: de energie in elke band.

## Stap 3: log

Van elke band neem je de logaritme. librosa rekent het om naar decibel. Dat lijkt meer op hoe we horen, want twee keer zoveel energie klinkt niet twee keer zo hard. Het zorgt er ook voor dat een hard en een zacht geluid met dezelfde klank een spectrum met dezelfde vorm krijgen. Alleen ligt het ene wat hoger dan het andere.

## Stap 4: DCT

De laatste stap is de DCT. Die beschrijft de rij van 64 log-waarden als een optelling van golfjes, van heel grof tot steeds fijner. Elke MFCC zegt hoeveel van één golfje er in het spectrum zit (Davis & Mermelstein, 1980).

We houden de eerste 20 over (`n_mfcc = 20`). MFCC 1 is nog geen golfje maar het gemiddelde van alle banden. MFCC 2 is het grofste golfje en MFCC 20 het fijnste dat we bewaren.

## Wat meten de lage en de hoge MFCC's?

- **MFCC 1** is ongeveer het gemiddelde van alle banden, dus hoe hard het frame is.
- **De lage MFCC's** (ongeveer 2 tot 5) beschrijven de grove vorm van het spectrum: zit de energie vooral laag of hoog? Dat is de klankkleur.
- **De hoge MFCC's** (ongeveer 10 tot 20) beschrijven kleine details, zoals pieken die steeds op dezelfde afstand van elkaar liggen.

Bij spraak zit in de lage coëfficiënten vooral de vorm van mond en keel, en in de hoge de toonhoogte van de stem (Rabiner & Schafer, 2010). Een toon met boventonen geeft namelijk pieken op gelijke afstand: de grondtoon, dan 2 keer de grondtoon, 3 keer, enzovoort. Dat is een snel, regelmatig patroon, en dat komt in de hoge coëfficiënten terecht.

## Waarom zou MFCC 20 belangrijk zijn voor hommelgeluid?

In de feature importance van lesweek 11 was `mfcc_20_mean` de belangrijkste feature voor de SVM (Ahmed, `notebooks/archief-oude-labels/feature_importance.ipynb`, ook genoemd in PR #29). Ik denk dat het met de toonhoogte van een buzz te maken heeft.

**Mijn redenering:**

1. Een buzz van *Bombus terrestris* heeft een grondtoon van ongeveer 310 tot 365 Hz (Pritchard & Vallejo-Marín, 2020; Morgan et al., 2016). De boventonen liggen dan ook ongeveer 313 Hz uit elkaar: 313, 626, 939 Hz, enzovoort.
2. Het golfje van MFCC 20 komt elke 6,7 mel-banden terug. Onder 1.000 Hz liggen de banden 46,4 Hz uit elkaar, dus het golfje komt ongeveer elke 313 Hz terug (eigen berekening).
3. Het golfje van MFCC 20 past dus precies op de boventonen van een buzz onder 1.000 Hz.

**Eerste test:** ik heb een kunstmatige toon van 313 Hz met boventonen gemaakt en daar MFCC's van berekend (eigen berekening, 40 MFCC's, 64 banden). MFCC 20 en 21 reageerden daar het sterkst op. Bij een toon van 198 Hz, de bovenkant van vlieggeluid, waren het MFCC 31 tot 33. Dat past bij de redenering, maar het is een test met nepgeluid en niet met onze opnames.

**Waar je op moet letten:**

- Het werkt alleen onder 1.000 Hz. Daarboven worden de banden breder en past het golfje niet meer.
- De boventonen van vlieggeluid liggen 135 tot 200 Hz uit elkaar (Pritchard & Vallejo-Marín, 2020; Morgan et al., 2016). Daarvoor heb je ongeveer MFCC 31 tot 44 nodig (eigen berekening). Met 20 MFCC's en 64 banden kan het model dat patroon dus niet zien.
- In de variant met 40 MFCC's en 128 banden stonden `mfcc_11_mean`, `mfcc_37_mean` en `mfcc_40_mean` bovenaan (PR #29). Bij MFCC 37 en 40 hoort een afstand van ongeveer 166 en 153 Hz (eigen berekening), en dat valt precies binnen vlieggeluid. Dat past bij mijn redenering. Toch werd de SVM met die variant niet beter (0,556 tegenover 0,566 macro-F1, PR #29).
- Andere geluiden met een vaste toon, zoals brom, kunnen ook zo'n patroon geven.

Om het echt te testen kunnen we kijken of `mfcc_20_mean` bij buzz anders is dan bij flight en ruis in onze eigen data. De test met de kunstmatige toon kan Ahmed of Khaleel ook in een notebook zetten, zodat iedereen hem kan herhalen.

# Deel 2: welke MFCC-instellingen we proberen

## Welke varianten er zijn

De standaard in `src/preprocessdata.py` is 20 MFCC's, `n_fft` 512 en 64 mel-banden. Khaleel heeft er vier varianten bij gemaakt (`MFCC_VARIANTS`):

| Variant | `n_mfcc` | `n_fft` | `n_mels` | Extra delta's |
|---|---|---|---|---|
| standaard | 20 | 512 | 64 | nee |
| 1 | 20 | 512 | 64 | ja |
| 2 | 40 | 512 | 64 | ja |
| 3 | 20 | 2048 | 128 | ja |
| 4 | 40 | 2048 | 128 | ja |

`fmin` en `fmax` staan overal op de standaard van librosa, dus 0 en 8.000 Hz (librosa, z.d.-b). De stap tussen frames is overal 256 getallen.

## `n_fft`: hoe lang een frame is

| `n_fft` | Lengte frame | Breedte vakje in het spectrum |
|---|---|---|
| 512 | 32 ms | 31,25 Hz |
| 2048 | 128 ms | 7,8 Hz |

*Eigen berekening: frame = `n_fft` / 16.000, vakje = 16.000 / `n_fft`.*

Wat betekent dat voor de grondtonen? Flight ligt rond 137 tot 198 Hz en buzz rond 313 tot 363 Hz (Pritchard & Vallejo-Marín, 2020; Morgan et al., 2016). Dat scheelt ongeveer 165 tot 175 Hz. Bij 512 zijn dat 5 à 6 vakjes en bij 2048 meer dan 20. Met allebei kun je buzz en flight dus uit elkaar houden.

Kleinere verschillen, zoals 313 tegenover 340 Hz binnen buzz, zie je met 512 niet. Dat verschil is 27 Hz, kleiner dan één vakje. Met 2048 zie je het wel, want dan zijn het 3 à 4 vakjes.

We proberen allebei omdat ze elk een voordeel hebben. Met 512 is het frame kort, dus je ziet snelle veranderingen binnen de seconde. Met 2048 is het spectrum veel fijner, maar wordt er over 128 ms gemiddeld. Een buzz bestaat vaak uit een paar korte trillingen achter elkaar (De Luca & Vallejo-Marín, 2022), en die kunnen in een lang frame wegvallen.

## `n_mels`: hoeveel mel-banden

| `n_mels` | Banden onder 1.000 Hz | Afstand tussen banden onder 1.000 Hz |
|---|---|---|
| 64 | 21 | 46,4 Hz |
| 128 | 42 | 23,4 Hz |

*Eigen berekening met `librosa.mel_frequencies`, 0 tot 8.000 Hz.*

Met meer banden zie je meer detail in het lage deel, waar de grondtonen en de eerste boventonen zitten.

128 banden heeft alleen zin samen met `n_fft` 2048. Bij 512 is een vakje 31 Hz breed, en dat is breder dan de afstand tussen de banden (23 Hz). Twee banden naast elkaar halen hun energie dan bijna uit dezelfde vakjes, en dat levert niks extra op. Daarom horen 512 en 64 bij elkaar, en 2048 en 128.

## `n_mfcc`: hoeveel coëfficiënten

`n_mfcc` kan niet groter zijn dan `n_mels`. Je kunt niet meer golfjes uit een rij halen dan er getallen in staan. De code checkt dat ook.

We proberen 20 en 40. Twintig is de standaard van librosa (librosa, z.d.-a). Veertig hebben we nodig om fijnere patronen te zien, zoals de boventonen van vlieggeluid (zie deel 1).

Bij spraak haalden Davis en Mermelstein (1980) al goede resultaten met 10 coëfficiënten. Bij spraak gaat het vooral om de grove vorm van het spectrum. Bij ons zijn de hoge coëfficiënten waarschijnlijk juist belangrijk, omdat het patroon van de boventonen daarin zit (deel 1).

## `fmin` en `fmax`: welk stuk van het spectrum

`fmax` blijft op 8.000 Hz. Hoger kan niet, want na het omzetten naar 16 kHz loopt de data maar tot 8.000 Hz (`docs/notitie-samplerate.md`). Volgens de literatuur lopen de boventonen van een buzz ook tot ongeveer 8 kHz (De Luca & Vallejo-Marín, 2022).

`fmin` blijft op 0 Hz. Als je `fmin` hoger zet om de brom rond 110 tot 120 Hz weg te halen, raak je ook de grondtoon van vlieggeluid, want die begint rond 135 Hz.

Iets wat we nog kunnen proberen is `fmax` = 4.000 Hz. Met 64 banden liggen er dan 27 onder 1.000 Hz in plaats van 21, ongeveer 36 Hz uit elkaar (eigen berekening). Dan zie je meer detail rond de grondtonen, maar je verliest de hoge boventonen. Dat verlies is waarschijnlijk klein, want tussen 450 en 1.000 Hz zit al minder energie dan tussen 100 en 400 Hz (De Luca & Vallejo-Marín, 2013). Dit staat nog niet in de code.

## Delta's: hoe snel het verandert

Een delta zegt hoe snel een MFCC verandert van het ene frame naar het volgende (Furui, 1986). librosa rekent dat uit over 9 frames (librosa, z.d.-c). Bij ons is dat ongeveer 144 ms.

| Feature | Wat het meet | In welke variant |
|---|---|---|
| `delta_j_mean` | de gemiddelde verandering binnen de seconde | alle |
| `delta_j_std` | hoe sterk de verandering op en neer gaat | met extra delta's |
| `delta2_j_std` | hoe grillig die verandering zelf is | met extra delta's |

We proberen delta's omdat ze bij spraak de herkenning beter maakten (Furui, 1986). Een buzz verandert ook snel, omdat hij uit korte trillingen bestaat.

Ahmed heeft uitgezocht wat ze bij ons doen (PR #28, `notebooks/delta_features.ipynb`). `delta_j_mean` ligt bij alle klassen rond nul, omdat stijgen en dalen binnen een seconde tegen elkaar wegvallen. `delta_j_std` verschilt wel per klasse, maar meet bijna hetzelfde als `mfcc_j_std`. Met de extra delta's wordt de SVM niet beter.

## Kort voor het methodehoofdstuk

- We berekenen MFCC's per frame van 32 ms (of 128 ms) en vatten ze per seconde samen met het gemiddelde en de standaarddeviatie.
- We vergelijken 20 en 40 coëfficiënten, en een grof spectrum (512 met 64 banden) met een fijn spectrum (2048 met 128 banden). Met allebei zijn de grondtonen van buzz en flight uit elkaar te houden.
- De hoge coëfficiënten kunnen het patroon van de boventonen oppikken. Dat kan verklaren waarom MFCC 20 belangrijk was, maar het moet nog getest worden op onze eigen data.

## Nog checken (voor de reviewer)

- Klopt het dat MFCC 20 op plek 1 stond in lesweek 11? Ahmed noemt het in PR #29. Het notebook zelf staat zonder outputs in de repo, dus ik kon het niet nakijken.
- De redenering over MFCC 20 en de boventonen is van mij. De test met de kunstmatige toon zou ik graag ook door Ahmed of Khaleel laten herhalen.

## Bronnen

Davis, S. B., & Mermelstein, P. (1980). Comparison of parametric representations for monosyllabic word recognition in continuously spoken sentences. *IEEE Transactions on Acoustics, Speech, and Signal Processing, 28*(4), 357–366. https://doi.org/10.1109/TASSP.1980.1163420

De Luca, P. A., & Vallejo-Marín, M. (2013). What's the 'buzz' about? The ecology and evolutionary significance of buzz-pollination. *Current Opinion in Plant Biology, 16*(4), 429–435. https://doi.org/10.1016/j.pbi.2013.05.002

De Luca, P. A., & Vallejo-Marín, M. (2022). Blooms and buzzing bees: Bridging buzz pollination and biotremology. In P. S. M. Hill, V. Mazzoni, N. Stritih-Peljhan, M. Virant-Doberlet, & A. Wessel (Eds.), *Biotremology: Physiology, ecology, and evolution* (pp. 261–292). Springer. https://doi.org/10.1007/978-3-030-97419-0_11

Furui, S. (1986). Speaker-independent isolated word recognition using dynamic features of speech spectrum. *IEEE Transactions on Acoustics, Speech, and Signal Processing, 34*(1), 52–59. https://doi.org/10.1109/TASSP.1986.1164788

librosa. (z.d.-a). *librosa.feature.mfcc*. Geraadpleegd op 15 december 2026, van https://librosa.org/doc/main/generated/librosa.feature.mfcc.html

librosa. (z.d.-b). *librosa.filters.mel*. Geraadpleegd op 15 december 2026, van https://librosa.org/doc/main/generated/librosa.filters.mel.html

librosa. (z.d.-c). *librosa.feature.delta*. Geraadpleegd op 15 december 2026, van https://librosa.org/doc/main/generated/librosa.feature.delta.html

McFee, B., Raffel, C., Liang, D., Ellis, D. P. W., McVicar, M., Battenberg, E., & Nieto, O. (2015). librosa: Audio and music signal analysis in Python. In *Proceedings of the 14th Python in Science Conference* (pp. 18–25). https://doi.org/10.25080/Majora-7b98e3ed-003

Morgan, T., Whitehorn, P., Lye, G. C., & Vallejo-Marín, M. (2016). Floral sonication is an innate behaviour in bumblebees that can be fine-tuned with experience in manipulating flowers. *Journal of Insect Behavior, 29*(2), 233–241. https://doi.org/10.1007/s10905-016-9553-5

Pritchard, D. J., & Vallejo-Marín, M. (2020). Floral vibrations by buzz-pollinating bees achieve higher frequency, velocity and acceleration than flight and defence vibrations. *Journal of Experimental Biology, 223*(11), jeb220541. https://doi.org/10.1242/jeb.220541

Rabiner, L. R., & Schafer, R. W. (2010). *Theory and applications of digital speech processing*. Pearson.

Ribeiro, A. P., da Silva, N. F. F., Mesquita, F. N., Araújo, P. C. S., Rosa, T. C., & Mesquita-Neto, J. N. (2021). Machine learning approach for automatic recognition of tomato-pollinating bees based on their buzzing-sounds. *PLOS Computational Biology, 17*(9), e1009426. https://doi.org/10.1371/journal.pcbi.1009426
