# Literatuur: clustering van dieren- en insectengeluid

**Auteur:** Malak Alshehabi
**Reviewer:** Tonna Tekle

Zelf clusteren valt hier buiten. Dat heeft Gamal gedaan in `notebooks/archief-oude-labels/clustering.ipynb` (PR #23).

## Vraag

Hoe gebruiken anderen unsupervised learning bij geluid van dieren of insecten? Waarop clusteren ze, welke methodes gebruiken ze en hoe kijken ze of de clusters goed zijn? En wat kunnen wij daarmee?

## Kort antwoord

- De meeste studies maken het geluid eerst kleiner met UMAP of t-SNE, zodat er maar een paar dimensies over zijn. Daarna clusteren ze met HDBSCAN, KMeans of een Gaussian mixture (GMM).
- Waarop je clustert, maakt het meeste uit. Clusteren op het spectrogram of op kenmerken die een model zelf geleerd heeft, werkte in deze studies beter dan clusteren op een klein setje features dat je zelf kiest (Sainburg et al., 2020; Best et al., 2023).
- Of de clusters goed zijn, bekijken ze op twee manieren: zonder labels (bijvoorbeeld met de silhouetscore) en met labels (bijvoorbeeld met de V-measure, homogeniteit of accuracy).
- Je kunt clustering ook gebruiken om nieuwe features te maken. Stowell en Plumbley (2014) deden KMeans op korte stukjes van het mel-spectrum, en hun model werd daar beter van.

## Per bron

| Bron | Dieren | Waarop geclusterd | Methode | Hoe beoordeeld |
|---|---|---|---|---|
| Sainburg et al. (2020) | Verschillende vogel- en zoogdiersoorten | Het spectrogram van elk los geluidje (een lettergreep of noot). Ter vergelijking ook een set zelfgekozen features. | UMAP en dan HDBSCAN. Ter vergelijking ook KMeans, PCA en t-SNE. | Met de labels: homogeniteit, volledigheid (*completeness*) en V-measure. Ook de silhouetscore. |
| Best et al. (2023) | Vogels en zeezoogdieren, 8 datasets van 6 soorten | Het spectrogram, zelfgekozen features, voorgetrainde modellen (zoals OpenL3) en een eigen auto-encoder | UMAP naar 8 dimensies en dan HDBSCAN | Met de labels van experts: Normalised Mutual Information (NMI), wat hetzelfde is als de V-measure |
| Stowell & Plumbley (2014) | Vogels, 4 grote datasets | Korte stukjes mel-spectrum met 40 banden, eerst genormaliseerd en met PCA bewerkt | KMeans met 500 clusters. Per stukje wordt bijgehouden hoe sterk het op elk clustermidden lijkt, en dat wordt per opname samengevat met het gemiddelde en de standaarddeviatie. | Niet de clusters zelf, maar een random forest op de nieuwe features: AUC en MAP |
| Carvalho Jr. et al. (2025) | Honingbijen, kasten met en zonder koningin | Het mel-spectrogram met 128 banden, eerst door een auto-encoder | t-SNE en dan HDBSCAN | Zonder labels: silhouetscore, Calinski-Harabasz en Davies-Bouldin. Daarna met de labels: accuracy en een confusion matrix. |

## Wat de bronnen vonden

**Sainburg et al. (2020)** zagen dat UMAP op spectrogrammen veel duidelijkere groepen geeft dan UMAP op zelfgekozen features. Bij de zang van een vogel (*Cassin's vireo*) was de silhouetscore 0,772 op het spectrogram, en maar 0,092 op de zelfgekozen features.

**Best et al. (2023)** vergeleken vier soorten input. De auto-encoder kwam bij bijna alle datasets het best overeen met de labels van experts, beter dan het spectrogram en de zelfgekozen features. Hij was ook beter dan de voorgetrainde modellen, behalve bij één dataset met dolfijnfluitjes.

**Stowell en Plumbley (2014)** clusterden niet om groepen te vinden, maar om nieuwe features te maken. Met die features haalde hun random forest op de LifeCLEF-dataset een AUC van 85,4%. Op het gewone mel-spectrum was dat 82,2% en op MFCC's 69,3%. Ze zagen ook dat MFCC's vaak slechter werken dan het mel-spectrum waar ze uit berekend zijn.

**Carvalho Jr. et al. (2025)** is de enige bron over bijen die ik vond. Hun clusters, gemaakt zonder labels, vielen bijna precies samen met kasten met en zonder koningin. De accuracy was 98,78% op 576 opnames. Hun silhouetscore was maar 0,121. Een lage silhouetscore betekent dus niet meteen dat de clusters niks waard zijn. Zelf noemen ze hun kleine dataset en de verschillen tussen opnames als grootste beperking.

## Twee manieren om clusters te beoordelen

| Hoe | Welke maten | Wat het zegt |
|---|---|---|
| Zonder labels | Silhouetscore, Calinski-Harabasz, Davies-Bouldin | Liggen de punten in een cluster dicht bij elkaar en ver van de andere clusters? Dit zegt niks over hommels. |
| Met labels | ARI, NMI of V-measure, homogeniteit, volledigheid | Vallen de clusters samen met de labels? |

Voor ons is vooral de homogeniteit handig. Die kijkt of er in elk cluster maar één label zit. Stel dat het hommelgeluid over drie clusters verdeeld is, maar die drie clusters bevatten bijna alleen hommel. Dan is de homogeniteit hoog. De volledigheid geeft juist een lage score als één label over meerdere clusters verdeeld is (Sainburg et al., 2020), en de ARI ook (mijn eigen uitleg). Als je een "hommelcluster" zoekt, gaat het er vooral om of het cluster zuiver is.

## Wat betekent dit voor ons?

Gamal heeft in lesweek 14 al geclusterd op onze 66 features per seconde (PR #23). De clusters volgden vooral de recorder (ARI 0,96) en niet de labels (ARI 0,07 of lager). Dat past bij de literatuur. Onze 66 features zijn zelfgekozen samenvattingen, en juist daarop vonden Sainburg et al. (2020) en Best et al. (2023) de minste structuur.

**Mijn advies voor lesweek 15:**

1. Clusteren op het mel-spectrogram in plaats van op de 66 features, want dat werkte in de bronnen het best. Doe het wel per recorder, of normaliseer eerst per opname. Anders komt de recorder er weer als grootste verschil uit. Dat laatste is mijn eigen redenering op basis van PR #23.
2. Clustering gebruiken om features te maken, zoals Stowell en Plumbley (2014): KMeans op korte frames van het mel-spectrum, en dan per seconde bijhouden hoeveel frames in elk cluster vallen. Zo kan een korte buzz binnen een seconde toch opvallen. Dat sluit ook aan bij het gesprek met Sam op 9 december: hij zei dat we binnen de seconde moeten kijken, en we spraken af dat clustering kan helpen om nieuwe features te maken.
3. Naast de ARI ook de homogeniteit en de V-measure geven. Dan zie je of er zuivere hommelclusters zijn, ook als het hommelgeluid over meerdere clusters verdeeld is.
4. Voorgetrainde modellen, zoals YAMNet dat buzzdetect gebruikt, kunnen ook. Maar doe dat alleen als er tijd over is. Bij Best et al. (2023) werkten ze meestal minder goed dan een eigen auto-encoder, en zo'n auto-encoder bouwen kost ons waarschijnlijk te veel tijd.

## Nog checken (voor de reviewer)

- Carvalho Jr. et al. (2025) is een workshopbijdrage zonder DOI. Het is wel de enige bron over bijen die ik vond.
- Geen enkele bron clustert hommelgedrag, dus buzz tegenover flight. Dat moeten we zelf uitzoeken.

## Bronnen

Best, P., Paris, S., Glotin, H., & Marxer, R. (2023). Deep audio embeddings for vocalisation clustering. *PLOS ONE, 18*(7), e0283396. https://doi.org/10.1371/journal.pone.0283396

Carvalho Jr., C. M., Rodrigues, Í. de L., & Gomes, D. G. (2025). Unsupervised acoustic detection of queenless hives in honeybees (*Apis mellifera ligustica*). In *Anais do XIX Brazilian e-Science Workshop (BreSci)* (pp. 49–56). Sociedade Brasileira de Computação. https://sol.sbc.org.br/index.php/bresci/article/download/36907/36693/

Sainburg, T., Thielk, M., & Gentner, T. Q. (2020). Finding, visualizing, and quantifying latent structure across diverse animal vocal repertoires. *PLOS Computational Biology, 16*(10), e1008228. https://doi.org/10.1371/journal.pcbi.1008228

Stowell, D., & Plumbley, M. D. (2014). Automatic large-scale classification of bird sounds is strongly improved by unsupervised feature learning. *PeerJ, 2*, e488. https://doi.org/10.7717/peerj.488
