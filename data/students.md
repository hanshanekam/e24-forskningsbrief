# E24 – studentarbeider

Innhentet: 2026-11-30T12:46:36.138132+00:00

```json
{
  "collected_at": "2026-11-30T12:46:36.138132+00:00",
  "period_start": "2026-11-27",
  "period_end": "2026-11-30",
  "complete_collection": false,
  "checkpoint_advanced": true,
  "sources": {
    "created_since": {
      "reported": 880,
      "unique_downloaded": 880,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "modified_since": {
      "reported": 1613,
      "unique_downloaded": 1612,
      "missing_vs_reported": 1,
      "complete": false,
      "failed_ranges": []
    },
    "published_since": {
      "reported": 938,
      "unique_downloaded": 938,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "OpenAlex": {
      "reported": 163,
      "unique_downloaded": 163,
      "missing_vs_reported": 0,
      "complete": true,
      "error": null
    }
  },
  "source_records": 3593,
  "matched_existing_or_duplicate": 3586,
  "history_duplicates_merged": 0,
  "unique_in_batch": 1737,
  "new_history_ids": 7,
  "categories": {
    "A_new_research": 175,
    "B_newly_registered": 363,
    "C_student_works": 32,
    "D_archive": 1167
  },
  "archive_reasons": {
    "Eldre arbeid eller metadataoppdatering": 498,
    "Eldre studentarbeid": 119,
    "Ikke prioritert publikasjonstype": 550
  },
  "publication_types": {
    "dissertation": 2,
    "preprint": 6,
    "ReportResearch": 55,
    "article": 91,
    "AcademicArticle": 502,
    "dataset": 16,
    "other": 9,
    "report": 2,
    "DegreePhd": 106,
    "ProfessionalArticle": 42,
    "book-chapter": 7,
    "review": 2,
    "conference-paper": 7,
    "software": 9,
    "NonFictionChapter": 3,
    "BookAnthology": 32,
    "ReportPolicy": 6,
    "AcademicChapter": 98,
    "ReportBasic": 11,
    "AcademicMonograph": 9,
    "ConferenceLecture": 185,
    "AcademicLiteratureReview": 12,
    "DataSet": 1,
    "CaseReport": 1,
    "NonFictionMonograph": 4,
    "ReportWorkingPaper": 1,
    "DegreeMaster": 150,
    "Lecture": 70,
    "MediaPodcast": 35,
    "Textbook": 1,
    "StudyProtocol": 3,
    "MediaInterview": 45,
    "MediaFeatureArticle": 20,
    "OtherPresentation": 61,
    "ConferencePoster": 17,
    "JournalLetter": 4,
    "MediaParticipationInRadioOrTv": 15,
    "PopularScienceArticle": 22,
    "ConferenceAbstract": 2,
    "ExhibitionProduction": 11,
    "ConferenceReport": 1,
    "MediaReaderOpinion": 7,
    "TextbookChapter": 2,
    "Encyclopedia": 2,
    "MusicPerformance": 20,
    "VisualArts": 2,
    "editorial": 3,
    "Introduction": 1,
    "PopularScienceChapter": 3,
    "PopularScienceMonograph": 3,
    "MediaBlogPost": 4,
    "MovingPicture": 1,
    "JournalIssue": 1,
    "Map": 1,
    "JournalLeader": 2,
    "OtherStudentWork": 1,
    "PerformingArts": 1,
    "book-review": 1,
    "peer-review": 4,
    "ExhibitionCatalogChapter": 2
  },
  "research_candidates": 538,
  "student_candidates": 32,
  "research_candidates_without_abstract": 195,
  "rejected_by_keyword_filter": 0,
  "journalistically_reviewed_by_script": 0
}
```

ADVARSEL: Innhentingen er ikke bekreftet komplett.

Nøkkelordscore er ikke en journalistisk vurdering.
Ingen kandidater er fjernet på grunn av lav score.
Tidligere innhentet betyr ikke journalistisk vurdert.

# Kategori C

## Energy-Optimal Mission Planning with Feasibility-Aware Kinematic Path Refinement in Maritime Navigation
Historikk-ID: 830
Kategori: C – Studentarbeid
Nøkkelordscore: 17
Type: DegreeMaster
Forfattere: Fossen, Thor Inge, Bernhardsen, Stian

Metadata: {"source": "NVA", "id": "01a21bcded3d-8303fac4-7a02-4dd5-bfe8-fa7845bd9dbf", "url": "https://api.nva.unit.no/publication/01a21bcded3d-8303fac4-7a02-4dd5-bfe8-fa7845bd9dbf", "publication_date": {"month": "06", "year": "2026", "type": "PublicationDate", "day": "03"}, "created": "2026-11-27T07:00:10.173013201Z", "modified": "2026-11-27T07:00:13.460057612Z", "authors": ["Fossen, Thor Inge", "Bernhardsen, Stian"], "institutions": [{"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Maritim transport står for over 80% av den globale handelen (Wang, 2025), og Den internasjonale sjøfartsorganisasjonen (IMO) har plassert utslippsreduksjon og integrering av autonome teknologier i sentrum av sin strategiske agenda for 2024 til 2029 (International Maritime Organization, 2024). Energieffektiv oppdragsplanlegging er én komponent i denne retningen, men i komplekse kystmiljøer som norskekysten må baner være kinematisk gjennomførbare for et gitt fartøy og økonomisk med hensyn til energikostnader knyttet til vindens påvirkning. Eksisterende tilnærminger behandler vanligvis enten energimålet eller målet om kinematisk gjennomførbarhet isolert, og sammenligner sjelden finjusteringsstrategier direkte under et felles energikriterium. Denne avhandlingen utvikler og evaluerer en tomoduls planleggingspipeline for maritime fartøy som opererer i statiske hindringsfelt utsatt for vindforstyrrelser.

Den første modulen er en energioptimal viapunktbasert oppdragsplanlegger som bygger et quadtree-basert okkupasjonsrutenett direkte fra geospatiale polygondata og anvender A*- eller Theta*-grafsøk, med Blendermanns vindkraft- modell innebygd i kostnadsfunksjonen.

Den andre modulen er et oppsett for banegjennomførbarhet og finjustering som interpolerer den resulterende viapunktsekvensen til en krumningsbegrenset bane ved bruk av én av tre utskiftbare metoder: energibevisste Dubins-baner, energioptimalisert klotoide-interpolasjon løst med Nelder-Mead, eller et ikke-lineært programmeringsproblem (NLP) løst med IPOPT.

Rammeverket ble evaluert på tvers av fire fartøytyper og et spekter av vindforhold. Under det felles energikriteriet reduserer Theta* banekostnaden med gjennomsnittlig 14,45% sammenlignet med A*, men har en betydelig høyere beregningstid, mens Dubins- og NLP-finjustering konvergerer til nærmest identisk energi på gjennomførbare baner, men skiller seg i skalerbarhet og determinisme. Klotoide-interpolasjon klarer ikke å konvergere i trange korridorer og anbefales derfor ikke for operasjonell bruk. Resultatene etablerer et modulært, energibevisst grunnlag for maritim navigasjon under vindforstyrrelser.

Ved bruk av energioptimalisert A*- eller Theta*-søk på et quadtree-basert okkupasjonsrutenett kombinert med tre krumningsbegrensede finjusterings- metoder (Dubins, klotoide og NLP), utvikler denne avhandlingen en tomoduls energioptimal oppdragsplanlegger for maritime fartøy, evaluert på tvers av to søkealgoritmer, fire fartøytyper og tre finjusteringsmetoder under en enkelt vindenergimodell.

## Retail Attention and Market Quality on the Oslo Stock Exchange: Evidence from Newsletter Dissemination of Analyst Recommendations
Historikk-ID: 566
Kategori: C – Studentarbeid
Nøkkelordscore: 9
Type: DegreeMaster
Forfattere: A. Theodor Gjelsten, Sivert Måseidvåg

Metadata: {"source": "NVA", "id": "01a21d312f4f-e23e7b0e-0799-4b8c-8a90-b99900598662", "url": "https://api.nva.unit.no/publication/01a21d312f4f-e23e7b0e-0799-4b8c-8a90-b99900598662", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-27T13:28:12.367465530Z", "modified": "2026-11-27T13:47:01.398470215Z", "authors": ["A. Theodor Gjelsten", "Sivert Måseidvåg"], "institutions": [{"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}, {"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

We ask whether disseminating analyst recommendations through the BørsXtra newsletter affects retail trading, market quality, and return predictability on Oslo Børs. From intraday trade-and-quote data cov-ering 2020–2024, we exploit the newsletter’s staggered two-tier release to isolate the marginal effect of dissemination. Trading front-loads into the event-day morning; the 14:00 release modestly improves mar-ket quality—spreads tighten, volatility declines, and adverse selection does not rise—consistent with disseminating already-public informa-tion, not informed trading. The effect is not concentrated in high-retail stocks. Retail order imbalance positively predicts returns over three to twenty days, but no more strongly when aligned with the call. Democratized access improves trading conditions without sharpening the informed–uninformed asymmetry.

## Time Series Momentum in Nordic Equity Markets
Historikk-ID: 522
Kategori: C – Studentarbeid
Nøkkelordscore: 5
Type: DegreeMaster
Forfattere: Sanna Bergljot Stenslie Thorud, Jacob Flaa

Metadata: {"source": "NVA", "id": "01a21d752e1d-3824f414-9f21-4576-a817-78188baf91e6", "url": "https://api.nva.unit.no/publication/01a21d752e1d-3824f414-9f21-4576-a817-78188baf91e6", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-27T14:42:28.505438118Z", "modified": "2026-11-27T14:45:55.723699426Z", "authors": ["Sanna Bergljot Stenslie Thorud", "Jacob Flaa"], "institutions": [{"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}, {"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

This thesis investigates whether time-series momentum (TSMOM) generates robust returns at the individual-stock level in the four Nordic equity markets. Following Moskowitz et al. (2012) and Fang et al. (2022), we form a long-short strategy that buys stocks with positive past returns and sells those with negative past returns. Based on monthly data from 1990 to 2026, we find that a stock’s own past twelve-month return positively predicts its future return, and that the strategy earns annualized Sharpe ratios between 0.75 and 1.30 across the four markets. The returns survive adjustment for the Fama-French five factors and the cross-sectional momentum factor. The effect is concentrated outside the large–cap segment, and constant-volatility scaling improves risk-adjusted performance in every market. The profit also survives transaction costs well above plausible institutional levels.

## Electric Vehicle Adoption Among Young Adults in Norway
Historikk-ID: 826
Kategori: C – Studentarbeid
Nøkkelordscore: 5
Type: DegreeMaster
Forfattere: Martin Falk, Ellingsen, Sofie Lehn Hultgren

Metadata: {"source": "NVA", "id": "01a21bcdf8a4-26323bd8-6cbc-4d84-9524-a08281b59097", "url": "https://api.nva.unit.no/publication/01a21bcdf8a4-26323bd8-6cbc-4d84-9524-a08281b59097", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "14"}, "created": "2026-11-27T07:00:13.092692105Z", "modified": "2026-11-27T07:00:14.741712574Z", "authors": ["Martin Falk", "Ellingsen, Sofie Lehn Hultgren"], "institutions": [{"nb": "Institutt for økonomi og IT", "en": "Department of Business and IT"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}


This master’s thesis examines factors associated with electric vehicle (EV) purchase intentions and actual EV ownership among young Norwegian consumers, with particular attention to social exposure, location, and sustainability importance. The study also explores the motivations young consumers consider when selecting a vehicle and whether stated sustainability attitudes correspond with EV-related choices. The analysis uses survey data collected from 507 respondents aged 16 to 29 in Norway. The quantitative analysis includes 428 respondents aged 18 to 29, while the analysis of actual ownership and sustainability importance is restricted to 208 respondents who own a vehicle. Binary probit models are used to examine EV purchase intentions and actual ownership, while an ordered probit model investigates sustainability importance. Qualitative responses are analysed to identify recurring themes in vehicle-choice motivations.

The results show that living in Oslo is positively and statistically significantly associated with both EV purchase intentions and actual EV ownership. Having close family or friends who own an EV is also positively and statistically significantly associated with purchase intentions. However, for actual EV ownership, only the association with friends’ EV ownership is statistically significant. The sustainability analysis shows that women report significantly higher sustainability importance than men, while location and the other included socioeconomic characteristics are not statistically significant. The qualitative findings indicate that price and practicality are prominent considerations when young consumers evaluate vehicle choices.

Overall, the findings suggest that EV purchase intentions, actual EV ownership, and sustainability importance are associated with partly different characteristics. The results also highlight a possible distinction between stated sustainability attitudes and EV-related choices, although the analysis does not directly establish an attitude-behaviour gap or causal relationships.

Keywords: Electric vehicles; EV ownership; Purchase intentions; Young Norwegian adults; Social exposure; Sustainability attitudes; Probit regression.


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


## Using Graph Neural Networks in High Energy Physics Data Analysis
Historikk-ID: 546
Kategori: C – Studentarbeid
Nøkkelordscore: 3
Type: DegreeMaster
Forfattere: Øystein Helmersen Vikane

Metadata: {"source": "NVA", "id": "01a21d48c65c-a724f51b-b34d-48ab-a0bd-c050032aabb3", "url": "https://api.nva.unit.no/publication/01a21d48c65c-a724f51b-b34d-48ab-a0bd-c050032aabb3", "publication_date": {"year": "2023", "type": "PublicationDate"}, "created": "2026-11-27T13:53:58.364860331Z", "modified": "2026-11-27T13:57:01.813202366Z", "authors": ["Øystein Helmersen Vikane"], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

The ATLAS experiment at CERN is designed to deepen our understanding of fundamental particles and to potentially discover new entities, such as dark matter. This ambitious objective requires a multifaceted approach, with a significant emphasis on data analysis to identify any deviations from known physics paradigms. 

This thesis delves into the intricate domain of jet tagging within particle physics, emphasizing the potential of graph neural networks (GNNs) in particle identification. By employing these advanced computational techniques, the research aims to enhance the differentiation between standard and anomalous events, especially in contexts suggestive of novel particle signatures. 

Through a rigorous analysis, this study seeks to evaluate and test various graph neural networks, focusing on their adaptability and performance in the realm of jet tagging. Utilizing simulated data, the research provides a controlled environment for these evaluations, ensuring the methodologies are refined and that the machine learning algorithms are primed for real-world data scenarios. 

In a comparative approach, the models developed in this research will undergo training and testing using the same datasets that have been employed by some of the most successful models in this domain. This strategy ensures a direct and fair comparison, with the end goal of ascertaining the potential improvements brought about by the proposed methodologies. The culmination of this thesis will present a comprehensive analysis, juxtaposing the performance of the developed models against existing state-of-the-art approaches in jet tagging.

## Probin the i-process, with the 130Te(a,d)132I
A nuclear reaction study of 132I relevant to intermediate neutron-capture nucleosynthesis
Historikk-ID: 829
Kategori: C – Studentarbeid
Nøkkelordscore: 3
Type: DegreeMaster
Forfattere: Ann-Cecilie Larsen, Maria Markova, Therese Einskau Mørk

Metadata: {"source": "NVA", "id": "01a21bcdf247-db5772a0-728b-4fcc-be37-f1529a5f5d31", "url": "https://api.nva.unit.no/publication/01a21bcdf247-db5772a0-728b-4fcc-be37-f1529a5f5d31", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-11-27T07:00:11.463052811Z", "modified": "2026-11-27T07:00:12.534544760Z", "authors": ["Ann-Cecilie Larsen", "Maria Markova", "Therese Einskau Mørk"], "institutions": [{"nb": "Fysisk institutt", "en": "Department of physics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

In this experiment, the nuclear level density (NLD) and γ-ray strength func-
tion (GSF) of 132I were be measured using the Oslo Method. The reaction
130Te(α, d)132I was studied at the Oslo Cyclotron Laboratory (OCL) us-
ing a 30 MeV α beam. Charged ejectiles were detected with SiRi, a silicon
particle-telescope array, while coincident γ-rays were measured with OSCAR,
a LaBr3(Ce) detector array. The particle-γ coincidence data were unfolded
and subjected to the first-generation method before the nuclear level density
(NLD) and the γ-ray strength function (GSF) were extracted.
As direct neutron resonance information is unavailable for 132I, the ab-
solute normalization was constrained using the systematics of neighbouring
nuclei. Both the Gilbert & Cameron and rigid-moment-of-inertia (RMI)
spin-cutoff models were considered. The extracted NLD shows a smooth
increase with excitation energy, while the GSF exhibits a pronounced low-
energy enhancement below approximately 2 MeV and additional resonance-
like strength at higher γ-ray energies. The GC and RMI normalizations yield
very similar overall NLD and GSF shapes.
The experimentally constrained NLD and GSF were subsequently used as
input to TALYS-2.2 to calculate the 131I(n, γ)132I cross section, Maxwellian-
Averaged cross section (MACS), and astrophysical reaction rate. The results
provide experimentally informed constraints on a nuclear-capture reaction
relevant to i-process nucleosynthesis.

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


## Physics-Informed Neural
Quantum States for
Quantum Dots
Historikk-ID: 825
Kategori: C – Studentarbeid
Nøkkelordscore: 2
Type: DegreeMaster
Forfattere: Morten Hjorth-Jensen, Aleksander Sekkelsten

Metadata: {"source": "NVA", "id": "01a21bcdfc6c-72bf862b-3cfe-447c-9b5a-c86b9e24b8f7", "url": "https://api.nva.unit.no/publication/01a21bcdfc6c-72bf862b-3cfe-447c-9b5a-c86b9e24b8f7", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-11-27T07:00:14.060202104Z", "modified": "2026-11-27T07:00:19.761728377Z", "authors": ["Morten Hjorth-Jensen", "Aleksander Sekkelsten"], "institutions": [{"nb": "Fysisk institutt", "en": "Department of physics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

A neural network used as a variational wavefunction is judged by its energy. When that energy stalls, or
two networks reach it by different routes, the number cannot say why: the representation may be wrong
for the problem, the optimiser may be failing, the samples that define the loss may no longer describe
the state, or the physics may have become harder. This thesis tries to tell those explanations apart in
the two-dimensional harmonic quantum dot, for N ∈ {2, 6, 12, 20} electrons, from the compact droplet
at ω = 1 to the Wigner molecule at ω = 10−3.
The ansatz is a Slater determinant dressed by a neural Jastrow correlator, which reshapes the ampli-
tude, and a coordinate backflow, which reshapes the nodes. Trained by residual pretraining and stochastic
reconfiguration, it agrees to within 0.05% with published reference energies at the confinements where
we compare with them, ω = 1, 0.5 and 0.1; below that, for N ≥ 6, its energies are predictions.
The correlator can be separable, encoding each particle and each pair independently before pooling
them, or message-passing, letting the particles exchange information first. The two reach the same energy,
but not the same state. The message-passing correlator carries a local-energy variance lower by a factor
of 1.2–3.4 at every confinement, and its leading tangent directions lie almost entirely within a handful of
physical collective modes (breathing, quadrupole, correlation hole), where a separable network of equal or
greater size leaves close to half of its tangent weight outside them. Stochastic reconfiguration and Adam
agree to four decimals on models whose metric has condition numbers of 107–1010; the failures suggest
that natural-gradient preconditioning pays when the metric can be estimated from a batch, not merely
when it is ill-conditioned.
On its own, the strong-form residual that a physics-informed network would minimise could not train
the backflow in any variant we tried: its learning signal lies at the nodes, where the local energy diverges,
and it stalls near 0.3%. A weak form, the variational energy gradient estimated by importance sampling
from an analytic proposal, keeps the Markov chain out of the gradient and has no such floor. With a
proposal refitted during training it trains the six-electron dot, on every seed and across the whole range
of confinement, to within 0.35% of the reference or, where there is none, of our own energies. Where it
fails, it fails through its samples: a fixed proposal collapses in the Wigner regime, to 1.5 effective samples
of 4096.
Read as instruments, the trained states resolve the crossover shell by shell. Radial shells form and
stiffen across the whole range, and the six-electron ring approaches its classical radius to within 1.7%.
Angular order does not keep pace: n-fold order within the shells stays at its random-angle value down
to ω = 0.1 and becomes large only at ω = 10−3, where the twelve-electron dot is predominantly a
(3, 9) molecule and the twenty-electron dot a (1, 7, 12) one. Those measurements return to the solver. A
proposal built from the measured shell geometry raises the effective sample size fifteen- to thirtyfold over
the fixed one, and carries a Markov-chain-free cascade of converged six-electron states to ω = 0.0035,
below which a converged state no longer survives the step to a weaker trap.
Every state is the lowest found at fixed spin projection, the architecture and optimiser comparisons
rest mainly on N =6, and the benchmark references also guide pretraining.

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


## Dividends as a Characteristic, Not a Premium
Historikk-ID: 542
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Anders Hagen Høglien, Magnus Haugland Halvorsen

Metadata: {"source": "NVA", "id": "01a21d50dc2f-36a0e168-1619-42dd-9cde-80f4690cbc75", "url": "https://api.nva.unit.no/publication/01a21d50dc2f-36a0e168-1619-42dd-9cde-80f4690cbc75", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-27T14:02:48.238997017Z", "modified": "2026-11-27T14:05:59.808821603Z", "authors": ["Anders Hagen Høglien", "Magnus Haugland Halvorsen"], "institutions": [{"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}, {"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Whether dividend-paying stocks earn a distinct premium or merely proxy for firm characteristics remains unsettled, especially in small equity markets. We test this question on the Oslo Stock Exchange from 2003 to 2024 by constructing a long–short portfolio of persis-tent high-dividend payers minus high price-to-book growth firms and estimating alphas with locally constructed asset-pricing fac-tors. The spread is large and significant under equal weighting, with a five-factor alpha of 2.08 percent per month, but insignifi-cant under value weighting. Decomposition shows that the effect is driven by speculative growth underperformance, not abnormal dividend returns. The result is robust to liquidity, size, and sector controls. Dividend payment therefore acts as a marker of firm ma-turity rather than an independent return source.

## Exploring Uncertainty Quantification in Neural Networks with Monte Carlo Dropout
Historikk-ID: 551
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Andreas Valen

Metadata: {"source": "NVA", "id": "01a21d42c8dc-ef506133-1c12-48fb-aca0-92857d2065d7", "url": "https://api.nva.unit.no/publication/01a21d42c8dc-ef506133-1c12-48fb-aca0-92857d2065d7", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-11-27T13:47:25.788105623Z", "modified": "2026-11-27T13:53:37.840247108Z", "authors": ["Andreas Valen"], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

The integration of machine learning models, especially deep learning, in Software Engineering introduces complexities in ensuring system reliability. This thesis explores uncertainty quantification to enhance the dependability of MLdriven software systems. Using Monte Carlo dropout techniques, we approximate Bayesian neural networks to explore prediction uncertainties. Our study employs a simulated dataset of energy deposits from proton-proton collisions at the ATLAS Experiment at CERN, aiming to classify these deposits using
convolutional neural networks. Key findings reveal a direct correlation between class imbalance in training data and increased uncertainty for underrepresented classes. This suggests that balancing training data could significantly impact the uncertainty distribution. An exploratory analysis with human-readable data, such as images of cats and dogs, indicates a potential link between feature visibility and model uncertainty when confidence is low.

Overall, this research contributes to developing more reliable ML-driven software systems, providing insights into managing uncertainties inherent in these
models.


## Innføring av Pasientens legemiddelliste (PLL) ved Otta legekontor
Historikk-ID: 552
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: James Currie, Henrik Hansten Due, Katharina Haakenstad, Laura Veshi, Ingeborg Nord Holmgren, Ieva Sadziute, Ulrikke Holler Thomassen, Henriette C. Jodal

Metadata: {"source": "NVA", "id": "01a21d428d0d-ad801722-372e-4a9e-8964-f86e9b78cdf2", "url": "https://api.nva.unit.no/publication/01a21d428d0d-ad801722-372e-4a9e-8964-f86e9b78cdf2", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-27T13:47:10.477855921Z", "modified": "2026-11-27T13:51:50.182440045Z", "authors": ["James Currie", "Henrik Hansten Due", "Katharina Haakenstad", "Laura Veshi", "Ingeborg Nord Holmgren", "Ieva Sadziute", "Ulrikke Holler Thomassen", "Henriette C. Jodal"], "institutions": [{"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Det medisinske fakultet", "en": "Faculty of Medicine"}, {"nb": "Avdeling for helseledelse og helseøkonomi", "en": "Department of Health Management and Health Economics"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Formålet med kvalitetsforbedringsarbeidet er å se på hvordan innføringen av Pasientens legemiddelliste (PLL) kan organiseres ved Otta legekontor for å sikre en mest mulig oppdatert legemiddelliste, redusere legemiddelavvik og styrke pasientsikkerheten. Kunnskapsgrunnlaget vårt bygger på tre enkeltstudier og nasjonal erfaringsoppsummering fra Helsedirektoratet. Studiene av Manskow og Kristiansen (2021), Josendal et al. (2021), Wang og Manskow (2024) og Helsedirektoratets rapport Kunnskap og erfaringer med pasientens legemiddelliste belyser utfordringer ved dagens praksis og erfaringer med innføring av en felles elektronisk legemiddelliste. Kunnskapsgrunnlaget viser at manglende felles legemiddelliste fører til tidkrevende manuelt arbeid, dårlig samhandling og økt risiko for feilbehandling. Innføringen av en felles elektronisk legemiddelliste kan redusere avvik og bedre kvaliteten på behandlingen. Tiltakene vi foreslår omfatter samstemming av legemiddellister før implementering, teknisk klargjøring, opplæring og gradvis innføring av PLL. Kvalitetsindikatorene skal måle legenes opplæring i og bruk av PLL, samt andel pasienter med opprettede PLL-er og samsvar med pasientens faktiske legemiddelbruk. Vi foreslår at innføringen av PLL organiseres som et lokalt kvalitetsforbedringsprosjekt med en prosjektgruppe ledet av kommuneoverlegen, i tillegg til innføring av en superbruker blant legene. Vi anbefaler innføring av PLL ved Otta legekontor på bakgrunn av at de kan bidra til færre legemiddelavvik og bedre pasientsikkerheten. For at PLL skal lykkes, er det avgjørende med god opplæring, tydelig ansvarsfordeling, koordinering og kontinuerlig oppfølging av bruk og kvalitet på legemiddellistene.

## A New Look at the Multiple Chromosomal Inversions in Atlantic Cod: Expanding Our Understanding of Their Evolutionary Role
Historikk-ID: 831
Kategori: C – Studentarbeid
Nøkkelordscore: 1
Type: DegreeMaster
Forfattere: Kjetill Sigurd Jakobsen, Ole Kristian Tørresen, Siv Nam Khang Hoff, Sissel Jentoft, Mark Lesther Valuz Reyes

Metadata: {"source": "NVA", "id": "01a21bcde7af-81b021fd-ca4e-4992-8619-4491839e6536", "url": "https://api.nva.unit.no/publication/01a21bcde7af-81b021fd-ca4e-4992-8619-4491839e6536", "publication_date": {"month": "09", "year": "2026", "type": "PublicationDate", "day": "30"}, "created": "2026-11-27T07:00:08.751628314Z", "modified": "2026-11-27T07:00:11.418256992Z", "authors": ["Kjetill Sigurd Jakobsen, Ole Kristian Tørresen, Siv Nam Khang Hoff, Sissel Jentoft", "Mark Lesther Valuz Reyes"], "institutions": [{"nb": "Institutt for biovitenskap", "en": "Department of Biosciences"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Atlantic cod (Gadus morhua) is a keystone and economically important species in the northern Atlantic Ocean. Given that it lives in a wide range of heterogeneous environments across northern waters, research into its genetic diversity across different populations is warranted to fully uncover what enables it to adapt to these environments. The generation of the first version of the Atlantic cod genome using the Roche sequencing technology together with population-genomic data revealed four larger chromosomal inversions on chromosomes 1, 2, 7, and 12. These inversions have been linked to local adaptation as well as differences in the life histories between the migratory Northeast Arctic cod and the non-migratory Norwegian coastal cod ecotypes. Thanks to the advent of long-read sequencing technologies such as those from Pacific Biosciences and Oxford Nanopore Technologies, more recent versions of this species' reference genomes have provided clearer resolution of differences in its genomic characteristics. In a recent study, additional putative inversions on chromosomes 4, 10, 11, 17, and 19 were identified. Using a newly generated reference genome of an individual acquired from the Oslofjord, genomically similar to that of the North Sea cod, I could not confirm their existence. In contrast, when comparing the assembly to other ecotypes and populations, I was able to confirm the well-known inversions, revealing that this Oslofjord NSC-like cod individual displayed the homozygote state of the ancestral (non-inverted) arrangement on chromosome 1, homozygote state of the derived (inverted) arrangement on chromosome 12, while heterozygous for the inversions on chromosomes 2 and 7. I also detected putative new, smaller inversions on chromosomes 1, 2, 7, and 12.
Furthermore, gene ontology enrichment analysis suggested that well-known inversions on chromosomes 2, 7, and 12 may be associated with oxygen, temperature, and salinity responses, temperature regulation, and detoxification, while the putative new, smaller inversions point to immune and dietary responses. Moreover, I used a repeat library from a previous study to generate a transposable element list for breakpoint analysis. This identified predominantly long interspersed nuclear elements and long terminal repeat retrotransposons, with DNA transposons also present in the well-known inversions. However, without statistical comparisons to background levels, I could not establish their enrichment or involvement in inversion formation. This study elucidates the genomic characteristics of an individual Oslofjord NSC-like cod. Further population data analysis is needed to support the key findings and fully explain this species’ adaptations, which can ultimately have implications for proper management.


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

Metadata: {"source": "NVA", "id": "01a22b4101b9-1da442f8-681f-4112-b6f6-35fe826e4c10", "url": "https://api.nva.unit.no/publication/01a22b4101b9-1da442f8-681f-4112-b6f6-35fe826e4c10", "publication_date": {"month": "07", "year": "2026", "type": "PublicationDate", "day": "31"}, "created": "2026-11-30T07:00:10.297787957Z", "modified": "2026-11-30T07:00:20.251755255Z", "authors": ["Lubbad, Raed", "Muskulus, Michael", "Streicher, Maximilian", "Rivera, Álvaro Gallardo", "Ruyssinck, Marie-Alexis"], "institutions": [{"nb": "Fakultet for ingeniørvitenskap", "en": "Faculty of Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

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

## Speculative Bubbles and Trading Performance: Evaluating Bubble Detection Methods in Technology and AI Stocks
Historikk-ID: 528
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Joachim Aaby Vinje, Trym Mygland Synnes

Metadata: {"source": "NVA", "id": "01a21d5e3f42-09e46258-8634-4243-8725-e739a1f63751", "url": "https://api.nva.unit.no/publication/01a21d5e3f42-09e46258-8634-4243-8725-e739a1f63751", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-27T14:17:25.570765092Z", "modified": "2026-11-27T14:33:47.255093107Z", "authors": ["Joachim Aaby Vinje", "Trym Mygland Synnes"], "institutions": [{"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}, {"nb": "Handelshøyskolen BI", "en": "BI Norwegian Business School"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study examines how bubble detection methods can become a profitable trading strategy. The analysis replicates the frame-work developed by Potrykus (2024) on the NQINTEL sample and extends it to NASDAQ-100 firms by adding LPPL and HMM. The results show that speculative behavior can be identified using quantitative methods and that bubble signals are often followed by weaker future returns. However, no single method consistently pro-vides a reliable trading signal. Instead, the methods appear most useful when combined, as they capture different aspects of specula-tive behavior. Overall, the findings suggest that bubble detection is more effective at identifying speculative risk than predicting ex-actly when a bubble will end.

## Assessing Model Robustness and Performance through Noise: A Case Study using data from the ATLAS experiment
Historikk-ID: 544
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Isabel Foster

Metadata: {"source": "NVA", "id": "01a21d4bb66b-bbc024cb-e5d0-4a1a-aee5-01a162db080b", "url": "https://api.nva.unit.no/publication/01a21d4bb66b-bbc024cb-e5d0-4a1a-aee5-01a162db080b", "publication_date": {"year": "2023", "type": "PublicationDate"}, "created": "2026-11-27T13:57:10.891379784Z", "modified": "2026-11-27T13:59:17.975938555Z", "authors": ["Isabel Foster"], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Multibody modelling and simulation of a Formula Student race car
Historikk-ID: 827
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Egeland, Olav, Bisal, Soraj Singh

Metadata: {"source": "NVA", "id": "01a21bcdf88e-db630543-1d27-40c5-834a-ee30f285502b", "url": "https://api.nva.unit.no/publication/01a21bcdf88e-db630543-1d27-40c5-834a-ee30f285502b", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "01"}, "created": "2026-11-27T07:00:13.070041494Z", "modified": "2026-11-29T07:00:12.384966403Z", "authors": ["Egeland, Olav", "Bisal, Soraj Singh"], "institutions": [{"nb": "Fakultet for ingeniørvitenskap", "en": "Faculty of Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

--- Abstract and files will be published: 2029-06-11

## Exploring Hardware Sharing in DirectX Compliant Accelerators for Floating Point Texture Filtering
Historikk-ID: 828
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Kjeldsberg, Per Gunnar, Fielding, Edvard, Castellanos, Luis Jalabert, Grelland, Inge

Metadata: {"source": "NVA", "id": "01a21bcdf43b-cc62506c-510b-4c86-a5b0-73f7f11d350b", "url": "https://api.nva.unit.no/publication/01a21bcdf43b-cc62506c-510b-4c86-a5b0-73f7f11d350b", "publication_date": {"month": "06", "year": "2026", "type": "PublicationDate", "day": "11"}, "created": "2026-11-27T07:00:11.963431749Z", "modified": "2026-11-29T07:00:10.378366238Z", "authors": ["Kjeldsberg, Per Gunnar", "Fielding, Edvard", "Castellanos, Luis Jalabert", "Grelland, Inge"], "institutions": [{"nb": "Fakultet for informasjonsteknologi og elektroteknikk", "en": "Faculty of Information Technology and Electrical Engineering"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

--- Abstract and files will be published: 2027-06-11

## 'Conveying authenticity'. A case study on the performance of Luciano Berio's Folk Songs
Historikk-ID: 5321
Kategori: C – Studentarbeid
Nøkkelordscore: 0
Type: DegreeMaster
Forfattere: Irina Anatoli Ødegaard Korchuganova

Metadata: {"source": "NVA", "id": "01a22c109251-985477fe-7406-452f-a9fc-55105f006059", "url": "https://api.nva.unit.no/publication/01a22c109251-985477fe-7406-452f-a9fc-55105f006059", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-11-30T10:46:53.265439399Z", "modified": "2026-11-30T12:27:29.350658086Z", "authors": ["Irina Anatoli Ødegaard Korchuganova"], "institutions": [{"nb": "Norges musikkhøgskole", "en": "Norwegian Academy of Music"}], "type": "DegreeMaster", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract - 
This project examines how singers within the classical music tradition can engage with folkbased repertoire in ways that address questions of authenticity. Using Luciano Berio’s Folk Songs (1964) as a case study, it asks: How can I, as a singer–researcher, develop and use working methods for performing music that is betwixt and between folk music and art music and still try to convey authenticity? Focusing on two songs from the cycle, the study combines philological and musical analysis with comparative listening to recordings, investigating how performers handle style, timbre, tempo and freedom. Semi‑structured interviews with singers who have performed Folk Songs provide further insight into their choices and ideas about authenticity, which are then reflected upon in relation to my own practice. The theoretical framework draws on Victor Turner’s concept of ritual and Dwight Conquergood’s view of performance as embodied, dialogic engagement with culture. The project suggests that a sense of authenticity on stage can emerge when performers develop informed working frameworks – grounded in sustained research into language, sources and performance practice – and let these guide their interpretative decisions.

