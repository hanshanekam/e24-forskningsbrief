# E24 – studentarbeider

Innhentet: 2026-12-01T07:49:57.540774+00:00

```json
{
  "collected_at": "2026-12-01T07:49:57.540774+00:00",
  "period_start": "2026-11-28",
  "period_end": "2026-12-01",
  "complete_collection": true,
  "checkpoint_advanced": true,
  "sources": {
    "created_since": {
      "reported": 863,
      "unique_downloaded": 863,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "modified_since": {
      "reported": 1540,
      "unique_downloaded": 1540,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "published_since": {
      "reported": 895,
      "unique_downloaded": 895,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "OpenAlex": {
      "reported": 72,
      "unique_downloaded": 72,
      "missing_vs_reported": 0,
      "complete": true,
      "error": null
    }
  },
  "source_records": 3370,
  "matched_existing_or_duplicate": 2800,
  "history_duplicates_merged": 0,
  "unique_in_batch": 1580,
  "new_history_ids": 570,
  "categories": {
    "A_new_research": 90,
    "B_newly_registered": 381,
    "C_student_works": 31,
    "D_archive": 1078
  },
  "archive_reasons": {
    "Eldre studentarbeid": 129,
    "Eldre arbeid eller metadataoppdatering": 441,
    "Ikke prioritert publikasjonstype": 508
  },
  "publication_types": {
    "article": 42,
    "dataset": 7,
    "AcademicArticle": 482,
    "ReportPolicy": 4,
    "dissertation": 1,
    "report": 1,
    "preprint": 1,
    "ReportResearch": 51,
    "other": 8,
    "review": 1,
    "conference-paper": 6,
    "book-chapter": 2,
    "software": 4,
    "ReportBasic": 7,
    "DegreePhd": 73,
    "BookAnthology": 45,
    "ProfessionalArticle": 40,
    "AcademicChapter": 108,
    "AcademicMonograph": 6,
    "ConferenceLecture": 138,
    "AcademicLiteratureReview": 12,
    "DataSet": 1,
    "ChapterConferenceAbstract": 1,
    "NonFictionMonograph": 4,
    "ArtisticDesign": 1,
    "NonFictionChapter": 1,
    "DegreeMaster": 154,
    "DegreeBachelor": 6,
    "OtherPresentation": 64,
    "MediaPodcast": 36,
    "StudyProtocol": 3,
    "MediaInterview": 60,
    "MediaFeatureArticle": 25,
    "Lecture": 53,
    "ConferencePoster": 24,
    "JournalLetter": 3,
    "MediaParticipationInRadioOrTv": 13,
    "ConferenceAbstract": 3,
    "ExhibitionProduction": 13,
    "ConferenceReport": 1,
    "PopularScienceArticle": 19,
    "MovingPicture": 2,
    "VisualArts": 13,
    "TextbookChapter": 2,
    "Encyclopedia": 2,
    "MusicPerformance": 14,
    "editorial": 2,
    "MediaReaderOpinion": 4,
    "Introduction": 2,
    "PopularScienceChapter": 3,
    "PopularScienceMonograph": 1,
    "JournalIssue": 1,
    "Map": 1,
    "JournalLeader": 2,
    "peer-review": 3,
    "ExhibitionCatalogChapter": 2,
    "MediaBlogPost": 1,
    "ReportBookOfAbstract": 1
  },
  "research_candidates": 471,
  "student_candidates": 31,
  "research_candidates_without_abstract": 205,
  "rejected_by_keyword_filter": 0,
  "journalistically_reviewed_by_script": 0
}
```

Nøkkelordscore er ikke en journalistisk vurdering.
Ingen kandidater er fjernet på grunn av lav score.
Tidligere innhentet betyr ikke journalistisk vurdert.

# Kategori C

## Evaluating Spiking Motion Compensation and Integrated Trajectory Prediction for Energy Efficient RGB Event Object Detection
Historikk-ID: 5376
Kategori: C – Studentarbeid
Nøkkelordscore: 5
Type: DegreeMaster
Forfattere: Zelek, John, Haddow, Pauline, Schøyen, Edvard, Jensen, Kristian Vaula

Metadata: {"source": "NVA", "id": "01a2306760c3-4fcd13c5-bb75-4097-b0d3-4eb383a1a977", "url": "https://api.nva.unit.no/publication/01a2306760c3-4fcd13c5-bb75-4097-b0d3-4eb383a1a977", "publication_date": {"month": "07", "year": "2026", "type": "PublicationDate", "day": "29"}, "created": "2026-12-01T07:00:11.074695833Z", "modified": "2026-12-01T07:00:14.845600747Z", "authors": ["Zelek, John", "Haddow, Pauline", "Schøyen, Edvard", "Jensen, Kristian Vaula"], "institutions": [{"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}, {"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Persepsjonssystemer for autonome kjøretøy må kunne oppdage andre trafikanter og forutsi hvordan de vil bevege seg, samtidig som kravene til responstid og energibruk på ressursbegrenset maskinvare overholdes. Konvensjonelle kameraer fanger opp tekstur og detaljer i bildet som objektgjenkjenning er avhengig av. De registrerer imidlertid bilder med en fast bildefrekvens og fungerer dårligere ved raske bevegelser og svært krevende lysforhold. Hendelsesbaserte kameraer fungerer derimot godt under raske bevegelser og krevende lysforhold, fordi de har en tidsoppløsning på mikrosekundnivå og stort dynamisk omfang. Hendelsesdataene er derimot glisne og inneholder ingen informasjon om det absolutte lysnivået, og det er derfor naturlig å kombinere de to sensortypene. Eksisterende fusjonsmetoder omformer imidlertid den asynkrone hendelsesstrømmen til tette tensorer, noe som fører til at den detaljerte tidsinformasjonen går tapt. De estimerer dessuten bevegelse for å justere hendelsene til tidspunktet for RGB-bildet, men forkaster deretter estimatet og beregner bevegelsen på nytt i et separat sporingssteg.

Denne oppgaven presenterer SMCM-MCFNet, en detektor som kombinerer bildeinformasjon fra RGB-bildet med bevegelsesinformasjon fra hendelsesdataene i én felles YOLOX-backbone. Arkitekturen bygger på to sentrale designvalg. For det første utføres bevegelseskompensasjonen direkte på den glisne hendelsesstrømmen ved hjelp av en modul basert på spiking nevrale nettverk. For det andre gjenbrukes bevegelsesfeltet i detektoren for å forutsi objektenes bevegelser på kort sikt. Bevegelsesfeltet forkastes dermed ikke, og trenger heller ikke beregnes på nytt i en separat sporingsmodell. Arkitekturen bygger på en strukturert litteraturgjennomgang og evalueres på DSEC-Detection ved å sammenligne den med en RGB-baseline og etablerte metoder for fusjon av RGB- og hendelsesdata.

På valideringssettet til DSEC-Detection oppnår fusjonsmodellen en mean average precision på 0.416, målt over intersection-over-union-terskler fra 0,5 til 0.95. RGB-baselinen oppnår til sammenligning 0.389. Modellen forutsier samtidig bevegelsesbanen til hvert oppdaget objekt 250 ms frem i tid, med en gjennomsnittlig forskyvningsfeil på 4.17 piksler. Til sammenligning har en prediktor basert på konstant hastighet en gjennomsnittlig forskyvningsfeil på 12.17 piksler. Ved å gjenbruke det samme bevegelsesestimatet til både deteksjon og prediksjon, i stedet for å utføre oppgavene med separate modeller koblet i serie, reduseres beregningskostnaden med omtrent halvparten. Dette gjør det også mulig å varsle om forestående kollisjoner tidligere enn med objektdeteksjon alene. Resultatene på PEOD-datasettet, som har høyere oppløsning, viser videre at god selvveiledet justering ikke nødvendigvis gir en hendelsesrepresentasjon som egner seg for objektdeteksjon. Oppgaven undersøker også hvordan riktig skalering av det estimerte bevegelsesfeltet og tiltak for økt robusthet kan gi stabil trening av detektoren. Funnene gir et grunnlag for å velge og bruke spiking moduler for bevegelseskompensasjon.

Ved å estimere bevegelsen én gang i den glisne hendelsesstrømmen og gjenbruke estimatet til både justering av hendelsene og prediksjon av bevegelsesbaner, unngår arkitekturen den doble bevegelsesberegningen i kaskadebaserte persepsjonssystemer. Målet er å kombinere objektdeteksjon med bevegelsesprediksjon på plattformer med begrenset energi- og regnekapasitet.

## Evaluating Spiking Motion Compensation and Integrated Trajectory Prediction for Energy Efficient RGB-Event Object Detection
Historikk-ID: 5377
Kategori: C – Studentarbeid
Nøkkelordscore: 5
Type: DegreeMaster
Forfattere: Haddow, Pauline, Zelek, John, Jensen, Kristian Vaula, Schøyen, Edvard

Metadata: {"source": "NVA", "id": "01a230675e46-77484cb2-5a08-4e17-978d-0f79f3f56d99", "url": "https://api.nva.unit.no/publication/01a230675e46-77484cb2-5a08-4e17-978d-0f79f3f56d99", "publication_date": {"month": "07", "year": "2026", "type": "PublicationDate", "day": "29"}, "created": "2026-12-01T07:00:10.438171466Z", "modified": "2026-12-01T07:00:14.630473853Z", "authors": ["Haddow, Pauline", "Zelek, John", "Jensen, Kristian Vaula", "Schøyen, Edvard"], "institutions": [{"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}, {"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Persepsjonssystemer for autonome kjøretøy må kunne oppdage andre trafikanter og forutsi hvordan de vil bevege seg, samtidig som kravene til responstid og energibruk på ressursbegrenset maskinvare overholdes. Konvensjonelle kameraer fanger opp tekstur og detaljer i bildet som objektgjenkjenning er avhengig av. De registrerer imidlertid bilder med en fast bildefrekvens og fungerer dårligere ved raske bevegelser og svært krevende lysforhold. Hendelsesbaserte kameraer fungerer derimot godt under raske bevegelser og krevende lysforhold, fordi de har en tidsoppløsning på mikrosekundnivå og stort dynamisk omfang. Hendelsesdataene er derimot glisne og inneholder ingen informasjon om det absolutte lysnivået, og det er derfor naturlig å kombinere de to sensortypene. Eksisterende fusjonsmetoder omformer imidlertid den asynkrone hendelsesstrømmen til tette tensorer, noe som fører til at den detaljerte tidsinformasjonen går tapt. De estimerer dessuten bevegelse for å justere hendelsene til tidspunktet for RGB-bildet, men forkaster deretter estimatet og beregner bevegelsen på nytt i et separat sporingssteg.

Denne oppgaven presenterer SMCM-MCFNet, en detektor som kombinerer bildeinformasjon fra RGB-bildet med bevegelsesinformasjon fra hendelsesdataene i én felles YOLOX-backbone. Arkitekturen bygger på to sentrale designvalg. For det første utføres bevegelseskompensasjonen direkte på den glisne hendelsesstrømmen ved hjelp av en modul basert på spiking nevrale nettverk. For det andre gjenbrukes bevegelsesfeltet i detektoren for å forutsi objektenes bevegelser på kort sikt. Bevegelsesfeltet forkastes dermed ikke, og trenger heller ikke beregnes på nytt i en separat sporingsmodell. Arkitekturen bygger på en strukturert litteraturgjennomgang og evalueres på DSEC-Detection ved å sammenligne den med en RGB-baseline og etablerte metoder for fusjon av RGB- og hendelsesdata.

På valideringssettet til DSEC-Detection oppnår fusjonsmodellen en mean average precision på 0.416, målt over intersection-over-union-terskler fra 0,5 til 0.95. RGB-baselinen oppnår til sammenligning 0.389. Modellen forutsier samtidig bevegelsesbanen til hvert oppdaget objekt 250 ms frem i tid, med en gjennomsnittlig forskyvningsfeil på 4.17 piksler. Til sammenligning har en prediktor basert på konstant hastighet en gjennomsnittlig forskyvningsfeil på 12.17 piksler. Ved å gjenbruke det samme bevegelsesestimatet til både deteksjon og prediksjon, i stedet for å utføre oppgavene med separate modeller koblet i serie, reduseres beregningskostnaden med omtrent halvparten. Dette gjør det også mulig å varsle om forestående kollisjoner tidligere enn med objektdeteksjon alene. Resultatene på PEOD-datasettet, som har høyere oppløsning, viser videre at god selvveiledet justering ikke nødvendigvis gir en hendelsesrepresentasjon som egner seg for objektdeteksjon. Oppgaven undersøker også hvordan riktig skalering av det estimerte bevegelsesfeltet og tiltak for økt robusthet kan gi stabil trening av detektoren. Funnene gir et grunnlag for å velge og bruke spiking moduler for bevegelseskompensasjon.

Ved å estimere bevegelsen én gang i den glisne hendelsesstrømmen og gjenbruke estimatet til både justering av hendelsene og prediksjon av bevegelsesbaner, unngår arkitekturen den doble bevegelsesberegningen i kaskadebaserte persepsjonssystemer. Målet er å kombinere objektdeteksjon med bevegelsesprediksjon på plattformer med begrenset energi- og regnekapasitet.

## Deep Learning for Seabed Detection with Conformal Prediction Bounds in Dual-Frequency EK80 Echosounder Data
A Repeated-Route Case Study on the M/F Bastø Electric
Historikk-ID: 452
Kategori: C – Studentarbeid
Nøkkelordscore: 4
Type: DegreeMaster
Forfattere: Ingelin, Steinsland, Kvarme, Per Fredrik, Hagen, Axel Friberg

Metadata: {"source": "NVA", "id": "01a220f44c07-771fae4e-3a43-4da4-a3a6-c8e9a3fef3c1", "url": "https://api.nva.unit.no/publication/01a220f44c07-771fae4e-3a43-4da4-a3a6-c8e9a3fef3c1", "publication_date": {"month": "08", "year": "2026", "type": "PublicationDate", "day": "03"}, "created": "2026-11-28T07:00:10.887384309Z", "modified": "2026-11-28T07:00:16.326475939Z", "authors": ["Ingelin, Steinsland", "Kvarme, Per Fredrik", "Hagen, Axel Friberg"], "institutions": [{"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Akustiske undersøkingar støttar bestandsestimering i fiskeri og kartlegging av lev- eområde, der botnregistrering skil tilbakespreiing frå vassøyla frå botnekkoet. Operative detektorar kan feile utan varsel når føresetnadene deira ikkje held, slik at feil blir førte vidare til analysar som behandlar den registrerte botnen som referanse. Som ein konseptstudie undersøker denne oppgåva om djup læring kan gjenskape algoritmiske referanseetikettar i Simrad EK80-prosessering og kvantifisere si eiga pålitelegheit med konformal prediksjon. Vi evaluerer U-Net-modellar for botnsegmentering på tofrekvente Simrad EK80-vidbandsekkogram med kalibrert volumtilbakespreiingsstyrke (Sv ) ved 38 kHz og 200 kHz, saman med S38 − S200. Etikettane blir genererte på 38 kHz-kanalen ved å ta gjennomsnittet av to tradisjonelle detektorar og jamne resultatet over tid. Dei er uverifiserte akustiske estimat, ikkje målte etikettar. Dataa kjem frå M/F Bastø Electric, ei ferje som kryssar Oslofjorden om lag 24 gonger dagleg, og gjev gjentekne opptak av ei rute under skiftande vêr, tidevatn og biologiske tilhøve.
På testperioden frå oktober 2024, som omfatta 378 filer som ikkje inngjekk i treninga, men som kryssa den same botnen, nådde Bastø Standard U-Net ein gjennomsnittleg snitt-over-union (IoU) på 0,9972, ein median på 0,998 og eit gjennomsnittleg djupneavvik på 0,57m. Innanfor dei respektive evalueringsprotokollane gav større enkodarar, ImageNet-førtrening, ensemble over tilfeldige frø og endringar i tapsfunksjonen lite evidens for avgjerande forbetringar. I ein separat ablasjon på 100 filer betra augmenteringar som etterliknar feil i datainnsamlinga djupnestabiliteten innanfor dette deldatasettet.
Konformal prediksjon gav kalibrerte band innanfor det same geografiske regimet, men ingen generell garanti for pålitelegheit. Eit supervisert split- konformalt band kalibrert på eit prediksjonsmellomlager frå januar 2025 dekte dei tilsvarande testmellomlagera frå februar og juni 2025 konservativt, med 92,6% dekning mot eit mål på 90%. Eit etikettfritt band basert på gjentekne kryssingar identifiserte upålitelege strekningar utan manuelle etikettar, heldt dekninga på 90,2% og reduserte median halvbreidd frå 7,59 til 3,59m. Ved overføring til ei NOAA-undersøking av stillehavslysing vart både segmenteringssamsvaret og dekninga med Bastø-kalibrering svakare. Ny kalibrering på 20 lysingfiler gav om lag 90% dekning, men breiare band, medan finjustering på lysingdata gjenoppretta både samsvar og dekning som domenespesifikk tilpassing, ikkje som ein universell modell. Bidraget er ein kasusstudie av lært EK80-botnsegmentering med kalibrert konformal diagnostikk innanfor ei fast rute, avgrensa av etikettkvalitet og avgrensa datasettmangfald.

## Where Does the Nordic Quality-Minus-Junk Premium Come From?
Historikk-ID: 47
Kategori: C – Studentarbeid
Nøkkelordscore: 3
Type: DegreeMaster
Forfattere: Magnus Heimdal Skjefstad, Alberto Seidel Noche

Metadata: {"source": "NVA", "id": "01a22c2ab8d5-f6297072-7b10-400c-952f-493013d96948", "url": "https://api.nva.unit.no/publication/01a22c2ab8d5-f6297072-7b10-400c-952f-493013d96948", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-30T11:15:27.061648326Z", "modified": "2026-11-30T11:24:24.190482095Z", "authors": ["Magnus Heimdal Skjefstad", "Alberto Seidel Noche"], "institutions": [{"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}, {"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

This thesis examines the Quality Minus Junk (QMJ) factor in Nordic equity markets over 1995–2025, using ﬁrm-level Compustat Global data for Norway, Sweden, Denmark, and Finland. We document a positive and statistically significant Nordic QMJ premium, with a monthly alpha of 0.481 percent against a five-factor-plus-momentum benchmark, but the result is not a simple regional replication of the U.S. evidence in Asness et al. (2019). The premium is concentrated almost entirely among small-capitalization stocks and operates through the short leg: small low-quality firms underperform their large-cap counterparts by 0.836 percent per month, while quality-stock returns are similar across the size distribution. The result is robust to currency conversion, a liquidity filter, transaction-cost assumptions, sector exclusions, and the inclusion of momentum. It shows little evidence of being driven by flight-to-quality behavior, valuation re-rating, or standard factor exposures. The findings are most consistent with a limits-to-arbitrage interpretation, although this explanation cannot be cleanly distinguished from an unmodeled Nordic source of priced risk. Two additional results qualify the U.S. evidence: growth in fundamentals, rather than their level, carries the most weight in the pricing of quality, and controlling for quality does not recover a Nordic size premium. The QMJ premium strengthens markedly after the 2008 financial crisis and persists through the most recent years of the sample. 

## Understanding the effects of using regime detection as a signal for reinforcement learning in quantitative trading
Historikk-ID: 417
Kategori: C – Studentarbeid
Nøkkelordscore: 3
Type: DegreeMaster
Forfattere: Simon Vedaa

Metadata: {"source": "NVA", "id": "01a221f68dba-832d72b4-6cdf-414d-b55a-9f95dd1e7726", "url": "https://api.nva.unit.no/publication/01a221f68dba-832d72b4-6cdf-414d-b55a-9f95dd1e7726", "publication_date": {"month": "06", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-11-28T11:42:15.994596972Z", "modified": "2026-11-28T11:42:27.092407620Z", "authors": ["Simon Vedaa"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Informatics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Reinforcement learning (RL) is widely used for algorithmic trading, but most RL trading agents are trained as if the market were stationary. Real markets shift between distinct regimes with different volatility, autocorrelation, and return characteristics, and an agent operating on raw price-derived features must infer these shifts on its own. This thesis asks whether providing an RL agent with an explicit regime label, as part of its observation, produces measurable and interpretable changes in policy behaviour, risk-adjusted performance, and learning stability. The setting is EUR/USD at 15-minute resolution over 2015-2025.

The trading task is formulated as a partially observable Markov decision process, with the regime label treated as a partial recovery of the hidden state the policy would otherwise infer from observation history. A modular detection pipeline combines unsupervised clustering with a tree-based classifier, selected by a composite criterion that prioritises economic differences between regimes (distributional tests on next-bar returns and volatility, time-series cross-validation, and penalties against degenerate partitions) over geometric tightness in feature space. The resulting label is supplied to PPO and A2C agents and compared against regime-agnostic baselines at both the aggregate and per-regime level.

The effect of regime conditioning is algorithm-dependent and concentrated in specific regimes. PPO improves on every primary risk-adjusted metric (Sharpe, Sortino, maximum drawdown) and reduces aggregate turnover by 9.4%, with almost all of the gain coming from the two regimes that dominate the evaluation window. A2C does not converge stably on this task in its default configuration under either condition, so its apparent degradation under conditioning cannot be attributed cleanly to the signal. Neither algorithm achieves consistently positive absolute returns over 2020-2025; adverse macroeconomic drift, transaction-cost drag, classifier label noise, and a non-risk-aware reward jointly account for this, and none can be addressed by regime conditioning alone.

Two methodological points follow. First, aggregate metrics hide where regime conditioning actually operates: the effect is asymmetric across regimes, and only a per-regime decomposition reveals it. Second, judging whether the regime signal helps an algorithm requires that algorithm to converge stably on the underlying task first. The PPO/A2C contrast observed here is mainly a difference in measurability, not evidence that regime conditioning is universally helpful or inert.


## The Struggle for "Expat" Status: Identity, Capital, and Geopolitical Exile in the Norwegian Migration
Historikk-ID: 5380
Kategori: C – Studentarbeid
Nøkkelordscore: 3
Type: DegreeBachelor
Forfattere: Zvonovskii, Gleb

Metadata: {"source": "NVA", "id": "01a230674e82-c32c9d90-ebfb-46dc-b826-850b0ceac82e", "url": "https://api.nva.unit.no/publication/01a230674e82-c32c9d90-ebfb-46dc-b826-850b0ceac82e", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "06"}, "created": "2026-12-01T07:00:06.402405319Z", "modified": "2026-12-01T07:00:10.273164116Z", "authors": ["Zvonovskii, Gleb"], "institutions": [{"nb": "Institutt for global utvikling og samfunnsplanlegging", "en": "Department of Global Development and Planning"}], "type": "DegreeBachelor", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Inkludering - mellom store ord og små øyeblikk

Fire kontaktlæreres refleksjoner over erfaringer med prosjektet Inkluderende praksis
Historikk-ID: 450
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Moen, Torill, Krabseth, Janniken

Metadata: {"source": "NVA", "id": "01a220f459a2-c563c94e-f133-4faa-80ea-0a0332e00550", "url": "https://api.nva.unit.no/publication/01a220f459a2-c563c94e-f133-4faa-80ea-0a0332e00550", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "02"}, "created": "2026-11-28T07:00:14.370964097Z", "modified": "2026-11-28T07:00:20.395431579Z", "authors": ["Moen, Torill", "Krabseth, Janniken"], "institutions": [{"nb": "Fakultet for samfunns- og utdanningsvitenskap", "en": "Faculty of Social and Educational Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag

Denne masterstudien handler om læreres erfaringer med det regionale kompetanseutviklingsprosjektet Inkluderende praksis. Prosjektet inngår i arbeidet med Kompetanseløftet for spesialpedagogikk og inkluderende praksis. Formålet med studien er å få innsikt i lærernes refleksjoner over deltakelsen, hvordan de forstår inkludering, og hvordan de vurderer prosjektet i arbeidet med elever som trenger ekstra støtte og tilrettelegging i den ordinære opplæringen.
Problemstillingen som ligger til grunn for studien, er: Hvordan reflekterer fire kontaktlærere over sine erfaringer med prosjektet Inkluderende praksis?
Studien har en kvalitativ tilnærming og et fenomenologisk utgangspunkt. Datamaterialet består av individuelle, semistrukturerte intervjuer med fire kontaktlærere på mellomtrinnet. Intervjuene ble gjennomført i mai 2026, mens prosjektet fortsatt pågikk. Materialet er analysert med utgangspunkt i den modifiserte Stevick–Colaizzi–Keen-metoden, slik den er beskrevet av Moustakas. Analysen undersøker både fellestrekk og variasjoner i lærernes erfaringer og forholdene erfaringene er knyttet til. Funnene drøftes med utgangspunkt i teori om inkludering, relasjonell forståelse, tilpasset opplæring og læreres læring gjennom refleksjon og samarbeid.
Funnene viser at lærerne tillegger prosjektet ulik betydning. Flere beskriver at deltakelsen har gitt anledning til å stoppe opp, undersøke egen praksis og drøfte utfordringer sammen med kolleger. Noen forteller om justeringer i undervisningen, mens andre først og fremst opplever at prosjektet har forsterket eller tydeliggjort en forståelse som allerede var etablert. Arbeid med konkrete problemstillinger over tid blir omtalt som nyttig, samtidig som enkelte opplever deler av prosjektarbeidet som omfattende og tidkrevende.
Lærerne beskriver inkludering gjennom tilhørighet, deltakelse, mestring og utbytte av opplæringen. I refleksjonene vurderer de både elevens individuelle behov og forhold ved undervisningen, relasjonene, læringsmiljøet og skolens organisering. Relasjonen til eleven og dialog om elevens egne erfaringer får betydning for vurderingen av støtte og tilrettelegging. Lærerne beskriver også avveininger mellom behovet for målrettet støtte og tilhørigheten til det faglige og sosiale fellesskapet.
Et sentralt funn er at muligheten til å følge opp refleksjonene avhenger av rammene rundt arbeidet. Tid, relevant kompetanse, tilgjengelig støtte, samarbeid og stabilitet i personalgruppen blir beskrevet som betydningsfulle. Studien peker dermed mot at kompetanseutvikling må ses i sammenheng med lærernes muligheter til å bruke kunnskapen og følge opp tiltak i skolehverdagen. Studien gir innsikt i de fire lærernes erfaringer og refleksjoner, men gir ikke grunnlag for å fastslå om prosjektet har ført til endret praksis.



## Når kompetanse skal spille sammen
Historikk-ID: 453
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Frostad, Per, Lauritzen, Annicken

Metadata: {"source": "NVA", "id": "01a220f44bc0-e0c8ab80-76ae-45c6-a5dc-df30c740bacc", "url": "https://api.nva.unit.no/publication/01a220f44bc0-e0c8ab80-76ae-45c6-a5dc-df30c740bacc", "publication_date": {"month": "08", "year": "2026", "type": "PublicationDate", "day": "26"}, "created": "2026-11-28T07:00:10.815904388Z", "modified": "2026-11-28T07:00:17.579835736Z", "authors": ["Frostad, Per", "Lauritzen, Annicken"], "institutions": [{"nb": "Fakultet for samfunns- og utdanningsvitenskap", "en": "Faculty of Social and Educational Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Elever med nedsatt hørsel i kombinasjon med andre funksjonsnedsettelser kan ha sammensatte pedagogiske, språklige og kommunikative behov. Dette kan stille krav til både spesialisert kompetanse og samarbeid mellom pedagogisk personale og ulike fagpersoner rundt eleven. Formålet med denne studien har vært å undersøke hvordan pedagogisk personale opplever samarbeidet med audiopedagogiske rådgivere for denne elevgruppen, med særlig oppmerksomhet på behov for veiledning og faktorer som kan hindre eller styrke samarbeidet.
Studien har et kvantitativt, deskriptivt tverrsnittsdesign. Data ble samlet inn gjennom et digitalt spørreskjema rettet mot pedagogisk personale som arbeider med elever med nedsatt hørsel i kombinasjon med andre funksjonsnedsettelser. Spørreskjemaet ble distribuert til skoler i ulike deler av Norge. Totalt deltok 23 respondenter, hvorav 21 fullførte hele spørreskjemaet. Datamaterialet ble analysert deskriptivt, blant annet ved hjelp av frekvensfordelinger og krysstabeller.
Resultatene viser at pedagogisk personale har ulike erfaringer med og behov for veiledning i arbeidet med elevgruppen. Det fremkommer variasjoner i datamaterialet knyttet til både veiledningsbehov og samarbeid, og resultatene belyser flere forhold som kan ha betydning for hvordan samarbeidet fungerer. Videre viser studien at både faglige og organisatoriske forhold inngår i respondentenes vurderinger av hva som kan hindre og styrke samarbeidet rundt eleven.
Samlet sett synliggjør studien at samarbeid og veiledning for elever med nedsatt hørsel i kombinasjon med andre funksjonsnedsettelser er et komplekst område. Funnene understreker betydningen av å se veiledningsbehov og samarbeid i sammenheng med både kompetansen til det pedagogiske personalet og rammene rundt det tverrfaglige arbeidet. Studien kan dermed bidra med kunnskap om hvordan samarbeid og veiledning rundt denne elevgruppen oppleves fra pedagogisk personales perspektiv.


## Developing and implementing AI capabilities for competitive advantage
Historikk-ID: 5371
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Espen Olsen, Kjørmo, Steven, Hjørungnes, Jon Svanes

Metadata: {"source": "NVA", "id": "01a230681408-b4a03a4d-e8cc-402f-bd7b-70828065742f", "url": "https://api.nva.unit.no/publication/01a230681408-b4a03a4d-e8cc-402f-bd7b-70828065742f", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "30"}, "created": "2026-12-01T07:00:56.968881158Z", "modified": "2026-12-01T07:00:58.280632065Z", "authors": ["Espen Olsen", "Kjørmo, Steven", "Hjørungnes, Jon Svanes"], "institutions": [{"nb": "UiS etter- og videreutdanning", "en": "UiS Lifelong Learning"}, {"nb": "UiS etter- og videreutdanning", "en": "UiS Lifelong Learning"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}


This thesis examines how companies develop and implement artificial intelligence (AI) capabilities and how these capabilities may contribute to competitive advantage, through a case study of one knowledge-intensive maritime electronics company. The study adopts a qualitative, interpretivist single-case design and is based on eight semi-structured interviews across roles and functions in Norway, the United States, and company-level activities. The material was analyzed abductively using an adapted template analysis approach, combining empirical coding with subsequent interpretation through organizational AI capability, the resource-based view, dynamic capabilities, and organizational ambidexterity. The findings show that organizational AI capability depends less on access to AI technology alone than on the repeatable combination of technology, data, technical competence, domain expertise, organizational learning, governance, and existing work practices. AI use and experimentation are evident across several activities, but the transfer of local learning into shared, repeatable practice remains uneven. Domain expertise plays a dual role in helping define relevant problems before AI is applied and by supporting evaluation of AI-generated outputs afterwards. Operational delivery pressures, uneven knowledge sharing, data integration challenges, and differences between formal safeguards and enacted governance shape how AI initiatives become embedded. Participants report on clear task-level benefits, including faster work, improved information access, development support, and selected customer-related opportunities. However, these accounts are self-reported and do not constitute independent measures of productivity, customer outcomes, or competitive performance. The study therefore concludes that AI may contribute to competitive differentiation when combined with firm-specific data, expertise, relationships, and organizational capabilities, but the available evidence does not establish sustained competitive advantage. The contribution lies in showing how useful local AI use may develop into organizational capability under the constraints of knowledge-intensive, project-based work.


## Den medisinske evakueringskjeden
Historikk-ID: 5373
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Almklov, Petter Grytten, Lauten, Anna Øie

Metadata: {"source": "NVA", "id": "01a23067773a-e6733e5f-e331-4483-a066-1ab0d81c0e57", "url": "https://api.nva.unit.no/publication/01a23067773a-e6733e5f-e331-4483-a066-1ab0d81c0e57", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-12-01T07:00:16.826653698Z", "modified": "2026-12-01T07:00:17.852766082Z", "authors": ["Almklov, Petter Grytten", "Lauten, Anna Øie"], "institutions": [{"nb": "Fakultet for samfunns- og utdanningsvitenskap", "en": "Faculty of Social and Educational Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Petroleumssektoren i Norskehavet opererer i et av verdens mest krevende maritime miljøer. Når en arbeidstaker blir alvorlig syk eller skadet, utgjør den medisinske evakueringskjeden den kritiske forbindelsen til helsevesenet på land. Kjeden er et sammensatt, tverrorganisatorisk beredskapssystem som sikrer et uavbrutt pasientforløp fra installasjon, via SAR-helikopter til mottakende sykehus.
Denne studien er en kvalitativ enkelcasestudie med to innebygde analyseenheter. 
Studiens problemstilling er: Hvordan organiseres den medisinske evakueringskjeden fra offshore til sykehus?

Datainnsamlingen bygger på en dokumentanalyse og kvalitative intervjuer med offshoresykepleiere og SAR-sykepleiere. Empirien er analysert gjennom mønstersammenligning av hendelsesforløpet, samt tematisk analyse av kontekstuelle og relasjonelle betingelser.
Studiens funn viser 1) at evakueringskjeden skifter modus etter situasjonens hastegrad. I rolige forløp følges en hieratisk, lineær og prosedyrestyrt praksis. I akutte forløp følges en desentralisert, parallell og relasjonelt styrt praksis. 2) viser at evakueringskjeden er robust under normale operative forhold, men blir sårbar ved langvarig uvær, kapasitetsbegrensninger og høy arbeidsbelastning. 3) viser at aktørene klarer å holde tempo i pasientforløpet gjennom faglig ekspertise, improvisasjon og et kontinuerlig artikulasjonsarbeid. 

Studiens hovedfunn er at den medisinske evakueringskjeden fra offshoreinstallasjonen til sykehuset fungerer gjennom et kontinuerlig samspill mellom den formelle strukturen, og en selvorganisert, situasjonstilpasset koordineringspraksis. Kjeden opprettholder funksjonen nettopp fordi disse to organiseringene utfyller hverandre. 


## Form og åpne rom
Historikk-ID: 5378
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Skovmand, Keld, Haug, Anders

Metadata: {"source": "NVA", "id": "01a230675a4c-621c44bd-c8a5-4170-bb1a-555a542d665b", "url": "https://api.nva.unit.no/publication/01a230675a4c-621c44bd-c8a5-4170-bb1a-555a542d665b", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-01T07:00:09.419808427Z", "modified": "2026-12-01T07:00:13.190624058Z", "authors": ["Skovmand, Keld", "Haug, Anders"], "institutions": [{"nb": "Fakultet for samfunns- og utdanningsvitenskap", "en": "Faculty of Social and Educational Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Denne masteroppgaven undersøker hvordan og hvorfor barn og unge investerer seg selv i ulike former for engasjement, med utgangspunkt i de teoretiske rammeverkene til Laurent Thévenot og Jan Frode Haugseth. Engasjementsteori, som tradisjonelt har blitt anvendt på økonomiske og sosiologiske fenomener, er fortsatt relativt ny innenfor utdanningskontekster. Likevel får den stadig større anerkjennelse blant pedagoger som et verdifullt perspektiv for å kunne forstå elevenes deltakelse og investeringer som handlende subjekter.
Oppgaven benytter dette teoretiske rammeverket for å undersøke hvordan yngre barn navigerer og investerer i ulike former for engasjement på tvers av flere domener, eller engasjementsregimer, slik Thévenot omtaler det. Ved å fremheve mangfoldet av engasjementer – fra personlige og affektive til kollektive og normative – søker oppgaven å belyse hvordan barns handlinger og forpliktelser formes både av individuelle erfaringer og større sosiale kontekster.
Sentralt står forståelsen av klasserommet som et intersubjektivt rom hvor elever og lærere sammen konstruerer mening og forhandler om former for deltakelse. Med utgangspunkt i Gert Biestas forståelse av utdanning som noe som grunnleggende preges av risiko og subjektiveringsprosesser, og Hannah Arendts tanke om handling som et unikt uttrykk for den menneskelige naturen, blir skolen betraktet som et sted hvor elever ikke bare sosialiseres eller undervises, men også utfordres til å tre frem som subjekter. Innenfor dette intersubjektive fellesskapet innebærer den relasjonelle dynamikken mellom lærer og elev en grad av åpenhet og uforutsigbarhet, der engasjement ikke fullt ut kan forutsies eller kontrolleres. Denne dynamikken kan enten muliggjøre eller begrense fremveksten av engasjement, og påvirker ikke bare hvilke former for engasjement som blir mulige, men også hvordan de blir anerkjent og verdsatt.
Denne oppgaven bygger på praksisfortellinger fra mitt eget liv som lærer i grunnskolen, og det er dette som er grunnlaget for de videre analysene. Med denne tilnærmingen ønsker jeg å bidra til en utvidet anvendelse av engasjementsteorien, hvor også yngre barns skolehverdag og barnas komplekse og situerte investeringer i skolens former og den sosiale samhandlingen blir belyst. 



## Tverrsanselig komposisjon - et forsøk på å beskrive en prosess
Historikk-ID: 5683
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Klaus Ellerhusen Holm

Metadata: {"source": "NVA", "id": "01a22c893667-8fb90205-405c-4cd0-8c24-ea2b1bbb1441", "url": "https://api.nva.unit.no/publication/01a22c893667-8fb90205-405c-4cd0-8c24-ea2b1bbb1441", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-30T12:58:39.591036794Z", "modified": "2026-11-30T13:38:32.295584407Z", "authors": ["Klaus Ellerhusen Holm"], "institutions": [{"nb": "Norges musikkhøgskole", "en": "Norwegian Academy of Music"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag: 
I mitt masterprosjekt undersøker jeg hvordan smakssansen og kunnskap om gastronomi kan brukes som en inspirasjonskilde til å skape ny musikk. Jeg undersøker også hvordan selve smaksopplevelsen, samt rutiner og ritualer knyttet til kjøkkenområdet kan fungere som en generativ ressurs i komposisjonsprosessen. Samtidig ser jeg på hvordan smak som en sanselig opplevelse kan brukes som en del av komponistens utvidede verktøykasse. 
Motivasjonen for prosjektet springer ut av min egen nysgjerrighet og interesse for smak, samt hvordan man som komponist kan bruke spesialkunnskap og personlige interesser som en ressurs i det skapende arbeidet. Å dyrke egne interesser kan bidra til å forme en tydeligere identitet som komponist, og kan samtidig styrke opplevelsen av eierskap og motivasjon i det kompositoriske arbeidet. Det å nyttiggjøre seg egne interesser kan være en måte å etablere et mer personlig forhold til det musikalske materialet på, samtidig som det kan gi et pusterom fra å måtte forholde seg til komposisjonshistoriens store omfang og tyngde.
Gjennom praksis, teori og filosofi ønsker jeg å utforske mulighetene og utfordringene ved å arbeide med tverrsanselig komposisjon. Her finner jeg støtte i Gernot Böhmes tanker om å utvikle en «ny estetikk», samtidig som jeg har latt meg inspirere av Hans-Georg Gadamers beskrivelse av «spillet» mellom verket, utøverne og publikum. I tillegg til at Maurice Merleau- Pontys tanker om fenomenologi og den sanselige opplevelsen har hatt stor direkte innflytelse på min egen praksis. 

## Interventional Causal Discovery on Lithium-ion Batteries
Historikk-ID: 420
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Christoffer Alvestad Slettebø

Metadata: {"source": "NVA", "id": "01a221f5cecd-49d69c63-9c28-4017-9cad-37f4ff9b0b60", "url": "https://api.nva.unit.no/publication/01a221f5cecd-49d69c63-9c28-4017-9cad-37f4ff9b0b60", "publication_date": {"month": "06", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-11-28T11:41:27.117387574Z", "modified": "2026-11-28T11:41:44.252968658Z", "authors": ["Christoffer Alvestad Slettebø"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Informatics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Lithium-ion batteries are central to our world which is becoming more and more reliant on energy. These batteries are widely used for their low weight and high energy storage. Extensive work has been done on lithium-ion batteries to increase their performance, uncovering the relationships of the different variables in the batteries are therefore desirable. A lot of research has been done on uncovering the dynamics in the batteries, but the research is mainly in the standard statistical approaches. We therefore take lithium-ion batteries into the field of causality, and use causal discovery to try to recover the underlying dynamics.

Causal discovery in machine learning uses causal discovery methods to try to uncover the underlying structure, which can be represented as a directed acyclic graph. The edges between the nodes represents causal relations, which tells us what variable causes which. Typically causal discovery uses observational data to uncover these underlying structures, but models built on observational data are limited by the results, this is due to observational data being data without external manipulation of the system like batteries. We therefore use interventional data and causal discovery methods that are built to exploit this data. Interventional data means data including external manipulation of variables. Interventional data allows methods to find differences in how the data was generated under external manipulation.

We use a dataset from experiments conducted on 39 different cells and 54 different module-level experiments on these cells, comparing the results on both cell level and module level. This is done by conducting experiments with observational assumption, then moving into interventional assumption. We provide the inferred graphs and compare against domain knowledge. Methods robustness are tested in form of frequency matrices over bootstrapping and seeds.

Considering the complex dynamics of batteries we aim to provide insight to the use of causal discovery in batteries with the use of interventional data. Our results show that interventional methods recover more consistent structures for both cell and module level, even though the system is complex and difficult for the methods to recover. 

## Konsolidering i tenkende klasserom: En typologi for helklasseavslutninger. En kvalitativ videoobservasjonsstudie av helklasseavslutningene i tenkende klasserom på videregående skole
Historikk-ID: 448
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Aleksander Jonas Viktor Selling, Mohamud Abdirizak Hersi

Metadata: {"source": "NVA", "id": "01a220f46338-a3e9bac3-affa-4c33-b6cd-f279701ce558", "url": "https://api.nva.unit.no/publication/01a220f46338-a3e9bac3-affa-4c33-b6cd-f279701ce558", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-11-28T07:00:16.823434989Z", "modified": "2026-11-28T07:00:21.071487881Z", "authors": ["Aleksander Jonas Viktor Selling", "Mohamud Abdirizak Hersi"], "institutions": [{"nb": "Institutt for lærerutdanning og skoleforskning", "en": "Department of Teacher Education and School Research"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Denne masteroppgaven undersøker hva som karakteriserer konsolideringen på slutten av matematikktimer i et tenkende klasserom. Studien retter oppmerksomheten mot avslutningssekvenser etter utforskende gruppearbeid på vertikale tavler, og undersøker hvordan lærerhandlinger og elevbidrag inngår i arbeidet med å etablere og bearbeide matematisk innhold. Problemstillingen er: Hva karakteriserer konsolideringen på slutten av matematikktimer i et tenkende klasserom? For å belyse problemstillingen, undersøkes hvilke konsolideringsstrategier lærere bruker i avslutningen av matematikktimer, og hvordan elevene bidrar i konsolideringssituasjoner.
Studien er en kvalitativ videoobservasjonsstudie og bygger på datamateriale fra forskningsprosjektet «Problemløsning og utforsking med vertikale tavler» ved Universitetet i Oslo. Materialet består av ti avslutningssekvenser fra matematikkundervisning i 1T, R1 og R2 ved én videregående skole. Analysen resulterte i 32 segmenter med en samlet varighet på om lag 92 minutter. Det analytiske rammeverket bygger på Abstraction in Context-rammeverket, særlig på de epistemiske handlingene recognizing, building-with og constructing. I tillegg analyseres lærerhandlinger som initierende og bearbeidende handlinger i konsolideringssituasjoner.
Analysen resulterte i en typologi med tre konsolideringstyper: gjenkjenningsbasert, lærerstøttet og relasjonell konsolidering. Gjenkjenningsbasert konsolidering kjennetegnes ved at elevbidragene hovedsakelig består av gjenkjenning av matematiske elementer, uten at relasjoner mellom dem etableres i elevdiskursen. Lærerstøttet konsolidering kjennetegnes ved at elevene bidrar med relevante matematiske elementer, men at de sentrale sammenhengene etableres gjennom lærerens bearbeiding. Relasjonell konsolidering kjennetegnes ved at matematiske sammenhenger etableres i elevbidragene, mens læreren tydeliggjør og stabiliserer dem i etterkant.
Lærerstøttet konsolidering dominerte materialet og forekom i 27 av 32 segmenter. Gjenkjenningsbasert konsolidering forekom i tre segmenter, mens relasjonell konsolidering forekom i to. Funnene viser at konsolideringen i materialet var lærerstyrt, men samtidig avhengig av elevbidrag. Elevene bidro ofte med relevante begreper, observasjoner og fremgangsmåter, men bidragene var i mange tilfeller additive og ufullstendige. Det matematiske sammenbindingsarbeidet ble derfor ofte utført av læreren gjennom handlinger som revoicing, eksemplifisering, fokusering, oppsummering og generalisering.
Studien viser at epistemisk nivå alene ikke skiller konsolideringstypene fra hverandre. Det avgjørende er hvilken funksjon elevbidragene får i interaksjonen, og hvor de matematiske sammenhengene etableres. Relasjonell konsolidering oppstod i segmenter der læreren etterspurte resonnement og sammenheng, og der elevbidragene var tilstrekkelig utviklet til å bære det videre matematiske arbeidet. Relasjonell konsolidering oppstod ikke isolert, men i forløp der forutgående lærerstøttede segmenter hadde etablert det matematiske grunnlaget elevdiskursen kunne bygge videre på. Studien bidrar med et begrepsapparat for å analysere konsolidering i tenkende klasserom og peker på betydningen av å rette mer oppmerksomhet mot forankringsfasen i utforskende matematikkundervisning.






## Engineering Qualification and Beam-Test Functional Validation of a Redesigned Cherenkov Detector Pressure-Retaining Body for Deployment in CERN Experimental Areas
Historikk-ID: 449
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Granly, Bjørg Margrethe , Kadi, Yacine, Romagnoli, Giulia, Hestnes, Adele

Metadata: {"source": "NVA", "id": "01a220f459dc-3410bded-78ca-4159-854a-8de2cf2fa009", "url": "https://api.nva.unit.no/publication/01a220f459dc-3410bded-78ca-4159-854a-8de2cf2fa009", "publication_date": {"month": "08", "year": "2026", "type": "PublicationDate", "day": "06"}, "created": "2026-11-28T07:00:14.428583624Z", "modified": "2026-11-28T07:00:19.048605699Z", "authors": ["Granly, Bjørg Margrethe ", "Kadi, Yacine", "Romagnoli, Giulia", "Hestnes, Adele"], "institutions": [{"nb": "Fakultet for ingeniørvitenskap", "en": "Faculty of Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Terskel-Cherenkovdetektorer (XCET-er) brukes i CERNs eksperimentområder til partikkelidentifikasjon og stråleinstrumentering. Denne masteroppgaven vurderer den tekniske kvalifikasjonsstatusen til et redesignet XCET-trykkhus som del av en integrert detektorprototype og identifiserer arbeidet som gjenstår før rutinemessig installasjon og drift.
Vurderingen omfatter regulatorisk gjennomgang, finite element-analyser på systemnivå, verifikasjon av produksjon og sammenstilling, pneumatisk trykktesting, vurdering av lekkasjetetthet, funksjonsverifikasjon, risikoanalyse og funksjonell validering gjennom stråletesting. Kvalifikasjonsgrunnlaget etableres med 
utgangspunkt i relevante CERN-krav, det europeiske trykkutstyrsdirektivet og EN 13445.
Den finite element-analysen identifiserer det beregnede globale spennings- og deformasjonsmønsteret ved driftstrykket på 15 bar(g) og dokumenterer den strukturelle screeningen som ble utført før kontrollert testing. Den sammenstilte prototypen gjennomførte deretter den pneumatiske trykktesten ved 23 bar(g) uten rapportert synlig permanent deformasjon, strukturell skade eller unormal oppførsel. Verifikasjonen av produksjon og sammenstilling bekrefter at prototypen ble inspisert, korrigert ved behov, sammenstilt og integrert med den eksisterende XCET-infrastrukturen.
Lokale inspeksjoner påviste ingen detekterbar utvendig lekkasje, mens den dokumenterte trykkholdingen og de operative sikkerhetstiltakene støttet en sikker gjennomføring av den kontrollerte, én uke lange stråletestkampanjen. Kvantitativ dokumentasjon av samsvar med det spesifiserte maksimale gassgjennomstrømningskravet på 0.034 mbar L/s er fortsatt nødvendig før rutinemessig installasjon og drift.
Under stråletestingen produserte prototypen det forventede trykkavhengige elektriske signalet fra fotomultiplikatorrøret (PMT). Under tilsvarende testkonfigurasjoner ble responsnivået og den trykkavhengige trenden vurdert som tilstrekkelige sammenlignet med den etablerte referansedetektoren XCET040 av den ansvarlige fysikeren.
Det samlede dokumentasjonsgrunnlaget støtter klassifiseringen av den redesignede detektoren som en kvalifisert prototype for den gjennomførte kontrollerte trykk- og stråletestkampanjen. Kvalifikasjon for rutinemessig installasjon og drift gjenstår inntil den resterende strukturelle verifikasjonen, den kvantitative lekkasjetestingen, dokumentasjonen, samsvarsvurderingen og de formelle godkjenningsaktivitetene er fullført.


## Forebygging av spiseforstyrrelser
Forsknings- og erfaringsbasert utvikling av en workshop for lærere
Historikk-ID: 5375
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Andreassen, Øyvind Soltun, Haugseth, Jan Frode, Melbo, Viktoria Haga

Metadata: {"source": "NVA", "id": "01a230676247-facc7d20-4d95-4d11-8c8f-a5965853a4c7", "url": "https://api.nva.unit.no/publication/01a230676247-facc7d20-4d95-4d11-8c8f-a5965853a4c7", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-01T07:00:11.463105448Z", "modified": "2026-12-01T07:00:14.992924724Z", "authors": ["Andreassen, Øyvind Soltun", "Haugseth, Jan Frode", "Melbo, Viktoria Haga"], "institutions": [{"nb": "Fakultet for samfunns- og utdanningsvitenskap", "en": "Faculty of Social and Educational Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Denne masteroppgaven undersøker hvordan spiseforstyrrelser kan forebygges i videregående 
skole, og utvikler en workshop som skal styrke læreres kompetanse i møte med sårbare 
elever. Arbeidet bygger på ulike kunnskapsformer, og kombinerer forskningsteori og 
erfaringsbasert kunnskap om anoreksi. Kunnskapsgrunnlaget viser at kroppsmisnøye, 
vektstigma og sosiale medier utgjør sentrale risikofaktorer for ungdom med genetisk sårbarhet 
for spiseforstyrrelser. Oppgaven identifiserer undervisningspraksiser som kan være utløsende, 
særlig kaloritelling, utregning av kroppsmasseindeks og moraliserende språk om bra og 
dårlig mat. Det presenteres helsefremmende alternativer basert på oppbygging av kroppsbilde 
gjennom lærernes holdninger og språkbruk, mediekritikk, og kritisk blikk på vektstigma og 
slankekulturen. Resultatet er en workshop som gir lærere økt kunnskapsgrunnlag, konkrete 
strategier, og undervisningsopplegg utviklet med inspirasjon fra det evidensbaserte 
programmet Confident Body, Confident Child og den norske adapsjonen Trygg i kroppen. 
Oppgaven konkluderer med at lærere, gjennom økt kunnskap og bevissthet om utvikling og 
forekomst av spiseforstyrrelser, kan være viktige aktører i forebyggingen av spiseforstyrrelser 
i skolen. 

## Temperature Limits to Sea Urchin Overgrazing in the Arctic (Masters Thesis)
Historikk-ID: 5383
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Victoria Westmark Sønnichsen, Karen Filbee-Dexter,  Per Juel Hansen

Metadata: {"source": "NVA", "id": "01a23063934d-3fc72796-d59d-4688-9a67-0d181cb3e3ea", "url": "https://api.nva.unit.no/publication/01a23063934d-3fc72796-d59d-4688-9a67-0d181cb3e3ea", "publication_date": {"year": "2025", "type": "PublicationDate"}, "created": "2026-12-01T06:56:01.869610776Z", "modified": "2026-12-01T07:04:26.874245703Z", "authors": ["Victoria Westmark Sønnichsen", "Karen Filbee-Dexter", " Per Juel Hansen"], "institutions": [{"nb": "Bunnsamfunn", "en": "Benthic communities"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

The rapid warming of the Arctic is predicted to drive large transformations of marine ecosys
tems such as kelp forests in the Arctic region. Sea urchin barrens as alternative stable states of 
kelp forests are documented widely in subarctic and temperate regions, however, not in the 
high Arctic region, where environmental factors such as low temperature might be limiting 
destructive grazing behaviours. Previous studies have investigated the effect of temperature 
on grazing rates and activity levels of the green sea urchin, Strongylocentrotus droe
bachiensis, parameters relevant to overgrazing, but have failed to include what happens at 
near-zero temperatures, which occur in high Arctic regions. This thesis investigated, through 
laboratory experiments conducted in Tromsø in March and August 2025, the role of tempera
ture across two seasons in regulating S. droebachiensis grazing rates on sugar kelp, Saccha
rina latissima, and activity levels in the middle to low end of the species’ thermal tolerance. 
The thesis demonstrated that grazing rates followed a non-linear relationship with tempera
ture, and at near-zero temperatures grazing was only marginally present if at all. Similarly, 
sea urchin activity declined at lower temperatures. These findings highlight how warming of 
the Arctic region may lead to increases in sea urchin activity levels and grazing rates, thereby 
potentially making Arctic kelp forest more susceptible to overgrazing

## "Kan vi gjøre dette igjen?"
En studie av fjerdeklassingers motivasjon for skriving
Historikk-ID: 14
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Bente Rigmor Walgermo, Silje Kristoffersen, Trine- Merete Thorkildsen

Metadata: {"source": "NVA", "id": "01990454ee22-9151dc0e-817a-488d-afc0-ebebc111745d", "url": "https://api.nva.unit.no/publication/01990454ee22-9151dc0e-817a-488d-afc0-ebebc111745d", "publication_date": {"month": "06", "year": "2022", "type": "PublicationDate", "day": "03"}, "created": "2025-09-01T08:11:38.914529905Z", "modified": "2026-11-30T11:52:50.193447427Z", "authors": ["Bente Rigmor Walgermo", "Silje Kristoffersen", "Trine- Merete Thorkildsen"], "institutions": [{"nb": "Nasjonalt senter for leseopplæring og leseforsking", "en": "National Centre for Reading Education and Research"}, {"nb": "Nasjonalt senter for leseopplæring og leseforsking", "en": "National Centre for Reading Education and Research"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "modified_since"}
Metadata: {"source": "NVA", "id": "01a22c4ce077-7aa1d4b2-021e-4290-9d62-800730d8382a", "url": "https://api.nva.unit.no/publication/01a22c4ce077-7aa1d4b2-021e-4290-9d62-800730d8382a", "publication_date": {"month": "06", "year": "2022", "type": "PublicationDate", "day": "03"}, "created": "2026-11-30T11:52:45.431636478Z", "modified": "2026-11-30T11:52:48.507381403Z", "authors": ["Bente Rigmor Walgermo", "Silje Kristoffersen", "Trine-Merete Thorkildsen"], "institutions": [{"nb": "Nasjonalt senter for leseopplæring og leseforsking", "en": "National Centre for Reading Education and Research"}, {"nb": "Nasjonalt senter for leseopplæring og leseforsking", "en": "National Centre for Reading Education and Research"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Formålet med masteroppgaven vår har vært å undersøke og prøve ut et forskningsbasert undervisningsopplegg for kreativ skriving hvor vi analyserte hvordan dette undervisningsopplegget hadde innvirkning på elevenes interesse og mestringstro for skriving. Vi søkte svar på problemstillingen: Har et undervisningsopplegg i kreativ skriving innvirkning på fjerdeklassingers interesse og mestringstro for skriving?

Kvantitativ metode lå til grunn for denne studien. For å samle inn data om elevenes interesse og mestringstro for skriving ble det utført en spørreundersøkelse før og etter undervisningsopplegget. 103 elever på 4. trinn gjennomførte spørreundersøkelsen. 

Studiens resultater tok utgangspunkt i effektstørrelser hvor Cohens d er tatt i bruk. Funnene viste at elevene er middels interessert i skriving før undervisningsopplegget og ved andre måletidspunkt, etter gjennomført undervisningsopplegg, ble det funnet signifikant økning i både elevenes mestringstro og interesse for skriving. Funnene viste at elevene har hatt moderat effekt knyttet til interesse og mestringstro for skriving etter at de deltok i undervisningsopplegget. 

Med bakgrunn i at forskning hevder at motivasjonen for skriving synker oppover i trinnene og at mange skriveoppgaver i skolen ikke nødvendigvis er motiverende, var våre resultat positive, og viste at med gode undervisningsopplegg kan elevenes motivasjon for skriving styrkes på relativt kort tid. 


## Postoperativ oppfølging av epidural smertelindring: et kvalitetsforbedringsprosjekt ved gastrokirurgisk sengepost og anestesiavdeling ved Akershus universitetssykehus
Historikk-ID: 140
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Synne Reinertsen, Sarah Sandnes, Charlotte Oliva Arild Solstad, Haziq Saif Ahmed, Jo Nagelhus, Tarunika Jothiswaran, Dima Fayad, Shahana Balakumaran, Mette Kalager

Metadata: {"source": "NVA", "id": "01a22bdc7032-9f2576c1-d1dc-4fa8-9612-001ab98bc6f0", "url": "https://api.nva.unit.no/publication/01a22bdc7032-9f2576c1-d1dc-4fa8-9612-001ab98bc6f0", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "30"}, "created": "2026-11-30T09:49:56.658871685Z", "modified": "2026-11-30T09:53:14.132567654Z", "authors": ["Synne Reinertsen", "Sarah Sandnes", "Charlotte Oliva Arild Solstad", "Haziq Saif Ahmed", "Jo Nagelhus", "Tarunika Jothiswaran", "Dima Fayad", "Shahana Balakumaran", "Mette Kalager"], "institutions": [{"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Avdeling for helseledelse og helseøkonomi", "en": "Department of Health Management and Health Economics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Tema/problemstilling
Torakal epiduralanalgesi er en effektiv smertelindringsmetode etter abdominalkirurgi. Likevel er det mange pasienter som får epiduralsvikt. I dag er det begrenset systematisk oppfølgning fra anestesi av pasienter som har fått epidural på sengepostene på Akershus universitetssykehus (Ahus). I dette kvalitetsforbedringsprosjektet kartlegges det om systematisk oppfølging av gastrokirurgiske pasienter med postoperativ epidural smertelindring, kan forbedre oppfølgingen fra anestesi. 

Kunnskapsgrunnlaget
Kunnskapsgrunnlaget bygger på søk i Pyramidesøket og gjennomgang av nasjonale prosedyrer og internasjonale anbefalinger for monitorering av epiduralanalgesi. Retningslinjene fremhever betydningen av systematisk monitorering av pasientens vitale tegn, smertelindring og funksjonsnivå, sensorisk og motorisk blokade, bivirkninger samt kontroll av epiduralpumpe og innstikksted. Litteraturen påpeker at bruk av Numeric Rating Scale (NRS) er en god smertemonitoreringsverktøy, Bromage-skala til vurdering av motorisk funksjon og at behov for økende systemiske opioider kan være en indikator på utilstrekkelig epiduralanalgesi.

Tiltak og kvalitetsindikator
Prosjektet vårt har som hensikt å systematisere oppfølgingen av gastrokirurgiske pasienter med epiduralanalgesi. Tiltaket vårt er å lage en rutine for hvor sykepleier hver vakt vurderer smerte, motorisk funksjon og behov for systemiske opioider. Ved oppfylte kriterier kontaktes anestesi. 

Ledelse og organisering
Prosjektet foreslås gjennomført ved gastrokirurgisk sengepost ved Ahus med en tidsramme på seks måneder. Prosjektet bør vurderes også for andre sengeposter som har pasienter med epiduralanalgesi.

Konklusjon
Prosjektet er gjennomførbart, klinisk relevant og kan bidra til et bedre helhetlig pasientforløp på tvers av fagområder. Den potensielle gevinsten i form av bedre pasientbehandling og økt pasientsikkerhet veier sannsynlig opp for økt ressursbruk. 

## Behandling av akutte etseskader på Oslo skadelegevakt
Historikk-ID: 144
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Ilanko Pirabahar, Anna Holmedahl, Anine Svae Karlsen, Abisha Serina Ravindranath, Sandra Vestly Sirevåg, Heirmon Sebathu Tesfamichael, Max Vassgård, Kawtar Oulkadi, Henriette C. Jodal

Metadata: {"source": "NVA", "id": "01a22bd4db88-210a244a-d069-47f5-ba3e-c4cb9224148e", "url": "https://api.nva.unit.no/publication/01a22bd4db88-210a244a-d069-47f5-ba3e-c4cb9224148e", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "30"}, "created": "2026-11-30T09:41:39.848802638Z", "modified": "2026-11-30T09:45:31.464570079Z", "authors": ["Ilanko Pirabahar", "Anna Holmedahl", "Anine Svae Karlsen", "Abisha Serina Ravindranath", "Sandra Vestly Sirevåg", "Heirmon Sebathu Tesfamichael", "Max Vassgård", "Kawtar Oulkadi", "Henriette C. Jodal"], "institutions": [{"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Avdeling for helseledelse og helseøkonomi", "en": "Department of Health Management and Health Economics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Assessment of Extreme Mooring Loads in a Tension Leg Platform Floating Offshore Wind Turbine under Focused Wave Conditions
Historikk-ID: 273
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Lubbad, Raed, Muskulus, Michael, Streicher, Maximilian, Rivera, Álvaro Gallardo, Ruyssinck, Marie-Alexis

Metadata: {"source": "NVA", "id": "01a22b4101b9-1da442f8-681f-4112-b6f6-35fe826e4c10", "url": "https://api.nva.unit.no/publication/01a22b4101b9-1da442f8-681f-4112-b6f6-35fe826e4c10", "publication_date": {"month": "07", "year": "2026", "type": "PublicationDate", "day": "31"}, "created": "2026-11-30T07:00:10.297787957Z", "modified": "2026-12-01T07:00:10.497116410Z", "authors": ["Lubbad, Raed", "Muskulus, Michael", "Streicher, Maximilian", "Rivera, Álvaro Gallardo", "Ruyssinck, Marie-Alexis"], "institutions": [{"nb": "Fakultet for ingeniørvitenskap", "en": "Faculty of Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

--- Abstract and files will be published: 2028-08-01

## Differentially-Private Decentralized Online Personalized Learning
Historikk-ID: 418
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Safiya Adan Mahamood

Metadata: {"source": "NVA", "id": "01a221f65ab8-08812661-4fdb-4544-9aa6-626b26c05294", "url": "https://api.nva.unit.no/publication/01a221f65ab8-08812661-4fdb-4544-9aa6-626b26c05294", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-11-28T11:42:02.936314144Z", "modified": "2026-11-28T11:42:10.670849692Z", "authors": ["Safiya Adan Mahamood"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Informatics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Piecewise-stationary Causal Bandits
Historikk-ID: 419
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Aurora Eriksen Ingebrigtsen

Metadata: {"source": "NVA", "id": "01a221f6271c-b0c8b8b5-23f0-43e1-b7af-f9459d2d5b48", "url": "https://api.nva.unit.no/publication/01a221f6271c-b0c8b8b5-23f0-43e1-b7af-f9459d2d5b48", "publication_date": {"month": "06", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-11-28T11:41:49.724929262Z", "modified": "2026-11-28T11:41:57.629602445Z", "authors": ["Aurora Eriksen Ingebrigtsen"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Informatics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Et psykologisk perspektiv på sammenhenger mellom skjermtid og hagearbeid – en scoping review
Historikk-ID: 451
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Pisoni, Siri Helene

Metadata: {"source": "NVA", "id": "01a220f4598a-cf2d7f3f-004d-4766-b537-3f51d57e9044", "url": "https://api.nva.unit.no/publication/01a220f4598a-cf2d7f3f-004d-4766-b537-3f51d57e9044", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-11-28T07:00:14.346359697Z", "modified": "2026-11-28T07:00:19.915989451Z", "authors": ["Pisoni, Siri Helene"], "institutions": [{"nb": "Institutt for psykologi", "en": "Department of Psychology"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}


Bakgrunn: De siste årene har det vært økt fokus på skjermtid og hvordan det kan være forbundet med uheldige påvirkninger. Aktivitet i naturen derimot blir ofte trukket frem som en aktivitet som henger sammen med en rekke positive helsegevinster.

Formål: Denne kunnskapsoppsummeringen søker å kartlegge hva som eksisterer av forskning på hagearbeid i relasjon til skjermtid, mulige sammenhenger og psykologiske mekanismer mellom de to.

Metode: For å belyse landskapet ble det valgt å gjennomføre en scoping review. Det ble søkt på artikler i Web of Science, PsychInfo og Scopus, på alle språk og med en avgrensning fra år 2000 – 2026. Zotero ble brukt til å importere og organisere samlingen og Excel til dataekstraksjon og utforming av tabeller og figurer.

Resultater: Det ble identifisert totalt 196 dokumenter fra søket etter fjerning av duplikater. Én ble identifisert via andre metoder. 24 studier ble vurder i fulltekst og 9 artikler ble inkludert i den endelige oversikten. Tabeller og figurer beskriver artiklene deskriptivt, mens andre sentrale trekk blir oppsummert tematisk. Undersøkelser på hagearbeid og skjermtid er preget av tverrsnittstudier på godt voksne.

Konklusjon: Studien avdekket kunnskapshull og et fragmentert landskap. Det er behov for eksperimentelle studier for å kunne si noe mer om sammenhengen.

Formål: Denne kunnskapsoppsummeringen søker å kartlegge hva som eksisterer av forskning på hagearbeid i relasjon til skjermtid, mulige sammenhenger og psykologiske mekanismer mellom de to.

Metode: For å belyse landskapet ble det valgt å gjennomføre en scoping review. Det ble søkt på artikler i Web of Science, PsychInfo og Scopus, på alle språk og med en avgrensning fra år 2000 – 2026. Zotero ble brukt til å importere og organisere samlingen og Excel til dataekstraksjon og utforming av tabeller og figurer.

Resultater: Det ble identifisert totalt 197 dokumenter etter fjerning av duplikater. Én av disse ble identifisert via andre metoder. 24 studier ble vurder i fulltekst og 9 artikler ble inkludert i den endelige oversikten. Tabeller og figurer beskriver artiklene deskriptivt, mens andre sentrale trekk blir oppsummert tematisk. Undersøkelser på hagearbeid og skjermtid er preget av tverrsnittstudier på godt voksne.

Konklusjon: Studien avdekket kunnskapshull og et fragmentert landskap. Det er behov for eksperimentellestudier for å kunne si noe mer om sammenhengen.


## Neither Spanish nor Chinese? Ethnic Identity, Ethnic Marginality, and Self-Esteem among Chinese adoptees in Spain
Historikk-ID: 454
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Jo Fosby Jaavall, Sara Danyao Segura Escribano

Metadata: {"source": "NVA", "id": "01a220f442db-284aa79c-63cb-4331-9f15-1b08a770367d", "url": "https://api.nva.unit.no/publication/01a220f442db-284aa79c-63cb-4331-9f15-1b08a770367d", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-11-28T07:00:08.539504018Z", "modified": "2026-11-30T07:00:12.724984553Z", "authors": ["Jo Fosby Jaavall", "Sara Danyao Segura Escribano"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

--- Abstract and files will be published: 2028-10-01

## 'Conveying authenticity'. A case study on the performance of Luciano Berio's Folk Songs
Historikk-ID: 5321
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Irina Anatoli Ødegaard Korchuganova

Metadata: {"source": "NVA", "id": "01a22c109251-985477fe-7406-452f-a9fc-55105f006059", "url": "https://api.nva.unit.no/publication/01a22c109251-985477fe-7406-452f-a9fc-55105f006059", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-30T10:46:53.265439399Z", "modified": "2026-11-30T12:27:29.350658086Z", "authors": ["Irina Anatoli Ødegaard Korchuganova"], "institutions": [{"nb": "Norges musikkhøgskole", "en": "Norwegian Academy of Music"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract - 
This project examines how singers within the classical music tradition can engage with folkbased repertoire in ways that address questions of authenticity. Using Luciano Berio’s Folk Songs (1964) as a case study, it asks: How can I, as a singer–researcher, develop and use working methods for performing music that is betwixt and between folk music and art music and still try to convey authenticity? Focusing on two songs from the cycle, the study combines philological and musical analysis with comparative listening to recordings, investigating how performers handle style, timbre, tempo and freedom. Semi‑structured interviews with singers who have performed Folk Songs provide further insight into their choices and ideas about authenticity, which are then reflected upon in relation to my own practice. The theoretical framework draws on Victor Turner’s concept of ritual and Dwight Conquergood’s view of performance as embodied, dialogic engagement with culture. The project suggests that a sense of authenticity on stage can emerge when performers develop informed working frameworks – grounded in sustained research into language, sources and performance practice – and let these guide their interpretative decisions.


## Designing for Social Interaction Across Locations: Further Development of Roamio
Historikk-ID: 5369
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeBachelor
Forfattere: Koray Canlar, Nils Seiersten, Ljunggren, Hans Emil Lincoln

Metadata: {"source": "NVA", "id": "01a2306815aa-d12c01f3-d395-4764-8b50-de13827862cf", "url": "https://api.nva.unit.no/publication/01a2306815aa-d12c01f3-d395-4764-8b50-de13827862cf", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "27"}, "created": "2026-12-01T07:00:57.386307560Z", "modified": "2026-12-01T07:00:58.872372724Z", "authors": ["Koray Canlar", "Nils Seiersten", "Ljunggren, Hans Emil Lincoln"], "institutions": [{"nb": "Institutt for produktdesign", "en": "Department of Product Design"}], "type": "DegreeBachelor", "status": "PUBLISHED", "retrieved_via": "published_since"}


This bachelor project examines how Roamio's existing social features could be designed to support interaction between digital nomads across different locations. Building on earlier user research and the existing design concept, the project analyses Events, Community and Contacts and explores how they could form a more coherent social experience.

The design process involved reviewing relevant research and existing platforms, developing wireframes and interaction flows, and conducting an informal walkthrough with a fellow student. The project resulted in refined interface proposals and an interactive mobile prototype developed using Superapp.dev. The current implementation includes event browsing and selected event-related interactions, using local sample data rather than a live backend. Community, Contacts and full messaging remain areas for further development.

The evaluation was limited to one informal session and did not involve participants recruited specifically as digital nomads. The project therefore does not establish whether Roamio improves social connection or reduces loneliness. Its main contribution is a more developed design proposal showing how the platform's existing features could work together. Further evaluation with digital nomads is needed to determine whether the proposed interactions meet their needs.


## Sakana Jakken
Historikk-ID: 5370
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeBachelor
Forfattere: Kristin Støren Wigum, Hoogstad, David Adrian Silvergieter

Metadata: {"source": "NVA", "id": "01a230681596-29689a44-9e8c-44df-8ad5-57cb58455831", "url": "https://api.nva.unit.no/publication/01a230681596-29689a44-9e8c-44df-8ad5-57cb58455831", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "28"}, "created": "2026-12-01T07:00:57.366068683Z", "modified": "2026-12-01T07:00:58.382188515Z", "authors": ["Kristin Støren Wigum", "Hoogstad, David Adrian Silvergieter"], "institutions": [{"nb": "Institutt for produktdesign", "en": "Department of Product Design"}], "type": "DegreeBachelor", "status": "PUBLISHED", "retrieved_via": "published_since"}


Sakana jakken er spesiell, men ikke på grunn av dens passform, lukkemekanisme eller kontrast knappene av metall. Det som gjør jaken spesiell er stoffet. Dette stoffets fiber er ulovlig å høste i Norge. Dette fibret er Hamp. 

Etter en lang undersøkelse om klesfibre og den livssyklus, kom jeg fram til at Hamp er det mest miljøvennlige. Denne jakken er skapt for å sette lys på fibretes styrker og dens skjønnhet, noe som har blitt satt i skyggen av dens misforstående historikk.


## Kunnskap i Danmark, Sverige og England - 1970-2030. En Diskursanalyse
Historikk-ID: 5374
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Turid Løyte Harboe., Jan Christian Lian.

Metadata: {"source": "NVA", "id": "01a230676ee3-28cd6592-59bf-4905-a292-e8a7810eba00", "url": "https://api.nva.unit.no/publication/01a230676ee3-28cd6592-59bf-4905-a292-e8a7810eba00", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-12-01T07:00:14.691333358Z", "modified": "2026-12-01T07:00:15.464896647Z", "authors": ["Turid Løyte Harboe.", "Jan Christian Lian."], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Denne oppgavens formål er å undersøke kunnskapsdiskursen og hvordan den fremkommer i prosessdokumenter knyttet til læreplaner i Sverige, Danmark og England i tidsperioden 1970-2030. Dette gjøres ved å undersøke uttalelser som omtaler kunnskap og læring knyttet til grunnskolenivå. Tolkningene av uttalelsene vil sees i lys av de ideologiske tradisjonene kommunitarisme og neoliberalisme, med et fokus på å trekke frem momenter som ansees å ha en tilknytning til disse tradisjonene.
Teorien for oppgaven omhandler plassen kommunitarisme og neoliberalisme har i oppgaven og undersøkelsesfeltet. Det blir også løftet frem teorier og tanker knyttet til ideologi, kunnskap og diskurs og hvordan disse blir forstått og brukt i oppgaven. Det tas bruk av en diskursanalytisk tilnærming i oppgaven, basert på en foucaultiansk tradisjon. Tilnærmingen tar bruk av utvalgte, etablerte begreper fra diskursfeltet. Analysen er delt i tre hoveddeler knyttet til tidsperiodene dokumentene tilhører, og blir behandlet kronologisk. Gjennom drøftingen er fokuset på de diskursive momentene som tolkes å fremtre i uttalelsene fra analysen. Tolkningene drøftes i lys av teori om prosessdokumentene, landområdene og noen fremtredende begreper. Gjennomgangen i drøftingen gjøres delvis kronologisk, for å utdype omkring den røde tråden som går gjennom oppgaven, men noen sammenligninger og sammenhenger mellom uttalelser og forhold knyttet til prosessdokumentene fremtrer. Formålet med oppgaven er ikke å beskrive hendelsesforløpet, men å skape et klarere, helhetlig bilde av kunnskapsdiskursen.
Avslutningen tar for seg de diskursive momentene som fremtrer i analysen og tolkningen, og forsøker å gi et oppsummerende bilde på deres posisjon og betydning. I denne oppgaven sees individualisme og «fellesskap» som diskursive momenter, og dette blir sett i sammenheng med ideen om «eleven», som en konkret person og som en postulert del av fellesskapet.

## Bruk av fedmemedikamenter blant pasienter operert med Roux-en-Y gastrisk bypass eller sleeve gastrektomi i Helse Midt-Norge i perioden 2010–2015
Historikk-ID: 5379
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Sandvik, Jorunn, Svennevik, Sara

Metadata: {"source": "NVA", "id": "01a23067596f-84a3c828-cedd-4419-81c8-d7a84aa05cf3", "url": "https://api.nva.unit.no/publication/01a23067596f-84a3c828-cedd-4419-81c8-d7a84aa05cf3", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-01T07:00:09.198624964Z", "modified": "2026-12-01T07:00:13.363658229Z", "authors": ["Sandvik, Jorunn", "Svennevik, Sara"], "institutions": [{"nn": "Noregs teknisk-naturvitskaplege universitet", "nb": "Norges teknisk-naturvitenskapelige universitet", "en": "Norwegian University of Science and Technology"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Bakgrunn
Fedme er en kronisk, residiverende og multifaktoriell sykdom forbundet med betydelig sykdomsbyrde, redusert livskvalitet og økt mortalitet. Ved alvorlig fedme er Roux-en-Y gastrisk bypass (RYGB) og sleeve gastrektomi (SG) veletablerte og effektive behandlingsmetoder. Selv om fedmekirurgi gir betydelig vektreduksjon hos mange pasienter, vil enkelte oppleve utilstrekkelig vekttap eller sekundær vektoppgang og ha behov for ytterligere behandling. Til tross for økende bruk av farmakologisk fedmebehandling er kunnskapsgrunnlaget om bruk av slike legemidler etter RYGB og SG begrenset. 

Formålet med denne studien er å undersøke og sammenligne bruk av fedmemedikamenter 
10–15 år etter RYGB og SG, samt å undersøke faktorer assosiert med slik legemiddelbruk.

Metode
I denne studien ble data fra 685 pasienter som deltok i tverrsnittsstudien Bariatric Surgery Observation Study Part 2 (BAROBS2), analysert. Studiepopulasjonen bestod av pasienter som hadde gjennomgått RYGB eller SG i perioden 2010–2015 ved St. Olavs hospital, Namsos sykehus og Ålesund sjukehus. Data ble innhentet gjennom spørreskjema, blodprøver og kliniske undersøkelser i perioden 2023–2025.

Resultater
I løpet av de 10–15 årene etter fedmekirurgi hadde om lag to av fem pasienter brukt minst ett fedmemedikament. Bruken var høyere blant pasienter som hadde gjennomgått SG enn blant pasienter som hadde gjennomgått RYGB og høyere blant kvinner enn menn. 

Konklusjon
En betydelig andel av pasientene som hadde gjennomgått RYGB eller SG, hadde brukt eller brukte fedmemedikamenter i løpet av de 10–15 årene etter operasjon. Funnene understreker betydningen av langsiktig og individuelt tilpasset oppfølging etter fedmekirurgi. 

## A Space Journey
Historikk-ID: 5576
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Ingvild Isaksen 

Metadata: {"source": "NVA", "id": "01a22cf641d5-d4f4dfc8-1925-4c8a-ab78-a79d161acbc1", "doi": "https://arkivet.space/about-the-work", "url": "https://api.nva.unit.no/publication/01a22cf641d5-d4f4dfc8-1925-4c8a-ab78-a79d161acbc1", "publication_date": {"year": "2020", "type": "PublicationDate"}, "created": "2026-11-30T14:57:45.941183917Z", "modified": "2026-11-30T15:10:08.045803127Z", "authors": ["Ingvild Isaksen "], "institutions": [{"nb": "Høgskolen i Østfold", "en": "Østfold University of Applied Sciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

A Space Journey is an intimate experience between you and the space you choose to go on the journey with, and for a brief moment to the world outside you both. However it is also a story of how places affect us, the process of letting go of a place dear to us and how these places can live on with us if we invite them to. 

This performance is a physical and imaginary experience shifting between being a story, a workshop and a reflection of the space you find yourself in. You are led through your own room via a written guide,  following steps with various sensing exercises inviting you to touch, translate, move, and be moved by your surroundings. Gradually a meeting point of several spaces around and within you emerge. 

Be ready for a surprise! 

Journeys are not available at the moment, but you can try the test-run.
