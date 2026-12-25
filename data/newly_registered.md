# E24 – nyregistrert forskning

Innhentet: 2026-12-25T12:12:46.351093+00:00

```json
{
  "collected_at": "2026-12-25T12:12:46.351093+00:00",
  "period_start": "2026-12-22",
  "period_end": "2026-12-25",
  "complete_collection": true,
  "checkpoint_advanced": true,
  "sources": {
    "created_since": {
      "reported": 595,
      "unique_downloaded": 595,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "modified_since": {
      "reported": 1009,
      "unique_downloaded": 1009,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "published_since": {
      "reported": 627,
      "unique_downloaded": 627,
      "missing_vs_reported": 0,
      "complete": true,
      "failed_ranges": []
    },
    "OpenAlex": {
      "reported": 300,
      "unique_downloaded": 300,
      "missing_vs_reported": 0,
      "complete": true,
      "error": null
    }
  },
  "source_records": 2531,
  "matched_existing_or_duplicate": 2399,
  "history_duplicates_merged": 0,
  "unique_in_batch": 1270,
  "new_history_ids": 132,
  "categories": {
    "A_new_research": 299,
    "B_newly_registered": 222,
    "C_student_works": 98,
    "D_archive": 651
  },
  "archive_reasons": {
    "Eldre arbeid eller metadataoppdatering": 345,
    "Eldre studentarbeid": 5,
    "Ikke prioritert publikasjonstype": 301
  },
  "publication_types": {
    "article": 223,
    "preprint": 47,
    "AcademicArticle": 363,
    "book-chapter": 3,
    "ReportResearch": 24,
    "data-paper": 1,
    "StudyProtocol": 3,
    "report": 2,
    "dataset": 13,
    "software": 4,
    "ReportBasic": 9,
    "editorial": 6,
    "letter": 1,
    "review": 6,
    "DegreePhd": 7,
    "AcademicChapter": 87,
    "BookAnthology": 15,
    "NonFictionChapter": 33,
    "ProfessionalArticle": 8,
    "AcademicMonograph": 4,
    "NonFictionMonograph": 2,
    "ReportPolicy": 1,
    "DegreeMaster": 95,
    "DegreeBachelor": 8,
    "ConferenceLecture": 63,
    "MediaReaderOpinion": 9,
    "Lecture": 35,
    "AcademicLiteratureReview": 7,
    "MediaInterview": 49,
    "JournalLeader": 7,
    "MediaPodcast": 14,
    "MusicPerformance": 10,
    "MediaParticipationInRadioOrTv": 3,
    "JournalLetter": 8,
    "TextbookChapter": 1,
    "PopularScienceArticle": 10,
    "Map": 1,
    "ConferenceReport": 1,
    "OtherPresentation": 32,
    "ConferencePoster": 9,
    "MediaBlogPost": 2,
    "MovingPicture": 1,
    "CaseReport": 1,
    "JournalReview": 6,
    "reference-entry": 1,
    "MediaFeatureArticle": 7,
    "Introduction": 2,
    "ArtisticDesign": 1,
    "Textbook": 1,
    "Encyclopedia": 3,
    "JournalIssue": 1,
    "peer-review": 2,
    "book-review": 2,
    "OtherArtisticOutput": 2,
    "supplementary-materials": 2,
    "PerformingArts": 10,
    "ConferenceAbstract": 1,
    "erratum": 1
  },
  "research_candidates": 521,
  "student_candidates": 98,
  "research_candidates_without_abstract": 113,
  "rejected_by_keyword_filter": 0,
  "journalistically_reviewed_by_script": 0
}
```

Nøkkelordscore er ikke en journalistisk vurdering.
Ingen kandidater er fjernet på grunn av lav score.
Tidligere innhentet betyr ikke journalistisk vurdert.

# Kategori B

## Decentralized AI-driven flexibility for transformer-constrained industrial energy communities
Historikk-ID: 20536
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 12
Type: AcademicArticle
Forfattere: Merkebu Zenebe Degefa, B Grønning, J A Arnø

Metadata: {"source": "NVA", "id": "01a2a27ad3c6-cd08d4bb-d555-40ba-ae85-2f223c25e653", "doi": "10.1088/1742-6596/3355/1/012057", "url": "https://api.nva.unit.no/publication/01a2a27ad3c6-cd08d4bb-d555-40ba-ae85-2f223c25e653", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T10:38:08.326325872Z", "modified": "2026-12-23T11:55:58.833578513Z", "authors": ["Merkebu Zenebe Degefa", "B Grønning", "J A Arnø"], "institutions": [{"nb": "Institutt for data- og elektroteknologi", "en": "Department of Electrical Engineering and Computer Science"}, {"nb": "Diverse norske bedrifter og organisasjoner"}, {"nb": "Diverse norske bedrifter og organisasjoner"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study investigates whether decentralised, AI-driven flexibility agents can collectively reduce transformer peak load in an industrial park, even when each agent has no real-time knowledge of aggregate transformer loading or co-located consumers’ actions. A two-stage simulation framework is used. First, a centralised day-ahead linear programme (LP) solves the joint scheduling problem for four industrial consumers over a synthetic training year, minimising peak transformer load subject to a ±10% per-hour flexibility envelope and daily energy neutrality. Its solutions serve as labelled training data, not an operational schedule. Second, one Random Forest model is trained per industry to map local inputs (own load profile, hour-of-day, calendar features) to the LP-optimal flexibility response; no transformer measurements or other industries’ data are used. On a held-out synthetic year never seen during training, the four independently operating models reduce annual peak transformer load by 4.1%, compared to 5.7% for the LP benchmark. They eliminate all transformer overloading hours present in the unoptimised baseline, improve the Peak-to-Average Ratio, and retain 95.8% of the LP cost saving. These results offer preliminary simulation evidence that centralised optimisation data could transfer implicit system-level knowledge to independently acting agents, enabling coordinated grid impact without real-time communication infrastructure. Scalability to larger consumer populations and robustness to real industrial load variability still require further investigation before deployment conclusions can be drawn.

## Pensjonsytelser i framtiden: Betydningen av ulike pensjonsordninger
Historikk-ID: 20733
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 9
Type: ReportResearch
Forfattere: Elin Halvorsen

Metadata: {"source": "NVA", "id": "01a29dd7fc33-79f0dee5-cfa1-49ba-979c-0c51f3c74042", "url": "https://api.nva.unit.no/publication/01a29dd7fc33-79f0dee5-cfa1-49ba-979c-0c51f3c74042", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-22T13:01:47.443542360Z", "modified": "2026-12-22T13:05:23.681766695Z", "authors": ["Elin Halvorsen"], "institutions": [{"nb": "Forskningsavdelingen, Makroøkonomi", "en": "Department, Macroeconomics"}], "type": "ReportResearch", "status": "PUBLISHED", "links": ["https://www.ssb.no/sosiale-forhold-og-kriminalitet/trygd-og-stonad/artikler/pensjonsytelser-i-framtiden"], "retrieved_via": "published_since"}

Denne rapporten analyserer hvordan pensjonsytelsene vil utvikle seg for framtidens 
alderspensjonister i Norge fram mot 2080, med særlig vekt på samspillet mellom de tre pilarene i 
pensjonssystemet: folketrygden, tjenestepensjoner og avtalefestet pensjon (AFP).

## Lønnsgapet mellom kvinner og menn: Utviklingen i lønnsforskjellene de siste årene i Norge
Historikk-ID: 20724
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 8
Type: ReportBasic
Forfattere: Hanna Haugen Strand, Knut Håkon Grini 

Metadata: {"source": "NVA", "id": "01a29df42316-9fd03ce4-fc0d-4b3c-9b0d-a93db43a817f", "url": "https://api.nva.unit.no/publication/01a29df42316-9fd03ce4-fc0d-4b3c-9b0d-a93db43a817f", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-22T13:32:32.406457797Z", "modified": "2026-12-22T13:37:22.134837435Z", "authors": ["Hanna Haugen Strand", "Knut Håkon Grini "], "institutions": [{"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}, {"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/arbeid-og-lonn/lonn-og-arbeidskraftkostnader/artikler/lonnsgapet-mellom-kvinner-og-menn"], "retrieved_via": "published_since"}

Arbeidsmarkedet i Norge har endret seg vesentlig over de siste femti årene. Kvinner har oftere høyere utdanning enn menn i dag, og nærmer seg samme sysselsettingsandel som menn. Likevel finnes det fortsatt et lønnsgap mellom kvinner og menn i Norge. 

## Navigating the energy transition: Transdisciplinary insights from marine science, blue economy, energy analytics, and sustainability education
Historikk-ID: 20004
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 6
Type: AcademicArticle
Forfattere: Md. Abdullah Al Mamun Hridoy, Chiara Bordin, Andleeb Masood, Gift Samuel David, Mahima Ranjan Acharjee, Azeez Olalekan Baki, Md. Maynuddin Pathan, Tanzila Gias, Aporna Rani Nath, Angan Sen

Metadata: {"source": "NVA", "id": "01a29d0a9139-5e23b3f6-e397-440b-a62a-a59b587ee5a7", "doi": "10.1016/j.egyr.2026.109301", "url": "https://api.nva.unit.no/publication/01a29d0a9139-5e23b3f6-e397-440b-a62a-a59b587ee5a7", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:17:25.177009857Z", "modified": "2026-12-22T10:02:35.417471362Z", "authors": ["Md. Abdullah Al Mamun Hridoy", "Chiara Bordin", "Andleeb Masood", "Gift Samuel David", "Mahima Ranjan Acharjee", "Azeez Olalekan Baki", "Md. Maynuddin Pathan", "Tanzila Gias", "Aporna Rani Nath", "Angan Sen"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Computational design of metal-free porphyrin dyes for sustainable dye-sensitized solar cells with perspectives towards energy-aware decision support
Historikk-ID: 20008
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 6
Type: AcademicArticle
Forfattere: Md Mahmudul Hasan, Chiara Bordin, Fairuz Islam, Tamanna Tasnim, Md Athar Ishtiyaq, Md Tasin Nur Rahim, Dhrubo Roy

Metadata: {"source": "NVA", "id": "01a29d0825ea-b2e0846b-74ac-4335-9e94-2edb075e421e", "doi": "10.1093/ooenergy/oiag010", "url": "https://api.nva.unit.no/publication/01a29d0825ea-b2e0846b-74ac-4335-9e94-2edb075e421e", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:14:46.634348642Z", "modified": "2026-12-22T10:01:35.431997923Z", "authors": ["Md Mahmudul Hasan", "Chiara Bordin", "Fairuz Islam", "Tamanna Tasnim", "Md Athar Ishtiyaq", "Md Tasin Nur Rahim", "Dhrubo Roy"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract Metal-free porphyrin dye-sensitized solar cells are promising low-cost and sustainable photovoltaic technologies, but their integration into energy-related decision processes is hindered by the lack of reliable, early-stage performance data. This study presents a high-performance-computing-enabled in-silico screening pipeline that links molecular-level dye design to techno-economic indicators and energy-aware decision support. We systematically design and evaluate 15 metal-free porphyrin D-π-A dyes by combining 5 donor units with 3 anchoring groups, including mono- and bi-dentate motifs. Density functional theory (DFT) and time-dependent DFT are used to compute optoelectronic and photovoltaic performance indicators, including highest occupied molecular orbital (HOMO)-lowest unoccupied molecular orbital (LUMO) alignment, absorption spectra, charge-transfer energetics (ΔGinj, ΔGreg), open-circuit voltage (VOC), short-circuit current (JSC), and power conversion efficiency (PCE). The screening identifies a top-performing dye (N1) with a predicted PCE of 14.37%, combining high voltage and efficient charge injection. Beyond materials discovery, this study highlights the role of high-performance computing in enabling predictive screening of dye candidates and generating structured performance indicators (HOMO-LUMO gaps, absorption spectra, charge-transfer free energies, photovoltaic metrics). These outputs can be interpreted as early-stage descriptors that inform energy informatics workflows and support exploratory techno-economic assessments. By positioning molecular-level predictions within a broader computational pipeline, the study illustrates how such data can be progressively translated into inputs for scenario-based analysis and energy-aware decision support. Overall, the work contributes to bridging computational chemistry and energy informatics by defining a scalable, data-driven pathway from molecular design to decision-relevant insights, supporting innovation in sustainable photovoltaic technologies and long-term energy transitions.

## Strategic Risk Modeling by Banks: Evidence from inside the Black Box
Historikk-ID: 20061
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 6
Type: AcademicArticle
Forfattere: Mike Mariathasan, Isil Erel, Ouarda Merrouche, Elizaveta Sizova

Metadata: {"source": "NVA", "id": "01a29c34256c-b00a18ff-ff98-41c2-9507-7877c5a5cd5f", "doi": "10.1093/rcfs/cfag024", "url": "https://api.nva.unit.no/publication/01a29c34256c-b00a18ff-ff98-41c2-9507-7877c5a5cd5f", "publication_date": {"month": "7", "year": "2026", "type": "PublicationDate", "day": "25"}, "created": "2026-12-22T05:23:12.875960995Z", "modified": "2026-12-22T05:41:47.769658170Z", "authors": ["Mike Mariathasan", "Isil Erel", "Ouarda Merrouche", "Elizaveta Sizova"], "institutions": [{"nb": "KU Leuven", "en": "University of Leuven"}, {"nb": "Université Paris Nanterre", "en": "Paris University Nanterre"}, {"nb": "Institutt for finans", "en": "Department of Finance"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Regulators condition bank capital on risk but struggle to measure risk accurately. Capital requirements thus rely on inputs from banks’ internal risk models, and banks have discretion over modeling choices. Using novel hand-collected data we show that reported bank risk varies systematically with simulation method, holding period, and historical data size. Hence, modeling choices can be a significant channel of underreporting of risk. Consistent with this presumption we find that less-capitalized banks tend to choose less conservative methods. Moreover, banks using a softer simulation method display higher actual market risk, while reporting lower market risk to regulators. (JEL G01, G21, G28)

## AI based optimal design of concentrated solar power plant integrated thermal energy storage system in Hurghada, Egypt
Historikk-ID: 20545
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 6
Type: AcademicArticle
Forfattere: N A Hussien, R A Swief, R A Ibrahim, Mohsen Assadi, H H Fayek

Metadata: {"source": "NVA", "id": "01a2a26b5f4c-f71b64da-33b7-42a3-a8e1-eea38fa7543a", "doi": "10.1088/1742-6596/3355/1/012056", "url": "https://api.nva.unit.no/publication/01a2a26b5f4c-f71b64da-33b7-42a3-a8e1-eea38fa7543a", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T10:21:15.467980619Z", "modified": "2026-12-23T12:02:19.459971548Z", "authors": ["N A Hussien", "R A Swief", "R A Ibrahim", "Mohsen Assadi", "H H Fayek"], "institutions": [{"nb": "Egypt", "en": "Egypt"}, {"nb": "Ain Shams University"}, {"nb": "Egypt", "en": "Egypt"}, {"nb": "Arab Academy for Science, Technology and Maritime Transport (AASTMT)"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}, {"nb": "Energi og modellering", "en": "Energy and Modelling"}, {"nb": "Egypt", "en": "Egypt"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The increase in demand for electricity all over the world has driven strong interest in Concentrated Solar Power (CSP) integrated with Thermal Energy Storage (TES). This paper offers an AI-assisted design framework for a 100 MW solar power tower plant in Hurghada, Egypt, integrating simulation, metaheuristic optimization, and artificial intelligence. System Advisor Model (SAM) simulations determine plant performance across 54 parametric Solar Multiple (SM)–TES combinations. The Aquila Optimizer (AO) determined the SM and TES duration minimizing the Levelized Cost of Energy (LCOE), subject to constraints on solar field area, TES capacity, and annual energy, and was benchmarked against the Grey Wolf Optimizer (GWO). An Artificial Neural Network (ANN) surrogate model, trained on AO-derived optimal configurations from seven Red Sea locations, was developed to rapidly predict the optimal solar field area and TES capacity from Direct Normal Irradiance (DNI) and mean ambient temperature. Results indicated that the AO identified an optimal configuration of SM = 2.646 and TES = 9.89 h, yielding an LCOE of 11.18 ¢/kWh, annual electricity generation of 516.22 GWh, and a capacity factor of 55.3%, where AO and GWO produced nearly identical optimal solutions over five independent trials, with GWO slightly more repeatable and AO settling in fewer iterations on average. The ANN model achieved R² values of 0.9987 and 0.9983 for solar-field area and TES capacity, respectively, on the seven training sites, whereas leave-one-out cross-validation gave a mean TES-capacity error of 5.4%; the surrogate is therefore presented as a proof of concept for rapid preliminary design screening that requires more training sites.

## Mobilitet og lønn: Karrieremønstre og lønnsforskjeller blant høyt utdannede i Norge  2015-2024
Historikk-ID: 20709
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 6
Type: ReportBasic
Forfattere: Eirik Øye

Metadata: {"source": "NVA", "id": "01a29e0c4404-021e7961-fabb-451c-8261-6767bbc37b74", "url": "https://api.nva.unit.no/publication/01a29e0c4404-021e7961-fabb-451c-8261-6767bbc37b74", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T13:58:53.700020416Z", "modified": "2026-12-22T14:01:21.760147217Z", "authors": ["Eirik Øye"], "institutions": [{"nb": "Avdeling for nærings- og miljøstatistikk", "en": "Department for business and environmental statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/arbeid-og-lonn/lonn-og-arbeidskraftkostnader/artikler/mobilitet-og-lonn"], "retrieved_via": "published_since"}

Denne rapporten følger 384 755 personer med master- eller doktorgrad registrert i Norge i 2015 gjennom fire tidspunkter frem til 2024.

## Translating climate commitments into practice: the institutionalization of environmental KPIs in Norway’s construction industry
Historikk-ID: 19901
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: AcademicArticle
Forfattere: Anne Sofie Handal Bjelland, Anders-Johan Almås

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253611547", "doi": "10.1080/09613218.2026.2775018", "url": "https://doi.org/10.1080/09613218.2026.2775018", "publication_date": "2026-12-20", "authors": ["Anne Sofie Handal Bjelland", "Anders-Johan Almås"], "institutions": ["Western Norway University of Applied Sciences"], "type": "article", "topics": ["Sustainable Building Design and Assessment", "Sustainability and Climate Change Governance", "Construction Management and Sustainability"], "links": ["https://www.tandfonline.com/doi/pdf/10.1080/09613218.2026.2775018?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/09613218.2026.2775018?needAccess=true"]}
Metadata: {"source": "NVA", "id": "01a29e87f23c-50c6fe9e-2a22-4a41-8ca7-09e395045844", "doi": "10.1080/09613218.2026.2775018", "url": "https://api.nva.unit.no/publication/01a29e87f23c-50c6fe9e-2a22-4a41-8ca7-09e395045844", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "2"}, "created": "2026-12-22T16:13:59.227943049Z", "modified": "2026-12-22T16:16:13.904340276Z", "authors": ["Anne Sofie Handal Bjelland", "Anders-Johan Almås"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}


The building sector is a major contributor to greenhouse gas emissions and resource depletion, 
making it a key arena for sustainability transitions. This study examines how environmental Key 
Performance Indicators (KPIs) become institutionalized in Norway’s construction sector and 
translate climate ambitions into practice. Focusing on Building Energy Performance Assessment 
(BEPA), Whole-Life Carbon Assessment (WLCA), and a Circularity Index, the study adopts a 
longitudinal, multi-source design combining historical document analysis, 146 industry 
statements, 60 podcast interviews, and public hearing responses.
Drawing on institutional and sustainability transition theories, KPI adoption is conceptualized as 
a 
multi-stakeholder process progressing through habitualization, objectification, and 
sedimentation. The findings show that institutionalization is enabled by public governance, 
experimentation, intermediary organizations, certification schemes, and evolving regulation. 
Barriers include industry fragmentation, limited SME capacity, inconsistent methodologies, and 
weak data infrastructures.
The study contributes theoretically by conceptualizing KPIs as governance mechanisms that 
shape sustainability transitions and by identifying intermediary organizations, government 
engagement, and firms’ absorptive capacity as key bridging mechanisms. More broadly, the 
findings demonstrate how coordinated action among public, private, and knowledge-sector 
actors can help translate climate commitments into practice.

## Improving Dementia Diagnostics in a Norwegian Memory Clinic Cohort Using Artificial Intelligence
Historikk-ID: 19945
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: AcademicArticle
Forfattere: Marianne L. Krogstad, Hanneke Frederica Maria Rhodius-Meester, Karin Ester Torun Persson, Oleksandr Frei, Antti Tolonen, Jyrki Lötjönen, Anne-Brita Knapskog

Metadata: {"source": "NVA", "id": "01a29d61955b-90a94b47-e6fe-4cc0-8b71-6aae825b696f", "doi": "10.1002/alz71967_002353", "url": "https://api.nva.unit.no/publication/01a29d61955b-90a94b47-e6fe-4cc0-8b71-6aae825b696f", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:52:27.867177514Z", "modified": "2026-12-22T11:02:36.880459730Z", "authors": ["Marianne L. Krogstad", "Hanneke Frederica Maria Rhodius-Meester", "Karin Ester Torun Persson", "Oleksandr Frei", "Antti Tolonen", "Jyrki Lötjönen", "Anne-Brita Knapskog"], "institutions": [{"nb": "Institutt for klinisk medisin", "en": "Institute of Clinical Medicine"}, {"nb": "Geriatrisk avdeling", "en": "Department of Geriatric Medicine"}, {"nb": "Geriatrisk avdeling", "en": "Department of Geriatric Medicine"}, {"nb": "Vrije Universiteit Amsterdam", "en": "Free University Amsterdam"}, {"nb": "Nasjonalt senter for aldring og helse", "en": "The Norwegian National Centre for Ageing and Health"}, {"nb": "Geriatrisk avdeling", "en": "Department of Geriatric Medicine"}, {"nb": "Klinikk psykisk helse og avhengighet -Stab", "en": "Administration, Division of Mental Health and Addiction"}, {"nb": "Senter for bioinformatikk", "en": "Centre for bioinformatics"}, {"nb": "Combinostics Oy", "en": "Combinostics Oy"}, {"nb": "Combinostics Oy", "en": "Combinostics Oy"}, {"nb": "Geriatrisk avdeling", "en": "Department of Geriatric Medicine"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract Background The rising prevalence of dementia will increase the workload for health care professionals in coming years. Dementia diagnosis remains time‐consuming and challenging, leaving many cases undetected. The need for a timely and accurate diagnosis becomes even more critical with the introduction of disease‐modifying therapies (DMTs). Clinical decision support systems (CDSS), based on artificial intelligence (AI), could aid in these challenges. The primary aim of this study is to enhance the diagnostic accuracy of dementia by validating a clinically feasible AI‐based digital tool in real world data. Methods In this study, a previously developed CDSS, cNeuro®, will be trained and tested to fit Norwegian memory clinic population and its dementia work‐up. The developed CDSS is a multiclass classifier and combines demographics, cognitive tests results, cerebrospinal fluid (CSF) biomarkers, APOE and automatically extracted magnetic resonance investigation (MRI) features. The tool has previously shown to classify accurately controls and various etiologies of dementia in other countries. We performed a retrospective analysis in 1074 participants from The Norwegian registry of Persons Assessed for Cognitive Symptoms (NorCog) and from a healthy control cohort. Results We report the first analysis incorporating automated MRI quantification in this dataset (see Table 1). The tool identified significant differences between controls and several dementia groups. Computed medial temporal atrophy (MTA) scores and global cortical atrophy (GCA) scores, as quantified by cNeuro®, are able to separate controls from Alzheimer’s disease (AD), frontotemporal dementia (FTD), dementia with Lewy bodies (DLB), and vascular dementia (VaD). Computed Fazekas scores differentiated VaD from all other groups. Anterior‐posterior index (APS) identified FTD. Additional analyses are in progress to quantify the contribution of cognitive tests, CSF biomarkers and genetic variants to model performance to evaluate the identification of the diagnostic subtypes. Analyses will be repeated comparing older and younger patients and men and women. Conclusion The CDSS produced robust, automated MRI markers that reliably distinguished healthy controls from major dementia types (AD, FTD, DLB, VaD). These findings suggest that integrating AI‐driven tools into routine dementia work‐ups can accelerate and improve diagnostic precision, facilitating earlier and more appropriate therapeutic decisions.

## «Vi er innvandrere, norsk er ikke vårt morsmål. Vi trenger mer forklaring.» : Utvikling av språk- og fagkompetanse hos voksne innvandrere i helsefagarbeiderutdanningen – et aksjonsforskningsprosjekt
Historikk-ID: 20045
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: DegreePhd
Forfattere: Tove Andersen

Metadata: {"source": "NVA", "id": "01a29cb0d437-5b787bc4-b7e6-4181-804d-960c0bbadf82", "url": "https://api.nva.unit.no/publication/01a29cb0d437-5b787bc4-b7e6-4181-804d-960c0bbadf82", "publication_date": {"year": "2027", "type": "PublicationDate"}, "created": "2026-12-22T07:39:24.087050868Z", "modified": "2026-12-22T07:50:54.240291508Z", "authors": ["Tove Andersen"], "institutions": [{"nb": "Timelønnede LUI", "en": "Part-time lecturer/employee LUI"}], "type": "DegreePhd", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag
Denne doktorgradsavhandlingen undersøker hvordan videregående skole gjennom ulike tilpassinger kan bidra til at voksne, minoritetsspråklige deltakere fullfører og består helsefagarbeiderutdanningen, får et fagbrev og bedrer sine muligheter i yrkeslivet og i samfunnet for øvrig. Studien har hatt en kritisk aksjonsforskningstilnærming og har kombinert utviklingsarbeid og forskning ved en yrkesfaglig videregående skole på Østlandet i Norge. Kunnskapen i prosjektet er utviklet med ønske om å bidra med praksisnære innsikter både overfor praksisfeltet, forskningsfeltet og aktuelle beslutningsmyndigheter. 

Avhandlingens problemstilling er: Hvordan kan videregående skole tilrettelegge for utvikling av tilstrekkelig språk- og fagkompetanse hos voksne innvandrere i helsefagarbeiderutdanningen, og hvordan oppleves og vurderes utdanningsløpet av lærere og deltakere?

Avhandlingen skrives inn i et forskningsfelt som har pekt på utfordringer knyttet til språkkompetanse, finansiering, organisering, samarbeid og lærerkompetanse ved liknende opplæringsløp for voksne. Denne studien bidrar med kunnskapsutvikling om tilrettelegging av opplæring for heterogene deltakergrupper i helsearbeiderfaget og om kompetanseutvikling for lærere rettet mot språklæring i yrkesfag. De teoretiske perspektivene som benyttes i avhandlingen er basert på sosiokulturelle teorier der interaksjon er sentralt. Dette omfatter et helhetlig, økologisk språklæringsperspektiv der integrert språk- og fagopplæring for voksne kombineres med yrkesdidaktiske prinsipper. Gjennom didaktisk relasjonstenkning plasseres både språk- og fagopplæring i en større didaktisk helhet.

Problemstillingen er belyst gjennom aksjonsforskning der didaktiske utprøvinger, observasjoner og samtaler om opplæringsløpet utgjorde kjernen. Aksjonsforskningstilnærmingen i prosjektet er inspirert av pedagogisk og kritisk aksjonsforskning. Som offentlig ph.d.-kandidat ved egen arbeidsplass har jeg hatt en intern forskerrolle.

Avhandlingens artikkel 1 tar utgangspunkt i utfordringer knyttet til læreplanenes og arbeidslivets krav til språkkompetanse for voksne innvandrere i helsefagarbeiderutdanningen. Artikkelen utforsker hvordan integrert språk- og fagopplæring kan bidra til å styrke kompetansen til de voksne innvandrerne og i tillegg hvordan lærernes profesjonskompetanse kan styrkes gjennom aksjonsforskning. Innenfor rammene av et videreutdanningstilbud i yrkespedagogisk utviklingsarbeid underviste og veiledet jeg lærere i deres egne prosjekter der utprøving av didaktiske strategier ved voksenopplæringen var sentralt. Analysen av erfaringsmaterialet indikerer at prinsippet om integrert språk- og fagopplæring har potensial til å styrke deltakernes kompetanse dersom rammene for opplæringen ivaretar deres behov, samtidig som aksjonsforskning kan være en arbeidsform som egner seg for kompetanseheving blant lærere.

Artikkel 2 er en teoretisk-metodologisk drøfting av forskerrollen og kunnskapsutviklingen i hele prosjektet. I artikkelen reflekterer jeg over styrker og utfordringer ved posisjonen som intern, «innfødt» forsker ved egen arbeidsplass og hva slags kunnskap jeg har utviklet gjennom aksjonsforskningsprosjektet. Artikkelen beskriver hvordan kunnskapen er utviklet i parallelle prosesser – for deltakerne, lærerne og meg selv som forsker – og drøfter hvordan erfaringsbasert, immanent kritikk kan benyttes i forsknings- og utviklingsarbeid. Artikkelen argumenterer for at forskning innenfra feltet med utgangspunkt i lokal erfaringskunnskap kan gi helhetlig forståelse og innsikt og samtidig støtte praksisfeltet i utviklingsarbeid rettet mot opplevde utfordringer.

I artikkel 3 undersøker jeg hvordan opplæringsløpet i helsearbeiderfaget for voksne oppleves og vurderes av deltakerne og lærerne samt hvilke krav arbeidslivet stiller til voksne innvandrere som vil bli helsefagarbeidere. Språkkravene som stilles i arbeidslivet, er svært utfordrende å nå for de fleste deltakerne. Artikkelen peker på et misforhold mellom deltakernes læreforutsetninger og rammefaktorene for opplæringen. Gjennom en kritisk tilnærming understreker artikkelen nødvendigheten av tilstrekkelige rammebetingelser og systemisk tilrettelegging dersom de voksne innvandrernes ulike behov skal kunne møtes i opplæringen.

Avhandlingen bidrar med paradigmatiske eksempler på hvordan integrert språk- og yrkesfagopplæring og aksjonsforskningsbasert kompetanseutvikling kan foregå i videregående skole. Innsikter som er utviklet i prosjektet kan danne grunnlag for nye forsknings- og utviklingsarbeider. Studien viser også hvordan innsikter kan utvikles fra en intern forskerposisjon og ses i et kritisk systemperspektiv.


## Model predictive control-based tool for multi-vector renewable energy integration on farms
Historikk-ID: 20591
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: AcademicArticle
Forfattere: M H Abdelrahman, Mohammad Mansouri, Dmytro Ivanko, Peter Helmut Herbert Breuhaus, Y N K Nasr Alarian

Metadata: {"source": "NVA", "id": "01a2a2195942-29ce8e16-04d4-40a6-b8ef-ca2bdddae972", "doi": "10.1088/1742-6596/3355/1/012049", "url": "https://api.nva.unit.no/publication/01a2a2195942-29ce8e16-04d4-40a6-b8ef-ca2bdddae972", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T08:51:39.970918792Z", "modified": "2026-12-23T08:56:16.779958690Z", "authors": ["M H Abdelrahman", "Mohammad Mansouri", "Dmytro Ivanko", "Peter Helmut Herbert Breuhaus", "Y N K Nasr Alarian"], "institutions": [{"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}, {"nb": "Energi og modellering", "en": "Energy and Modelling"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}, {"nb": "Energi og modellering", "en": "Energy and Modelling"}, {"nb": "Energi og modellering", "en": "Energy and Modelling"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Widespread deployment of on-farm multi-vector energy systems is essential for the transition towards sustainable and efficient agriculture. Modelling and simulation tools are crucial for supporting farmers in informed decision-making at both the planning stage and throughout the operational lifetime of renewable energy systems. This article presents models for integrating multi-vector renewable energy systems on farms and a user-friendly web-based tool for practical application by farmers. The developed tool incorporates a wide range of technologies, including solar panels, wind turbines, hydropower, biogas units, wood-chip boilers, and energy storage systems, enabling them to operate as a coordinated system rather than as individual assets. To ensure efficient operation of the integrated energy system, a centralized Economic Model Predictive Control (MPC) framework and optimization function are incorporated into the model. The model and tool were tested using real operational data from a farm in Norway. The resulting energy production was compared with the farm’s energy demand and existing energy production, enabling case-study evaluation of the proposed model and assessment of its suitability for real-world agricultural applications. In addition, an integrated multi-vector configuration capable of meeting the farm’s annual energy demand was identified from multiple modelling-based alternatives.

## Assessment of awareness level towards Industry 4.0 technology in manufacturing industry
Historikk-ID: 20595
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: AcademicArticle
Forfattere: N F Gedefa, Hirpa G. Lemu, T L Woldassilasie

Metadata: {"source": "NVA", "id": "01a2a210701f-ac6ada4d-cf26-45c4-9d57-2135e392f27e", "doi": "10.1088/1742-6596/3355/1/012044", "url": "https://api.nva.unit.no/publication/01a2a210701f-ac6ada4d-cf26-45c4-9d57-2135e392f27e", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T08:41:55.999454619Z", "modified": "2026-12-23T08:46:21.023770708Z", "authors": ["N F Gedefa", "Hirpa G. Lemu", "T L Woldassilasie"], "institutions": [{"nb": "Ambo University"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Ambo University"}, {"nb": "Ambo University"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Fourth Industrial Revolution has recently been aware and occurred in manufacturing sector of high-income countries. However, some low-income countries such as Ethiopian manufacturing awareness level towards Industry 4.0 (I4.0) technology was not known The aims of this research is to assess awareness level towards I4.0 technology in Ethiopian Manufacturing Industry, a case of drinking Water Bottle Companies such as; Ambo Mineral Water Share Company, Top water Ethiopia and Gold Water and Non-alcoholic beverage. The study used both close ended with single and multiple response and open ended questionnaire to collect primary data from the respondents. The collected data was analysed using descriptive statistics using SPSS v27 software. The finding of this study shows that, the case companies knowledge regarding I4.0 concepts and its key technologies was insufficient. About 65 % of participants in this study indicate that the case companies were not aware with I4.0 concepts. Providing training for employee, preparing work shop with different stake holders, expert consultation, linkage with technology provider are the way of I4.0 implementations. The conceptual frame work of critical success factor for I4.0 implementation was developed for future research.

## A balanced approach to oxygen electrodes | Nature Energy
Historikk-ID: 20614
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 5
Type: AcademicArticle
Forfattere: Einar Vøllestad

Metadata: {"source": "NVA", "id": "01a2a1e9b53c-a0964bfd-1684-49c6-820b-4aa2f0c25380", "doi": "10.1038/s41560-026-02056-z", "url": "https://api.nva.unit.no/publication/01a2a1e9b53c-a0964bfd-1684-49c6-820b-4aa2f0c25380", "publication_date": {"month": "05", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-23T07:59:37.788546314Z", "modified": "2026-12-23T08:00:51.134347773Z", "authors": ["Einar Vøllestad"], "institutions": [{"nb": "Bærekraftig energiteknologi", "en": "Sustainable Energy Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://www.nature.com/articles/s41560-026-02056-z"], "retrieved_via": "published_since"}

Although reversible solid oxide cells show promise for clean energy conversion, performance and stability is still limited by their oxygen electrodes. New work demonstrates a design that accelerates oxygen exchange by targeting balanced transport of oxide ions and electrons.

## Operating envelope of a high-speed ammonia-diesel dual direct-injection engine across load conditions: Effects of ammonia energy share and injection timing
Historikk-ID: 9175
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicArticle
Forfattere: Mohammad Mahdi Salahi, Krister Aaen Pedersen, Amin Andwari

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7242157176", "doi": "10.1016/j.applthermaleng.2026.134130", "url": "https://doi.org/10.1016/j.applthermaleng.2026.134130", "publication_date": "2026-12-02", "authors": ["Mohammad Mahdi Salahi", "Krister Aaen Pedersen", "Amin Mahmoudzadeh Andwari"], "institutions": ["Norwegian University of Science and Technology", "SINTEF Energy Research"], "type": "article", "topics": ["Advanced Combustion Engine Technologies", "Biodiesel Production and Applications", "Combustion and flame dynamics"]}
Metadata: {"source": "NVA", "id": "01a29c913b4f-676fac53-a3d1-436d-8e8d-44751f204bc3", "doi": "10.1016/j.applthermaleng.2026.134130", "url": "https://api.nva.unit.no/publication/01a29c913b4f-676fac53-a3d1-436d-8e8d-44751f204bc3", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T07:04:53.327226332Z", "modified": "2026-12-22T07:08:35.057637985Z", "authors": ["Mohammad Mahdi Salahi", "Krister Aaen Pedersen", "Amin Andwari"], "institutions": [{"nb": "Oulun yliopisto", "en": "University of Oulu"}, {"nb": "Energiomstilling", "en": "Energy Transition"}, {"nb": "Institutt for energi- og prosessteknikk", "en": "Department of Energy and Process Engineering"}, {"nb": "Oulun yliopisto", "en": "University of Oulu"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Ammonia-diesel dual direct injection delivers liquid ammonia into the cylinder near top dead center, allowing it to burn in a mixing-controlled mode alongside a diesel pilot. The timing of ammonia injection relative to the pilot is a governing control variable, but its effect, and the ammonia energy share (AES) it can support, are not established across the load range relevant to practical operation. In this work, three fixed loads (nominal overall equivalence ratio 0.30, 0.45 and 0.60) are simulated using a computational fluid dynamics framework with a reduced ammonia/n-heptane mechanism, validated against high-pressure dual-fuel experiments on the same single-cylinder engine. At each load, AES is varied from 15% to 90%, with a diesel-only reference at each load, and ammonia start of injection swept from −25° to 0° CA aTDC. Efficiency, emissions, and a tank-to-wake greenhouse gas metric are mapped across this space, including premixed admission. Injection timing governs performance differently across loads and AES, and the highest ammonia energy share at which a candidate operating condition remains near the non-dominated thermal efficiency–greenhouse gas front rises with load, from 60% at low load to 75% at mid and high load. At mid and high load, best performance occurs when ammonia injection is concurrent with, or shortly before, the diesel pilot. At mid load and 75% AES, concurrent injection reaches about 44.5% indicated thermal efficiency with about 46.5% of CO2-equivalent avoided relative to an energy-equivalent diesel case. At this timing, the simulated ammonia slip is also at its minimum, and NOx falls below the diesel-only reference at the same diesel timing at most conditions. With a suitable injection timing, direct injection gave higher combustion efficiency and thermal efficiency and lower ammonia slip than premixed admission at every load and AES tested. © 2026 The Authors.

## Selection of Motor Drive for Electric Vehicle Applications Using AHP-SAW Based MCDM Approach
Historikk-ID: 19992
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicChapter
Forfattere: Kalkin Loganathan, M K Loganathan, C M Tan, Rohith Krishna C, Josheph Fernando L, Ajit Kumar Verma

Metadata: {"source": "NVA", "id": "01a29d1412d8-4a37a91c-4af8-4113-8337-a46cc23ee161", "doi": "10.1109/parc68365.2026.11453674", "url": "https://api.nva.unit.no/publication/01a29d1412d8-4a37a91c-4af8-4113-8337-a46cc23ee161", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:27:48.184564043Z", "modified": "2026-12-23T08:44:17.729467063Z", "authors": ["Kalkin Loganathan", "M K Loganathan", "C M Tan", "Rohith Krishna C", "Josheph Fernando L", "Ajit Kumar Verma"], "institutions": [{"nb": "India", "en": "India"}, {"nb": "Suresh Gyan Vihar University", "en": "Suresh Gyan Vihar University"}, {"nb": "Chang Gung University"}, {"nb": "India", "en": "India"}, {"nb": "India", "en": "India"}, {"nb": "Inst. for sikkerhet, kjemi-og bioing.fag"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Choosing a suitable motor drive is a critical decision making process in electric vehicle (EV) design, as it substantially affects overall performance, efficiency, and cost. Various motor types such as Brushed DC motors, Brushless DC (BLDC) motors, Switched Reluctance Motors (SRM), Induction Motors (IM), and Permanent Magnet Synchronous Motors (PMSM) are widely considered for EV systems. Each type offers various benefits and limitations with respect to torque, efficiency, power density, control complexity, reliability, and life cycle cost. This paper evaluates and compares these motor drive options based on multiple operational parameters to chose the best alternative for EV applications, using a well- known Multi-Criteria Decision Making (MCDM) approach; AHP-SAW. This research provides a framework for selecting optimal motor drives, supporting informed decision-making in developing efficient and reliable EVs.

## Data-driven performance assessment and forecasting of solar water heaters using artificial intelligence techniques
Historikk-ID: 20558
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicArticle
Forfattere: M Magdy, R A Ibrahim, Mohammad Mansouri, N E Zakzouk

Metadata: {"source": "NVA", "id": "01a2a24893a2-90cf0020-3ea2-4340-8f8d-85b0b55b10da", "doi": "10.1088/1742-6596/3355/1/012055", "url": "https://api.nva.unit.no/publication/01a2a24893a2-90cf0020-3ea2-4340-8f8d-85b0b55b10da", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T09:43:15.106582425Z", "modified": "2026-12-23T12:53:28.308808866Z", "authors": ["M Magdy", "R A Ibrahim", "Mohammad Mansouri", "N E Zakzouk"], "institutions": [{"nb": "Arab Academy for Science, Technology and Maritime Transport (AASTMT)"}, {"nb": "Arab Academy for Science, Technology and Maritime Transport (AASTMT)"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}, {"nb": "Arab Academy for Science, Technology and Maritime Transport (AASTMT)"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Solar water heating systems (SWHS) provide a convenient means of reducing energy consumption for both residential and commercial applications, space conditioning and domestic hot water production. Performance assessment and forecasting of solar heaters are essential for evaluating energy conversion efficiency, identifying performance degradation and predicting future thermal energy availability and required maintenance. However, conventional physics-based assessment may not fully capture the nonlinear and transient behaviour of real solar heaters, motivating the development of data-driven forecasting models which outweigh the former regarding accuracy, flexibility, computational efficiency, and reduced dependence on physical parameters. In this work, a data-driven model for an SWHS is developed, trained and evaluated based on a MATLAB/Simulink model and selected physical response trends. The model was first used to generate 1097 operating points covering a wide range of environmental and operational conditions. These operating points were defined by eight input variables, comprising three meteorological variables and five design and operating variables with collector efficiency selected as the prediction target. Second, several models were created to forecast collector efficiency including, Multiple Linear Regression (MLR), Polynomial Regression (PR), and machine learning (ML) techniques including Support Vector Regression (SVR), Random Forest (RF), Decision Tree (DT), and Extreme Gradient Boosting (XGBoost), in addition to an Artificial Neural Networks (ANN) model. The performance of these methods was analysed using different performance metrics. The results indicated the highest forecasting ability for SVR, followed by ANN, demonstrating the superiority of non-linear ML models in capturing SWH performance characteristics compared to conventional regression models.

## Operational evaluation of a dry-cooler-only heat source mode in a hybrid geothermal energy plant
Historikk-ID: 20583
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicArticle
Forfattere: Fredrik Skaug Fadnes, Mohsen Assadi

Metadata: {"source": "NVA", "id": "01a2a2221b1e-26de68c6-6ed5-4ba7-914a-25647bdd4410", "doi": "10.1088/1742-6596/3355/1/012050", "url": "https://api.nva.unit.no/publication/01a2a2221b1e-26de68c6-6ed5-4ba7-914a-25647bdd4410", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T09:01:13.886807208Z", "modified": "2026-12-23T09:31:33.783475799Z", "authors": ["Fredrik Skaug Fadnes", "Mohsen Assadi"], "institutions": [{"nb": "Norconsult AS"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}, {"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract The new energy plant at the University of Stavanger provides efficient low-temperature heating and intermediate-temperature cooling to the entire campus, using ammonia heat pumps connected to a geothermal borehole field and three dry coolers. Three operating modes were designed for the low-temperature heat supply, including one in which the dry coolers alone serve as the heat source. In practice, this mode caused frequent switching to other modes and was temporarily disabled. This paper evaluates whether the mode has a practical role by combining historical operating data, a controlled test, and a simplified steady-state capacity model. The dry-cooler-only mode is found to be physically feasible only in a narrow operating window that is already covered by the combined-source mode, and the analysis also identifies a potential for additional borehole charging during periods of high ambient temperature. The work illustrates how simple models can support the development of robust control strategies during design and subsequently be refined using operational data.

## Ethics in a Black Box? Artificial Intelligence in Research and Ethics
Historikk-ID: 20625
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicChapter
Forfattere: Fred Espen Benth

Metadata: {"source": "NVA", "id": "01a2a1c75704-5d0061e6-d0a9-400d-9cde-8d033bea5d94", "doi": "10.23865/cdf.297.ch3", "url": "https://api.nva.unit.no/publication/01a2a1c75704-5d0061e6-d0a9-400d-9cde-8d033bea5d94", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-23T07:22:05.444175919Z", "modified": "2026-12-23T07:26:52.403020347Z", "authors": ["Fred Espen Benth"], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This paper reflects on the ethical challenges of integrating artificial intelligence into scientific research, focusing specifically on replicability and explainability within deep learning and large language models. Referencing European ethical frameworks, numerical weather prediction and generative AI, assistants are used as cases to examine the current scientific transition to “black box” machine learning models. A central concern is the shift in scientific methodology: while classical models rely on physical laws, modern machine learning systems are often trained directly on data only. The paper highlights how the inherent randomness in AI training – and the stochastic nature of responses from large language models – may create challenges to replicability. Furthermore, while machine learning approaches can offer superior predictive performance, they often lack causal reasoning and thus explainability. The article argues for a critical, knowledge-based approach to ensure that artificial intelligence is a reliable tool for scientific understanding.

## Research Ethics, Telos, and Generative AI: Science in the Shadow of Academic Capitalism
Historikk-ID: 20684
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicChapter
Forfattere: Virginia Conde

Metadata: {"source": "NVA", "id": "01a29eb1ffff-eec31eb7-a543-49d6-8bc4-0a6639494c23", "doi": "10.23865/cdf.297.ch1", "url": "https://api.nva.unit.no/publication/01a29eb1ffff-eec31eb7-a543-49d6-8bc4-0a6639494c23", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T16:59:55.263655468Z", "modified": "2026-12-22T17:05:39.746430097Z", "authors": ["Virginia Conde"], "institutions": [{"nb": "Seksjon for forskningsferdigheter og litteratursøk", "en": "Section for Research Skills and Literature Searching"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

In this paper, I will argue that the widespread and rapid adoption of a productivity-enhancing technology such as generative artificial intelligence (GenAI) in academia has its roots in the quantification of scientific efficiency and productivity. Far from aligning with the core telos of science as the pursuit of truth, this adoption supports the goals of institutions that have high stakes (financial or otherwise) in the currently imperative economies of knowledge. Furthermore, I will argue that to understand the implications of this conceptual and pragmatic shift in the scientific enterprise, we have to consider three main themes: 1) the core purpose of science (telos of science), 2) the role of research ethics as supporting the primary telos of science, and as a set of principles to ensure its upholding, and 3) the system of academic capitalism in which science is currently being performed, in which behaviours that seem to exist in direct tension to the telos of science (such as questionable research practices) are reinforced within a gamified system of quantitative metrics in the name of progress and innovation.

## The impedance of a charged flat-plate electric double-layer capacitor
Historikk-ID: 20717
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 4
Type: AcademicArticle
Forfattere: Adrian Usler, David Fertig, Mathijs Adriaan Janssen

Metadata: {"source": "NVA", "id": "01a29e047d41-2a5038f4-d618-4a44-9e61-24b3e4b0b768", "doi": "10.48550/arxiv.2606.21980", "url": "https://api.nva.unit.no/publication/01a29e047d41-2a5038f4-d618-4a44-9e61-24b3e4b0b768", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T13:50:24.065606261Z", "modified": "2026-12-22T14:09:21.879383998Z", "authors": ["Adrian Usler", "David Fertig", "Mathijs Adriaan Janssen"], "institutions": [{"nb": "Institutt for fysikk", "en": "Department of Physics"}, {"nb": "Institutt for fysikk", "en": "Department of Physics"}, {"nb": "Institutt for fysikk", "en": "Department of Physics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

We determine the impedance of a flat-plate electric double-layer (EDL) capacitor through finite element method simulations and through asymptotic analysis of the modified Poisson−Nernst−Planck equations. Previous work found a slanted line in Nyquist plots of the impedance if the capacitor was biased by a voltage, Ubias≠0, or if the cation and anion diffusion coefficients differed, D−≠D+. Here, by inspecting the concentration perturbations, we find that the slanted line is in both cases related to ambipolar salt diffusion. Our asymptotic analysis for thin EDLs yields an analytical expression for the system's impedance, with an exact equivalent circuit representation containing Warburg open and short impedances. From the Warburg impedances' prefactors follow exact expressions for the width of the slanted line in terms of the ambipolar diffusion timescale, the chemical capacitance of the bulk electrolyte, and the differential charge efficiency of the EDLs. These relations explain why the width of the slanted line saturates at large biases, why it vanishes for large ion packing fractions, and how the closed system's overall capacitance is limited by its finite amount of ions. In this way, our work disproves previous claims that 1) the width Rsl of the slanted-line region represents an EDL resistance; and 2) the slope ksl of the slanted line is a measure of the ratio of the diffusion and charging time scales, τdiff/τc.

## The Mind of Jesus: Reception and Generation of Parables through Artificial Intelligence
Historikk-ID: 19735
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicChapter
Forfattere: Justin David Strong

Metadata: {"source": "NVA", "id": "019f94a863bc-06d6e197-6f2b-4239-820f-bbafe833da67", "doi": "10.1515/9783111429434-013", "url": "https://api.nva.unit.no/publication/019f94a863bc-06d6e197-6f2b-4239-820f-bbafe833da67", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-07-24T15:04:51.388194508Z", "modified": "2026-12-21T12:09:31.653199866Z", "authors": ["Justin David Strong"], "institutions": [{"nb": "University of Pretoria", "en": "University of Pretoria"}, {"nb": "MF vitenskapelig høyskole for teologi, religion og samfunn", "en": "MF Norwegian School of Theology, Religion and Society"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "modified_since"}
Metadata: {"source": "NVA", "id": "01a2a0f153c6-719b5c42-fd98-47d2-b5e5-2ced37502b7e", "url": "https://api.nva.unit.no/publication/01a2a0f153c6-719b5c42-fd98-47d2-b5e5-2ced37502b7e", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "8"}, "created": "2026-12-23T03:28:19.910700635Z", "modified": "2026-12-23T03:29:47.620120589Z", "authors": ["Justin David Strong"], "institutions": [{"nb": "MF vitenskapelig høyskole", "en": "MF Norwegian School of Theology, Religion and Society"}], "type": "ConferenceLecture", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Digitalisering, sosial kapital og frivillig engasjement
Historikk-ID: 19930
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: ReportResearch
Forfattere: Jon Kåre Skiple, Ivar Eimhjellen

Metadata: {"source": "NVA", "id": "01a29d819597-f0f95ad3-a3dd-41a8-9666-608b936443f9", "url": "https://api.nva.unit.no/publication/01a29d819597-f0f95ad3-a3dd-41a8-9666-608b936443f9", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T11:27:25.065042879Z", "modified": "2026-12-22T11:31:32.587222866Z", "authors": ["Jon Kåre Skiple", "Ivar Eimhjellen"], "institutions": [{"nb": "Demokrati og samfunn", "en": "Democracy and Society"}, {"nb": "Senter for forskning på sivilsamfunn og frivillig sektor", "en": "Centre for Research on Civil Society and the Voluntary Sector"}, {"nb": "Demokrati og samfunn", "en": "Democracy and Society"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

I denne rapporten har vi analysert tverrsnittsdata frå spørjeundersøkingar frå 2016, 2018 og 2025 for å undersøke fire overordna forskingsspørsmål: 

1. Har omfanget av fysisk og digitalt frivillig arbeid endra seg over tid?
2. Korleis varierer omfanget av digitalt frivillig arbeid i ulike typar organisasjonar?
3. Korleis skil sosiale ulikskapsmønster seg i digitalt og fysisk frivillig arbeid?
4. Korleis varierer omfanget av digitalt og fysisk frivillig arbeid med omfanget av digital og fysisk sosial kapital?

Resultata frå analysane viser at det er ei gradvis aukande digitalisering av det frivillige arbeidet, der etablerte mønster for sosial ulikskap ser ut til å bli forsterka. Samtidig er det mykje frivillig arbeid som ikkje kan digitaliserast. Vi finn også ein viss samvariasjon mellom fysisk sosial kapital og kombinasjonar av fysiske og digitale frivillige arbeidsformer. Funna i rapporten kan forståast i lys av teorien om «mediatization» der det er ei tett samanveving og gjensidig avhengigheit mellom digital kommunikasjonsteknologi og frivilliglivet: Grensene mellom digitalt og fysisk frivillig arbeid – det medierte og det ikkjemedierte – er diffuse fordi begge delar ofte skjer i kombinasjon

## From Models to Meaning - Understanding the Human Dimensions of Optimization in Energy System Modelling Through Autoethnography
Historikk-ID: 19988
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicChapter
Forfattere: Chiara Bordin

Metadata: {"source": "NVA", "id": "01a29d18ee01-90f52917-ab25-46ae-9c2e-5c57968979fb", "doi": "10.1007/978-3-032-19134-2_22", "url": "https://api.nva.unit.no/publication/01a29d18ee01-90f52917-ab25-46ae-9c2e-5c57968979fb", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:33:06.433273837Z", "modified": "2026-12-22T09:36:24.049150391Z", "authors": ["Chiara Bordin"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## 2026 IEEE 4th International Conference on Power Electronics &amp;amp; IoT Applications in Renewable Energy and its Control (PARC)
Historikk-ID: 19994
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: BookAnthology
Forfattere: IEEE

Metadata: {"source": "NVA", "id": "01a29d12d6ba-b847357c-25ae-4248-b55a-436232449212", "doi": "10.1109/parc68365.2026", "url": "https://api.nva.unit.no/publication/01a29d12d6ba-b847357c-25ae-4248-b55a-436232449212", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:26:27.258241705Z", "modified": "2026-12-22T09:27:31.265832890Z", "authors": ["IEEE"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Operational early-warning forecasts of aquaculture water quality: Interpretable ML for TDS under walk-forward validation
Historikk-ID: 20003
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicArticle
Forfattere: Md. Abdullah Al Mamun Hridoy, Matteo Bodini, Munshaibur Rahman Mahin, Petra Schneider, Paolo Pastorino, Chiara Bordin, Md. Abdullah Al Mamun, Leonardo Goliatt

Metadata: {"source": "NVA", "id": "01a29d0b7fa4-bfa38f6c-e1a1-4294-b548-184b663a5571", "doi": "10.1016/j.ecoinf.2026.103804", "url": "https://api.nva.unit.no/publication/01a29d0b7fa4-bfa38f6c-e1a1-4294-b548-184b663a5571", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:18:26.211998727Z", "modified": "2026-12-22T10:03:13.834293574Z", "authors": ["Md. Abdullah Al Mamun Hridoy", "Matteo Bodini", "Munshaibur Rahman Mahin", "Petra Schneider", "Paolo Pastorino", "Chiara Bordin", "Md. Abdullah Al Mamun", "Leonardo Goliatt"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Simulation and field validation of Volt-VAr optimization
Historikk-ID: 20011
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicArticle
Forfattere: Karoline Ingebrigtsen, Chiara Bordin, Matteo Chiesa, Sigurd Bakkejord

Metadata: {"source": "NVA", "id": "01a29d06bc70-bf06b749-a02b-4430-b85f-5b004d461d7d", "doi": "10.1007/s42452-026-09503-2", "url": "https://api.nva.unit.no/publication/01a29d06bc70-bf06b749-a02b-4430-b85f-5b004d461d7d", "publication_date": {"month": "9", "year": "2026", "type": "PublicationDate", "day": "11"}, "created": "2026-12-22T09:13:14.096197341Z", "modified": "2026-12-22T10:01:05.480579071Z", "authors": ["Karoline Ingebrigtsen", "Chiara Bordin", "Matteo Chiesa", "Sigurd Bakkejord"], "institutions": [{"nb": "Institutt for fysikk og teknologi", "en": "Department of Physics and Technology"}, {"nb": "Institutt for informatikk", "en": "Department of Computer Science"}, {"nb": "Institutt for fysikk og teknologi", "en": "Department of Physics and Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract The transition to renewable energy introduces significant voltage regulation challenges, particularly in radial feeders. While inverter-based Volt-VAr control offers a solution, standardised settings like IEEE 1547 often fail to address feeder-specific dynamics under high load or low generation conditions, leading to voltage compliance issues. This study presents a framework for tuning inverter Volt-VAr control, tailored to renewable-powered distribution networks. The framework integrates expert knowledge from the local distribution system operator, an existing optimization model for Volt-VAr curve tuning and a newly developed feeder-specific power flow model, using real operational data from a 22 kV radial feeder in Northern Norway supplying an industrial community. Simulations show that the proposed framework for Volt-VAr tuning restored voltage compliance for 153 out of 168 h in a worst-case scenario, compared to only 1 h with no control and under IEEE 1547 settings. Field-informed validation show that in simulations the BESS overcompensate the voltage regulation compared to field measurements, while the reactive power response temporal trends are reproduced. Discrepancies are due to simplified modelling and limited data availability. Additionally, the study highlights the need for coordinated control strategies in feeders with multiple reactive power sources, as uncoordinated responses can undermine regulation. The framework also supports planning decisions, as a long-term analysis reveals that 4 MVAr of inverter reactive power capacity is required in a 2030 industry-growth scenario. This work provides a reproducible and practical framework for improving voltage regulation while deferring costly infrastructure upgrades.

## Analysis of CO₂Release Incidents and Fire Extinguishing Systems: a Bow-Tie approach Developed through Database Investigation
Historikk-ID: 20049
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicArticle
Forfattere: Leonardo Giannini, Helene Berntsen Auflem, Marta Bucelli

Metadata: {"source": "NVA", "id": "01a29c96fcef-f9561656-9a86-480a-bfe4-48ba68754847", "url": "https://api.nva.unit.no/publication/01a29c96fcef-f9561656-9a86-480a-bfe4-48ba68754847", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T07:11:10.575828816Z", "modified": "2026-12-22T09:49:04.554335677Z", "authors": ["Leonardo Giannini", "Helene Berntsen Auflem", "Marta Bucelli"], "institutions": [{"nb": "Energiomstilling", "en": "Energy Transition"}, {"nb": "Energiomstilling", "en": "Energy Transition"}, {"nb": "Energiomstilling", "en": "Energy Transition"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The recent increasing interest in CO2 handling, storage and transport highlights the necessity of developing safety guidelines tailored to the properties and characteristics of CO2. Specific applications of CO2 technology involve fire-suppression systems, typically implemented aboard ships, commercial facilities and industries in general for their effectiveness in extinguishing electric and chemical fires. However, CO₂ accidental releases can pose additional hazards – especially in confined environments or where CO2 can accumulate potentially leading to asphyxiation due to oxygen displacement. Thus, this study focuses on such release incidents, with a specific focus on events related to CO2-based fire extinguishing technologies. Rooted in the screening of various databases – which include information on large scale CO2 releases – this study classifies the dataset by failure mode, equipment type, and consequence severity, showing a significant occurrence of events connected to unintentional activations and failure/malfunction of components within fire-suppressing systems, potentially leading to unwanted CO2 discharges and hazardous events. A representative bow-tie model for CO2 release scenarios is developed to capture the key causes, the intermediate events leading to the accidental scenario and the following consequences, mainly in terms of injuries and casualties. The bow-tie model is developed through an analysis of the documented accidents, providing a basis to discuss the identified safety concerns. Special focus is given to accidents triggered by human errors, incorrect operations and unintended activations. Results highlight failure modes, contributing factors, and a considerable risk of injuries/casualties associated with the analyzed events. Through a structured overview of CO2 release risks connected to fire extinguishing systems, the outcome of this study supports improvement of design, operation, and maintenance practices. © 2026, National Technical University of Athens. All rights reserved.

## AI and Renewable Energy Storage Synergy : Fundamentals and Applications
Historikk-ID: 20516
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: BookAnthology
Forfattere: Naveed Ahmed, Mumtaz A. Qaisrani

Metadata: {"source": "NVA", "id": "01a2a2acf8cf-5c51a343-b647-4427-9e54-fa400f93cac8", "doi": "10.1201/9781003516132", "url": "https://api.nva.unit.no/publication/01a2a2acf8cf-5c51a343-b647-4427-9e54-fa400f93cac8", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T11:32:54.603833176Z", "modified": "2026-12-23T11:39:40.689355381Z", "authors": ["Naveed Ahmed", "Mumtaz A. Qaisrani"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Bird–aquaculture interactions along the Norwegian coast: first records of bird mortality and suspected salmon depredation
Historikk-ID: 20592
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicArticle
Forfattere: Fredrik Staven, Pierre Blévin

Metadata: {"source": "NVA", "id": "01a2a218dcb6-8213625b-846c-42ef-927b-e7c8e8097fe8", "doi": "10.1016/j.aquaculture.2026.744834", "url": "https://api.nva.unit.no/publication/01a2a218dcb6-8213625b-846c-42ef-927b-e7c8e8097fe8", "publication_date": {"month": "3", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T08:51:08.085974667Z", "modified": "2026-12-23T08:54:26.864172075Z", "authors": ["Fredrik Staven", "Pierre Blévin"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Laboratorieanalyser
Historikk-ID: 20621
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: NonFictionChapter
Forfattere: Jens Vikse, Livia Bajelan, Bente Fjeld, Erik Pareli Wåland, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1da49a8-732607c8-3678-49fc-ba87-59409e36247e", "url": "https://api.nva.unit.no/publication/01a2a1da49a8-732607c8-3678-49fc-ba87-59409e36247e", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T07:42:47.194975950Z", "modified": "2026-12-23T07:50:21.643693658Z", "authors": ["Jens Vikse", "Livia Bajelan", "Bente Fjeld", "Erik Pareli Wåland", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avdeling for immunologi og transfusjonmedisin", "en": "Department of Immunology"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Kontrollmåling av vegtrafikkstøy fra Rv.706,  Bratsbergkrysset etter ombygging og tiltak
Historikk-ID: 20701
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: ReportResearch
Forfattere: Truls Svenn Berge

Metadata: {"source": "NVA", "id": "01a29e18047e-d0b4c7a6-125e-42f3-bb73-8e51cee32159", "url": "https://api.nva.unit.no/publication/01a29e18047e-d0b4c7a6-125e-42f3-bb73-8e51cee32159", "publication_date": {"year": "1998", "type": "PublicationDate"}, "created": "2026-12-22T14:11:43.870444824Z", "modified": "2026-12-22T14:27:50.925611686Z", "authors": ["Truls Svenn Berge"], "institutions": [{"nb": "Sustainable Communication Technologies", "en": "Sustainable Communication Technologies"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Det er målt utvendig og innvendig støynivå på 4 boliger i Birkebeinerveién og utvendig på en bolig i 
Klæbuveien, med formål å kontrollere støynivå etter ombygging av Bratsbergkrysset på Rv.706 
(Omkjøringsveien).
Målingene viser at støynivået foran fasade for de målte boligene med dagens trafikk ligger i området 
50-55 dB(A) for l.etg. og 55-60 dB(A) for 2.etg.
Innvendig nivå ligger i området 25-30 dB(A), med en fasadeisolasjon bedre enn 25 dB(A):

## When Is Redundancy Worth Its Cost? Resource-Resilience Trade-offs in Service Function Chain Protection
Historikk-ID: 20729
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 3
Type: AcademicArticle
Forfattere: Trond Vatten, Malin Raanes Ludvigsen, Henny Løfqvist, Poul Einar Heegaard

Metadata: {"source": "NVA", "id": "01a29de570ad-715f98c0-6eeb-4348-9568-572d35e8845c", "doi": "10.23919/cnsm71600.2026.11814875", "url": "https://api.nva.unit.no/publication/01a29de570ad-715f98c0-6eeb-4348-9568-572d35e8845c", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T13:16:29.228874133Z", "modified": "2026-12-22T13:30:10.496182791Z", "authors": ["Trond Vatten", "Malin Raanes Ludvigsen", "Henny Løfqvist", "Poul Einar Heegaard"], "institutions": [{"nb": "Institutt for informasjonssikkerhet og kommunikasjonsteknologi", "en": "Department of Information Security and Communication Technology"}, {"nb": "Institutt for informasjonssikkerhet og kommunikasjonsteknologi", "en": "Department of Information Security and Communication Technology"}, {"nb": "Institutt for informasjonssikkerhet og kommunikasjonsteknologi", "en": "Department of Information Security and Communication Technology"}, {"nb": "Institutt for informasjonssikkerhet og kommunikasjonsteknologi", "en": "Department of Information Security and Communication Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Embedding a Service Function Chain (SFC) means placing an ordered sequence of virtual network functions on servers and routing traffic between them. A backup can keep the service running after a failure, but reserves compute and bandwidth that could serve other requests. We study when this gain justifies its resource cost. Our main contribution is a planning framework that compares the availability gained from backup with the capacity it reserves, while accounting for failures shared by the primary and backup. It uses structure functions to represent when each complete plan works and selects plans within CPU and bandwidth limits. We compare using a primary alone, selecting primary and backup separately or jointly, and sharing backup capacity. Experiments on public backbone graphs with synthetic capacities, component availabilities, and requests show how the preferred approach changes with the required availability. At the studied baseline requirements, adding backup after choosing the primary serves the most requests at their required availability. Under stricter requirements, choosing the pair jointly serves more such requests with less reserved capacity than choosing them separately. Redundancy decisions should therefore consider required availability, available capacity, and failures that could disable both primary and backup.

## Talentutvikling i breddeklubb: ett guttelag – åtte proffkontrakter
Historikk-ID: 20009
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicChapter
Forfattere: Dag Vidar Hanstad

Metadata: {"source": "NVA", "id": "01a29d07fc70-242dc69e-e01f-41d6-8fae-c56e48b2ee20", "doi": "10.23865/cdf.282.ch6", "url": "https://api.nva.unit.no/publication/01a29d07fc70-242dc69e-e01f-41d6-8fae-c56e48b2ee20", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:14:36.016499427Z", "modified": "2026-12-22T09:15:50.904138525Z", "authors": ["Dag Vidar Hanstad"], "institutions": [{"nb": "Institutt for idrett og samfunnsvitenskap", "en": "Department of Sport and Social Sciences"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter examines the success factors behind the talent development of a youth team for boys at a grassroots club in Norway. Ten years after the team started in 2015 at thirteen year, eight of the sixteen players had signed professional contracts, and five had represented Norwegian national teams (U15–Senior A). The holistic and ecological approach, inspired by Bronfenbrenner’s (1979, 2004) ecological model, is used to understand the factors that contributed to this success. The Athletic Talent Development Environment (ATDE) encompasses structural components that surround the athletes. At the micro-level, findings show that two coaches, a private football academy, and teammates were central actors. The team had limited or no access to expertise in the form of physical coaches, a goalkeeper coach, and medical staff, which is common in higher-level clubs. At the macro-level, socio-economic conditions were important. Regarding the environmental success factors (ESF), preconditions included challenging factors such as poor club economy and lack of facilities, but this was resolved by the families (economy) and players (creativity to find places to play football). The process was characterized by extensive and varied training in different forms. The players took ownership of their development and often trained together outside of organized sessions. This contributed to a strong organizational culture with camaraderie, a will to win, and a sense of responsibility. However, the tough tone from demanding coaches and between the players did not always contribute to joy.

## Digital Twin Solutions for Heat Storage Applications
Historikk-ID: 20509
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicChapter
Forfattere: Ahmad Jamil

Metadata: {"source": "NVA", "id": "01a2a2b3b30c-6cab9645-afbc-483e-8065-aae65631d076", "doi": "10.1201/9781003516132-7", "url": "https://api.nva.unit.no/publication/01a2a2b3b30c-6cab9645-afbc-483e-8065-aae65631d076", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T11:40:15.500760119Z", "modified": "2026-12-23T11:44:10.869631842Z", "authors": ["Ahmad Jamil"], "institutions": [{"nb": "Institutt for energi- og petroleumsteknologi", "en": "Department of Energy and Petroleum Engineering"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter introduces the concept of the digital twin at a foundational level to address common ambiguities and misconceptions surrounding the term. It aims to help readers not only understand what a digital twin is, but also how to systematically approach its development. The focus is on establishing a clear, technology-agnostic framework that guides the creation of effective digital twins. By prioritizing conceptual understanding over specific tools or platforms, this chapter provides core guidelines that can be applied across various domains. These principles are then demonstrated through a case study involving the development of a digital twin for a laboratory-scale packed-bed thermal energy storage system. The case study illustrates how the proposed guidelines can be practically implemented, and maps them to a more complex, technology-specific digital twin developed in the original study - highlighting the adaptability and robustness of the framework.

## Structural Integrity of Flange Connection in Onshore Wind Turbine Towers
Historikk-ID: 20518
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicChapter
Forfattere: Elin Herredsvela, Stig Roar Lyse Rødne, Sudath C. Siriwardane , Fredrik Bjørheim

Metadata: {"source": "NVA", "id": "01a2a2a59c19-95e4532e-7cc1-4dc5-80b3-c5ca86078ccc", "doi": "10.1007/978-3-032-19744-3_36", "url": "https://api.nva.unit.no/publication/01a2a2a59c19-95e4532e-7cc1-4dc5-80b3-c5ca86078ccc", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T11:24:52.121448047Z", "modified": "2026-12-23T11:29:16.920812225Z", "authors": ["Elin Herredsvela", "Stig Roar Lyse Rødne", "Sudath C. Siriwardane ", "Fredrik Bjørheim"], "institutions": [{"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Premature bolt failure on onshore wind turbine towers is a major issue that compromises field operation safety. This article examines the structural integrity of 32CrB4 steel M56 high strength grade 10.9 bolts used for flange connection of wind turbine towers. Mechanical properties, chemical composition and microstructure were comprehensively investigated for three failure bolts from a wind turbine in Scandinavia. Mechanical testing was employed to determine the mechanical properties such as strength and ductility, of the bolts. Analysis of the chemical composition conducted with scanning electron microscopy (SEM) and energy dispersive spectroscopy, revealed elemental distributions that could influence material behaviour. Defects and inconsistencies in the material were investigated using optical microscopy, SEM, and electron backscatter diffraction. This showed that while the bolts met their mechanical requirements, evidence of hydrogen embrittlement was observed. These included intergranular cracking near the edges of the fracture surface on all three bolts. Additionally, the variations in size and distribution of gaps indicated material weakness. Despite these findings, the exact causes of bolt failure could not be conclusively identified due to data limitations and the complex interaction of failure mechanisms. This study underscores the need for further research in this area to fully understand all factors affecting the fracture in these bolts. The insights presented can support interesting parties in the wind turbine industry in developing more effective maintenance strategies, ultimately enhancing reliability of wind turbine operation. 

## Opphoping av fattigdomsproblem: Resultat frå Levekårsundersøkinga EU-SILC
Historikk-ID: 20716
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: ReportBasic
Forfattere: Ingrid Haugland, Håvard Bergesen Dalen

Metadata: {"source": "NVA", "id": "01a29e05167e-60af9e28-89b4-45ee-8d5b-a63f665984ac", "url": "https://api.nva.unit.no/publication/01a29e05167e-60af9e28-89b4-45ee-8d5b-a63f665984ac", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-22T13:51:03.294766816Z", "modified": "2026-12-22T13:56:43.376968326Z", "authors": ["Ingrid Haugland", "Håvard Bergesen Dalen"], "institutions": [{"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}, {"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/sosiale-forhold-og-kriminalitet/levekar/artikler/opphoping-av-fattigdomsproblem"], "retrieved_via": "published_since"}

Resultat frå Levekårsundersøkinga EU-SILC 2025 viser at ein betydeleg del av befolkninga opplever opphoping av fattigdomsproblem. Dette i form av betalingsvanskar og manglande økonomisk evne til å skaffe seg materielle og sosiale gode.

## Minimal Scenario-Based Uncertainty Representation for Optimal Sizing of Isolated Power Systems
Historikk-ID: 20992
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicArticle
Forfattere: Niccolo Andreetta, Spyridon Chapaloglou, Elisabetta Tedeschi

Metadata: {"source": "NVA", "id": "01a2a6f20203-d0455db7-b29b-4bcf-828c-d89b57188a66", "doi": "10.1109/eeeic/icpseurope69405.2026.11840988", "url": "https://api.nva.unit.no/publication/01a2a6f20203-d0455db7-b29b-4bcf-828c-d89b57188a66", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T07:26:47.810987014Z", "modified": "2026-12-24T07:36:30.179151871Z", "authors": ["Niccolo Andreetta", "Spyridon Chapaloglou", "Elisabetta Tedeschi"], "institutions": [{"nb": "Institutt for elektrisk energi", "en": "Department of Electric Energy"}, {"nb": "Institutt for elektrisk energi", "en": "Department of Electric Energy"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

A recent opportunity in the energy transition of Isolated Power Systems (IPSs) is the integration of Renewable Energy Sources (RESs), such as Wind Turbines (WTs), Photo-Voltaic Panels (PVs), and Wave Energy Converters (WECs), combined with Battery Energy Storage System (BESS), partially replacing conventional Fuel Based Generators (FBGs). The techno-economic feasibility of this process is enabled by optimization models capable of determining the size of generation and storage assets. These models typically rely on historical time series of load and renewable resource availability. However, when considering uncertainty in the operating conditions, the problem complexity can grow significantly and quickly become practically unsolvable. Therefore, methods to reduce the problem size while preserving the features of the original datasets are essential. This paper presents a data-driven approach that, starting from an input dataset, first generates time series of load and renewable production, and then reduces them to a small number of scenarios with minimum information loss. A cost-function stability criterion is used to determine the minimum number of scenarios required to reproduce the full dataset adequately. In the selected IPS test case, results show that 30 scenarios are sufficient to capture the impact of uncertainty on the objective value, while limiting unmet energy due to the necessary information loss to only 1.5% of the total load consumption.

## SIANs usynlige støttespillere
Historikk-ID: 21031
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicChapter
Forfattere: Anders Ravik Jupskås, Hans Peter Tranøy

Metadata: {"source": "NVA", "id": "01a2a4bbd5a3-4ebe13de-d380-4d9e-8597-9caa0bfd75d3", "doi": "https://www.scup.com/doi/10.18261/9788294167333-26-07", "url": "https://api.nva.unit.no/publication/01a2a4bbd5a3-4ebe13de-d380-4d9e-8597-9caa0bfd75d3", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-23T21:08:23.071415163Z", "modified": "2026-12-23T21:13:18.967291409Z", "authors": ["Anders Ravik Jupskås", "Hans Peter Tranøy"], "institutions": [{"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Kapittelet presenterer funn fra en spørreundersøkelse blant 184 medlemmer av Stopp islamiseringen av Norge (SIAN), Norges mest sentrale muslimfiendtlige bevegelse i perioden etter terrorangrepet 22. juli 2011. Undersøkelsen gjør det mulig å tegne et mer representativt bilde av medlemmenes sosiale bakgrunn, politiske orientering og motivasjoner enn studier av de mest synlige aktivistene. Medlemmene av SIAN skiller seg fra stereotype forestillinger om høyreekstreme som unge menn fra lavere sosiale lag: De er gjennomgående eldre, ressurssterke og sosialt integrerte, uten en klar yrkesmessig eller geografisk profil. Politisk er de solid forankret på ytre høyre fløy, med sterk vekt på nasjonalisme, motstand mot islam og muslimsk innvandring samt skepsis til EU. De uttrykker omfattende mistillit til sentrale liberaldemokratiske institusjoner som regjering, storting, medier, rettsvesen, politi og akademia, og deler kjerneelementer i ytre høyre-ideologi: ekskluderende nasjonalisme, autoritære holdninger og populisme. Rekrutteringen til SIAN skjer primært gjennom medieeksponering og nettaktivisme, ikke via sosiale nettverk eller lokal forankring, og medlemskapet er først og fremst drevet av ideologisk fellesskap fremfor behov for sosial tilhørighet. Medlemmene opplever ytringsfriheten som under press og ser SIAN som en arena hvor de kan uttrykke kontroversielle synspunkter og forsøke å påvirke samfunnsutviklingen, særlig gjennom digital aktivisme. Organisasjonen fremstår dermed som marginal i gatebildet, men ikke som sosialt marginalisert, og dens budskap har fortsatt betydelig resonans i befolkningen. Dette tyder på at noe av tankegodset bak 22. juli-angrepet fortsatt har fotfeste og legitimitet i Norge, og at det norske samfunnet ikke har tatt et reelt oppgjør med disse holdningene.

## Complexity, Risk, and Resilience in Circular Supply Chains: A Systematic Literature Review
Historikk-ID: 21256
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 2
Type: AcademicArticle
Forfattere: Simbarashe Muparangi, Terje Andersen

Metadata: {"source": "NVA", "id": "01a2aa376f36-e09851ba-e740-4c40-bcc4-0bbe3b064725", "doi": "10.55845/joce-2026-41315", "url": "https://api.nva.unit.no/publication/01a2aa376f36-e09851ba-e740-4c40-bcc4-0bbe3b064725", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-24T22:41:29.398616784Z", "modified": "2026-12-24T22:55:00.258522237Z", "authors": ["Simbarashe Muparangi", "Terje Andersen"], "institutions": [{"nb": "Avdeling for logistikk", "en": "Faculty of Logistics"}, {"nb": "Avdeling for logistikk", "en": "Faculty of Logistics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The adoption of Circular Economy is increasingly promoted as a sustainable alternative to traditional linear supply chains. The popularity of the concept is based on its effectiveness in reducing the consumption of virgin resources by keeping materials in circulation. However, the transition to circular economy introduces new challenges and complexity, resulting in risk exposure. This in turn requires resilience strategies for adaptation and viability. This study conducts a systematic literature review of 55 peer-reviewed articles using PRISMA approach. Relevant studies were systematically retrieved from Scopus and Web of Science databases, covering the period 2013–2025, and analyzed through a combination of frequency analysis and thematic coding in MAXQDA. Through this review, authors identify complexity as a source of risks in circular supply chains. The implementation of circular economy strategies is associated with complexities related to product characteristics, consumer needs, and emerging technologies.  These complexities, in turn, generate risks which affect the implementation of circular economy. Furthermore, resilience strategies provide more mitigation against circular supply chain risks. This study contributes to theory by proposing an integrative framework that explains the sources and management of risks in circular supply chains. The study calls for future research to explore the impact of resilience strategies on the management of risks and complexity.

## Emergence of Extended-Spectrum Beta-Lactamase-Producing Haemophilus influenzae in Sweden: First Reported Strain Outside Portugal
Historikk-ID: 9305
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Dagfinn Skaare, Māra Saule, Nermin Zecic, Ola Bjørang, Erika Matuschek

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7242597722", "doi": "10.3390/antibiotics15121220", "url": "https://doi.org/10.3390/antibiotics15121220", "publication_date": "2026-12-04", "authors": ["Dagfinn Skaare", "Māra Saule", "Nermin Zecic", "Ola Bjørang", "Erika Matuschek"], "institutions": ["Sykehuset i Vestfold"], "type": "article", "topics": ["Antibiotic Resistance in Bacteria", "Antibiotic Use and Resistance", "Bacterial Identification and Susceptibility Testing"]}
Metadata: {"source": "NVA", "id": "01a29d29be6c-527125da-3139-4a1c-99c3-fe2dcc6dd0ce", "doi": "10.3390/antibiotics15121220", "url": "https://api.nva.unit.no/publication/01a29d29be6c-527125da-3139-4a1c-99c3-fe2dcc6dd0ce", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "4"}, "created": "2026-12-22T09:51:28.363982347Z", "modified": "2026-12-22T10:48:59.723752790Z", "authors": ["Dagfinn Skaare", "Mara Saule", "Zecic Nermin", "Ola Bjørang", "Erika Matuschek"], "institutions": [{"nb": "Klinikk medisinsk diagnostikk", "en": "Division of Diagnostics"}, {"nb": "Medisinsk klinikk", "en": "Division of Medicine"}, {"nb": "Karolinska Universitetssjukhuset", "en": "Karolinska University Hospital"}, {"nb": "Klinikk medisinsk diagnostikk", "en": "Division of Diagnostics"}, {"nb": "Klinikk medisinsk diagnostikk", "en": "Division of Diagnostics"}, {"nb": "Centrallasarettet Växjö"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Background/Objectives: Haemophilus influenzae is a common cause of lower respiratory tract infections, and antimicrobial resistance is an increasing challenge. Following the recent report of the first extended-spectrum beta-lactamase (ESBL)-producing H. influenzae strain in Portugal, we identified and characterised a Swedish isolate with unusually low susceptibility to cefotaxime. Methods: Antimicrobial susceptibility testing was performed using broth microdilution and disk diffusion according to recommendations and interpretive criteria from the European Committee on Antimicrobial Susceptibility Testing (EUCAST). Cefotaxime/clavulanic acid synergy was investigated using double-disk diffusion and combined-disk methods. Whole-genome sequencing was performed using a MinION device (Oxford Nanopore Technologies), followed by bioinformatic analysis with the MOSTAR pipeline. The complete genome sequence was submitted to the PubMLST Haemophilus database for molecular typing. Results: Phenotypic testing demonstrated resistance to cefotaxime together with cefotaxime/clavulanic acid synergy, consistent with ESBL production. Genomic characterisation identified a predicted integrative conjugative element (ICE), here designated Tn8052, harbouring the ESBL gene blaCTX-M-15 on a Tn3-like transposon. An identical copy of Tn8052 was present in the previously reported, genetically unrelated ESBL-producing strain from Portugal. Conclusions: We report what is, to our knowledge, the first blaCTX-M-15-carrying H. influenzae strain identified outside Portugal and only the second ESBL-producing strain reported worldwide. The presence of Tn8052 in unrelated H. influenzae strains suggests that ICEs may contribute to the emergence of blaCTX-M-15 within this species, although the conjugative potential of Tn8052 remains to be determined. Increased awareness, surveillance, improved microbiological sampling, and reliable laboratory detection methods are needed to monitor further dissemination of ESBL-producing H. influenzae.

## Coupling of acid–base sites in Fe–Ni–Ca–O bifunctional catalysts: mechanistic insights into CO2 capture-assisted dry reforming of methane
Historikk-ID: 14473
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Meng Sun, Xiaotong Ren, Lin Mu, Ming Dong, Liang Wang, Jianbiao Chen, Yan Shang, Chu Wang

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7250225765", "doi": "10.1016/j.ces.2026.125885", "url": "https://doi.org/10.1016/j.ces.2026.125885", "publication_date": "2026-12-10", "authors": ["Meng Sun", "Xiaotong Ren", "Lin Mu", "Ming Dong", "Liang Wang", "J Chen", "Yan Shang", "Chu Wang"], "institutions": ["SINTEF Energy Research"], "type": "article", "topics": ["Catalysts for Methane Reforming", "Carbon Dioxide Capture Technologies", "CO2 Reduction Techniques and Catalysts"]}
Metadata: {"source": "NVA", "id": "01a29c8a3adb-8077a98d-9394-40d8-8f12-699553089e7d", "doi": "10.1016/j.ces.2026.125885", "url": "https://api.nva.unit.no/publication/01a29c8a3adb-8077a98d-9394-40d8-8f12-699553089e7d", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T06:57:14.458945876Z", "modified": "2026-12-22T07:01:45.635823517Z", "authors": ["Meng Sun", "Xiaotong Ren", "Lin Mu", "Ming Dong", "Liang Wang", "Jianbiao Chen", "Yan Shang", "Chu Wang"], "institutions": [{"nb": "Dalian University of Technology"}, {"nb": "Dalian University of Technology"}, {"nb": "Dalian University of Technology"}, {"nb": "Dalian University of Technology"}, {"nb": "Energibruk", "en": "Energy Use"}, {"nb": "Nanjing University of Technology"}, {"nb": "Dalian University of Technology"}, {"nb": "Dalian University of Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Dry reforming of methane is a key technology for the utilization of CO2 and CH4. Herein, density functional theory combined with microkinetic modeling is employed to investigate the regulatory effects and catalytic mechanism of Ca modification on surface reactions over NiFe2O4. The results show that Ca2+ preferentially substitutes surface octahedral sites, enabling stable doping. In particular, the Ca1-doped system reduces the initial CH4 dehydrogenation energy barrier from 1.87 eV (pristine) to 1.26 eV, while maintaining an apparent activation energy of 2.43 × 105J/mol over 600–1000 K, significantly outperforming pristine NiFe2O4. Loading CaO clusters further increases the CO2 adsorption energy to −1.99 eV and lowers the CH4 dehydrogenation barrier. The Lewis acid sites of NiFe2O4 and the basic sites introduced by Ca modification dominate CH4 dehydrogenation and CO2 activation, respectively, thereby effectively suppressing coke precursor formation. The multi-site surface system exhibits an apparent activation energy of 2.44 × 105J/mol, demonstrating strong kinetic complementarity. This study provides atomic-level theoretical guidance for designing highly efficient, coke-resistant integrated catalysts for CO2 capture and conversion. © 2026 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Epidemiological and clinical trends in patients with perforated peptic ulcer: a population-based study over two decades
Historikk-ID: 16108
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Gunnar Velde, Jon Arne Søreide, Jan Terje Kvaløy, Kenneth Thorsen

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7251667330", "doi": "10.1080/00365521.2026.2777546", "url": "https://doi.org/10.1080/00365521.2026.2777546", "publication_date": "2026-12-14", "authors": ["Gunnar Velde", "Jon Arne Søreide", "Jan Terje Kvaløy", "Kenneth Thorsen"], "institutions": ["Stavanger University Hospital", "University of Bergen", "University of Stavanger"], "type": "article", "topics": ["Gastrointestinal Bleeding Diagnosis and Treatment", "Helicobacter pylori-related gastroenterology studies", "Abdominal Surgery and Complications"], "links": ["https://www.tandfonline.com/doi/pdf/10.1080/00365521.2026.2777546?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/00365521.2026.2777546?needAccess=true"]}
Metadata: {"source": "NVA", "id": "01a29da3a307-813ae9bd-8424-4bd9-bd01-834e8b8832a5", "doi": "10.1080/00365521.2026.2777546", "url": "https://api.nva.unit.no/publication/01a29da3a307-813ae9bd-8424-4bd9-bd01-834e8b8832a5", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "14"}, "created": "2026-12-22T12:04:36.743526084Z", "modified": "2026-12-23T07:55:23.899118350Z", "authors": ["Gunnar Velde", "Jon Arne Søreide", "Jan Terje Kvaløy", "Kenneth Thorsen"], "institutions": [{"nb": "Kirurgisk avdeling"}, {"nb": "Klinisk institutt 1", "en": "Department of Clinical Medicine"}, {"nb": "Kirurgisk avdeling"}, {"nb": "Klinisk institutt 1", "en": "Department of Clinical Medicine"}, {"nb": "Forskningsavdelingen"}, {"nb": "Institutt for matematikk og fysikk", "en": "Department of Mathematics and Physics"}, {"nb": "Kirurgisk avdeling"}, {"nb": "Klinisk institutt 1", "en": "Department of Clinical Medicine"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

BACKGROUND: PPU is a severe gastrointestinal emergency associated with high morbidity and mortality, and its epidemiology varies by geography. Although the incidence of gastroduodenal ulcers has declined over recent decades, the incidence of perforated peptic ulcer (PPU) has not shown a similar decrease. AIM: This study aimed to analyze if the incidence rates of PPU changed over the last two decades, and to describe demographics, clinical characteristics and epidemiological trends of patients with PPU in a population-based cohort. METHODS: This retrospective study included a consecutive cohort of patients surgically treated for PPU between 2001 and 2020 at a population-based hospital serving a well-defined geographic population. Clinical data were obtained from electronic records and operative notes. Crude and adjusted incidence rates were calculated using the national population register. RESULTS: Among 313 included patients, 54.3% were women. Median age was 69 years. Women were older than men, 73 vs 62 years (p < 0.001). The crude annual incidence was 5.3/100,000, while adjusted incidence rate were 5.7/100,000 in men and 6.6/100,000 in women. The incidence decreased from 7.6/100,000 to 5.7/100,000 between the first and final 5-year period. This decline was estimated to be a reduction of 2% annually (p = 0.024). Laparoscopic technique was performed in 16.3% of the cases during in the first period, increasing to 79.3% toward the end the study. Overall, 30-day mortality was 16% and remained stable over time. CONCLUSION: The incidence of perforated peptic ulcer declined over the study period. During the same period, laparoscopy replaced laparotomy as the primary surgical approach.

## Process support or cognitive substitution? Faculty norms on student use of generative AI in classroom presentations
Historikk-ID: 19327
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Hiba Abdelkafi, Luca Paolo Ardigò, Ahmed Ghorbel, Mohamed Yaakoubi, Georgian Bădicu, Åke Elden, Adnene Gharbi, Omar Trabelsi

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252917712", "doi": "10.1080/2331186x.2026.2750057", "url": "https://doi.org/10.1080/2331186x.2026.2750057", "publication_date": "2026-12-18", "authors": ["Hiba Abdelkafi", "Luca Paolo Ardigò", "Ahmed Ghorbel", "Mohamed Yaakoubi", "Georgian Bădicu", "Åke Elden", "Adnene Gharbi", "Omar Trabelsi"], "institutions": ["NLA University College"], "type": "article", "topics": ["Artificial Intelligence in Education", "Artificial Intelligence in Healthcare and Education", "Academic integrity and plagiarism"], "links": ["https://www.tandfonline.com/doi/pdf/10.1080/2331186X.2026.2750057?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/2331186X.2026.2750057?needAccess=true"]}
Metadata: {"source": "NVA", "id": "01a29cd17534-da893bde-ee22-492f-ab18-6ba7ce28a9ef", "doi": "10.1080/2331186x.2026.2750057", "url": "https://api.nva.unit.no/publication/01a29cd17534-da893bde-ee22-492f-ab18-6ba7ce28a9ef", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-22T08:15:02.452635245Z", "modified": "2026-12-22T08:21:23.525510220Z", "authors": ["Hiba Abdelkafi", "Luca Paolo Ardigò", "Ahmed Ghorbel", "Mohamed Yaakoubi", "Georgian Badicu", "Åke Elden", "Adnene Gharbi", "Omar Trabelsi"], "institutions": [{"nb": "Avdeling for lærerutdanning", "en": "Department of Teacher Education"}, {"nb": "NLA Høgskolen", "en": "NLA University College"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Generative artificial intelligence (GenAI) is rapidly transforming how students prepare classroom presentations, yet normative boundaries governing its acceptable use in this specific pedagogical context remain under-specified. This study examines faculty judgments of acceptability regarding AI-assisted presentation preparation and identifies underlying patterns structuring these evaluations. A survey of 728 university teachers assessed the perceived legitimacy of 19 presentation-specific GenAI-supported tasks using a purpose-developed multi-dimensional instrument with preliminary psychometric support. Results indicate a consistent distinction between process-oriented support and product-oriented substitution within the presentation workflow. Tasks perceived as supporting student effort, including language correction, design assistance, and feedback, were broadly accepted. In contrast, tasks perceived as replacing core intellectual or communicative work, such as generating slide content or drafting presentation speech, were evaluated more critically. After correction for multiple comparisons, a small number of gender differences remained statistically significant, consistently favoring higher acceptance among female teachers, with small to medium effect sizes. The findings suggest that faculty norms in this sample are organized around a perceived boundary: GenAI use is generally seen as legitimate when it is perceived to enhance student agency (augmentation) and is viewed more critically when it is perceived to displace it (substitution). The augmentation-substitution distinction is therefore proposed as a heuristic interpretation of faculty perceptions, not as a validated or prescriptive framework for determining appropriate student AI use, and may inform, pending further validation, the development of coherent institutional guidelines.

## Semantic segmentation of forest stands using deep learning
Historikk-ID: 19916
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Håkon Næss Sandum, Hans Ole Ørka, Oliver Tomic, Erik Næsset, Terje Gobakken

Metadata: {"source": "NVA", "id": "01a29db2ba99-5348b4d1-2152-4131-b883-b03a1e7e7c8d", "doi": "10.14214/sf.25010", "url": "https://api.nva.unit.no/publication/01a29db2ba99-5348b4d1-2152-4131-b883-b03a1e7e7c8d", "publication_date": {"month": "3", "year": "2026", "type": "PublicationDate", "day": "27"}, "created": "2026-12-22T12:21:05.817729541Z", "modified": "2026-12-22T12:29:37.790057044Z", "authors": ["Håkon Næss Sandum", "Hans Ole Ørka", "Oliver Tomic", "Erik Næsset", "Terje Gobakken"], "institutions": [{"nb": "Institutt for datavitenskap", "en": "Department of Data Science"}, {"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Forest stands are the fundamental units in forest management inventories, silviculture, and financial analysis within operational forestry. Over the past two decades, stand borders have typically been delineated through manual interpretation of stereographic aerial images. This is a time-consuming and subjective process, which limits operational efficiency and introduces inconsistencies. Substantial effort has been devoted to automating the process, using various algorithms together with aerial images and canopy height models constructed from airborne laser scanning (ALS) data, but the manual interpretation remains the preferred method. Deep learning (DL) methods have demonstrated great potential in computer vision, yet their application to forest stand delineation remains unexplored in published research. This study presents a novel approach, framing stand delineation as a multiclass segmentation problem and applying U-Net-based DL-framework. The model was trained and evaluated using multispectral images, ALS data, and an existing stand map created by an expert interpreter. Performance was assessed on independent data using overall accuracy, a standard metric for classification tasks that measures the proportions of correctly classified pixels. The model achieved a pixel-level overall accuracy of 0.72. These results demonstrate the strong potential for DL-based stand delineation to be faster and more objective than manual methods. However, a few key challenges were noted, especially for complex forest environments. In these environments, model predictions showed over-segmentation and complex, irregular stand boundaries.

## Behavioral Skills Training, Staff Competence, and Implementation Quality in Inclusive Early Childhood Education and Care
Historikk-ID: 19920
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: DegreePhd
Forfattere: Hege Tryggestad

Metadata: {"source": "NVA", "id": "01a29dac8cc8-4ea310bf-597f-440a-ac59-2afbef718602", "url": "https://api.nva.unit.no/publication/01a29dac8cc8-4ea310bf-597f-440a-ac59-2afbef718602", "publication_date": {"year": "2027", "type": "PublicationDate"}, "created": "2026-12-22T12:14:20.872010485Z", "modified": "2026-12-22T12:31:30.035781715Z", "authors": ["Hege Tryggestad"], "institutions": [{"nb": "Institutt for atferdsvitenskap", "en": "Department of Behavioural Science"}], "type": "DegreePhd", "status": "PUBLISHED", "retrieved_via": "published_since"}

Despite strong evidence for behavioral interventions for children with autism spectrum disorder (ASD), limited research has examined how staff skills can be systematically developed and sustained to ensure high implementation quality and high-quality learning environments in inclusive preschool settings. This dissertation examined the effects of Behavioral Skills Training (BST) on staff competence and implementation quality in inclusive Norwegian early childhood education and care (ECEC) settings serving children with ASD. The thesis was grounded in applied behavior analysis (ABA) and organizational behavior management (OBM) and informed by principles from implementation science. It investigated whether BST could improve treatment fidelity and implementation quality in inclusive preschools. 

Three empirical studies employing a single-case design were conducted at the system, supervisory, and individual practitioner levels. Study 1 evaluated a staff training program combining BST with coaching, aimed at increasing the occurrence of correctly implemented learning opportunities and improving the quality of the educational environment in inclusive preschools. Environmental quality improved in two of three preschools, and increases in correctly implemented learning opportunities and child responses were observed across all three preschools. Improvements in the quality of Early Intensive Behavioral Intervention (EIBI) were observed in two preschools during the coaching period and in one preschool at a 10-week follow-up. Study 2 examined the effects of BST on Board Certified Behavior Analysts’ performance feedback skills during paired-stimulus preference assessments and demonstrated substantial improvements in supervisory feedback and associated supervisee performance. Study 3 evaluated BST for training preschool special educators to conduct and interpret trial-based functional analyses (TBFA), resulting in marked improvements in treatment fidelity, graph interpretation, and data-based decision-making, with evidence of generalization and short-term maintenance.

Overall, BST was associated with consistent improvements in practitioner performance. Sustainability was moderated by organizational factors, including team structure, supervisory support, and staffing instability. Collectively, the findings support BST as an adaptable and empirically supported training framework that, when embedded within organizational performance systems, may enhance implementation quality in inclusive early childhood settings.


## Human safety in the maritime green and digital transitions: a scoping review
Historikk-ID: 19923
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Bhavana Singh Bondili, Margareta Lützhöft, Simon Norheim Colclough, Joel Scanlan

Metadata: {"source": "NVA", "id": "01a29d996fbf-854da0d7-3d58-4f22-b4d0-9633797c3d27", "doi": "10.1016/j.trip.2026.102423", "url": "https://api.nva.unit.no/publication/01a29d996fbf-854da0d7-3d58-4f22-b4d0-9633797c3d27", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "9"}, "created": "2026-12-22T11:53:28.255610036Z", "modified": "2026-12-23T08:13:43.455444863Z", "authors": ["Bhavana Singh Bondili", "Margareta Lützhöft", "Simon Norheim Colclough", "Joel Scanlan"], "institutions": [{"nb": "Handelshøgskulen HVL"}, {"nb": "Inst. for maskin- og maritime studium"}, {"nb": "Inst. for maskin- og maritime studium"}, {"nb": "Handelshøgskulen HVL"}, {"nb": "Inst. for maskin- og maritime studium"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The maritime industry’s reliance on the human workforce highlights the importance of personnel safety, especially as the sector undergoes technological transitions to comply with evolving regulations. This scoping review maps the existing literature on human safety in the context of maritime green and digital transitions. A comprehensive literature search was conducted across three databases, Scopus, Web of Science, and GreenFILE, to identify peer-reviewed studies relevant to the topic. The search yielded 6663 records, of which 88 full-text studies were assessed for eligibility, and 27 studies were included in the review. A narrative synthesis was used to interpret key findings, identify gaps, and map the existing evidence. The review indicates that technologies introduced for emissions reduction and digitalisation do not explicitly address human safety. In most studies, human safety considerations appear as a byproduct of safe design, design optimisation and operational efficiency. As a result, personnel safety often remains implicit rather than being examined directly. The existing literature primarily focuses on improving working environments and strategies to enhance human performance. Notable gaps persist in several areas, including the safety implications of alternative fuels, the marginalisation of seafarers’ views, and the limited integration of human-centred design principles within the maritime sector. By systematically mapping these gaps, this review highlights the need to address them to ensure workforce safety during the maritime transition, rather than treating safety as a secondary outcome of technological innovation. 

## From Reel to Real: Truth-Based Labeling and Construction of the “Real Muslim” in Norwegian Film Synopses
Historikk-ID: 19932
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Annette Gjerde-Hansen

Metadata: {"source": "NVA", "id": "01a29d7b8341-46cc2221-dd55-4d61-9ed1-d5af1454dc15", "doi": "10.18261/njrs.39.2.3", "url": "https://api.nva.unit.no/publication/01a29d7b8341-46cc2221-dd55-4d61-9ed1-d5af1454dc15", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T11:20:47.169105170Z", "modified": "2026-12-22T11:23:04.298533053Z", "authors": ["Annette Gjerde Hansen"], "institutions": [{"nb": "Institutt for religion og livssyn", "en": "Department of Religious Studies"}, {"nb": "Det teologiske fakultet", "en": "Faculty of Theology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253862320", "doi": "10.18261/njrs.39.2.3", "url": "https://doi.org/10.18261/njrs.39.2.3", "publication_date": "2026-12-21", "authors": ["Annette Gjerde-Hansen"], "institutions": ["University of Oslo"], "type": "article", "topics": ["Media Discourse and Social  Analysis", "Cultural Identity and Representation", "Religious, Philosophical, and Educational Studies"]}

Truth-based labeling (TBL) is a marketing strategy observed in film synopses. This article investigates how Muslims are represented in the synopses of all films screened in Norwegian cinemas from 2017–2024 (n = 1640). Inspired by Stuart Hall’s encoding/decoding this study combines the quantitative coding of synopses with qualitative discursive analysis. The findings reveal the term “real events” in synopses, which functions as a marker of authenticity—a truth claim—reinforcing the perceived truth of religious representations. Whereas previous studies have uncovered the dichotomy of the “good” and the “bad” Muslim, this study reveals how the practice of stating films as “based on real/true events” constructs what I term “the real Muslim.” TBL makes it difficult to negate or reject a message sealed with the stamp “real events,” effectively forecloses critique, and leaves the representation of Muslims as violent and unmodern unchallenged as factual information. The study also underscores how the message about the real Muslim sold to a Norwegian audience is largely shaped by US cultural production, follows the narratology of the drama genre, it is created by men (directors) and embodied by male protagonists.

## Buffalo-bur (Solanum rostratum Dunal) invasiveness, bioactivities, and utilization: a review
Historikk-ID: 19954
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Sandra Amarachi Ozuzu, Rizvi Syed Arif Hussain, Nigora Kuchkarova, Gift Donu Fidelis, Shixing Zhou, Theogene Habumugisha, Hua Shao

Metadata: {"source": "NVA", "id": "01a29d4c0567-58b402c2-c061-46e8-9201-4cc7e92282fe", "doi": "10.7717/peerj.17112", "url": "https://api.nva.unit.no/publication/01a29d4c0567-58b402c2-c061-46e8-9201-4cc7e92282fe", "publication_date": {"month": "3", "year": "2024", "type": "PublicationDate", "day": "27"}, "created": "2026-12-22T10:28:54.759379998Z", "modified": "2026-12-22T10:30:13.510868456Z", "authors": ["Sandra Amarachi Ozuzu", "Rizvi Syed Arif Hussain", "Nigora Kuchkarova", "Gift Donu Fidelis", "Shixing Zhou", "Theogene Habumugisha", "Hua Shao"], "institutions": [{"nb": "Institutt for kjemi og bioingeniørfag", "en": "Department of Chemistry and Biomedical Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Solanum rostratum Dunal, belongs to the Solanaceae family and has drawn attention for its intricate interplay of invasiveness, phytochemical composition, and potential bioactivities. Notably invasive, S. rostratum employs adaptive mechanisms during senescence, featuring thorn formation on leaves, fruits, and stems seed self-propulsion, and resistance to drought. This adaptability has led to its proliferation in countries such as China, Canada, and Australia, extending beyond its Mexican origin. Despite its invasive historical reputation, recent studies unveil a rich array of phytochemicals in S. rostratum , suggesting untapped economic potential due to under-exploration. This review delves into exploring the potential uses of S. rostratum while elucidating the bioactive compounds associated with diverse identified bioactivities. In terms of phytochemistry, S. rostratum reveals an abundance of various bioactive compounds, including alkaloids, flavonoids, phenols, saponins, and glycosides. These compounds confer a range of beneficial bioactivities, encompassing antioxidant, antifungal, anticarcinogenic, anti-inflammatory, phytotoxic, and pesticidal properties. This positions S. rostratum as a reservoir of valuable chemical constituents with potential applications, particularly in medicine and agriculture. The review provides comprehensive insights into the phytochemistry, bioactivities, and bioactivity-guided fractionation of S. rostratum . In this review, we focus on the potential utilization of S. rostratum by emphasizing its phytochemical profile, which holds promise for diverse applications. This review is the first that advocates for further exploration and research to unlock the plant’s full potential for both economic and environmental benefit.

## Idrottsgymnasier som talangutvecklingsmiljö – utmaningar och möjligheter
Historikk-ID: 19999
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicChapter
Forfattere: Henrik Gustafsson, Filip Andersson, Claes Nyberg, Per Göran (PG) Fahlström, Stefan Wagnsson

Metadata: {"source": "NVA", "id": "01a29d0d89f9-7ac7f99b-2a84-4972-8d51-5b629d84ac65", "doi": "10.23865/cdf.282.ch8", "url": "https://api.nva.unit.no/publication/01a29d0d89f9-7ac7f99b-2a84-4972-8d51-5b629d84ac65", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:20:39.929426126Z", "modified": "2026-12-22T09:22:22.723320301Z", "authors": ["Henrik Gustafsson", "Filip Andersson", "Claes Nyberg", "Per Göran (PG) Fahlström", "Stefan Wagnsson"], "institutions": [{"nb": "Karlstads universitet", "en": "Karlstad University"}, {"nb": "Institutt for idrett og samfunnsvitenskap", "en": "Department of Sport and Social Sciences"}, {"nb": "Linnéuniversitetet", "en": "Linnæus University"}, {"nb": "Karlstads universitet", "en": "Karlstad University"}, {"nb": "Linnéuniversitetet", "en": "Linnæus University"}, {"nb": "Karlstads universitet", "en": "Karlstad University"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter provides an overview of Sweden’s upper secondary school sports programs (RIG and NIU), which aim to support talented youth in combining elite sports with academic education. It traces the historical development and policy background of these programs and highlights key challenges such as early specialization, socio-economic bias, relative age effects, and the complexity of talent identification. Although designed to foster dual careers, the programs often struggle to balance athletic and academic demands, potentially leading to stress, injury, burnout, and dropout—especially among female athletes and those lacking support structures. Research indicates that while many top-level athletes have attended these programs, a significant number have not, raising questions about the effectiveness and inclusivity of current selection processes. The chapter also addresses the evolving role of special sports teachers, who face complex responsibilities involving pedagogy, performance development, and admission decisions. New educational reforms emphasize the need for students to gain knowledge about elite sports career pathways, highlighting the importance of career education alongside sport-specific training. In conclusion, the chapter calls for a more flexible and evidence-informed approach to talent development, one that considers long-term athlete well-being and broader access to support systems. It recommends targeted mental health initiatives, injury prevention strategies, and greater attention to transitions within and beyond sport. Finally, it stresses the need for future research into learning processes and the key role of educators in dual career environments.

## Filtering techniques for lithium-ion battery state of health and remaining useful life prediction
Historikk-ID: 20006
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Md Ibrahim, Mohd Zeeshan Hasan, Mohd Salman, M. S. Hossain Lipu, Iftiab Ahammed Sarker, Shaheer Ansari, Chiara Bordin

Metadata: {"source": "NVA", "id": "01a29d094ed7-20c0da52-d206-4e94-a907-302d34053122", "doi": "10.1038/s44435-026-00010-9", "url": "https://api.nva.unit.no/publication/01a29d094ed7-20c0da52-d206-4e94-a907-302d34053122", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "3"}, "created": "2026-12-22T09:16:02.647278023Z", "modified": "2026-12-22T10:02:05.531096698Z", "authors": ["Md Ibrahim", "Mohd Zeeshan Hasan", "Mohd Salman", "M. S. Hossain Lipu", "Iftiab Ahammed Sarker", "Shaheer Ansari", "Chiara Bordin"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract Battery safety, longevity, and reliability are enhanced through accurate assessment of the state of health (SOH) and remaining useful life (RUL). Traditional research often relies on a single model framework to estimate SOH/RUL in lithium-ion batteries (LIBs). However, due to the complex internal mechanisms of LIBs and varying external conditions, a single model may not provide reliable predictions. Recently, increasing attention has been given to hybrid techniques that combine data-driven and model-based approaches with filtering methods such as Kalman filters (KF) and particle filters (PFs), given their accuracy and robustness across different environments. Still, relatively few studies focus on filtering-based assessments of SOH/RUL. This work provides a review of hybrid approaches integrated with KF and PF for SOH/RUL estimation. It also examines co-estimation methods and discusses applications in electric vehicles, while outlining key challenges and future research directions.

## RT-NAT: Stability-Guided Real-Time Neural Adaptation for Virtual Inertia Control in Islanded DC Microgrids
Historikk-ID: 20016
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Abd Alelah Derbas, Khayrat Nawaya, Chiara Bordin, Frede Blaabjerg

Metadata: {"source": "NVA", "id": "01a29d00f915-25cabcee-65c4-4f98-8b23-293f84c91f49", "doi": "10.1109/access.2026.3761341", "url": "https://api.nva.unit.no/publication/01a29d00f915-25cabcee-65c4-4f98-8b23-293f84c91f49", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "7"}, "created": "2026-12-22T09:06:56.405544159Z", "modified": "2026-12-23T16:33:30.556938030Z", "authors": ["Abd Alelah Derbas", "Khayrat Nawaya", "Chiara Bordin", "Frede Blaabjerg"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}, {"nb": "Institutt for informatikk", "en": "Department of Computer Science"}, {"nb": "Institutt for informatikk", "en": "Department of Computer Science"}, {"nb": "Aalborg Universitet", "en": "Aalborg University"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This paper proposes a real-time neural adaptation technique (RT-NAT) as a dedicated artificial intelligence (AI)-based control block for stability-guided tuning of virtual inertia and damping in islanded DC microgrids. RT-NAT is implemented as a standalone module that uses only local measurements and is designed for integration into existing converter controllers without modifying the baseline voltage--current control loops. A closed-loop small-signal model incorporating source, converter, feeder, and load dynamics is developed, and spectral-abscissa-based screening at sampled operating points within a prescribed operating envelope is used to establish an admissible virtual-inertia parameter region for the online adaptation. The neural adaptation acts as an error-driven virtual inertia control (VIC) parameter scheduler rather than a plant-gradient optimizer, with the applied parameters constrained to the offline-screened admissible set. The proposed RT-NAT block is integrated into a virtual-inertia loop to mitigate poorly damped oscillations and improve decentralized current sharing under load, source, and network changes. Real-time emulation studies on a multi-bus DC microgrid comprising three distributed generation (DG) units under successive constant-power-load (CPL) variations, DG plug-and-play, and topology reconfiguration show substantially improved oscillation damping and post-transient current-sharing behavior compared with droop-only operation. The settled DG#1 voltage deviation is reduced by approximately 6.58--6.63% across the investigated CPL operating conditions, while the root-mean-square (RMS) voltage error is reduced by 6.43%. Moreover, all recorded online VIC parameter trajectories during the CPL-variation scenario remain within the offline-screened region. The proposed approach therefore combines offline stability guidance with fully decentralized online adaptation without inter-DG communication or online optimization.

## Reforming adult immigrant education in Norway: teachers’ and leaders’ experiences implementing the new basic education model below upper secondary level
Historikk-ID: 20020
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Marina Yurievna Prilutskaya, Ruta Zabityte Andreassen

Metadata: {"source": "NVA", "id": "01a29cfe01ac-1a3d80bf-ab32-4e4e-b2c8-c4880e05a0f8", "doi": "10.1080/02601370.2026.2782158", "url": "https://api.nva.unit.no/publication/01a29cfe01ac-1a3d80bf-ab32-4e4e-b2c8-c4880e05a0f8", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T09:03:41.996263369Z", "modified": "2026-12-22T09:09:16.644768993Z", "authors": ["M. Prilutskaya", "R. Z. Andreassen"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253919644", "doi": "10.1080/02601370.2026.2782158", "url": "https://doi.org/10.1080/02601370.2026.2782158", "publication_date": "2026-12-21", "authors": ["Marina Yurievna Prilutskaya", "Ruta Zabityte Andreassen"], "institutions": ["Nord University"], "type": "article", "topics": ["Adult and Continuing Education Topics", "Education and experiences of immigrants and refugees", "Second Language Learning and Teaching"], "links": ["https://www.tandfonline.com/doi/pdf/10.1080/02601370.2026.2782158?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/02601370.2026.2782158?needAccess=true"]}

This study examines how teachers and leaders experience the implementation of Norway’s new modular model for adult basic education (FOV), targeting immigrant adults without upper secondary education. The model emphasizes flexibility and integrates subject learning with Norwegian language development through a Content and Language Integrated Learning (CLIL) approach. Drawing on semi-structured interviews with ten teachers and four leaders from three adult education centers (AECs), the study explores how FOV is enacted in practice, focusing on perceived strengths, challenges, and areas for improvement. The analysis is informed by the Theory of Practice Architectures, providing an integrated theoretical and analytical framework for understanding the conditions that enable and constrain FOV implementation and possibilities for practice transformation. Findings show that the opportunities and challenges of FOV are shaped by interactions between cultural-discursive, material-economic, and social-political arrangements rather than individual competence or willingness to adapt. The study contributes to research on adult basic education beyond Norway by demonstrating how national policy reforms are mediated through local practice architectures and offering transferable insights into conditions that may support more sustainable and equitable implementation of adult education reforms across diverse educational settings and institutional contexts, while acknowledging the importance of locally situated practices and conditions.

## Simulation-supported implementation of stroke thrombectomy in a remote region
Historikk-ID: 20028
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: DegreePhd
Forfattere: Olav Søvik, Per Kristian Hyldmo, Arnstein Tveiten, Halvor Øygarden

Metadata: {"source": "NVA", "id": "01a29cf434e8-4b0a07a8-d49d-48db-868f-e670c43c5c57", "url": "https://api.nva.unit.no/publication/01a29cf434e8-4b0a07a8-d49d-48db-868f-e670c43c5c57", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T08:52:59.752834788Z", "modified": "2026-12-22T09:16:40.583871120Z", "authors": ["Olav Søvik", "Per Kristian Hyldmo", "Arnstein Tveiten", "Halvor Øygarden"], "institutions": [{"nb": "Kir klinkk - akutttmed"}, {"nb": "Avdeling for folkehelse", "en": "Department of Public Health"}, {"nb": "Kir klinkk - akutttmed"}, {"nb": "Avdeling for kvalitet og helseteknologi", "en": "Department of Quality and Health Technology"}, {"nb": "Medisinsk klinikk"}, {"nb": "Medisinsk klinikk"}, {"nb": "Helse Bergen HF - Haukeland universitetssykehus", "en": "Bergen Hospital Trust - Haukeland University Hospital"}, {"nb": "Institutt for helse- og sykepleievitenskap", "en": "Department of Health and Nursing Science"}, {"nb": "UiO Campus Sør", "en": "UiO Campus South"}], "type": "DegreePhd", "status": "PUBLISHED", "retrieved_via": "published_since"}

Background
Endovascular thrombectomy (EVT) is the treatment of choice for acute ischemic stroke caused by large-vessel occlusion. Its efficacy is highly time-dependent and requires advanced procedural expertise. This creates a fundamental dilemma in geographically dispersed settings: while centralization of EVT services may ensure high procedural quality through specialist expertise and higher case volumes, long transport distances can lead to treatment delays, rendering many patients ineligible for EVT due to irreversible brain injury.

Insufficient and unequal access to EVT remains a major global challenge. Current stroke systems largely assume that EVT performed in low-volume settings cannot achieve sufficient quality, thereby justifying treatment delays and limited access associated with transfer to distant comprehensive stroke centers. Whether this assumption is valid remains uncertain.

In a geographically remote region of Norway, health authorities established a local EVT service, which was supported by a structured simulation-based quality improvement program designed to facilitate safe implementation while maintaining treatment quality.

Aim
The overall aim of this thesis was to evaluate the impact of establishing a local EVT service in a remote region, supported by the simulation program, on system performance and patient outcomes. Specifically, the thesis examined diagnostic accuracy for large-vessel occlusion, access to EVT, treatment timelines, competence development, and patient outcomes benchmarked against international recommendations.

Methods
The studies were conducted in Agder County, southern Norway, where three local hospitals serve approximately 310,000 inhabitants and are located about 300 km from the nearest comprehensive stroke center. Estimated transport time to the comprehensive stroke center was approximately three hours by ground transport and 75 minutes by helicopter.

Three complementary studies were conducted. Article 1 was a multicenter quasi-experimental before–after study evaluating the five-month virtual reality (VR) simulator training component of the simulation program for interventional radiologists during service implementation. Simulator performance metrics were recorded automatically, while continuous quality monitoring was used to assess clinical outcomes.

Articles 2 and 3 were retrospective observational studies comparing system performance before and five years after implementation of the local EVT service, using prospectively collected data from the Norwegian Stroke Registry supplemented by patient records and imaging. CT examinations were systematically reviewed to identify large-vessel occlusions, and EVT eligibility was assessed by an expert panel.

Results
Before local EVT was available, 30% of large-vessel occlusions were initially not diagnosed, and 50% of EVT-eligible patients did not receive EVT, largely due to transport delays exceeding three hours. Patients who did not undergo EVT had significantly worse outcomes than those who received treatment.

After completion of the simulation program, interventional radiologists demonstrated significant improvement across nearly all predefined simulator performance metrics.
Five years after implementation, the proportion of missed large-vessel occlusions decreased from 30% to 4% (p < 0.001). During local service hours, 94% of eligible patients underwent EVT, compared with 35% outside service hours requiring interhospital transfer (p < 0.001). Median time from first-hospital arrival to reperfusion was reduced by more than three hours (p < 0.001). Patient outcomes remained within international guideline benchmarks during the first five years.

Conclusions
Establishment of a local EVT service in a geographically remote region was associated with substantial improvements in diagnostic accuracy, access to EVT, and time to reperfusion, while maintaining guideline-consistent patient outcomes.

The results indicate that EVT can be delivered safely and effectively in low-volume settings when implementation is supported by a structured simulation program. Importantly, when treatment quality is maintained within accepted standards, improving timely access for a larger proportion of eligible patients may yield greater population-wide benefit than delayed treatment at high-expertise centers for a smaller treated subset.

Collectively, these findings demonstrate that evaluation of EVT systems should extend beyond procedure-specific outcomes to include population-level effectiveness. They also challenge the assumption that high procedural volume is necessary for safe and effective EVT and supports the use of implementation strategies incorporating structured simulation to improve access and outcomes in geographically underserved regions worldwide.



## Guldalit: Resonance and Indigenous Perspectives on Listening
Historikk-ID: 20039
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicChapter
Forfattere: Åse Áva Fredheim, Øivind Varkøy, Karette Stensæth, Sigrid Røyseng

Metadata: {"source": "NVA", "id": "01a29cd5f7fc-62a747bb-f69c-400b-ac1c-798430f49b2e", "doi": "https://cdforskning.no/cdf/catalog/book/310", "url": "https://api.nva.unit.no/publication/01a29cd5f7fc-62a747bb-f69c-400b-ac1c-798430f49b2e", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T08:19:58.076664168Z", "modified": "2026-12-22T08:24:40.226384579Z", "authors": ["Eirik Sørbø", "Catharina Christophersen"], "institutions": [{"nb": "Institutt for rytmisk musikk Kristiansand", "en": "Department of Popular Music"}, {"nb": "Institutt for kunstfag", "en": "Department of Arts Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a1399a7cb0-c6204b64-c6f6-4b91-9568-9042e4395621", "doi": "https://cdforskning.no/cdf/catalog/book/310", "url": "https://api.nva.unit.no/publication/01a1399a7cb0-c6204b64-c6f6-4b91-9568-9042e4395621", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-10-14T08:49:48.208095217Z", "modified": "2026-12-23T12:50:01.064897266Z", "authors": ["Åse Áva Fredheim", "Øivind Varkøy", "Karette Stensæth", "Sigrid Røyseng"], "institutions": [{"nb": "Institutt for rytmisk musikk Kristiansand", "en": "Department of Popular Music"}, {"nb": "Senter for samiske studier", "en": "Centre for Sami Studies"}, {"nb": "Fagseksjon for musikkpedagogikk og musikkterapi"}, {"nb": "Fagseksjon for musikkpedagogikk og musikkterapi"}, {"nb": "Fagseksjon for musikkpedagogikk og musikkterapi"}, {"nb": "Institutt for kommunikasjon og kultur", "en": "Department of Communication and Culture"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter brings Indigenous knowledge systems into dialogue with Hartmut Rosa’s resonance theory. I investigate relational dynamics within and between these different ontologies by considering resonance and listening as interrelated concepts. When translating “to listen” into North Sámi, the word is guldalit, which also means to touch, feel, test, and try. This conveys listening as connected to other parts of human perception, depicting a multisensory orientation. I examine the research subjects—understood as interlocutors, human or non-human—by combining qualitative methods within the framework of Indigenous onto-epistemologies. Through research-creation, I exemplify this by explicating how a broadened understanding of listening may support the rematriation of luohti (yoik). An Indigenous outlook positions “being” as a bodily, perceptive, and responsive mode of enduring resonance, where guldalit offers a constant condition of relational attunement. Reading Rosa’s theory on resonance within this framework implicates that we may experience resonance at different degrees. Rosa’s definition depicts intensified, time-limited experiences; resonance-as-momentary attunement. In an Indigenous worldview, resonance is embedded within a constant mode of being in the world; resonance-as-relationality.

## Governing quantum sensing: a policy-design perspective
Historikk-ID: 20448
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: article
Forfattere: Raymond Andreas Stokke, Trond Halvorsen, Hans Yngvar Torvatn, Klaus Magnus Johansen, Lasse Vines

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253863693", "doi": "10.1140/epjqt/s40507-026-00622-8", "url": "https://doi.org/10.1140/epjqt/s40507-026-00622-8", "publication_date": "2026-12-21", "authors": ["Raymond Andreas Stokke", "Trond Halvorsen", "Hans Yngvar Torvatn", "Klaus Magnus Johansen", "Lasse Vines"], "institutions": ["SINTEF Digital"], "type": "article", "topics": ["Technology Assessment and Management", "Quantum Information and Cryptography", "Research, Science, and Academia"]}
Metadata: {"source": "NVA", "id": "01a2a2f1c062-669b7a44-ce32-4f94-b215-90628b8ed62b", "doi": "10.1140/epjqt/s40507-026-00622-8", "url": "https://api.nva.unit.no/publication/01a2a2f1c062-669b7a44-ce32-4f94-b215-90628b8ed62b", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T12:48:02.145706961Z", "modified": "2026-12-23T13:02:31.935402764Z", "authors": ["Raymond Andreas Stokke", "Trond Halvorsen", "Hans Yngvar Torvatn", "Klaus Magnus H Johansen", "Lasse Vines"], "institutions": [{"nb": "Teknologiledelse", "en": "Technology Management"}, {"nb": "Teknologiledelse", "en": "Technology Management"}, {"nb": "Teknologiledelse", "en": "Technology Management"}, {"nb": "Smart Sensors and Microsystems", "en": "Smart Sensors and Microsystems"}, {"nb": "Seksjon for materialfysikk og kvanteteknologi", "en": "Solid-state Physics and Quantum Technology"}, {"nb": "Seksjon for materialfysikk og kvanteteknologi", "en": "Solid-state Physics and Quantum Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Quantum sensing is moving unevenly from laboratory demonstrations into field trials and early deployment in biomedicine, infrastructure, geophysics, navigation, and timing. The same capacity to measure the physical world can have military and intelligence value, yet neither readiness nor strategic sensitivity is uniform across applications. This Perspective argues that governance should focus on demonstrated tasks and consequential information rather than treating quantum sensing as a homogeneous dual-use technology. Each application should be assessed by what it can reveal, under which conditions, who can access the information, and the consequences of its use. We use a two-dimensional typology of radical or incremental innovation and lower or higher dual-use potential to distinguish four governance orientations: open promotion, standards-based governance, strategic anticipatory governance, and targeted dual-use governance. Our principal contribution is a four-step, revisable decision cycle that connects application profiling, field-performance evidence, exposure and data access, and documented triggers for reassessment. A published quantum-gravity survey illustrates how credible civil measurement does not by itself establish operational suitability for more sensitive uses. The framework links innovation support to proportionate, accountable review without confusing policy judgements with binding export-control classifications.

## Bodø Hovedflystasjon og verden rundt: Storbritannia og USA
Historikk-ID: 20508
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: ProfessionalArticle
Forfattere: Karl Lorentz Kleve

Metadata: {"source": "NVA", "id": "01a2a2b4fe07-696d550c-dc3c-4085-9d06-a184bdc85dfa", "url": "https://api.nva.unit.no/publication/01a2a2b4fe07-696d550c-dc3c-4085-9d06-a184bdc85dfa", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-23T11:41:40.231298118Z", "modified": "2026-12-23T11:44:59.193489194Z", "authors": ["Karl Lorentz Kleve"], "institutions": [{"nb": "Norsk luftfartsmuseum", "en": "Norwegian Aviation Museum"}], "type": "ProfessionalArticle", "status": "PUBLISHED", "links": ["https://digitaltmuseum.no/0211817383223/bodo-hovedflystasjon-og-verden-rundt-storbritannia-og-usa"], "retrieved_via": "published_since"}

Bodø Hovedflystasjon åpnet i 1952. Den ble foreslått av den norske Forsvarsledelsen, men finansiert av NATO, i praksis USA. Og de fleste flyene som var stasjonert der de første 40 årene av den kalde krigen var gratis amerikansk militærhjelp. Flystasjonen er Forsvarets største fotavtrykk i Bodø, men byen var og er også åsted for en rekke andre militære enheter og tjenester, i tillegg til å være kommandosenter for det norske Forsvaret og for NATO-alliansen i nord. Den internasjonale dimensjonen ble årsak til Bodø Hovedflystasjons og Bodøs enorme militarisering under den kalde krigen, og jeg vil over to artikler se nærmere på hvordan denne dimensjonen artet seg. Først og fremst i forhold til de 4 mest sentrale av våre naboer: Våre stormaktsbeskyttere Storbritannia og USA, vår nærmeste nabo Sverige og grunnen til at Bodø Hovedflystasjon i det hele tatt vokste frem: Nærheten til Fienden i Øst: Sovjetunionen. Dette er Del 1 og fokuserer på Storbritannia og USA. Del 2 ser på Sverige og Sovjetunionen/Russland.

## Fedrar sine opplevingar av å delta  på søvnkurs for små barn i regi av  helsestasjonstenesta i Karmøy
Historikk-ID: 20568
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Ane Wilhelmsen-Langeland, Ane Sigrid England

Metadata: {"source": "NVA", "id": "01a2a239448b-9dfa230b-191b-45cb-9fec-57859fab2c8d", "doi": "https://www.helse-bergen.no/4a91d8/contentassets/674a1099e333472393226a8da81daeb4/sovn-nr.2-2026_fedrar-sine-opplevingar-av-a-delta-pa-sovnkurs-for-sma-barn-i-regi-av-helsestasjonstenesta-i-karmoy.pdf", "url": "https://api.nva.unit.no/publication/01a2a239448b-9dfa230b-191b-45cb-9fec-57859fab2c8d", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-23T09:26:31.819351006Z", "modified": "2026-12-23T09:39:02.757565205Z", "authors": ["Ane Wilhelmsen-Langeland", "Ane Sigrid England"], "institutions": [{"nb": "Divisjon psykisk helsevern", "en": "Division of Psychiatry"}, {"nb": "Institutt for helse- og omsorgsvitskap", "en": "Departement of Health and Caring Sciences"}, {"nb": "Institutt for helse- og omsorgsvitskap", "en": "Departement of Health and Caring Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Fedrar sine opplevingar av å delta på søvnkurs for små barn i regi av helsestasjonstenesta i Karmøy

Bakgrunn: Søvnvanskar er vanlege i småbarnsalderen og heng saman med både utviklinga til barnet og den psykiske helsa til foreldra. Helsestasjonstenesta i Karmøy har i om lag tretti år tilbode søvnkurs i grupper for foreldre til barn i alderen 7 månader til 2 år. Kurset byggjer på «den gylne timen» og søvntrening etter prinsippet om ekstinksjon med faste tidsintervall. Det finst lite kunnskap om korleis fedrar opplever å ha barn med søvnvanskar.

Føremål: Å undersøkje korleis fedrar opplever å ha barn som strevar med søvn, og kva erfaringar dei har etter å ha delteke på søvnkurs.

Metode: Kvalitativ studie med eit utforskande, fenomenologisk inspirert design. Åtte fedrar som hadde delteke på søvnkurs i 2024, vart intervjua med semistrukturerte intervju. Intervjua vart analyserte med refleksiv tematisk analyse etter Braun og Clarke.

Resultat: Analysen gav tre hovudtema: (1) Betre kjent med barnet, (2) Frå skytteltrafikk til fritid og (3) Frå skepsis til tryggleik. Før kurset opplevde fedrane at mykje av ansvaret for legginga låg på mor, og søvnvanskane gjekk ut over energi, tolmod og parforholdet. Etter kurset skildra sju av åtte fedrar raskare innsovning og færre oppvakningar. Dei fortalde om ei meir likestilt legging, nærare kontakt med barnet og at dei fekk kveldane tilbake. Kunnskapsbasert informasjon, støtte frå helsesjukepleiarane og det å delta saman med mor og i gruppe snudde skepsis til tryggleik. Éin far hadde negative erfaringar og peikte på at det er viktig å vere open om at metoden ikkje verkar for alle.

Konklusjon: Fedrane opplevde søvnkurset som nyttig for seg sjølve, for relasjonen til barnet og mor og for heile familien. Studien støttar strukturerte, kunnskapsbaserte søvnkurs i helsestasjonstenesta og at begge foreldra bør inkluderast. Vidare forsking bør undersøkje langtidseffektar på søvnen til barnet og på relasjonen mellom far og barn.

## E-scooter micromobility in Cluj-Napoca (Romania): Safety, security, satisfaction and user profiles
Historikk-ID: 20666
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: Emanuel-Cristian Adorean, Cristian Tosa, Manuel García-Ruiz, Filipe Moura

Metadata: {"source": "NVA", "id": "01a29f9cbdd2-53df10b2-eaff-4c09-88f3-ababe62b0e89", "doi": "10.1016/j.cstp.2026.102055", "url": "https://api.nva.unit.no/publication/01a29f9cbdd2-53df10b2-eaff-4c09-88f3-ababe62b0e89", "publication_date": {"year": "2027", "type": "PublicationDate"}, "created": "2026-12-22T21:16:19.271611373Z", "modified": "2026-12-22T21:24:52.696721336Z", "authors": ["Emanuel-Cristian Adorean", "Cristian Tosa", "Manuel García-Ruiz", "Filipe Moura"], "institutions": [{"nb": "Institutt for sikkerhet, økonomi og planlegging", "en": "Department of Safety, Economics and Planning"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253882517", "doi": "10.1016/j.cstp.2026.102055", "url": "https://doi.org/10.1016/j.cstp.2026.102055", "publication_date": "2026-12-21", "authors": ["Adorean Emanuel-Cristian", "T. Cristian", "García-Ruiz Manuel", "Moura Filipe"], "institutions": ["University of Stavanger"], "type": "article", "topics": ["Transportation and Mobility Innovations", "Urban Transport and Accessibility", "Transportation Planning and Optimization"]}

This study examines ES use in Cluj-Napoca, Romania, combining survey data from 310 ES users with official crash records. Descriptive and spatial analyses were used to compare shared and privately owned ES users and to examine the correspondence between recorded crash occurrence and neighbourhoods perceived as less safe.
Binary logistic regression was applied to identify user characteristics associated with reported harassment, while a weighted MCA-PCA representation was used as input to k-means clustering to identify broad user profiles based on socio-demographic characteristics, mobility behaviour and satisfaction with ES operating conditions. Shared ES users were generally younger, less experienced and associated with shorter and less frequent trips, whereas privately owned ES users displayed more regular and utilitarian mobility patterns. Recorded crash occurrence
was strongly associated with neighbourhoods identified as less safe by both shared and privately owned ES users.
Privately owned ES use and greater user experience were independently associated with higher odds of reporting harassment. The profile analysis identified two broad groups: young occasional users, strongly associated with shared ES and shorter trips, and established experienced users, characterised by more regular use and more critical evaluations of infrastructure and multimodal integration. These findings highlight substantial hetero-
geneity among ES users and extend empirical evidence to a Central and Eastern European urban context that remains underrepresented in micromobility research.

## The acquisition of grammatical gender in Dutch
Historikk-ID: 20676
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicChapter
Forfattere: Brechje Antonet van Osch

Metadata: {"source": "NVA", "id": "01a29f51adef-174e645d-6d52-458a-a844-953cdd1593f9", "doi": "10.1093/9780191957215.003.0008", "url": "https://api.nva.unit.no/publication/01a29f51adef-174e645d-6d52-458a-a844-953cdd1593f9", "publication_date": {"month": "7", "year": "2026", "type": "PublicationDate", "day": "2"}, "created": "2026-12-22T19:54:20.014600987Z", "modified": "2026-12-23T07:42:27.139552693Z", "authors": ["Brechje Antonet van Osch"], "institutions": [{"nb": "Institutt for kultur- og språkvitenskap", "en": "Department of Cultural Studies and Languages"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract This chapter aims to provide a comprehensive synthesis of the most relevant research concerning the acquisition of gender in Dutch, spanning monolingual children as well as early and late bilinguals. It highlights that the intricacies of the Dutch gender system contribute to a prolonged acquisition process for monolingual children, involving a lengthy phase marked by the utilization of default forms. In bilingual children, the tendency to overuse default forms can persist even longer and even result in fossilization. Late learners show a qualitatively distinct error pattern involving overuse of the neuter gender as well, suggesting potential difficulties in acquiring the gender feature entirely. The chapter discusses to what extent various extra-linguistic factors such as input quantity, input quality, and cross-linguistic influence can affect the acquisition of gender. It concludes with recommendations for future research.

## Kontrollmåling av vegtrafikkstøy  fra Rv.706, parsell Nardo trafo -  Moholt-krysset, etter vegutvidelse  og tiltak.
Historikk-ID: 20694
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: ReportResearch
Forfattere: Michael Newman

Metadata: {"source": "NVA", "id": "01a29e4287d0-017dca6a-839e-411f-ba32-c70be977064e", "url": "https://api.nva.unit.no/publication/01a29e4287d0-017dca6a-839e-411f-ba32-c70be977064e", "publication_date": {"year": "1996", "type": "PublicationDate"}, "created": "2026-12-22T14:58:09.995443500Z", "modified": "2026-12-22T15:01:08.079675601Z", "authors": ["Michael Newman"], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Kontrollmålinger av trafikkstøy fra Rv.706, Omkjørings vegen, parsell Nardo trafo - Moholt-krysset, er utført ved 7 eiendommer. Hensikten var å måle støybelastningen ute og innendørs for et utvalg boliger, etter vegutvidelsen og med de støyreduserende tiltak som er gjennomført (støyskjerming, fasadeisolering).
Rapporten presenterer eksisterende støynivåer (LAekv, døgn (dB)),pr. 1994-95, sammendrag av tidligere måledata, samt framskrevne støynivåer for en tenkt prognosesituasjon.

## Kontrollmåling av veg trafikkstøy fra Rv. 706,  parsell Klæbuvn. -  undergang Nardo skole,  etter vegutvidelse og tiltak.
Historikk-ID: 20695
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: ReportResearch
Forfattere: Herold Olsen, Michael Newman

Metadata: {"source": "NVA", "id": "01a29e3b60ea-95023bb3-b7fa-4b85-9041-d9e09389c5e4", "url": "https://api.nva.unit.no/publication/01a29e3b60ea-95023bb3-b7fa-4b85-9041-d9e09389c5e4", "publication_date": {"year": "1992", "type": "PublicationDate"}, "created": "2026-12-22T14:50:21.275854601Z", "modified": "2026-12-22T15:03:40.681699806Z", "authors": ["Herold Olsen", "Michael Newman"], "institutions": [{"nb": "Sustainable Communication Technologies", "en": "Sustainable Communication Technologies"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Kontrollmålinger av trafikkstøy fra Rv.706, Omkjøringsvegen, parsell Klæbuvn. - undergang Nardo skole, er utført ved 8 eiendommer. Hensikten var å måle støybelastningen ute og innendørs for et utvalg boliger, etter vegutvidelsen og med de støyreduserende tiltak som er gjennomført (støyskjerming, fasadeisolering). Rapporten presenterer eksisterende støynivåer (LAekv> døgn (dB)), sammendrag av tidligere måle- data, samt framskrevne støynivåer for en tenkt prognosesituasjon.

## VEGTRAFIKKSTØY FRA OMKJØRINGSVEIEN RV 706 I TRONDHEIM Måledata for strekningen mellom Nardo trafo og  Brøsetvegen.
Historikk-ID: 20696
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: ReportResearch
Forfattere: Truls Svenn Berge

Metadata: {"source": "NVA", "id": "01a29e325816-e4edd936-2bf5-45d2-b6ff-b67939d26c5f", "url": "https://api.nva.unit.no/publication/01a29e325816-e4edd936-2bf5-45d2-b6ff-b67939d26c5f", "publication_date": {"year": "1991", "type": "PublicationDate"}, "created": "2026-12-22T14:40:29.206219821Z", "modified": "2026-12-22T14:46:44.602279917Z", "authors": ["Truls Svenn Berge"], "institutions": [{"nb": "Sustainable Communication Technologies", "en": "Sustainable Communication Technologies"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Støy fra RV 706 - Omkjøringsveien - er målt ved 11 eiendommer langs strekningen Nardo trafo - Brøsetvegen. Hensikten med målingene er å kartlegge eksisterende støybelastning i dette området. Målingene er i hovedsak gjennomført som heldøgns registreringer for å bestemme døgn- ekvivalent støynivå med god nøyaktighet.
Resultatene viser at kun 2 av boligene har støynivå under 60 dBA i 1 eller 2 etg. De øvrige har nivåer i området 60-65 dBA.

## A survey on good practice and innovations in control education resources
Historikk-ID: 20745
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicArticle
Forfattere: J.A. Rossiter, C. Stoica, A. Visioli, Damiano Varagnolo, Damiano Rotondo, S. Knorn, P.B. Moura Oliveira, M. Gulan, J.L. Guzmán, B. Douglas

Metadata: {"source": "NVA", "id": "01a29dbb3488-676f3f01-367b-44ac-b883-a771efde6363", "doi": "10.1016/j.ifacsc.2026.100461", "url": "https://api.nva.unit.no/publication/01a29dbb3488-676f3f01-367b-44ac-b883-a771efde6363", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T12:30:21.320829249Z", "modified": "2026-12-22T12:42:40.150155098Z", "authors": ["J.A. Rossiter", "C. Stoica", "A. Visioli", "Damiano Varagnolo", "Damiano Rotondo", "S. Knorn", "P.B. Moura Oliveira", "M. Gulan", "J.L. Guzmán", "B. Douglas"], "institutions": [{"nb": "University of Sheffield"}, {"nb": "Université Paris-Saclay", "en": "University of Paris-Saclay"}, {"nb": "Università degli Studi di Brescia", "en": "University of Brescia"}, {"nb": "Università degli Studi di Padova", "en": "University of Padua"}, {"nb": "Institutt for teknisk kybernetikk", "en": "Department of Engineering Cybernetics"}, {"nb": "Institutt for data- og elektroteknologi", "en": "Department of Electrical Engineering and Computer Science"}, {"nb": "Technische Universität Berlin", "en": "Technical University Berlin"}, {"nb": "Universidade de Trás-os-Montes e Alto Douro", "en": "University of Trás-os-Montes e Alto Douro"}, {"nb": "INESC TEC - Institute for Systems and Computer Engineering, Technology and Science", "en": "INESC TEC - Institute for Systems and Computer Engineering, Technology and Science"}, {"nb": "Slovenská technická univerzita v Bratislave", "en": "Slovak University of Technology in Bratislava"}, {"nb": "Universidad de Almería", "en": "University of Almería"}, {"nb": "USA", "en": "USA"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The rapid changes in technology in recent years have caused massive changes in day-to-day lives and the learning styles, skills and attitudes required differ significantly from those popular in the past. Consequently, there is a need for those involved in education to continually update and change their practice to reflect the needs of a modern learner. This paper discusses and evaluates some recent projects within the community that are developing and consolidating effective control education learning resources for the 21st century. The topics range from improving the accessibility of laboratory like activities, engaging and enthusing students, supporting independent learning and self-reflection and the ever increasing role of generative AI tools.

## Ice Adhesion on Hydrophilic and Hydrophobic Surfaces: Visualization with Cryo-FIB-SEM
Historikk-ID: 20985
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicChapter
Forfattere: Hassan Abbas Khawaja, Lorenz Holzer, Christian Zaubitzer, Gernot Kurt Boiger

Metadata: {"source": "NVA", "id": "01a2a76a2e7d-91230185-4d32-42ec-a66e-55c576bdf871", "url": "https://api.nva.unit.no/publication/01a2a76a2e7d-91230185-4d32-42ec-a66e-55c576bdf871", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T09:38:03.514290485Z", "modified": "2026-12-24T10:44:20.717569185Z", "authors": ["Hassan Abbas Khawaja", "Lorenz Holzer", "Christian Zaubitzer", "Gernot Kurt Boiger"], "institutions": [{"nb": "Institutt for automasjon og prosessteknologi", "en": "Department of Automation and Process Engineering"}, {"nb": "Zürcher Hochschule für Angewandte Wissenschaften", "en": "Zurich University of Applied Sciences"}, {"nb": "ETH Zurich"}, {"nb": "Zürcher Hochschule für Angewandte Wissenschaften", "en": "Zurich University of Applied Sciences"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Ice accretion and adhesion on solid surfaces remain critical challenges for aviation, energy infrastructure, and maritime systems operating in cold climates. The performance of anti-icing and de-icing strategies strongly depends on the interfacial bonding between ice and substrate materials, yet the mechanisms governing this interaction at micro- and nanoscale remain insufficiently resolved.
This study investigates and compares ice adhesion characteristics on hydrophilic, hydrophobic, and hybrid engineered surfaces using an advanced cryogenic microscopy workflow. We apply Cryogenic Focused Ion Beam Scanning Electron Microscopy (Cryo-FIB-SEM), performed using a TFS Helios 600i system, enabling direct visualization of the ice-substrate interface at nanometer resolution while preserving the frozen state.
Four representative surface configurations were evaluated: (1) rime ice on a roughened hydrophilic aluminum surface, (2) glaze ice on the same aluminum surface, (3) glaze ice on a hydrophobic PDMS-coated aluminum substrate, and (4) glaze ice on a patterned hybrid Al/PDMS surface. The imaging results reveal striking differences in interfacial behavior. Hydrophilic aluminum exhibits strong, continuous contact with ice without observable voids, indicative of robust adhesion. In contrast, hydrophobic PDMS surfaces display distinct interfacial separation gaps and reduced bonding. Hybrid patterned surfaces further show spatially selective adhesion: detachment in PDMS regions and localized mechanical interlocking over exposed aluminum, demonstrating the ability to tailor adhesion through surface chemistry and topology.
Cryo-FIB-SEM additionally enabled visualization of ice crystalline morphology (primarily Ice Ih) and localized phase transitions associated with ion beam exposure, providing deeper insight into ice deformation and damage mechanisms at sub-micron scale.
This work demonstrates the unique capability of cryo-microscopy to resolve ice adhesion phenomena with unprecedented clarity and supports the development of engineered materials that strategically reduce ice bonding. The findings contribute to advancing durable and energy-efficient icephobic solutions for cold-region applications.

## Resonance and Gender in Heavy Metal: A Posthuman Reconfiguration of Hartmut Rosa’s Theory
Historikk-ID: 21255
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 1
Type: AcademicChapter
Forfattere: Gaute Storsve, Mari Ystanes Fjeldstad

Metadata: {"source": "NVA", "id": "01a2aa51dfa4-02be09c8-acc9-4deb-a291-66ec4db33737", "url": "https://api.nva.unit.no/publication/01a2aa51dfa4-02be09c8-acc9-4deb-a291-66ec4db33737", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-24T23:10:22.102141454Z", "modified": "2026-12-24T23:21:59.273439373Z", "authors": ["Gaute Storsve", "Mari Ystanes Fjeldstad"], "institutions": [{"nb": "Norges musikkhøgskole, Diverse fagseksjoner"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter takes the form of a dialogue between two researchers
who approach Rosa’s theory of resonance with curiosity and a desire to think
with theoretical concepts. Rosa’s framework has gained traction in music educa-
tion research as a counterpoint to alienation and acceleration. As musicians, we
find it particularly relevant to engage with his book Når monstre brøler og engle
synger [When Monsters Roar and Angels Sing] (Rosa, 2024), where resonance is
explored through heavy metal. Drawing on empirical excerpts from a study of
electric guitar and bass students (Storsve, 2024, 2025, 2026; Storsve & Johansen,
2025), we explore how resonance emerges through volume, feedback, vibration,
bodily engagement and gendered dynamics within and beyond school settings. We
read Rosa’s resonance theory (Rosa, 2019) through Barad’s posthuman theory of
agential realism, particularly the concept of diffraction (Barad, 2007), asking how
interference, distortion and friction might generate new understandings of learn-
ing, gender and relationality in music education. In doing so, we discuss the pos-
sibility of expanding resonance from a metaphor to a figuration (Haraway, 2004),
attending to its physical, musical and material doings. Furthermore, inspired by
Barad’s (2007) agential realism, we reconceptualise resonance as re/sonance.
Rather than positioning our contribution as a critique of resonance, we extend its
meaning towards relational and more-than-human agencies.

## Sleep in Non-Offending Parents of Children and Adolescents Exposed to Maltreatment: The Association with Parental Victimization History
Historikk-ID: 4997
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Kaia Kjørstad, Mari Hysing, Anders Dovran, Gertrud Sofie Hafstad, Viktor Schønning, Børge Sivertsen

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7239425677", "doi": "10.1080/15402002.2026.2762859", "url": "https://doi.org/10.1080/15402002.2026.2762859", "publication_date": "2026-11-24", "authors": ["Kaia Kjørstad", "Mari Hysing", "Anders Dovran", "Gertrud Sofie Hafstad", "Viktor Schønning", "Børge Sivertsen"], "institutions": ["Fonna Hospital Trust", "Haukeland University Hospital", "Norwegian Centre for Violence and Traumatic Stress Studies", "Norwegian Institute of Public Health", "University of Bergen"], "type": "article", "links": ["https://www.tandfonline.com/doi/pdf/10.1080/15402002.2026.2762859?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/15402002.2026.2762859?needAccess=true"], "topics": ["Sleep and related disorders", "Child Abuse and Trauma", "Child Welfare and Adoption"]}
Metadata: {"source": "NVA", "id": "01a29bc72175-ce3dbc6b-597b-42f2-96d8-5e6e8e8585ca", "doi": "10.1080/15402002.2026.2762859", "url": "https://api.nva.unit.no/publication/01a29bc72175-ce3dbc6b-597b-42f2-96d8-5e6e8e8585ca", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T03:24:08.437080629Z", "modified": "2026-12-23T10:21:20.245731025Z", "authors": ["Kaia Kjørstad", "Mari Hysing", "Anders Dovran", "Gertrud Sofie Hafstad", "Viktor Schønning", "Børge Sivertsen"], "institutions": [{"nb": "Avdeling for helsefremmende arbeid", "en": "Health Promotion"}, {"nb": "Institutt for samfunnspsykologi", "en": "Department of Psychosocial Science"}, {"nb": "Stine Sofies Stiftelse"}, {"nb": "Nasjonalt kunnskapssenter om vold og traumatisk stress", "en": "Norwegian Center for Studies on Violence and Traumatic Stress"}, {"nb": "Divisjon psykisk helsevern", "en": "Division of Psychiatry"}, {"nb": "Avdeling for helsefremmende arbeid", "en": "Health Promotion"}, {"nb": "Forsknings- og innovasjonsavdelingen", "en": "Department of Research and Innovation"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Objectives: Sleep among non-offending parents of children exposed to maltreatment is insufficiently described, particularly in relation to parents’ own victimization histories. We described sleep characteristics and examined differences according to parental childhood maltreatment and adulthood victimization.

Methods: The analytic cohort comprised 585 non-offending parents recruited through a national learning and coping center for children and adolescents with substantiated maltreatment. Childhood maltreatment was assessed with the Childhood Trauma Questionnaire and adulthood victimization with items on physical violence and sexual assault. Participants were classified into four groups: no victimization, adulthood only, childhood only, and both childhood and adulthood victimization. Sleep was self-reported for weekdays and weekends, and probable insomnia was defined using an approximation of DSM-5 criteria. Continuous outcomes were analyzed with robust linear regression and probable insomnia with modified Poisson regression, adjusted for age, sex, and education.

Results: Overall, 74.0% reported childhood and/or adulthood victimization, and 28.2% had probable insomnia. Compared with parents without reported victimization, all three victimization groups had lower sleep efficiency, greater sleep deficit, more wake after sleep onset, and shorter weekend sleep duration. Probable insomnia was more prevalent in the childhood-only group (PR 1.85, 95% CI 1.09–3.14) and the combined group (PR 1.86, 95% CI 1.16–2.99). Sensitivity analyses yielded similar estimates.

Conclusions: Non-offending parents of children exposed to maltreatment experience substantial sleep difficulties. Associations were most consistent for wake after sleep onset, sleep efficiency, and sleep deficit, and were also evident for sleep duration and probable insomnia, particularly among parents with childhood or repeated life-course victimization.

## Effect of Chemical Treatment on Mechanical, Morphological, and Thermal Properties of Enset Fiber-Reinforced Composite
Historikk-ID: 5107
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Tishager Taye Teriya, Hirpa Gelgele Lemu, Endalkachew Mosisa Gutema, Kidane Fanta Gebremariam

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7240046331", "doi": "10.1080/15440478.2026.2766615", "url": "https://doi.org/10.1080/15440478.2026.2766615", "publication_date": "2026-11-26", "authors": ["Tishager Taye Teriya", "Hirpa Gelgele Lemu", "Endalkachew Mosisa Gutema", "Kidane Fanta Gebremariam"], "institutions": ["University of Stavanger"], "type": "article", "links": ["https://www.tandfonline.com/doi/pdf/10.1080/15440478.2026.2766615?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/15440478.2026.2766615?needAccess=true"], "topics": ["Natural Fiber Reinforced Composites", "Dyeing and Modifying Textile Fibers", "Fiber-reinforced polymer composites"]}
Metadata: {"source": "NVA", "id": "01a29d42e6ce-96474686-a19c-4354-90f6-b22795c06874", "doi": "10.1080/15440478.2026.2766615", "url": "https://api.nva.unit.no/publication/01a29d42e6ce-96474686-a19c-4354-90f6-b22795c06874", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "26"}, "created": "2026-12-22T10:18:57.102407549Z", "modified": "2026-12-22T10:24:24.874794007Z", "authors": ["Tishager Taye Teriya", "Hirpa G. Lemu", "Endalkachew Mosisa Gutema", "Kidane Fanta Gebremariam"], "institutions": [{"nb": "Wollega University"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Wollega University"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Avdeling konservering", "en": "Department of Conservation"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Natural fibers are replacing synthetic fiber in composite applications because of their biodegradability, lightweight, low cost, and availability. However, the variability of mechanical properties due to the hydrophilic nature and poor adhesion with the hydrophobic matrix limits the widespread application. This study investigates the effects of chemical treatment of fiber on enset fiber-reinforced epoxy composite, fabricated using the hand lay-up method. Enset fiber was treated involving a constant concentration of sodium hypochlorite (NaOCl) as a bleaching pretreatment, followed by various concentration of NaOH and benzoyl chloride. A Taguchi L9 orthogonal array with four factors (NaOH concentration (A), benzoyl chloride concentration (B), drying temperature (C), and immersion time (D)) and three levels was designed to optimize the parameters based on mechanical, structural, and thermal properties. XRD, SEM, FTIR, TGA, and DTG were used for characterization. L2 achieved a crystallinity index of 65.79% and 8.11% residual mass at 600°C, while L1 showed optimum tensile strength (37 MPa) and flexural strength (57 MPa). The Taguchi signal-to-noise ratio analysis identified A1B2C3D1 for tensile and A2B2C1D1 for flexural strength as the optimum factor-level combination for mechanical performance. The analysis indicated that treatment conditions must be carefully controlled to achieve a balance between mechanical performance and fiber modification.

## Comparative Evaluation of Biological and Physical Processing on Raffinose Family Oligosaccharides and Phytic Acid Content in Faba Bean and Yellow Pea Cultivars Grown under Nordic Conditions
Historikk-ID: 5215
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Tora Asledottir, Emilie Gullberg Jørgensen, Hilde Marit Østlie, Gerd Elisabeth Vegarud, Davide Porcellato, Lucy Qiu, Ingrid Røstad, Tove Gulbrandsen Devold

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7240236409", "doi": "10.1021/acsfoodscitech.6c00470", "url": "https://doi.org/10.1021/acsfoodscitech.6c00470", "publication_date": "2026-11-27", "authors": ["Tora Asledottir", "Emilie Gullberg Jørgensen", "Hilde Marit Østlie", "Gerd Elisabeth Vegarud", "Davide Porcellato", "Lucy Qiu", "Ingrid Røstad", "Tove Gulbrandsen Devold"], "institutions": ["Norwegian University of Life Sciences"], "type": "article", "links": ["https://pubs.acs.org/afsthl/article-pdf/doi/10.1021/acsfoodscitech.6c00470/69325110/acsfoodscitech.6c00470.pdf", "https://pubs.acs.org/afsthl/article-pdf/doi/10.1021/acsfoodscitech.6c00470/69325110/acsfoodscitech.6c00470.pdf"], "topics": ["Phytase and its Applications", "Food composition and properties", "Microbial Metabolites in Food Biotechnology"]}
Metadata: {"source": "NVA", "id": "01a29daf00b0-b96e178b-fa41-4a2a-b293-f8605c9ae59b", "doi": "10.1021/acsfoodscitech.6c00470", "url": "https://api.nva.unit.no/publication/01a29daf00b0-b96e178b-fa41-4a2a-b293-f8605c9ae59b", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "27"}, "created": "2026-12-22T12:17:01.616420133Z", "modified": "2026-12-22T12:20:04.494335319Z", "authors": ["Tora Asledottir", "Emilie Gullberg Jørgensen", "Hilde Marit Østlie", "Gerd Vegarud", "Davide Porcellato", "Lucy Qiu", "Ingrid Røstad", "Tove Gulbrandsen Devold"], "institutions": [{"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}, {"nb": "Kjemi, bioteknologi og matvitenskap", "en": "Faculty of Chemistry, Biotechnology and Food Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study compared the effects of processing methods on raffinose family oligosaccharides (RFOs) and phytic acid content in two varieties of Norwegian-grown yellow peas and faba beans. Soaking reduced RFOs by up to 50%, and germination for 24 h achieved a 70–90% reduction across cultivars, with the final RFO levels below 0.4 g/100 g dry matter after 72 h of germination. Fermentation decreased RFOs by up to 70% in one cultivar of faba bean, while phytic acid content was only modestly reduced (≤25%) by germination and unaffected by fermentation across all cultivars. Dehulling shifted the distribution of RFO and phytic acid, while air classification resulted in co-enrichment of protein, phytic acid, and RFO. These results demonstrate that soaking, germination, and fermentation are effective for reducing RFOs and may improve the digestive tolerance of pulses. However, targeted strategies for reducing antinutrients are necessary, especially for protein-enriched pulse ingredients, where fractionation can lead to their accumulation.

## Strong Ku‐band Altimetric Backscatter From Above the Waterline After Flooding on Antarctic Sea Ice
Historikk-ID: 8307
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Robbie David Christopher Mallett, Vishnu Nandan, Julienne Stroeve, Rosemary Willatt, Gaëlle Veyssière, John Yackel, Jeremy Wilkinson

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7242124933", "doi": "10.1029/2026gl126356", "url": "https://doi.org/10.1029/2026gl126356", "publication_date": "2026-12-02", "authors": ["Robbie D. C. Mallett", "Vishnu Nandan", "Julienne Strœve", "Rosemary C. Willatt", "Gaëlle Veyssière", "John Yackel", "Jeremy Wilkinson"], "institutions": ["UiT The Arctic University of Norway"], "type": "article", "topics": ["Arctic and Antarctic ice dynamics", "Ocean Waves and Remote Sensing", "Cryospheric studies and observations"], "links": ["https://onlinelibrary.wiley.com/doi/pdfdirect/10.1029/2026GL126356", "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1029/2026GL126356"]}
Metadata: {"source": "NVA", "id": "01a2a43f3679-c8fd74ea-f4f9-4d6f-b528-b8c04bf3fe49", "doi": "10.1029/2026gl126356", "url": "https://api.nva.unit.no/publication/01a2a43f3679-c8fd74ea-f4f9-4d6f-b528-b8c04bf3fe49", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "2"}, "created": "2026-12-23T18:52:15.865223616Z", "modified": "2026-12-23T18:55:04.366571495Z", "authors": ["Robbie David Christopher Mallett", "Vishnu Nandan", "Julienne Stroeve", "Rosemary Willatt", "Gaëlle Veyssière", "John Yackel", "Jeremy Wilkinson"], "institutions": [{"nb": "Institutt for fysikk og teknologi", "en": "Department of Physics and Technology"}, {"nb": "Institutt for fysikk og teknologi", "en": "Department of Physics and Technology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract The interaction between Ku‐band radar waves and snow on sea ice is a key uncertainty in satellite‐derived sea ice thickness estimates. We present radar and snow/ice geophysical measurements from first‐year Antarctic sea ice before and after a snowfall‐induced flooding event that caused heavy wetting of the basal snow layer and masked the radar return from sea ice. Analysis of previous measurements collected from three other locations in the Arctic, and at the site before the flooding, indicates that backscatter from the wet snow is, on average, 2–25 times more than that of the non‐flooded ice surfaces. This suggests that even partial flooding of a CryoSat‐2 or Sentinel‐3 footprint could lead to misclassification of radar waveforms, or biasing of derived radar freeboards. However, this strong signature hints at a route to the detection of flooding itself and its contribution to sea ice mass balance, which is currently poorly constrained.

## Hospital referral and subsequent risk of self-harm among people with recurrent mental health crises: a nationwide target trial emulation
Historikk-ID: 9294
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Johan Hå‌kon Bjø‌rngaard, Sara Marie Nilsen, Kjartan Sarheim Anthun, Andreas Asheim, Ottar Arild Bjerkeset, Ragnild Bremnes, Christina Hansen Edwards, Neil M Davies, Trond Hatling, Tove Røsstad, Terje Torgersen, Alexandra Pitman

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7242589787", "doi": "10.1186/s12916-026-05454-y", "url": "https://doi.org/10.1186/s12916-026-05454-y", "publication_date": "2026-12-04", "authors": ["Johan Hå‌kon Bjø‌rngaard", "Sara Marie Nilsen", "Kjartan Sarheim Anthun", "Andreas Asheim", "Ottar Arild Bjerkeset", "Ragnild Bremnes", "Christina Hansen Edwards", "Neil M Davies", "Trond Hatling", "Tove Røsstad", "Terje Torgersen", "Alexandra Pitman"], "institutions": ["NTNU Samfunnsforskning", "Nord University", "Norwegian Institute of Public Health", "Norwegian University of Science and Technology", "SINTEF", "SINTEF Digital", "St Olav's University Hospital", "Trondheim Kommune"], "type": "article", "topics": ["Suicide and Self-Harm Studies", "Psychiatric care and mental health services", "Emergency and Acute Care Studies"]}
Metadata: {"source": "NVA", "id": "01a29cc760da-08665eed-26e3-4a83-a655-2af1f33530aa", "doi": "10.1186/s12916-026-05454-y", "url": "https://api.nva.unit.no/publication/01a29cc760da-08665eed-26e3-4a83-a655-2af1f33530aa", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "04"}, "created": "2026-12-22T08:04:01.882820314Z", "modified": "2026-12-22T08:08:25.621823068Z", "authors": ["Bjørngaard, Johan Håkon", "Nilsen, Sara Marie", "Anthun, Kjartan Sarheim", "Asheim, Andreas", "Bjerkeset, Ottar", "Bremnes, Ragnild", "Edwards, Christina Hansen", "Davies, Neil Martin", "Hatling, Trond", "Røsstad, Tove", "Torgersen, Terje", "Pitman, Alexandra"], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://link.springer.com/article/10.1186/s12916-026-05454-y"], "retrieved_via": "published_since"}

Background Acute hospital admission is a commonly used intervention for people experiencing mental health crises. However, the evidence supporting its effectiveness in reducing subsequent self-harm or suicide remains limited. We examined the combined risk of self-harm and suicide, as well as health service utilisation and costs, in the period following acute hospital referral compared with no referral, among people experiencing recurrent mental health crises in an out‑of‑hours setting. Methods Using nationwide data from Norwegian out-of-hours primary care services and hospital records between 2015 and 2021, we emulated a target trial. Referral decisions were classified into four mutually exclusive categories: no referral, referral for general medical admission, voluntary psychiatric admission, or involuntary psychiatric admission, and compared using within-individual Poisson regression and instrumental variable analyses. Outcomes included incidence of self-harm/suicide, secondary or primary care follow-up, and hospital costs within 30 days following referral. Results We included 72,328 adults with multiple mental health-related contacts in out-of-hours primary care, totalling 347,941 consultations over seven years. Acute hospital referral occurred in 27% of out-of-hours primary care services contacts. We found that when referred to hospital, patients had similar risk of self-harm/suicide in the period following the index out-of-hours contact compared with periods with no referral. Referral to hospital admission was associated with a 3% (95% confidence interval (CI) -3% to 9%) increased risk of confirmed self-harm/suicide compared with no referral. Effect estimates were similar across admission types compared with no referral: medical/surgical (RR 1.03, 95% CI: 0.87 to 1.23), voluntary psychiatric (RR 1.02, 95% CI: 0.95 to 1.10), and involuntary psychiatric (RR 1.04, 95% CI: 0.95 to 1.13) care. When referred to hospital, patients had similar rates of subsequent secondary and primary care outpatient follow-up appointments. Psychiatric referrals, especially involuntary, were associated with higher hospital costs. Conclusions Our findings do not provide evidence that referral for hospital admission reduces self-harm risk in the 3–30 days following out-of-hours primary care consultations among patients with repeated mental health crises. However, the direct costs of hospital admissions were considerable.

## Satisfaction of Basic Psychological Needs, Social Connectedness, and Perseverance Account for Associations Between Organised Leisure-Time Activity Participation and Well-Being in Early Adolescents
Historikk-ID: 12394
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Catherine Lorentzen, Mari Nicholls Espetvedt, Lars Bauger

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7248762212", "doi": "10.1007/s12187-026-10491-3", "url": "https://doi.org/10.1007/s12187-026-10491-3", "publication_date": "2026-12-08", "authors": ["Catherine Lorentzen", "Mari Nicholls Espetvedt", "Lars Bauger"], "institutions": ["University of South-Eastern Norway"], "type": "article", "links": ["https://link.springer.com/content/pdf/10.1007/s12187-026-10491-3.pdf", "https://link.springer.com/content/pdf/10.1007/s12187-026-10491-3.pdf"], "topics": ["Youth Development and Social Support", "Recreation, Leisure, Wilderness Management", "Psychological Well-being and Life Satisfaction"]}
Metadata: {"source": "NVA", "id": "01a2a279145b-8fc2eaca-27c5-415f-8fe3-494c0a60df8d", "doi": "10.1007/s12187-026-10491-3", "url": "https://api.nva.unit.no/publication/01a2a279145b-8fc2eaca-27c5-415f-8fe3-494c0a60df8d", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "08"}, "created": "2026-12-23T10:36:13.787856847Z", "modified": "2026-12-23T10:44:08.480545675Z", "authors": ["Catherine Anne Nicole Lorentzen", "Mari Katrine Nicholls Espetvedt", "Lars Bauger"], "institutions": [{"nb": "Institutt for helse-, sosial- og velferdsfag", "en": "Department of Health, Social and Welfare Studies"}, {"nb": "Vestfold fylkeskommune"}, {"nb": "Institutt for helse-, sosial- og velferdsfag", "en": "Department of Health, Social and Welfare Studies"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://link.springer.com/article/10.1007/s12187-026-10491-3"], "retrieved_via": "published_since"}

Participation in organised leisure time activities (OLTAs) positively impacts adolescents’ well-being, but the mechanisms underlying these effects remain underexplored. This cross-sectional study investigated whether OLTA participation frequency is associated with subjective well-being (SWB) among Norwegian adolescents aged 11–13 years, whether this association is accounted for by basic psychological needs’ (BPNs) satisfaction within activities, general social connectedness, and perseverance, and whether gender moderates these associations. Results showed small positive associations between OLTA participation frequency and SWB (life satisfaction: β = 0.08, n = 4391; life excitement: β = 0.17, n = 4388). In serial and parallel mediation models (estimated separately for life satisfaction and life excitement), these associations were partly statistically accounted for by three indirect pathways: (1) higher participation frequency was associated with greater BPNs’ satisfaction, which in turn was associated with higher SWB (indirect β = 0.03 for both outcomes); (2) higher participation frequency was associated with greater BPNs’ satisfaction, which was associated with higher social connectedness, and in turn with higher SWB (indirect β = 0.01 for both outcomes); and (3) higher participation frequency was associated with greater perseverance, which was associated with higher SWB (indirect β = 0.01 for both outcomes). Gender did not moderate these indirect associations. These findings indicate that more frequent OLTA participation might contribute to adolescents’ well-being by supporting BPNs, overall social connectedness, and perseverance.

## Age as Proxy for Participation – Global Views on Child Involvement in Decisions About Their Well-Being
Historikk-ID: 14128
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Marit Skivenes

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7250229448", "doi": "10.1163/15718182-bja10087", "url": "https://doi.org/10.1163/15718182-bja10087", "publication_date": "2026-12-10", "authors": ["Marit Skivenes"], "institutions": ["University of Bergen"], "type": "article", "topics": ["Children's Rights and Participation", "Legal and Social Justice Studies", "Ethics and Legal Issues in Pediatric Healthcare"]}
Metadata: {"source": "NVA", "id": "01a2a3a885ae-740bb175-683b-49ca-be9c-b2fdb42fc390", "doi": "10.1163/15718182-bja10087", "url": "https://api.nva.unit.no/publication/01a2a3a885ae-740bb175-683b-49ca-be9c-b2fdb42fc390", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "10"}, "created": "2026-12-23T16:07:40.205865689Z", "modified": "2026-12-23T16:09:56.018823385Z", "authors": ["Marit Skivenes"], "institutions": [{"nb": "Institutt for politikk og forvaltning", "en": "Department of Government"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract This study examines global attitudes toward children’s participation rights through an experimental survey, designed by the author, of over 66,000 respondents across 60 countries, representing 80% of the global population. It investigates whether age functions as a proxy for children’s competency, presenting scenarios involving children aged 5, 10, and 15 to country-representative samples. Despite near-universal ratification of children’s right to express views in matters affecting them, results reveal significant gaps between legal obligations and public support. Because age was randomly assigned, differences in support across age groups can be interpreted as causal effects of age. Around 15% oppose participation even for 15-year-olds, and cross-national variation is substantial: support ranges from 50–60%, largely unaffected by age, in some countries, to 80–90% across all ages in others. Regional differences consistent with theories of welfare-state family culture and power distance emerge for Africa and Asia, though weak. The KidsRights Index shows no association with public support, pointing to a disconnect between institutional commitments and popular attitudes.

## Science and democracy in times of crises
Historikk-ID: 14150
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Cathrine Holst, Øystein Linnebo

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7250258481", "doi": "10.1080/0020174x.2026.2760948", "url": "https://doi.org/10.1080/0020174x.2026.2760948", "publication_date": "2026-12-10", "authors": ["Cathrine Holst", "Øystein Linnebo"], "institutions": ["University of Oslo"], "type": "article", "topics": ["Political Theory and Democracy", "Logic and Philosophy of Science", "Feminist Epistemology and Gender Studies"], "links": ["https://www.tandfonline.com/doi/pdf/10.1080/0020174X.2026.2760948?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/0020174X.2026.2760948?needAccess=true"]}
Metadata: {"source": "NVA", "id": "01a2a4291b29-13165fd8-3064-4da5-b780-660cfa2ea88b", "doi": "10.1080/0020174x.2026.2760948", "url": "https://api.nva.unit.no/publication/01a2a4291b29-13165fd8-3064-4da5-b780-660cfa2ea88b", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "10"}, "created": "2026-12-23T18:28:07.081625829Z", "modified": "2026-12-23T18:29:35.729485613Z", "authors": ["Cathrine Holst", "Øystein Linnebo"], "institutions": [{"nb": "Filosofi", "en": "Philosophy"}, {"nb": "Filosofi", "en": "Philosophy"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

The article is an introduction to the special issue 'Science and democracy in times of crisis' which consists of eight articles. The introduction starts out by clarifying the idea of crisis and the focus of the special issue on societal emergencies, such as global pandemics, democratic backsliding, and environmental crises. It goes on to reflect on how the questions investigated, the cases relied on, but also the arguments of the articles, reflect a situation of crisis. Finally, some ideas and imperatives for future philosophical interrogation of science and democracy are sketched. It is argued that philosophical scholarship should make explicit the implications of its references to crisis, compare cases drawn from circumstances of crisis and ordinary cases, and distinguish between different types of crises. Given that our times are almost continuously ridden by poly-crisis, philosophy must also question the assumption that contemporary circumstances have an 'ordinary' mode at all, untainted by some crisis or other. Possibly, a philosophy of science and democracy cannot but be a philosophy of science and democracy in times of crises.

## Music literacy, musikkliteracy eller musikalsk kompetanse? På vei mot en felles forståelse av utvalgte kjernebegreper i norsk fagspråk
Historikk-ID: 14161
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Katarzyna Julia Leikvoll

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7250265925", "doi": "10.23865/nrme.v7.7409", "url": "https://doi.org/10.23865/nrme.v7.7409", "publication_date": "2026-12-10", "authors": ["Katarzyna Julia Leikvoll"], "institutions": ["University of Bergen"], "type": "article", "links": ["https://nrme.no/index.php/nrme/article/download/7409/12882", "https://nrme.no/index.php/nrme/article/download/7409/12882"], "topics": ["Diverse Music Education Insights", "Music Education and Analysis", "Musicology and Musical Analysis"]}
Metadata: {"source": "NVA", "id": "01a29e03995a-d5f43bf2-5463-448a-a17f-5f22d1f9d409", "doi": "10.23865/nrme.v7.7409", "url": "https://api.nva.unit.no/publication/01a29e03995a-d5f43bf2-5463-448a-a17f-5f22d1f9d409", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "10"}, "created": "2026-12-22T13:49:25.722904129Z", "modified": "2026-12-23T12:04:57.808617046Z", "authors": ["Katarzyna Julia Leikvoll"], "institutions": [{"nb": "Griegakademiet &#8211; Institutt for musikk", "en": "The Grieg Academy &#8211; Department of Music"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

I denne teoretiske artikkelen undersøker jeg hvordan music literacy forstås i nyere engelskspråklig musikkpedagogisk litteratur, og hvordan denne forståelsen kan belyse og problematisere bruken av relaterte norske fagbegreper, inkludert musikkliteracy. Med utgangspunkt i en komparativ begrepsanalyse viser jeg hvordan betydningsinnholdet i literacy-begrepet internasjonalt har utviklet seg fra å være snevert og notasjonsorientert til å romme bredere forståelser knyttet til musikalsk meningsskaping, deltakelse og praksis. I en norsk kontekst er musikkliteracy derimot ofte nært knyttet til beherskelse av musikknotasjon, noe som kan skape uklarhet i faglige samtaler. I artikkelen diskuterer jeg hvordan et norsk begrepsrepertoar, med begreper som musikalsk kompetanse, notekyndighet, noteopplæring og skriftlighet i musikk, kan brukes mer presist og komplementært. Målet er ikke å erstatte literacy-begrepet, men å tydeliggjøre hvilke begreper som egner seg i ulike faglige sammenhenger, og hvordan norsk musikkpedagogikk kan dra nytte av et mer operasjonalisert og kontekstsensitivt begrepsapparat. Abstract in English:Music literacy, musikkliteracy, or musikalsk kompetanse? Towards a common understanding of selected core terms in Norwegian scientific languageThis theoretical article examines how music literacy is understood in recent English-language music education literature, and how this understanding can illuminate and problematize the use of related Norwegian professional terms, including musikkliteracy. Based on a comparative concept analysis, the article shows how the literacy concept internationally has developed from a narrower, notation-oriented meaning to broader understandings connected to musical meaning-making, participation, and practice. In the Norwegian context, however, musikkliteracy is often closely tied to mastery of music notation, which can create ambiguity in professional discussions. The article therefore discusses how a Norwegian repertoire of terms, including musikalsk kompetanse, notekyndighet, noteopplæring og skriftlighet i musikk, can be used more precisely and complementarily. The aim is not to replace the literacy concept, but to clarify which terms are suitable in different professional contexts, and how Norwegian music education can benefit from a more operationalized and context-sensitive conceptual apparatus.

## Towards sustainability of European radiation protection research: the first PIANOFORTE infrastructures workshop
Historikk-ID: 14373
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Elizabeth A. Ainsbury, Christophe Badie, Simon D Bouffler, Jonathan Eakins, Gráinne O’Brien, Florence Miller, Yannick Saintigny, E. Cisbani, C. De Angelis, Alan Henry Tkaczyk, Omid Azimzadeh, Antony Bexon, Francesca Antonelli, Sahar Arjmand, Roberto Catalano, François Chevalier, Katalin Balázs, Hrvoje Brkić, Valentina Dini, Andrea Gandini, Veronika Groma, Eymeric Lafranque, Erica Maremonti, Deborah Helen Oughton, Luka Pavelić, Simonetta Pazzaglia, Ivica Prlić, Gaia Pupillo, Almudena Real, Marc Rousseau, Andrea Salvini, H. Stadtmann, Paul N. Schofield, Benjamin Zorko, G. Cuttone

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7250406986", "doi": "10.1093/rpd/ncag137", "url": "https://doi.org/10.1093/rpd/ncag137", "publication_date": "2026-12-11", "authors": ["Elizabeth A. Ainsbury", "Christophe Badie", "Simon D Bouffler", "Jonathan Eakins", "Gráinne O’Brien", "Florence Miller", "Yannick Saintigny", "E. Cisbani", "C. De Angelis", "Alan Henry Tkaczyk", "Omid Azimzadeh", "Antony Bexon", "Francesca Antonelli", "Sahar Arjmand", "Roberto Catalano", "François Chevalier", "Katalin Balázs", "Hrvoje Brkić", "Valentina Dini", "Andrea Gandini", "Veronika Groma", "Eymeric Lafranque", "Erica Maremonti", "Deborah Helen Oughton", "Luka Pavelić", "Simonetta Pazzaglia", "Ivica Prlić", "Gaia Pupillo", "Almudena Real", "Marc Rousseau", "Andrea Salvini", "H. Stadtmann", "Paul N. Schofield", "Benjamin Zorko", "G. Cuttone"], "institutions": ["Norwegian University of Life Sciences"], "type": "article", "topics": ["Research, Science, and Academia", "Research Data Management Practices", "International Science and Diplomacy"]}
Metadata: {"source": "NVA", "id": "01a29da2b0cf-ea24ac43-dddd-4cbd-b884-fa03fe6b6162", "doi": "10.1093/rpd/ncag137", "url": "https://api.nva.unit.no/publication/01a29da2b0cf-ea24ac43-dddd-4cbd-b884-fa03fe6b6162", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "11"}, "created": "2026-12-22T12:03:34.735130137Z", "modified": "2026-12-22T12:14:28.420011407Z", "authors": ["Elizabeth A Ainsbury", "Christophe Badie", "Simon Bouffler", "Jonathan Eakins", "Grainne O’Brien", "Florence Miller", "Yannick Saintigny", "Evaristo Cisbani", "Cinzia De Angelis", "Alan H Tkaczyk", "Omid Azimzadeh", "Antony Bexon", "Francesca Antonelli", "Sahar Arjmand", "Roberto Catalano", "Francois Chevalier", "Katalin Balázs", "Hrvoje Brkic", "Valentina Dini", "Andrea Gandini", "Veronika Groma", "Eymeric Lafranque", "Erica Maremonti", "Deborah H Oughton", "Luka Pavelic", "Simonetta Pazzaglia", "Ivica Prlic", "Gaia Pupillo", "Almudena Real", "Marc Rousseau", "Andrea Salvini", "Hannes Stadtmann", "Paul Schofield", "Benjamin Zorko", "Giacomo Cuttone"], "institutions": [{"nb": "Storbritannia og Nord-Irland", "en": "United Kingdom"}, {"nb": "UK Health Security Agency", "en": "UK Health Security Agency"}, {"nb": "Imperial College London"}, {"nb": "UK Health Security Agency", "en": "UK Health Security Agency"}, {"nb": "UK Health Security Agency", "en": "UK Health Security Agency"}, {"nb": "Université Paris-Saclay", "en": "University of Paris-Saclay"}, {"nb": "Université Paris-Saclay", "en": "University of Paris-Saclay"}, {"nb": "Istituto Superiore di Sanità", "en": "National Institute of Health"}, {"nb": "Istituto Superiore di Sanità", "en": "National Institute of Health"}, {"nb": "Tartu Ülikool", "en": "University of Tartu"}, {"nb": "Tyskland", "en": "Germany"}, {"nb": "UK Health Security Agency", "en": "UK Health Security Agency"}, {"nb": "ENEA - Italian National Agency for New Technologies, Energy and Sustainable Economic Development", "en": "ENEA - Italian National Agency for New Technologies, Energy and Sustainable Economic Development"}, {"nb": "Istituto Nazionale di Fisica Nucleare", "en": "National Institute of Nuclear Physics"}, {"nb": "Istituto Nazionale di Fisica Nucleare", "en": "National Institute of Nuclear Physics"}, {"nb": "Université de Caen Normandie", "en": "University of Caen Normandy"}, {"nb": "Ungarn", "en": "Hungary"}, {"nb": "Sveučilište Josipa Jurja Strossmayera u Osijeku", "en": "Josip Juraj Strossmayer University of Osijek"}, {"nb": "Istituto Superiore di Sanità", "en": "National Institute of Health"}, {"nb": "Università degli Studi di Pavia", "en": "University of Pavia"}, {"nb": "Ungarn", "en": "Hungary"}, {"nb": "Centre d'étude sur l'Evaluation de la Protection dans le domaine Nucléaire", "en": "Nuclear Protection Evaluation Centre"}, {"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}, {"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}, {"nb": "Kroatia", "en": "Croatia"}, {"nb": "ENEA - Italian National Agency for New Technologies, Energy and Sustainable Economic Development", "en": "ENEA - Italian National Agency for New Technologies, Energy and Sustainable Economic Development"}, {"nb": "Kroatia", "en": "Croatia"}, {"nb": "Istituto Nazionale di Fisica Nucleare", "en": "National Institute of Nuclear Physics"}, {"nb": "CIEMAT - Centro de Investigaciones Energéticas , Medioambientales y Tecnológicas", "en": "CIEMAT - Research Centre for Energy, Environment and Technology"}, {"nb": "Université de Caen Normandie", "en": "University of Caen Normandy"}, {"nb": "Università degli Studi di Pavia", "en": "University of Pavia"}, {"nb": "Tyskland", "en": "Germany"}, {"nb": "University of Cambridge"}, {"nb": "Jožef Stefan Institute", "en": "Jožef Stefan Institute"}, {"nb": "Istituto Nazionale di Fisica Nucleare", "en": "National Institute of Nuclear Physics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

There is a clear and critical need for the international sharing of knowledge, resources, and expertise in all aspects of radiation protection research. Access to common infrastructures and knowledge accelerates the progress of science and facilitates projects which otherwise would be impossible to carry out using local resources alone. Connection, collaboration, and co-operation in a world of FAIR and Open data and harmonized standards provide the best environment in which to do research, and the best value for money for society. Work Package 5 of the PIANOFORTE partnership seeks to address these issues, with researchers and representatives of the radiation protection community working together towards a self-sustaining network of EU radiation protection research infrastructures available for the whole community that, together, implement an agreed set of best practices which include ensuring appropriate access to resources, quality assurance, and sharing of all outputs according to the FAIR principles. This paper summarizes the outcomes of the first PIANOFORTE Infrastructures Workshop which took place in Catania, Italy in 2024, and discusses the potential next steps towards sustainability of EU radiation protection research infrastructures.

## Elranatamab for Relapsed or Refractory Multiple Myeloma after Anti-CD38 Therapy
Historikk-ID: 16897
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Ola Landgren, María‐Victoria Mateos, Aurore Perrot, Cyrille Touzeau, Meletios Athanasios Dimopoulos, Hang Quach, Elena Zamagni, Fredrik Hellem Schjesvold, Luděk Pour, Paola Andrea Ochoa, Miriam Kull, Rayan Kaedbey, Juha Matti Lievonen, Thomas Chalopin, Magnus Moksnes, James Campbell Wagemann, Ronan Le Calloch, Simon L. Hallam, Tobias Schmidt Slørdahl, Jorge H. Milone, Monika Martha Engelhardt, Sebastian Schlaweck, Laura Abril Sabater, Jindriska Lindsay, Supratik Basu, Hannah Victoria Giles, Vittorio Montefusco, Catharina H. M. J. van Elssen, Max Flogegård, Saulius Kazmiems Girnius, Youngil Koh, Hiroshi Handa, Jaimal Kothari, Natalie S. Callander, Javier de la Rubia, Steven Robert Schuster, Fangxin Hong, Ashleigh O’Connell, Anne Yver, Samhita Chakraborty, Charlotte Pawlyn

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252398806", "doi": "10.1056/nejmoa2613294", "url": "https://doi.org/10.1056/nejmoa2613294", "publication_date": "2026-12-15", "authors": ["Ola Landgren", "María‐Victoria Mateos", "Aurore Perrot", "Cyrille Touzeau", "Meletios Athanasios Dimopoulos", "Hang Quach", "Elena Zamagni", "Fredrik Hellem Schjesvold", "Luděk Pour", "Paola Andrea Ochoa", "Miriam Kull", "Rayan Kaedbey", "Juha Matti Lievonen", "Thomas Chalopin", "Magnus Moksnes", "James Campbell Wagemann", "Ronan Le Calloch", "Simon L. Hallam", "Tobias Schmidt Slørdahl", "Jorge H. Milone", "Monika Martha Engelhardt", "Sebastian Schlaweck", "Laura Abril Sabater", "Jindriska Lindsay", "Supratik Basu", "Hannah Victoria Giles", "Vittorio Montefusco", "Catharina H. M. J. van Elssen", "Max Flogegård", "Saulius Kazmiems Girnius", "Youngil Koh", "Hiroshi Handa", "Jaimal Kothari", "Natalie S. Callander", "Javier de la Rubia", "Steven Robert Schuster", "Fangxin Hong", "Ashleigh O’Connell", "Anne Yver", "Samhita Chakraborty", "Charlotte Pawlyn"], "institutions": ["Oslo University Hospital", "St Olav's University Hospital", "Sykehuset i Vestfold"], "type": "article", "topics": ["Multiple Myeloma Research and Treatments", "Monoclonal and Polyclonal Antibodies Research", "Protein Degradation and Inhibitors"]}
Metadata: {"source": "NVA", "id": "01a29d02cd5a-08e5df3a-e121-4a04-bb2a-0d16927a05fe", "doi": "10.1056/nejmoa2613294", "url": "https://api.nva.unit.no/publication/01a29d02cd5a-08e5df3a-e121-4a04-bb2a-0d16927a05fe", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-22T09:08:56.282130081Z", "modified": "2026-12-22T09:46:05.226661538Z", "authors": ["Ola Landgren", "María Victoria Mateos", "Aurore Perrot", "Cyrille Touzeau", "Meletios A. Dimopoulos", "Hang Quach", "Elena Zamagni", "Fredrik Schjesvold", "Ludek Pour", "Paola Ochoa", "Miriam Kull", "Rayan Kaedbey", "Juha Lievonen", "Thomas Chalopin", "Magnus Moksnes", "James Campbell Wagemann", "Ronan Le Calloch", "Simon Hallam", "Tobias Schmidt Slørdahl", "Jorge Milone", "Monika Engelhardt", "Sebastian Schlaweck", "Laura Abril Sabater", "Jindriska Lindsay", "Supratik Basu", "Hannah Giles", "Vittorio Montefusco", "Catharina van Elssen", "Max Flogegård", "Saulius Girnius", "Youngil Koh", "Hiroshi Handa", "Jaimal Kothari", "Natalie Callander", "Javier de la Rubia", "Steven Schuster", "Fangxin Hong", "Ashleigh O’Connell", "Anne Yver", "Samhita Chakraborty", "Charlotte Pawlyn"], "institutions": [{"nb": "University of Miami", "en": "University of Miami"}, {"nb": "Universidad de Salamanca", "en": "University of Salamanca"}, {"nb": "Frankrike", "en": "France"}, {"nb": "Centre Hospitalier Universitaire de Nantes", "en": "Centre Hospitalier Universitaire de Nantes"}, {"nb": "Korea University"}, {"nb": "National and Kapodistrian University of Athens", "en": "National and Kapodistrian University of Athens"}, {"nb": "University of Melbourne"}, {"nb": "Università degli Studi di Bologna", "en": "University of Bologna"}, {"nb": "Avdeling for immunologi og transfusjonmedisin", "en": "Department of Immunology"}, {"nb": "Fakultní Nemocnice Brno", "en": "University Hospital Brno"}, {"nb": "Argentina", "en": "Argentina"}, {"nb": "Tyskland", "en": "Germany"}, {"nb": "McGill University"}, {"nb": "HUS Helsingin Yliopistollinen Sairaala", "en": "HUS Helsinki University Hospital"}, {"nb": "Frankrike", "en": "France"}, {"nb": "Medisinsk klinikk", "en": "Division of Medicine"}, {"nb": "Chile", "en": "Chile"}, {"nb": "Frankrike", "en": "France"}, {"nb": "St Bartholomew's Hospital"}, {"nb": "Institutt for klinisk og molekylær medisin", "en": "Department of Clinical and Molecular Medicine"}, {"nb": "Argentina", "en": "Argentina"}, {"nb": "Albert-Ludwigs-Universität Freiburg", "en": "University of Freiburg"}, {"nb": "Universitätsklinikum Bonn", "en": "University Hospital Bonn"}, {"nb": "Universitat Autònoma de Barcelona", "en": "Autonomous University of Barcelona"}, {"nb": "Storbritannia og Nord-Irland", "en": "United Kingdom"}, {"nb": "University of Wolverhampton"}, {"nb": "Storbritannia og Nord-Irland", "en": "United Kingdom"}, {"nb": "Italia", "en": "Italy"}, {"nb": "Universiteit Maastricht", "en": "Maastricht University"}, {"nb": "Sverige", "en": "Sweden"}, {"nb": "USA", "en": "USA"}, {"nb": "Seoul National University"}, {"nb": "Gunma Daigaku", "en": "Gunma University"}, {"nb": "Storbritannia og Nord-Irland", "en": "United Kingdom"}, {"nb": "University of Wisconsin-Madison"}, {"nb": "Hospital Universitari i Politècnic La Fe de Valencia"}, {"nb": "USA", "en": "USA"}, {"nb": "Pfizer Inc."}, {"nb": "Pfizer Inc."}, {"nb": "Frankrike", "en": "France"}, {"nb": "Pfizer Inc."}, {"nb": "Institute of Cancer Research"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

BACKGROUND: Patients with relapsed or refractory multiple myeloma after anti-CD38 therapy need effective and convenient treatment options. METHODS: We conducted a phase 3 trial to evaluate elranatamab, a BCMA-CD3 bispecific antibody, in patients with relapsed or refractory multiple myeloma who had received one to four previous lines of therapy, including anti-CD38 therapy and lenalidomide. Patients were randomly assigned to receive elranatamab or the investigator's choice of combination therapy: elotuzumab-pomalidomide-dexamethasone, pomalidomide-bortezomib-dexamethasone, or carfilzomib-dexamethasone. Elranatamab dose intensity was reduced from a once-weekly dose in cycle 1 to once every 2 weeks in cycles 2 and 3 and then once every 4 weeks, regardless of disease response. The primary end point was progression-free survival, assessed by independent review. The key secondary end point was overall survival. Additional secondary end points included a complete response or better and minimal residual disease (MRD) negativity. Here, we report the results from the prespecified second interim analysis. RESULTS: Overall, 263 patients were assigned to elranatamab and 260 to combination therapy. At a median follow-up of 9.6 months, treatment with elranatamab significantly prolonged progression-free survival as compared with combination therapy (P<0.001); 12-month progression-free survival was 74.1% with elranatamab and 48.3% with combination therapy. The results appeared to favor elranatamab across most clinically relevant subgroups. Data on overall survival remain immature. A complete response or better occurred in 42.6% of patients with elranatamab and in 7.7% with combination therapy; MRD negativity was reported in 26.6% and 1.2%, respectively. Grade 3 or 4 adverse events occurred in 72.9% and 66.9%, and fatal adverse events in 2.7% and 3.6%. Among elranatamab-treated patients, cytokine release syndrome occurred in 69.8% and immune effector cell-associated neurotoxicity syndrome in 3.9%. Grade 3 or 4 infections occurred in 26.7% of patients with elranatamab and in 18.1% with combination therapy. CONCLUSIONS: In patients with multiple myeloma previously treated with anti-CD38 therapy and lenalidomide, treatment with elranatamab led to significantly longer progression-free survival than the investigator's choice of combination therapy; however, the risk of infection associated with elranatamab warrants monitoring and proactive management. (Funded by Pfizer; MagnetisMM-32 ClinicalTrials.gov number, NCT06152575.).

## Physics-based digital twin for fixed monopile offshore wind turbines
Historikk-ID: 16984
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Nursultan Jyeniskhan, ΔΗΜΗΤΡΙΟΣ ΠΑΥΛΟΥ, Hojjat Adeli

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252480245", "doi": "10.1680/jmaen.26.00066", "url": "https://doi.org/10.1680/jmaen.26.00066", "publication_date": "2026-12-16", "authors": ["Nursultan Jyeniskhan", "ΔΗΜΗΤΡΙΟΣ ΠΑΥΛΟΥ", "Hojjat Adeli"], "institutions": ["University of Stavanger"], "type": "article", "topics": ["Wind Energy Research and Development", "Wave and Wind Energy Systems", "Wind Turbine Control Systems"]}
Metadata: {"source": "NVA", "id": "01a29dab97f1-4a3f228f-dd8e-4f9b-9185-a3e3dbd4ac54", "doi": "10.1680/jmaen.26.00066", "url": "https://api.nva.unit.no/publication/01a29dab97f1-4a3f228f-dd8e-4f9b-9185-a3e3dbd4ac54", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T12:13:18.192673436Z", "modified": "2026-12-22T12:16:33.497786321Z", "authors": ["Nursultan Jyeniskhan", "Dimitrios Pavlou", "Hojjat Adeli"], "institutions": [{"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "The Ohio State University"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Digital twins (DTs) open many possibilities by deploying emerging technologies and immersive visualisation. In this study, a DT framework for offshore wind turbines (OWTs) is developed. A simulation of a fixed-bottom monopile foundation OWT was performed considering the aero-hydro-servo-elastic interaction. To this end, the OpenFAST platform was selected due to its accessibility and open-access nature. Custom-developed Python scripts ensure automated workflow from input parameterisation, simulation execution, and capturing and postprocessing of simulation outputs. Operational and structural outputs, including power generation, rotor speed, bending moment distribution, and tower-top displacements, are treated as synthetic sensor data and reconstructed using temporal interpolation and deterministic time series. Beam theory is used for the bending stress distribution for both visualisation and stress calculation at the critical areas of the tower. Mean absolute error, root mean square error (RMSE), and normalised RMSE results demonstrate strong agreement between the DT and the reference model, with minor deviations in structural deflection attributed to the dynamic component. Real-time performance evaluation shows stable execution at interactive frame rates with negligible latency. This work unifies physics-based and visualisation-driven DT approaches, previously treated separately, into a single platform that enables practical pathways for operator training and condition monitoring.

## A qualitative study of nurse educators’ experiences with simulation-based learning in critical care nursing education in Norway
Historikk-ID: 17263
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Olesen, Susanne, Bredesen, Ida Marie, Heyn, Lena Günterberg, Eide, Hilde, Mattsson, Janet, Johansen, Edda

Metadata: {"source": "NVA", "id": "01a2805c9b88-21255d43-9444-4617-8190-629414afeb41", "doi": "10.1186/s12912-026-05493-z", "url": "https://api.nva.unit.no/publication/01a2805c9b88-21255d43-9444-4617-8190-629414afeb41", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "14"}, "created": "2026-12-16T19:38:02.503998753Z", "modified": "2026-12-16T19:41:42.883783822Z", "authors": ["Olesen, Susanne", "Bredesen, Ida Marie", "Heyn, Lena Günterberg", "Eide, Hilde", "Mattsson, Janet", "Johansen, Edda"], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://link.springer.com/article/10.1186/s12912-026-05493-z"], "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a29d66c331-38d6e2f0-f115-46a8-a993-9edf3489434c", "doi": "10.1186/s12912-026-05493-z", "url": "https://api.nva.unit.no/publication/01a29d66c331-38d6e2f0-f115-46a8-a993-9edf3489434c", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "14"}, "created": "2026-12-22T10:58:07.280982651Z", "modified": "2026-12-22T11:49:53.413459060Z", "authors": ["Susanne Olesen", "Ida Marie Bredesen", "Lena Heyn", "Hilde Eide", "Janet Mattsson", "Edda Aslaug Johansen"], "institutions": [{"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Ortopedisk avdeling", "en": "Department of Orthopaedic Surgery"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Karolinska Institutet", "en": "Karolinska Institutet"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Drammen sykehus"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://link.springer.com/article/10.1186/s12912-026-05493-z"], "retrieved_via": "published_since"}

Simulation-based learning is recognized as an effective pedagogical approach in nursing education. Prior research has focused on student outcomes and facilitation strategies in undergraduate and continuing education, but less attention has been given to nurse educators’ experiences with simulation-based learning in master’s-level critical care nursing programs. Facilitators must balance clinical authenticity with pedagogical support, adapt to diverse learning needs, create psychologically safe environments and promote reflective learning. There is limited knowledge about how nurse educators experience and enact their facilitation role, particularly in Norway. The aim of this study is to explore the experiences of nurse educators with primary responsibility for simulation-based learning in master’s-level critical care nursing education. This is an exploratory study with a qualitative approach using reflexive thematic analysis. This study was conducted in Norway, where critical care nursing education is offered at the master’s level. Contextual information about educational institutions was collected with a questionnaire before the interview. Nine educators from eight educational institutions were interviewed in eight sessions. Participants were selected based on their specific responsibility for simulation within critical care nursing education. The interview guide was based on the didactic relational model by Bjørndal and Lieberg. Three main themes were identified: complex competence, careful facilitation, and system barriers. Complex competence concerned the mentally demanding nature of SBL and the need for broad facilitation skills, including experience-based, pedagogical, professional and technical competence, as well as continuity and peer support to build confidence. Careful facilitation described preparation, creation of safe and progressive learning environments, and tailoring scenarios and roles to students’ experiences. System barriers captured misalignment between strategic ambitions and available time, resources and technical support, making personal engagement and support by leaders crucial for sustaining high-quality simulation. The nurse educators in our study described simulation-based learning as both valuable and demanding. Their accounts suggest that effective simulation relies on the interplay between educator expertise, learner-centered facilitation, and organizational conditions. For facilitators and educational leaders, these perceptions highlight that the implementation of simulation-based learning depends not only on individual competence but also on sufficient time, continuity, and organisational support.

## Lesson study for teacher professional development in hybrid environments: lessons from a North–South mathematics education collaboration in Malawi
Historikk-ID: 17523
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Arne Jakobsen, Mercy Kazima

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252537888", "doi": "10.1007/s11858-026-01879-0", "url": "https://doi.org/10.1007/s11858-026-01879-0", "publication_date": "2026-12-16", "authors": ["Arne Jakobsen", "Mercy Kazima"], "institutions": ["University of Stavanger"], "type": "article", "links": ["https://link.springer.com/content/pdf/10.1007/s11858-026-01879-0.pdf", "https://link.springer.com/content/pdf/10.1007/s11858-026-01879-0.pdf"], "topics": ["Mathematics Education and Teaching Techniques", "Teacher Education and Leadership Studies", "History and Theory of Mathematics"]}
Metadata: {"source": "NVA", "id": "01a29db1b936-e21ccdd0-a630-42b7-bf2c-930f1fd30b08", "doi": "10.1007/s11858-026-01879-0", "url": "https://api.nva.unit.no/publication/01a29db1b936-e21ccdd0-a630-42b7-bf2c-930f1fd30b08", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T12:19:59.926240426Z", "modified": "2026-12-22T12:25:39.931689275Z", "authors": ["Arne Jakobsen", "Mercy Kazima"], "institutions": [{"nb": "Inst. for grunnskolelærerutdanning, idrett og spesialpedagogikk", "en": "Department of Education and Sports Science"}, {"nb": "University of Malawi"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study reports from the North–South collaboration project Strengthening Numeracy in the Early Years of Primary Education through Professional Development of Teachers (2016–2022), which aimed to strengthen mathematics teaching in Malawi through professional development using Lesson Study (LS). The project involved 138 teachers from a rural area in Malawi. Drawing on Ball et al.’s framework of the mathematical tasks of teaching and sociocultural perspectives of learning, particularly boundary crossing and boundary objects, the study investigates what professional knowledge became visible and how it developed through LS across four collaborative levels. Teachers’ lesson plans, notebook reflections, and written reflections from project team members were analysed thematically. The study addresses four research questions concerning professional knowledge development in (1) teacher–teacher LS collaboration within LS groups, (2) collaboration between teachers from different LS groups, (3) collaboration between teachers and the project team, and (4) collaboration between the Norwegian and Malawian project teams. The findings show that LS functions as a hybrid collaborative boundary space where participants engage with different professional perspectives. Within LS groups, teachers moved from transmissive views of teaching towards approaches emphasising learners’ active engagement with mathematical tasks. Cross-group sharing of research lessons enabled teachers to learn instructional strategies and reflect on their practices. Collaboration between teachers and the project team refined lesson design and highlighted context-specific practices. Collaboration between the Norwegian and Malawian project teams fostered reciprocal learning about LS implementation and mathematics teaching in resource-constrained contexts. Overall, the study demonstrates the potential of LS to support professional learning in international teacher education collaborations.

## A “Good and Useful Thing”: The Reception of the Silvester Legend in Twelfth-Century Norway and Iceland
Historikk-ID: 17596
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Synnøve Myking

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252602226", "doi": "10.33112/gripla.37.3", "url": "https://doi.org/10.33112/gripla.37.3", "publication_date": "2026-12-15", "authors": ["Synnøve Myking"], "institutions": ["University of Oslo"], "type": "article", "links": ["https://gripla.arnastofnun.is/gripla/article/download/600/487", "https://gripla.arnastofnun.is/gripla/article/download/600/487"], "topics": ["Medieval Literature and History", "Viking Age and Medieval Scandinavia", "Historical, Literary, and Cultural Studies"]}
Metadata: {"source": "NVA", "id": "01a2a2dcfe1e-faaac2ba-9132-49cb-83a4-a2868b36f249", "doi": "10.33112/gripla.37.3", "url": "https://api.nva.unit.no/publication/01a2a2dcfe1e-faaac2ba-9132-49cb-83a4-a2868b36f249", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-23T12:25:21.694547975Z", "modified": "2026-12-23T12:34:00.436539618Z", "authors": ["Synnøve Midtbø Myking"], "institutions": [{"nb": "Det norske institutt i Roma", "en": "The Norwegian Institute in Rome"}, {"nb": "Institutt for lingvistiske, litterære og estetiske studier", "en": "Department of Linguistic, Literary and Aesthetic studies"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This article examines the reception of the Donation of Constantine and the Silvester legend in twelfth-century Norway and Iceland, connecting for the first time the Old Norse Silvesters saga to the references to Constantine and Silvester in Niðarós during the archiepiscopate of Eysteinn Erlendsson (d. 1188). These references are commonly interpreted as expressions of Eysteinn’s reforminfluenced politics and desire to use the Donation to obtain privileges for his church. The article reconsiders this interpretation in light of a close reading of the evidence, arguing that neither in Silvesters saga and contemporary Icelandic sources nor in the references to Constantine and Silvester in twelfth-century Niðarós was the Donation motif a prominent part of the legend’s reception. Rather, other aspects of the story, including the potential for both Silvester and Constantine to serve as role models, are reflected in the evidence and, therefore, were probably of more importance to the audiences.

## “Identity-related, you’re like a leftover”: experiences of cumulative discrimination in the education system among young Kvens and Norwegian-Finns
Historikk-ID: 17734
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Soile Päivikki Hämäläinen, Britt‐Inger Keisu, Sofie Kampen, Anita Salamonsen

Metadata: {"source": "NVA", "id": "01a2886e593b-5a57d39a-396b-4312-9b3d-d091a5be41c5", "doi": "10.1080/22423982.2026.2778894", "url": "https://api.nva.unit.no/publication/01a2886e593b-5a57d39a-396b-4312-9b3d-d091a5be41c5", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-18T09:14:22.907087921Z", "modified": "2026-12-18T09:19:20.840152756Z", "authors": ["Soile Päivikki Hämäläinen", "Britt-Inger Keisu", "Sofie Kampen", "Anita Salamonsen"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252673202", "doi": "10.1080/22423982.2026.2778894", "url": "https://doi.org/10.1080/22423982.2026.2778894", "publication_date": "2026-12-17", "authors": ["Soile Päivikki Hämäläinen", "Britt‐Inger Keisu", "Sofie Kampen", "Anita Salamonsen"], "institutions": ["UiT The Arctic University of Norway"], "type": "article", "links": ["https://www.tandfonline.com/doi/pdf/10.1080/22423982.2026.2778894?needAccess=true", "https://www.tandfonline.com/doi/pdf/10.1080/22423982.2026.2778894?needAccess=true"], "topics": ["Racial and Ethnic Identity Research", "Indigenous Health, Education, and Rights", "Migration, Education, Indigenous Social Dynamics"]}
Metadata: {"source": "NVA", "id": "01a29d777f0e-40a62a7a-b9f0-4d1d-877c-37d55576a695", "doi": "https://www.tandfonline.com/doi/full/10.1080/22423982.2026.2778894", "url": "https://api.nva.unit.no/publication/01a29d777f0e-40a62a7a-b9f0-4d1d-877c-37d55576a695", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-22T11:16:23.950833798Z", "modified": "2026-12-22T21:39:54.003914616Z", "authors": ["Soile Päivikki Hämäläinen", "Britt-Inger Keisu", "Sofie Kampen", "Anita Salamonsen"], "institutions": [{"nb": "Regionalt kunnskapssenter for barn og unge - Nord"}, {"nb": "Umeå universitet", "en": "Umeå University"}, {"nb": "Forskningsgruppe for barne- og familievern"}, {"nb": "Avdeling for kvalitet og helseteknologi", "en": "Department of Quality and Health Technology"}, {"nb": "Forskningsgruppe for barne- og familievern"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Discrimination, whether intentional or not, has well-known negative health effects on individuals and groups. Youth with Kven and Norwegian-Finnish backgrounds live with the consequences of forced assimilation and Norwegianization, which deprived many of their language and cultural markers. Yet, education about this minority and its history is rarely included in Norwegian schools, and these youth have hardly been studied. Qualitative interviews with 21 participants aged 16 to 35 were conducted during 2024. Most of the participants lived in or originated from Northern Norway. The study shows that Kven and Norwegian-Finnish youth encounter interlinked forms of direct and indirect discrimination-through invisibilizing, diminishing, ridiculing, misdefining, and ignorance-which together produce cumulative discrimination across the educational system. The youths' responses to discrimination demonstrate agency and resilience. The youth also propose improvements to educational practices that would ensure they are seen and recognized as valued members of society, thereby helping counter cumulative discrimination and aligning schools more closely with democratic values of equality and human rights.

## Wohnen und Wohnräume. Zur Darstellung von Zeitgeschichte in deutschsprachiger Gegenwartsliteratur
Historikk-ID: 19072
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Thorsten Päplow, Linda Karlsson Hammarfelt, Edgar Platen

Metadata: {"source": "NVA", "id": "01a134b15956-379806a1-7121-4963-87b0-3a0b320ddca0", "url": "https://api.nva.unit.no/publication/01a134b15956-379806a1-7121-4963-87b0-3a0b320ddca0", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-10-13T09:56:40.406272320Z", "modified": "2026-12-21T11:04:27.203005166Z", "authors": ["Thorsten Päplow", "Linda Karlsson Hammarfelt", "Edgar Platen"], "institutions": [{"nb": "Institutt for fremmedspråk og oversetting", "en": "Department of Foreign Languages and Translation"}, {"nb": "Göteborgs universitet", "en": "University of Gothenburg"}, {"nb": "Göteborgs universitet", "en": "University of Gothenburg"}], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "modified_since", "doi": "https://www.iudicium.de/katalog/86205-771.htm"}
Metadata: {"source": "NVA", "id": "01a134b8604a-fd7857ab-b45b-4ed6-96be-48121aaf53db", "doi": "https://www.iudicium.de/katalog/86205-771.htm", "url": "https://api.nva.unit.no/publication/01a134b8604a-fd7857ab-b45b-4ed6-96be-48121aaf53db", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-10-13T10:04:20.938098814Z", "modified": "2026-12-18T17:04:53.203536093Z", "authors": ["Thorsten Päplow"], "institutions": [{"nb": "Institutt for fremmedspråk og oversetting", "en": "Department of Foreign Languages and Translation"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "modified_since"}
Metadata: {"source": "NVA", "id": "01a29d8d522b-dfbb07a1-5c07-4227-8987-e4ace5e5374a", "doi": "https://www.iudicium.de/katalog/86205-771.htm", "url": "https://api.nva.unit.no/publication/01a29d8d522b-dfbb07a1-5c07-4227-8987-e4ace5e5374a", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T11:40:14.251424636Z", "modified": "2026-12-22T11:44:47.856104437Z", "authors": ["Elin Nesje Vestli"], "institutions": [{"nb": "Institutt for språk, litteratur og kultur", "en": "Department of Languages, Literature and Culture"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Multi-criteria evaluation of explainable AI in health research: application to pain and psychological distress in young adults
Historikk-ID: 19319
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Martin Gorosito, Anis Yazidi, Bjørnar Berg, Britt Elin Øiestad, Børge Sivertsen, Kåre Rønn Richardsen, Margreth Grotle, Hårek Haugerud

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252909971", "doi": "10.1186/s12911-026-03996-y", "url": "https://doi.org/10.1186/s12911-026-03996-y", "publication_date": "2026-12-18", "authors": ["Martin A Gorosito", "Anis Yazidi", "Bjørnar Berg", "Britt Elin Øiestad", "Børge Sivertsen", "Kåre Rønn Richardsen", "Margreth Grotle", "Hårek Haugerud"], "institutions": ["Fonna Hospital Trust", "Norwegian Institute of Public Health", "Oslo University Hospital", "OsloMet – Oslo Metropolitan University", "University of Oslo", "University of South-Eastern Norway"], "type": "article", "topics": ["Explainable Artificial Intelligence (XAI)", "Artificial Intelligence in Healthcare", "Machine Learning in Healthcare"]}
Metadata: {"source": "NVA", "id": "01a2a675afac-e37833e0-c4f7-44ab-91fa-aa395fdac1d5", "doi": "10.1186/s12911-026-03996-y", "url": "https://api.nva.unit.no/publication/01a2a675afac-e37833e0-c4f7-44ab-91fa-aa395fdac1d5", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-24T05:11:00.268968418Z", "modified": "2026-12-24T05:17:11.041770866Z", "authors": ["Martin Gorosito", "Anis Yazidi", "Bjørnar Berg", "Britt Elin Øiestad", "Børge Sivertsen", "Kåre Rønn Richardsen", "Margreth Grotle", "Hårek Haugerud"], "institutions": [{"nb": "Institutt for informasjonsteknologi", "en": "Department of Computer Science"}, {"nb": "Simula", "en": "Simula"}, {"nb": "Avdeling for plastikk og rekonstruktiv kirurgi", "en": "Department of Plastic and Reconstructive Surgery"}, {"nb": "Institutt for informasjonsteknologi", "en": "Department of Computer Science"}, {"nb": "Vitenskapelige beregninger og maskinlæring", "en": "Scientific Computing and Machine Learning"}, {"nb": "Fakultet for helsevitenskap", "en": "Faculty of Health Sciences"}, {"nb": "Masterspesialiseringer", "en": "Postgraduate Studies"}, {"nb": "Avdeling for helsefremmende arbeid", "en": "Health Promotion"}, {"nb": "Forsknings- og innovasjonsavdelingen", "en": "Department of Research and Innovation"}, {"nb": "Fakultet for helse- og sosialvitenskap", "en": "Faculty of Health and Social Sciences"}, {"nb": "Masterspesialiseringer", "en": "Postgraduate Studies"}, {"nb": "Institutt for informasjonsteknologi", "en": "Department of Computer Science"}, {"nb": "Software engineering", "en": "Software Engineering"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract Background Ensuring transparency and trustworthiness in machine learning models is essential in research. However, explanation quality remains difficult to assess due to the lack of standard evaluation practices. This study applies a unified, multi-criteria framework to systematically evaluate explanation quality across intrinsically interpretable and post-hoc explainability methods. Methods Using data from the Norwegian Students’ Health and Well-being Survey (SHoT2018; n  = 34,469), three binary classification datasets were constructed representing chronic pain, psychological distress, and their co-occurrence against a healthy group. Four explainability methods were evaluated: Logistic Regression, Tsetlin Machines, and the post-hoc explainers SHAP and LIME applied to a CatBoost classifier. Explanation quality was assessed globally using four properties—Correctness, Continuity, Consistency, and Coherence—and locally for SHAP and LIME. Results Predictive performance was similar across models, yet explanation quality varied substantially. SHAP demonstrated the strongest global Correctness, while Logistic Regression provided the most stable and reproducible explanations, particularly in Consistency. SHAP and LIME exhibited reduced stability in local explanations. Tsetlin Machines underperformed with feature-importance-based evaluation but may provide additional interpretability strengths not captured by these metrics. Higher explanation quality correlated with improved model discrimination. Conclusion Explanation quality varied substantially across XAI methods despite comparable predictive accuracy, highlighting the need for structured, multi-dimensional evaluation. The framework was generalisable across models but limited by its reliance on feature importance and a single survey-based dataset. No method was universally optimal; however, they provided complementary strengths. Combining multiple XAI approaches can enhance the reliability and trustworthiness of model interpretation in health research. Although demonstrated in a health survey setting, the framework is broadly applicable, and future work should integrate human-grounded evaluation to ensure explanations are meaningful for end-users. Clinical trial number Not applicable.

## Likeverdig partnerskap mellom lærerutdanningsbarnehager og barnehagelærerutdanningen, hva innebærer det?
Historikk-ID: 19323
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Lillian Ylvisåker Pedersen, Ruth Ingrid Skoglund, Hege Wergerdahl

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252912943", "doi": "10.23865/nbf.v23.892", "url": "https://doi.org/10.23865/nbf.v23.892", "publication_date": "2026-12-17", "authors": ["Lillian Ylvisåker Pedersen", "Ruth Ingrid Skoglund", "Hege Wergerdahl"], "institutions": ["Western Norway University of Applied Sciences"], "type": "article", "topics": ["Teacher Education and Leadership Studies", "Early Childhood Education and Development", "Innovative Education and Learning Practices"], "links": ["https://nordiskbarnehageforskning.no/index.php/nbf/article/download/892/1350", "https://nordiskbarnehageforskning.no/index.php/nbf/article/download/892/1350"]}
Metadata: {"source": "NVA", "id": "01a29cc3299b-e690dd02-3add-4d13-963d-b9c833b59bd0", "doi": "10.23865/nbf.v23.892", "url": "https://api.nva.unit.no/publication/01a29cc3299b-e690dd02-3add-4d13-963d-b9c833b59bd0", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T07:59:25.595751537Z", "modified": "2026-12-22T09:05:03.692666758Z", "authors": ["Lillian Ylvisåker Pedersen", "Ruth Ingrid Skoglund", "Hege Wergedahl", "Mari Engesæter", "Johanne Geitung Håvik", "Hege Johansen", "Remi Kaldhussæter"], "institutions": [{"nb": "Inst. for ped., religion og samfunnsfag", "en": "Department of Pedagogy, Religion and Social Studies"}, {"nb": "Inst. for ped., religion og samfunnsfag", "en": "Department of Pedagogy, Religion and Social Studies"}, {"nb": "Inst. for idrett, kosthald og naturfag", "en": "Department of Sport, Food and Natural Sciences"}, {"nb": "Diverse norske bedrifter og organisasjoner"}, {"nb": "Inst. for ped., religion og samfunnsfag", "en": "Department of Pedagogy, Religion and Social Studies"}, {"nb": "Diverse norske bedrifter og organisasjoner"}, {"nb": "Inst. for ped., religion og samfunnsfag", "en": "Department of Pedagogy, Religion and Social Studies"}, {"nb": "Diverse norske bedrifter og organisasjoner"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://nordiskbarnehageforskning.no/index.php/nbf/article/view/892"], "retrieved_via": "published_since"}

Artikkelen bygger på en studie av hvordan partnerskapet mellom lærerutdanningsbarnehager (LUbarnehager) og en høgskole erfares av barnehagene, og hva som trengs for å styrke et likeverdig partnerskap. Med en medforskende tilnærming og ved bruk av refleksiv tematisk analyse, analyseres fire timer med lydopptak fra et erfaringsseminar. Fire representanter fra fire LU-barnehager deltok i analysene. Teoretisk ramme er tredje generasjons aktivitetsteori, med vekt på grensekryssing, grensemeklere, grenseobjekter og «det tredje rommet». Tre hovedtemaer kom til syne gjennom analysen: 1) «Fra famling til flyt» — formelle roller (LU- og FoU-kontakter, prosjektleder) bidrar til stabilitet; 2) «Tiltak for samarbeid» — felles kompetanseheving, hospitering og samarbeid om praksisoppgaver styrker relasjoner og praksisnærhet; 3) «Systemiske utfordringer» — manglende systematikk, asymmetrisk styring fra høgskolen, utilstrekkelig involvering i verktøyinnføring (MOSO) og vansker med delte stillinger som hemmer likeverdighet. Sentralt i artikkelen er at likeverdighet må bygges gjennom institusjonaliserte møteplasser, forhandlinger om felles mål, samt organisering som støtter gjensidig påvirkning og læring mellom de to aktivitetssystemene. ENGLISH ABSTRACT Equitable partnership – what does it entail? This study examines how the partnership between teacher-education kindergartens (LU-kindergartens) and a university is experienced by the kindergartens, and what is required to strengthen an equitable partnership. With a co-research approach and using reflexive thematic analysis, 4 hours of audio recordings from an experiential seminar are analyzed. Four representatives from four LU kindergartens participated in the analyses. The theoretical framework is third-generation activity theory, with emphasis on boundary crossing, boundary brokers, boundary objects, and the “third space.” Three main themes became visible through the analysis: (1) “From fumbling to flow” — formalised roles (LU- and R&D- contacts, project leader) contribute to stability; (2) “Measures for collaboration” — joint professional development, staff hospitations, and co‑development of practice tasks strengthen relationships and practice‑relatedness; and (3) “Structural challenges” — lack of systemic coordination, asymmetrical governance from the college, insufficient involvement in tool implementation (MOSO), and difficulties establishing shared posts impede equity. Central to the article is that equality must be built through institutionalized meeting places, negotiations over common goals, and systems that legitimize mutual influence and learning between the two activity systems.

## Erfarne sykepleiere og deres praktisering av selvivaretakelse i psykisk helsevern. En kvalitativ intervjustudie
Historikk-ID: 19341
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Daniel Langerud, Margareth Kristoffersen

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7252931442", "doi": "10.18261/nsf.16.3.7", "url": "https://doi.org/10.18261/nsf.16.3.7", "publication_date": "2026-12-18", "authors": ["Daniel Langerud", "Margareth Kristoffersen"], "institutions": ["University of Stavanger"], "type": "article", "topics": ["Mindfulness and Compassion Interventions", "Occupational Health and Burnout", "Psychological Well-being and Life Satisfaction"]}
Metadata: {"source": "NVA", "id": "01a29d3325ef-cb3a65bd-01c3-4887-8c0a-2a62896ebb9c", "doi": "10.18261/nsf.16.3.7", "url": "https://api.nva.unit.no/publication/01a29d3325ef-cb3a65bd-01c3-4887-8c0a-2a62896ebb9c", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-22T10:01:44.687307135Z", "modified": "2026-12-22T10:04:44.213783210Z", "authors": ["Daniel Langerud", "Margareth Kristoffersen"], "institutions": [{"nb": "Gjesdal kommune"}, {"nb": "Avdeling for omsorg og etikk", "en": "Department of Caring and Ethics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Bakgrunn: Sykepleiere som utøver sykepleie i psykisk helsevern, skal også ivareta seg selv. Det trengs utvidet kunnskap om deres praktisering av selvivaretakelse. Hensikt: Studiens hensikt var å beskrive erfarne sykepleieres praktisering av selvivaretakelse i psykisk helsevern. Metode: En kvalitativ forskningsdesign ble benyttet. Det var seks deltakere, alle erfarne sykepleiere ansatt i psykiatriske døgnavdelinger. Individuelle intervjuer ble gjennomført, og datamaterialet er analysert i en innholdsanalyseprosess. COREQ sjekkliste ble brukt. Resultater: Fire tema ble formulert: 1) Drar fordel av sine livshendelser, 2) drar fordel av oppmerksomhet rettet mot seg selv, 3) drar fordel av sitt kollegafellesskap, og 4) drar fordel av sin humor. Konklusjon: Selvmedfølelse synes å ligge til grunn for erfarne sykepleieres selvivaretakelse, noe som innebærer å inngå i en felles menneskelig sammenheng, ha et oppmerksomt nærvær overfor seg selv og vise vennlighet overfor seg selv. Dette gir fordeler som muliggjør for erfarne sykepleiere å fortsette i psykisk helsevern.

## Real-world utilization of romosozumab in Sweden, Denmark and Norway: results from the ROmosozumab in Scandinavia real-world Evidence Study (ROSES)
Historikk-ID: 19871
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Mattias Lorentzon, Tove Tveitan Borgen, Estelle Bajtner, Tanja Kaarill, Ingrid Schager, Christina Andersson, Alireza Moayyeri, Oskar Ström, Johan Liseth Hansen, Vegard Lybæk, Bente Lomholt Langdahl

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253021218", "doi": "10.1007/s00198-026-08316-8", "url": "https://doi.org/10.1007/s00198-026-08316-8", "publication_date": "2026-12-19", "authors": ["Mattias Lorentzon", "Tove Tveitan Borgen", "Estelle Bajtner", "Tanja Kaarill", "Ingrid Schager", "Christina Andersson", "Alireza Moayyeri", "Oskar Ström", "Johan Liseth Hansen", "Vegard Lybæk", "Bente Lomholt Langdahl"], "institutions": ["Drammen Hospital", "University of Oslo", "Vestre Viken Hospital Trust"], "type": "article", "links": ["https://link.springer.com/content/pdf/10.1007/s00198-026-08316-8.pdf", "https://link.springer.com/content/pdf/10.1007/s00198-026-08316-8.pdf"], "topics": ["Bone health and osteoporosis research", "Bone health and treatments", "Menopause: Health Impacts and Treatments"]}
Metadata: {"source": "NVA", "id": "01a29d5452db-1b11c41d-48f0-4981-8e01-e59b61b04215", "doi": "10.1007/s00198-026-08316-8", "url": "https://api.nva.unit.no/publication/01a29d5452db-1b11c41d-48f0-4981-8e01-e59b61b04215", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "19"}, "created": "2026-12-22T10:37:58.875274689Z", "modified": "2026-12-22T10:39:14.784742528Z", "authors": ["Mattias Lorentzon", "Tove T. Borgen", "Estelle Bajtner", "Tanja Kaarill", "Ingrid Schager", "Christina Andersson", "Alireza Moayyeri", "Oskar Ström", "Johan Andre Liseth Hansen", "Vegard Lybæk", "Bente L. Langdahl"], "institutions": [{"nb": "Avdeling for helseledelse og helseøkonomi", "en": "Department of Health Management and Health Economics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This multi-country registry study from Sweden, Denmark, and Norway demonstrates good real-world implementation of current osteoporosis treatment guidance, with 47-77% of patients being treatment-naïve prior to starting romosozumab. High persistence and timely transition to antiresorptive therapy reflect growing adoption of anabolic-first in sequential treatment of severe osteoporosis. PURPOSE: The efficacy of romosozumab has been established in clinical trials; however, real-world evidence from Europe regarding its use, patient profiles, and prescriber characteristics remains limited. This study aimed to describe romosozumab utilization, persistence, and treatment transitions across Sweden, Denmark, and Norway. METHODS: This non-interventional, registry-based multi-county cohort study included women aged ≥50 years with osteoporosis who received romosozumab or other osteoporosis treatments between 2020 and 2025. Three cohorts were analyzed: (1) romosozumab-treated patients, (2) osteoporosis-treated patients with a recent fragility fracture, and (3) osteoporosis-treated patients without recent fractures. Patient and prescriber characteristics, treatment history, persistence (only in Sweden and Norway), and transitions (Denmark and Norway) to subsequent therapies were assessed. RESULTS: A total of 368,648 women were included. Romosozumab accounted for 1.2% of treated patients in Norway and 0.8% in both Sweden and Denmark. Romosozumab-treated patients were generally younger and had a lower comorbidity burden than other osteoporosis-treated patients. The proportion of treatment-naïve patients was 70-80% in Sweden, 54% in Denmark, and 47% in Norway, indicating frequent first-line use. Geriatrics, endocrinology, and rheumatology were the most common prescribing specialties in Sweden, Denmark, and Norway, respectively. Persistence was high, with 78% and 72% of patients in Sweden and Norway, respectively, remaining on treatment at 12 months. Most transitioned to antiresorptive therapy within 15 months, consistent with recommended clinical practice. CONCLUSION: Romosozumab is used as a first-line therapy in the Scandinavian countries, with high persistence and guideline-concordant transitions. These findings reflect a good real-world adherence to evolving osteoporosis management recommendations.

## Risk Perception and the Acceptance of Residual Risk in Large‐Scale Explosive Remnants of War (ERW) Remediation: Transferable Insights From Military Training Areas
Historikk-ID: 19915
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Geir Petter Novik

Metadata: {"source": "NVA", "id": "01a29db8c05d-f642a317-a2f0-4705-b705-3b1a8f052ffa", "doi": "10.1002/rem.70101", "url": "https://api.nva.unit.no/publication/01a29db8c05d-f642a317-a2f0-4705-b705-3b1a8f052ffa", "publication_date": {"month": "9", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T12:27:40.509192482Z", "modified": "2026-12-22T12:29:41.505143256Z", "authors": ["Geir Petter Novik"], "institutions": [{"nn": "Totalforsvar", "nb": "Totalforsvar", "en": "Total Defence"}, {"nb": "Institutt for sikkerhet, økonomi og planlegging", "en": "Department of Safety, Economics and Planning"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Large‐scale remediation of explosive remnants of war (ERW) involves decisions about how much risk can realistically be eliminated and what level of residual risk can be considered acceptable. However, technically assessed risk and perceived risk are not necessarily aligned. This distinction is particularly important when explosive‐contaminated areas are remediated for public access and recreational use. This paper examines the relationship between technically assessed and perceived risk through a case study of the remediation of the former Hjerkinn Firing Range in Norway. The 165 km 2 area underwent an extensive remediation program between 2006 and 2021, involving systematic unexploded ordnance (UXO) clearance and the subsequent transformation of the area into a national park. Technical assessments, georeferenced clearance data, and statistical modeling indicated that a substantial proportion of the original UXO contamination could remain undetected, despite extensive clearance efforts. The analysis draws on risk governance theory to explore the potential divergence between technically assessed residual risk and societal perceptions of safety. Particular attention is given to the implications of future land use, public access, uncertainty, and communication when determining acceptable residual risk. The case illustrates that resource constraints and the scale of contaminated landscapes often make absolute safety unattainable, highlighting the importance of risk‐informed decision‐making. Effective ERW remediation therefore requires not only technically defensible risk assessments but also transparent communication and governance that acknowledge the distinction between assessed and perceived risk.

## Place and Scale in Sustainability Transitions
Historikk-ID: 19917
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Lars Martel Antoine Coenen, Christian Binz, James T Murphy, Bernhard Truffer

Metadata: {"source": "NVA", "id": "01a29db1ac6c-32da124d-c9db-4774-9315-358928740c76", "doi": "10.1017/9781009437318.028", "url": "https://api.nva.unit.no/publication/01a29db1ac6c-32da124d-c9db-4774-9315-358928740c76", "publication_date": {"month": "2", "year": "2026", "type": "PublicationDate", "day": "28"}, "created": "2026-12-22T12:19:56.652026297Z", "modified": "2026-12-22T12:23:16.162331524Z", "authors": ["Lars Martel Antoine Coenen", "Christian Binz", "James T Murphy", "Bernhard Truffer"], "institutions": [{"nb": "Handelshøgskulen HVL"}, {"nb": "Lunds universitet", "en": "Lund University"}, {"nb": "Clark University"}, {"nb": "Universiteit Utrecht", "en": "Utrecht University"}, {"nb": "Lunds universitet", "en": "Lund University"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

In today’s world of increasing spatial inequalities, geopolitical tensions and global shifts in value chains, having a solid grasp of the spatial and multi-scalar dynamics that condition transition dynamics is of ever more importance. Initial theories of sustainability transitions have been criticised for being insufficiently equipped to assess the benefits, conflicts and unevenness that are constituted by the territorial contexts in which transitions dynamics and pathways unfold. Questions how sustainability transitions emerge across places and scales were largely off the radar. Interest and engagement with geographical dimensions of sustainability transitions grew however quickly into a prominent sub-field, characterised by a fruitful trading zone populated by geographers, transition scholars and other social scientists seeking to better account for place specificity, multi-scalarity, and spatial unevenness. This chapter outlines the contours of the Geography of Sustainability Transitions (GeoST) wider theoretical research agenda and ongoing debates, framing these specifically around conceptualisations of place and scale.

## Private aktører i hjemmetjenesten: Organisering, målgrupper og personell
Historikk-ID: 19921
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportBasic
Forfattere: Mia Larnholm, Bjarne Tautra Hoem, Dag Ragnvald Abrahamsen

Metadata: {"source": "NVA", "id": "01a29da49288-71921d43-8c5c-4629-9f10-24383cde3654", "url": "https://api.nva.unit.no/publication/01a29da49288-71921d43-8c5c-4629-9f10-24383cde3654", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "30"}, "created": "2026-12-22T12:05:38.056794798Z", "modified": "2026-12-22T12:30:43.559289384Z", "authors": ["Mia Larnholm", "Bjarne Tautra Hoem", "Dag Ragnvald Abrahamsen"], "institutions": [{"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}, {"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}, {"nb": "Avdeling for person- og sosialstatistikk", "en": "Department of social statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/helse/helsetjenester/artikler/private-aktorer-i-hjemmetjenesten"], "retrieved_via": "published_since"}

Denne rapporten analyserer forskjeller mellom kommunale og private hjemmetjenestevirksomheter når det gjelder tjenestetilbud, målgrupper og personellsammensetning.

## Sjøfugl i norske havområder: Status, utfordringer og veien mot effektive tiltak
Historikk-ID: 19922
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Signe Christensen-Dalsgaard, Sebastien Descamps, Christoffer Høyvik Hilde, Leif Nøttestad, Tone Kristin Reiertsen, Øystein Skagseth

Metadata: {"source": "NVA", "id": "01a29da0c336-b472126d-92dc-4afa-a748-8027d64954b7", "url": "https://api.nva.unit.no/publication/01a29da0c336-b472126d-92dc-4afa-a748-8027d64954b7", "publication_date": {"month": "1", "year": "2027", "type": "PublicationDate", "day": "5"}, "created": "2026-12-22T12:01:28.370133553Z", "modified": "2026-12-22T12:11:49.155610572Z", "authors": ["Signe Christensen-Dalsgaard", "Sebastien Descamps", "Christoffer Høyvik Hilde", "Leif Nøttestad", "Tone Kristin Reiertsen", "Øystein Skagseth"], "institutions": [{"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Forskningsavdelingen", "en": "Research department"}, {"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Pelagisk fisk", "en": "Pelagic Fish"}, {"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Oseanografi og klima", "en": "Oceanography and Climate"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Rapporten publiseres i januar 2027

## Spenninger og muligheter i psykisk helsearbeid: En kvalitativ studie av erfaringer med samhandling blant ansatte i Nav, psykisk helsetjeneste og Fontenehus
Historikk-ID: 19926
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Helene Molvig, Hanna Marie Ihlebæk, Mette Sønderskov

Metadata: {"source": "NVA", "id": "01a29d8eaf3c-e58c543d-3328-4b4e-84cf-d96171a57099", "doi": "https://www.fonteneforskning.no/forskning/spenninger-og-muligheter-i-psykisk-helsearbeid-en-kvalitativ-studie-av-erfaringer-med-samhandling-blant-ansatte-i-nav-psykisk-helsetjeneste-og-fontenehus/2746814", "url": "https://api.nva.unit.no/publication/01a29d8eaf3c-e58c543d-3328-4b4e-84cf-d96171a57099", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-22T11:41:43.612613771Z", "modified": "2026-12-22T11:50:55.034920404Z", "authors": ["Helene Molvig", "Hanna Marie Ihlebæk", "Mette Sønderskov"], "institutions": [{"nb": "Institutt for organisasjon, ledelse, styring", "en": "Department of Organisation, Leadership and Management"}, {"nb": "Institutt for sykepleie, helse og bioingeniørfag", "en": "Department of Nursing, Health and laboratory science"}, {"nb": "Institutt for organisasjon, ledelse, styring", "en": "Department of Organisation, Leadership and Management"}, {"nb": "Senter for omsorgsforskning", "en": "Centre for Care Research"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://www.fonteneforskning.no/forskning/spenninger-og-muligheter-i-psykisk-helsearbeid-en-kvalitativ-studie-av-erfaringer-med-samhandling-blant-ansatte-i-nav-psykisk-helsetjeneste-og-fontenehus/2746814"], "retrieved_via": "published_since"}

Sammendrag mangler.

## Ressursbruk til forskning i helseforetakene i 2025: Hovedresultater og dokumentasjon
Historikk-ID: 19929
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportBasic
Forfattere: Ole Wiig, Bjørn Magne Olsen

Metadata: {"source": "NVA", "id": "01a29d8257bd-45f604ed-3406-42d0-9f17-098f3b75431a", "url": "https://api.nva.unit.no/publication/01a29d8257bd-45f604ed-3406-42d0-9f17-098f3b75431a", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "26"}, "created": "2026-12-22T11:28:14.781885456Z", "modified": "2026-12-22T11:32:15.313054898Z", "authors": ["Ole Wiig", "Bjørn Magne Olsen"], "institutions": [{"nb": "Avdeling for nærings- og miljøstatistikk", "en": "Department for business and environmental statistics"}, {"nb": "Avdeling for nærings- og miljøstatistikk", "en": "Department for business and environmental statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/teknologi-og-innovasjon/forskning-og-innovasjon-i-naeringslivet/artikler/ressursbruk-til-forskning-i-helseforetakene-i-2025"], "retrieved_via": "published_since"}

I denne rapporten sammenfatter vi hovedresultater fra målingen av ressursbruk til forskning og utviklingsarbeid (FoU) i 2025 for helseforetak og private, ideelle sykehus, dvs. spesialisthelsetjenesten. Rapporten dokumenterer også hvordan ressursmålingen er lagt opp og gjennomført.

## The Routledge History of Global Nazism
Historikk-ID: 19931
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicMonograph
Forfattere: Patrick Peter Bernhard

Metadata: {"source": "NVA", "id": "01a29d7be8f2-e62851c7-0061-4fa0-b97c-9fb7277dc4bb", "url": "https://api.nva.unit.no/publication/01a29d7be8f2-e62851c7-0061-4fa0-b97c-9fb7277dc4bb", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T11:21:13.202519039Z", "modified": "2026-12-22T11:24:59.539709067Z", "authors": ["Patrick Peter Bernhard"], "institutions": [{"nb": "Historie", "en": "Historie"}], "type": "AcademicMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## En strandlinje i endring og de første menneskene på Monsøya
Historikk-ID: 19933
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ProfessionalArticle
Forfattere: Lisbeth Prøsch-Danielsen

Metadata: {"source": "NVA", "id": "01a29d79bb4a-2e1fd05a-89f1-43c5-ba76-f1af6353ce9e", "url": "https://api.nva.unit.no/publication/01a29d79bb4a-2e1fd05a-89f1-43c5-ba76-f1af6353ce9e", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T11:18:50.442627068Z", "modified": "2026-12-22T11:20:36.054714537Z", "authors": ["Lisbeth Prøsch-Danielsen"], "institutions": [{"nb": "Avdeling samlinger", "en": "Department of Collections"}], "type": "ProfessionalArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Fascism`s Global Script: Mussolini’s Italy and the Rise and Radicalization of Nazism
Historikk-ID: 19936
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Patrick Peter Bernhard

Metadata: {"source": "NVA", "id": "01a29d754e39-e49fbd2f-4602-468a-9917-339922408463", "url": "https://api.nva.unit.no/publication/01a29d754e39-e49fbd2f-4602-468a-9917-339922408463", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T11:14:00.377919374Z", "modified": "2026-12-22T11:26:55.899356184Z", "authors": ["Patrick Peter Bernhard"], "institutions": [{"nb": "Historie", "en": "Historie"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Nazi Germany was a latecomer. A full ten years after Benito Mussolini, Adolf Hitler came to power in January 1933. By this time, Rome had set the standard for fascist regimes and had itself become a much-imitated model for similar movements in Europe and beyond. Drawing on theories of Transnational Legal Orders, this chapter understands fascism as a global script that preceded National Socialism in Germany. After January 1933, the new regime in Berlin had to emerge from the shadow cast, in particular, by fascist Italy and demonstrate its supposed uniqueness through intransigent rhetoric and policies. However, as the chapter shows, in various fields, fascist Italy continued to set the tone globally well into the 1940s. Thus, examining fascist Italy’s discursive power helps to better understand the rise and radicalization of Nazism.

## Temporal Smoothness in Bayesian Inverse Modelling of Atmospheric Microplastics
Historikk-ID: 19937
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Michal Uliáš, Ondřej Tichý, Václav Šmídl, Nikolaos Evangeliou

Metadata: {"source": "NVA", "id": "01a29d6d71e1-9697162b-41bf-4dc3-b20a-97cc12223767", "doi": "10.1007/978-3-032-45367-9_4", "url": "https://api.nva.unit.no/publication/01a29d6d71e1-9697162b-41bf-4dc3-b20a-97cc12223767", "publication_date": {"month": "1", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T11:05:25.217813459Z", "modified": "2026-12-22T11:08:40.145161997Z", "authors": ["Michal Uliáš", "Ondřej Tichý", "Václav Šmídl", "Nikolaos Evangeliou"], "institutions": [{"nb": "Akademie ved Ceské Republiky", "en": "Czech Academy of Sciences"}, {"nb": "Akademie ved Ceské Republiky", "en": "Czech Academy of Sciences"}, {"nb": "Akademie ved Ceské Republiky", "en": "Czech Academy of Sciences"}, {"nb": "Forskningsseksjonen", "en": "Research Section"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Hjorteviltets bruk av viltpassasjer på Rv3 mellom Løten og Elverum. Sluttrapport 2020-2026
Historikk-ID: 19938
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Lars Rød-Eriksen, Markus Fjellstad Israelsen, Christer Moe Rolandsen

Metadata: {"source": "NVA", "id": "01a29d6c8baa-4a276fda-d00a-4e7c-bc53-17d812988df3", "url": "https://api.nva.unit.no/publication/01a29d6c8baa-4a276fda-d00a-4e7c-bc53-17d812988df3", "publication_date": {"month": "1", "year": "2027", "type": "PublicationDate", "day": "5"}, "created": "2026-12-22T11:04:26.282221313Z", "modified": "2026-12-22T12:03:34.252562863Z", "authors": ["Lars Rød-Eriksen", "Markus Fjellstad Israelsen", "Christer Moe Rolandsen"], "institutions": [{"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Rapporten publiseres i januar 2027

## Intelligent Data Engineering and Automated Learning – IDEAL 2026. 27th International Conference, Manchester, UK, November 19–21, 2026, Proceedings, Part I
Historikk-ID: 19941
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Hujun Yin, Frank-Michael Schleif, Richard Allmendinger, Truong Dinh, Antonio Tallón-Ballesteros

Metadata: {"source": "NVA", "id": "01a29d66c96f-1184da59-c554-4e67-b75e-a0e6a6279d68", "doi": "10.1007/978-3-032-45367-9", "url": "https://api.nva.unit.no/publication/01a29d66c96f-1184da59-c554-4e67-b75e-a0e6a6279d68", "publication_date": {"month": "1", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:58:08.879152087Z", "modified": "2026-12-22T11:12:08.920579668Z", "authors": ["Hujun Yin", "Frank-Michael Schleif", "Richard Allmendinger", "Truong Dinh", "Antonio Tallón-Ballesteros"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## No Gentleman’s War: Writing the North African Campaign back into WWII
Historikk-ID: 19943
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Patrick Peter Bernhard

Metadata: {"source": "NVA", "id": "01a29d639606-1bb52985-7a7f-4a87-8f4c-cfa99823e031", "doi": "https://www.iris.unina.it/retrieve/3eb5d3d8-27e0-4b29-b813-ae20df186a6e/aterrano%20m.m.%2c%20an%20«irregular%20lake»%20in%20a%20global%20war.%20the%20mediterranean%20theatre%2c%201935-1949.pdf", "url": "https://api.nva.unit.no/publication/01a29d639606-1bb52985-7a7f-4a87-8f4c-cfa99823e031", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T10:54:39.110335861Z", "modified": "2026-12-22T11:10:18.329752240Z", "authors": ["Patrick Peter Bernhard"], "institutions": [{"nb": "Historie", "en": "Historie"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

In my article, I challenge the prevailing narrative that the North African Campaign was a "gentleman's war" devoid of atrocities. By recontextualizing this campaign within the broader political and ideological frameworks of WWII, I aim to shed light on the complexities often overlooked in conventional accounts. 

## Når naturen telles: Kvalitativ innsikt i nasjonalt naturregnskap
Historikk-ID: 19944
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Marte Kristine Lindseth, Statistisk sentralbyrå

Metadata: {"source": "NVA", "id": "01a29d6277ee-eca8cf24-0b9e-4aad-9c6c-b725831e951f", "url": "https://api.nva.unit.no/publication/01a29d6277ee-eca8cf24-0b9e-4aad-9c6c-b725831e951f", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "25"}, "created": "2026-12-22T10:53:25.870852594Z", "modified": "2026-12-22T11:16:29.426332483Z", "authors": ["Marte Kristine Lindseth", "Statistisk sentralbyrå"], "institutions": [{"nb": "Avdeling for økonomisk statistikk", "en": "Department for economic statistics"}], "type": "ReportResearch", "status": "PUBLISHED", "links": ["https://www.ssb.no/natur-og-miljo/naturregnskap/artikler/nar-naturen-telles"], "retrieved_via": "published_since"}

Denne rapporten setter tallene i naturregnskapet i sammenheng, beskriver hva de fanger opp og ikke fanger opp, og peker på begrensninger i datagrunnlag og metoder som har betydning for tolkningen.

## Determinants of environmental changes in human-modified ecosystems: Effects of plastics on moisture gradients, nutrients, and clay properties
Historikk-ID: 19947
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Jean Claude Ndayishimiye, Jacqueline Nyirajana, Pascaline Nyirabuhoro, Patrick Irakoze Nacumuyiki, Akinwale Oladotun Coker, Folake Olubunmi Akintayo, Yuri Mazei, Damir Saldaev, François Nkinahamira, Theogene Habumugisha, Theophile Murwanashyaka, Valens Hishamunda

Metadata: {"source": "NVA", "id": "01a29d594515-c60e6c76-6b82-4976-8fc2-9cb47b787dee", "doi": "10.1016/j.heliyon.2024.e38738", "url": "https://api.nva.unit.no/publication/01a29d594515-c60e6c76-6b82-4976-8fc2-9cb47b787dee", "publication_date": {"month": "10", "year": "2024", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:43:23.029331529Z", "modified": "2026-12-22T10:48:52.951807248Z", "authors": ["Jean Claude Ndayishimiye", "Jacqueline Nyirajana", "Pascaline Nyirabuhoro", "Patrick Irakoze Nacumuyiki", "Akinwale Oladotun Coker", "Folake Olubunmi Akintayo", "Yuri Mazei", "Damir Saldaev", "François Nkinahamira", "Theogene Habumugisha", "Theophile Murwanashyaka", "Valens Hishamunda"], "institutions": [{"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Application of Coloured Petri Nets for Modelling the Software Architecture of the SmartOcean Data Service Platform
Historikk-ID: 19949
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Lars Michael Kristensen

Metadata: {"source": "NVA", "id": "01a29d578a3d-541057e3-cbaf-452c-9357-e5dcf77d7a51", "doi": "10.1007/978-3-662-73305-9_10", "url": "https://api.nva.unit.no/publication/01a29d578a3d-541057e3-cbaf-452c-9357-e5dcf77d7a51", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:41:29.661871855Z", "modified": "2026-12-22T10:46:02.428160192Z", "authors": ["Lars Michael Kristensen"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Thallium removal by the montmorillonite biochar composite: insights and environmental implications
Historikk-ID: 19950
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Eric Cyubahiro, Zhuanxi Luo, Alexis Kayiranga, Theogene Habumugisha, François Nkinahamira, Jean Claude Ndayishimiye, Changzhou Yan, Jianhua Guo, Zhenhong Wang

Metadata: {"source": "NVA", "id": "01a29d56c631-27330cb4-3e8f-4234-a945-e827bf024a84", "doi": "10.5004/dwt.2022.28301", "url": "https://api.nva.unit.no/publication/01a29d56c631-27330cb4-3e8f-4234-a945-e827bf024a84", "publication_date": {"month": "3", "year": "2022", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:40:39.473053708Z", "modified": "2026-12-22T10:41:56.887716829Z", "authors": ["Eric Cyubahiro", "Zhuanxi Luo", "Alexis Kayiranga", "Theogene Habumugisha", "François Nkinahamira", "Jean Claude Ndayishimiye", "Changzhou Yan", "Jianhua Guo", "Zhenhong Wang"], "institutions": [{"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}, {"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Modifications to Snow-Melting and Flooding Processes in the Hydrological Model—A Case Study in Issyk-Kul, Kyrgyzstan
Historikk-ID: 19952
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Solange Uwamahoro, Tie Liu, Vincent Nzabarinda, Jules Maurice Habumugisha, Theogene Habumugisha, Barthelemy Harerimana, Anming Bao

Metadata: {"source": "NVA", "id": "01a29d5257d4-2b67e414-a3d3-48ed-8f5e-1c2d1f0c865a", "doi": "10.3390/atmos12121580", "url": "https://api.nva.unit.no/publication/01a29d5257d4-2b67e414-a3d3-48ed-8f5e-1c2d1f0c865a", "publication_date": {"month": "11", "year": "2021", "type": "PublicationDate", "day": "27"}, "created": "2026-12-22T10:35:49.076137272Z", "modified": "2026-12-22T10:37:04.622519002Z", "authors": ["Solange Uwamahoro", "Tie Liu", "Vincent Nzabarinda", "Jules Maurice Habumugisha", "Theogene Habumugisha", "Barthelemy Harerimana", "Anming Bao"], "institutions": [{"nb": "Institutt for kjemi og bioingeniørfag", "en": "Department of Chemistry and Biomedical Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Streamflow impacts water supply and flood protection. Snowmelt floods occur frequently, especially in mountainous areas, and they pose serious threats to natural and socioeconomic systems. The current forecasting method relies on basic snowmelt accumulation and has geographic limitations that restrict the accuracy and timeliness of flood simulation and prediction. In this study, we clarified the precipitation types in two selected catchments by verifying accumulated and maximum temperatures’ influences on snow melting using a separation algorithm of rain and snow that incorporates with the temperatures. The new snow-melting process utilizing the algorithm in the soil and water assessment tool model (SWAT) was also developed by considering the temperatures. The SWAT model was used to simulate flooding and snowmelt in the catchments. We found that the contributions of snowmelt to the river flow were approximately 6% and 7% higher, according to our model compared to the original model, for catchments A and B, respectively. After the model improvement, the flood peaks increased by 49.42% and 43.87% in A and B, respectively. The contributions of snowmelt to stream flow increased by 24.26% and 31% for A and B, respectively. Generally, the modifications improved the model accuracy, the accuracy of snowmelt’s contributions to runoff, the accuracy of predicting flood peaks, the time precision, and the flood frequency simulations.

## Pesticides in the typical agricultural groundwater in Songnen plain, northeast China: occurrence, spatial distribution and health risks
Historikk-ID: 19953
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Fuyang Huang, Zeyan Li, Chong Zhang, Theogene Habumugisha, Fei Liu, Ximing Luo

Metadata: {"source": "NVA", "id": "01a29d4fdcbd-ce70ad84-3be2-482f-9499-808cc7865ef7", "doi": "10.1007/s10653-019-00331-5", "url": "https://api.nva.unit.no/publication/01a29d4fdcbd-ce70ad84-3be2-482f-9499-808cc7865ef7", "publication_date": {"month": "5", "year": "2019", "type": "PublicationDate", "day": "25"}, "created": "2026-12-22T10:33:06.493890836Z", "modified": "2026-12-22T10:34:15.873080736Z", "authors": ["Fuyang Huang", "Zeyan Li", "Chong Zhang", "Theogene Habumugisha", "Fei Liu", "Ximing Luo"], "institutions": [{"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Preserving LTL Properties in Sweep-Line State Space Exploration with Partial-Order Reduction
Historikk-ID: 19955
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Sami Evangelista, Lars M. Kristensen, Laure Petrucci

Metadata: {"source": "NVA", "id": "01a29d4b82de-582498e0-7da2-4db7-9845-d9d3b82825c3", "doi": "10.1007/978-3-032-27879-1_9", "url": "https://api.nva.unit.no/publication/01a29d4b82de-582498e0-7da2-4db7-9845-d9d3b82825c3", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "9"}, "created": "2026-12-22T10:28:21.342536561Z", "modified": "2026-12-22T10:39:12.268726249Z", "authors": ["Sami Evangelista", "Lars M. Kristensen", "Laure Petrucci"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Impacts of polystyrene nanoplastics on zebrafish gut microbiota and mechanistic insights
Historikk-ID: 19956
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Abdul Rehman, Theogene Habumugisha, Fuyi Huang, Zixing Zhang, Claude Kiki, Mamun Abdullah Al, Changzhou Yan, Uzma Shaheen, Xian Zhang

Metadata: {"source": "NVA", "id": "01a29d494528-d37931fd-0a26-44b8-9d4c-af3798add8cf", "doi": "10.1016/j.ecoenv.2025.118332", "url": "https://api.nva.unit.no/publication/01a29d494528-d37931fd-0a26-44b8-9d4c-af3798add8cf", "publication_date": {"month": "7", "year": "2025", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:25:54.472321498Z", "modified": "2026-12-22T10:27:39.556133869Z", "authors": ["Abdul Rehman", "Theogene Habumugisha", "Fuyi Huang", "Zixing Zhang", "Claude Kiki", "Mamun Abdullah Al", "Changzhou Yan", "Uzma Shaheen", "Xian Zhang"], "institutions": [{"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Nanoplastic contamination: Impact on zebrafish liver metabolism and implications for aquatic environmental health
Historikk-ID: 19957
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Abdul Rehman, Fuyi Huang, Zixing Zhang, Theogene Habumugisha, Changzhou Yan, Uzma Shaheen, Xian Zhang

Metadata: {"source": "NVA", "id": "01a29d47788f-2e658db1-dc8f-4d02-94e2-4aa4dfc4771a", "doi": "10.1016/j.envint.2024.108713", "url": "https://api.nva.unit.no/publication/01a29d47788f-2e658db1-dc8f-4d02-94e2-4aa4dfc4771a", "publication_date": {"month": "5", "year": "2024", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:23:56.559601848Z", "modified": "2026-12-22T10:25:23.616552197Z", "authors": ["Abdul Rehman", "Fuyi Huang", "Zixing Zhang", "Theogene Habumugisha", "Changzhou Yan", "Uzma Shaheen", "Xian Zhang"], "institutions": [{"nb": "Chinese Academy of Sciences"}, {"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Characterization and antivibrio activity of chitosan-citral Schiff base calcium complex for a calcium citrate sustained release antibacterial agent
Historikk-ID: 19959
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Ran Tao, Ning Zhang, Liangliang Zhang, Theogene Habumugisha, Yicun Chen, Yin Lu, Yinjuan Wang, Kui Wang, Yangdong Wang, Jianchun Jiang

Metadata: {"source": "NVA", "id": "01a29d4607b7-6d46ee6f-afdd-46ef-976d-0e50c72cef18", "doi": "10.1016/j.ijbiomac.2023.124355", "url": "https://api.nva.unit.no/publication/01a29d4607b7-6d46ee6f-afdd-46ef-976d-0e50c72cef18", "publication_date": {"month": "6", "year": "2023", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:22:22.135220656Z", "modified": "2026-12-22T10:23:27.008129164Z", "authors": ["Ran Tao", "Ning Zhang", "Liangliang Zhang", "Theogene Habumugisha", "Yicun Chen", "Yin Lu", "Yinjuan Wang", "Kui Wang", "Yangdong Wang", "Jianchun Jiang"], "institutions": [{"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Insights into thallium adsorption onto the soil, bamboo-derived biochar, and biochar amended soil in Pomelo orchard
Historikk-ID: 19962
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Alexis Kayiranga, Zhuanxi Luo, Jean Claude Ndayishimiye, François Nkinahamira, Eric Cyubahiro, Theogene Habumugisha, Changzhou Yan, Jianhua Guo, Zhuo Zhen, Alexandre Tuyishimire, Hildebrand Didier Izabayo

Metadata: {"source": "NVA", "id": "01a29d439aa3-1feca541-b30c-4462-8792-0bc77190ee2e", "doi": "10.1007/s42773-021-00095-1", "url": "https://api.nva.unit.no/publication/01a29d439aa3-1feca541-b30c-4462-8792-0bc77190ee2e", "publication_date": {"month": "6", "year": "2021", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:19:43.139351581Z", "modified": "2026-12-22T10:20:43.028455783Z", "authors": ["Alexis Kayiranga", "Zhuanxi Luo", "Jean Claude Ndayishimiye", "François Nkinahamira", "Eric Cyubahiro", "Theogene Habumugisha", "Changzhou Yan", "Jianhua Guo", "Zhuo Zhen", "Alexandre Tuyishimire", "Hildebrand Didier Izabayo"], "institutions": [{"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Sorption-enhanced steam reforming technology for promoting hydrogen production with in-situ CO2 capture: Recent advances and prospects
Historikk-ID: 19964
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Fabrice Ndayisenga, Anam Jalil, Ed W.J. van Niel, Chengyu Zhang, Longyu Wang, Berhanu Sugebo Helallo, Hikmatullah Ahmadi, Theogene Habumugisha, Yiming Zhang, Dandan Zhou, Zhisheng Yu

Metadata: {"source": "NVA", "id": "01a29d4182d4-0c4ef5c6-9173-46c8-b5fd-d341b7f14b6a", "doi": "10.1016/j.ccst.2025.100479", "url": "https://api.nva.unit.no/publication/01a29d4182d4-0c4ef5c6-9173-46c8-b5fd-d341b7f14b6a", "publication_date": {"month": "9", "year": "2025", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:17:25.972053638Z", "modified": "2026-12-22T10:18:54.578159211Z", "authors": ["Fabrice Ndayisenga", "Anam Jalil", "Ed W.J. van Niel", "Chengyu Zhang", "Longyu Wang", "Berhanu Sugebo Helallo", "Hikmatullah Ahmadi", "Theogene Habumugisha", "Yiming Zhang", "Dandan Zhou", "Zhisheng Yu"], "institutions": [{"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Applied improvisation as an embodied approach in workintegrated learning: developing awareness of nonverbal behavior and power dynamics
Historikk-ID: 19965
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Carina Nyvoll, Marius Opheim Thomasen, Ingvild Müller Seljeseth

Metadata: {"source": "NVA", "id": "01a29d416e60-db681b3a-b566-45a0-a3cb-4294931c5baf", "url": "https://api.nva.unit.no/publication/01a29d416e60-db681b3a-b566-45a0-a3cb-4294931c5baf", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T10:17:20.736574704Z", "modified": "2026-12-22T10:38:06.312945478Z", "authors": ["Carina Nyvoll", "Marius Opheim Thomasen", "Ingvild Müller Seljeseth"], "institutions": [{"nb": "Institutt for markedsføring og økonomi", "en": "Department of Marketing and Economics"}, {"nb": "Organisasjon og ledelse", "en": "Organisation and Management"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Investigation of the Historical Trends and Variability of Rainfall Patterns during the March–May Season in Rwanda
Historikk-ID: 19966
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Constance Uwizewe, Li Jianping, Théogène Habumugisha, Ahmad Abdullahi Bello

Metadata: {"source": "NVA", "id": "01a29d3f9bb9-66f415c6-2c75-4aac-9c49-37e4e4da0ae4", "doi": "10.3390/atmos15050609", "url": "https://api.nva.unit.no/publication/01a29d3f9bb9-66f415c6-2c75-4aac-9c49-37e4e4da0ae4", "publication_date": {"month": "5", "year": "2020", "type": "PublicationDate", "day": "17"}, "created": "2026-12-22T10:15:21.273474551Z", "modified": "2026-12-22T10:16:52.029603057Z", "authors": ["Constance Uwizewe", "Li Jianping", "Théogène Habumugisha", "Ahmad Abdullahi Bello"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study explores the spatiotemporal variability and determinants of rainfall patterns during the March to May (MAM) season in Rwanda, incorporating an analysis of teleconnections with oceanic–atmospheric indices over the period 1983–2021. Utilizing the Climate Hazards Group Infrared Precipitation with Stations (CHIRPS) dataset, the study employs a set of statistical tools including standardized anomalies, empirical orthogonal functions (EOF), Pearson correlation, the Mann–Kendall (MK) trend test, and Sen’s slope estimator to dissect the intricacies of rainfall variability, trends, and their association with large-scale climatic drivers. The findings reveal a distinct southwest to northwest rainfall gradient across Rwanda, with the MK test signaling a decline in annual precipitation, particularly in the southwest. The analysis for the MAM season reveals a general downtrend in rainfall, attributed in part to teleconnections with the Indian Ocean Sea surface temperatures (SSTs). Notably, the leading EOF mode for MAM rainfall demonstrates a unimodal pattern, explaining a significant 51.19% of total variance, and underscoring the pivotal role of atmospheric dynamics and moisture conveyance in shaping seasonal rainfall. The spatial correlation analysis suggests a modest linkage between MAM rainfall and the Indian Ocean Dipole, indicating that negative (positive) phases are likely to result in anomalously wet (dry) conditions in Rwanda. This comprehensive assessment highlights the intricate interplay between local rainfall patterns and global climatic phenomena, offering valuable insights into the meteorological underpinnings of rainfall variability during Rwanda’s critical MAM season.

## Plastic waste in the East African Community (EAC): status, discharge, contamination, and mitigation strategies
Historikk-ID: 19968
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Habasi Patrick Manzi, Stanislas Nsanzamahoro, Theogene Habumugisha, Jean Yves Uwamungu

Metadata: {"source": "NVA", "id": "01a29d3d36b3-1325e77f-033f-404f-a54a-9b0d149a07a9", "doi": "10.1016/j.hazadv.2025.100881", "url": "https://api.nva.unit.no/publication/01a29d3d36b3-1325e77f-033f-404f-a54a-9b0d149a07a9", "publication_date": {"month": "11", "year": "2025", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:12:44.339494288Z", "modified": "2026-12-22T10:14:33.350862666Z", "authors": ["Habasi Patrick Manzi", "Stanislas Nsanzamahoro", "Theogene Habumugisha", "Jean Yves Uwamungu"], "institutions": [{"nb": "Chinese Academy of Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Integrating advanced deep learning with ecological indicators for accurate prediction of harmful algal bloom occurrence and intensity
Historikk-ID: 19969
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Md. Abdullah Al Mamun Hridoy, Petra Schneider, Chiara Bordin, Matteo Bodini, Abdullah Ibna Shawkat, Khairul Nizam Abdul Maulud, Md. Abdullah Al Mamun, Paolo Pastorino

Metadata: {"source": "NVA", "id": "01a29d3c4ea5-477b5fc2-28e9-4083-91a7-55e5ad4edbd8", "doi": "10.1016/j.hazadv.2026.101348", "url": "https://api.nva.unit.no/publication/01a29d3c4ea5-477b5fc2-28e9-4083-91a7-55e5ad4edbd8", "publication_date": {"month": "8", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:11:44.933385068Z", "modified": "2026-12-23T08:19:06.760366054Z", "authors": ["Md. Abdullah Al Mamun Hridoy", "Petra Schneider", "Chiara Bordin", "Matteo Bodini", "Abdullah Ibna Shawkat", "Khairul Nizam Abdul Maulud", "Md. Abdullah Al Mamun", "Paolo Pastorino"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Physics-informed LLM-guided dynamic spatio-temporal graph deep network for short-term wind farm power forecasting
Historikk-ID: 19970
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Mehdi Neshat, Seyedali Mirjalili, Chiara Bordin, Natasa Markovska, Amir H. Gandomi

Metadata: {"source": "NVA", "id": "01a29d3a34f8-62cc3bcb-1fab-45e3-9b5d-5d47836bc21b", "doi": "10.1016/j.enconman.2026.121974", "url": "https://api.nva.unit.no/publication/01a29d3a34f8-62cc3bcb-1fab-45e3-9b5d-5d47836bc21b", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:09:27.288480448Z", "modified": "2026-12-22T10:09:44.709474449Z", "authors": ["Mehdi Neshat", "Seyedali Mirjalili", "Chiara Bordin", "Natasa Markovska", "Amir H. Gandomi"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Mapping the water–health landscape of persistent organic pollutants
Historikk-ID: 19973
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Md. Abdullah Al Mamun Hridoy, Paolo Pastorino, Chiara Bordin, S.M. Sertaz Islam, Md. Maynuddin Pathan, Shuvro Dev, Aurnob Sarker, Manoshi Sarkar, Azeez Olalekan Baki, Md. Hafijul Islam, Monoara Akter Lima

Metadata: {"source": "NVA", "id": "01a29d392b25-74ffe9e6-a687-4c67-9938-3c1da8a06be3", "doi": "10.1016/j.clwat.2026.100353", "url": "https://api.nva.unit.no/publication/01a29d392b25-74ffe9e6-a687-4c67-9938-3c1da8a06be3", "publication_date": {"month": "3", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T10:08:19.237116541Z", "modified": "2026-12-22T10:08:47.868010589Z", "authors": ["Md. Abdullah Al Mamun Hridoy", "Paolo Pastorino", "Chiara Bordin", "S.M. Sertaz Islam", "Md. Maynuddin Pathan", "Shuvro Dev", "Aurnob Sarker", "Manoshi Sarkar", "Azeez Olalekan Baki", "Md. Hafijul Islam", "Monoara Akter Lima"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Alexander L. Kielland-ulykken 1980–2025: Fire kunnskapstradisjoner i endring
Historikk-ID: 19974
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Frode Fanebust, Eva Joly, Marie Smith-Solbakken, Tor Gunnar Tollaksen

Metadata: {"source": "NVA", "id": "01a29d384785-e992ebd4-9823-4702-8b41-26fd71c708f0", "doi": "10.18261/ht.105.4.2", "url": "https://api.nva.unit.no/publication/01a29d384785-e992ebd4-9823-4702-8b41-26fd71c708f0", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "19"}, "created": "2026-12-22T10:07:20.965247754Z", "modified": "2026-12-22T10:11:37.095384481Z", "authors": ["Frode Fanebust", "Eva Joly", "Marie Smith-Solbakken", "Tor Gunnar Tollaksen"], "institutions": [{"nb": "Inst. for grunnskolelærerutdanning, idrett og spesialpedagogikk", "en": "Department of Education and Sports Science"}, {"nb": "Frankrike", "en": "France"}, {"nb": "Inst. for grunnskolelærerutdanning, idrett og spesialpedagogikk", "en": "Department of Education and Sports Science"}, {"nb": "Inst. for grunnskolelærerutdanning, idrett og spesialpedagogikk", "en": "Department of Education and Sports Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

I artikkelen blir det undersøkt hvordan fire kunnskapstradisjoner har formet forståelsen av Kielland-ulykken: den havaritekniske ingeniørtradisjonen, den journalistisk-kritiske dokumentartradisjonen, den historisk-kritiske institusjonsanalysen og den polyfone narrative minnetradisjonen. I stedet for å gjenskape hendelsesforløpet analyserer vi hvordan metoder, kilder og forklaringsambisjoner i disse tradisjonene har snevret inn eller utvidet bildet av årsaker og ansvar. Med Thomas Mathiesens begreper isolering og pulverisering av ansvar som ramme og Riksrevisjonens vurderinger som målestokk viser vi at en monokausal teknisk forklaring ble dominerende, mens forhold knyttet til drift, organisering og regelverk i liten grad ble integrert. Den tekniske skadehendelsen er godt dokumentert; vårt spørsmål er hvordan denne innsikten ble rammet inn, og hvilke konsekvenser det fikk for ansvarsforståelsen. Vi argumenterer for at de alternative tradisjonene har fungert som en avisolering av ulykken der særlig minnetradisjonen representerer en betydelig utvidelse av kunnskapsgrunnlaget: Berørtes erfaringer er gjort åpne og etterprøvbare via Alexander L. Kielland-ulykkens minnebank. Gjennom en samlesning av vitnesbyrd, avhør og dokumenter på tvers av tradisjonene fungerer denne metodiske tilnærmingen som en kritisk kontroll. Helhetsbildet er at den utløsende årsaken ble avklart, mens det overordnede ansvaret forble uavklart, med langvarige følger for læring, tillit og opplevelse av rettferdighet.

## Erfaringer fra utprøving av faseorienterte undersøkelser i barnevernet
Historikk-ID: 19981
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Kirsten Buck Rustad, Svein Arild Vis

Metadata: {"source": "NVA", "id": "01a29d2c775f-7de205df-f707-499b-b2c4-8e8ce536bd94", "doi": "https://www.fonteneforskning.no/files/2026/12/18/2_rustad%20og%20vis.pdf", "url": "https://api.nva.unit.no/publication/01a29d2c775f-7de205df-f707-499b-b2c4-8e8ce536bd94", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-22T09:54:26.783133689Z", "modified": "2026-12-22T10:03:02.316191183Z", "authors": ["Kirsten Buck Rustad", "Svein Arild Vis"], "institutions": [{"nb": "Forskningsgruppe for barne- og familievern"}, {"nb": "Forskningsgruppe for barne- og familievern"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://www.fonteneforskning.no/forskning/erfaringer-fra-utproving-av-faseorienterte-undersokelser-i-barnevernet/2747590"], "retrieved_via": "published_since"}

Barnevernstjenestene står overfor et økende press på undersøkelseskapasiteten. Tidligere studie viser at undersøkelsespraksis i stor grad preges av standardiserte forløp, med begrenset tilpasning til sakens alvorlighetsgrad (Christiansen et al., 2019). Dette reiser spørsmål om ressursbruk, forholdsmessighet og kvalitet i undersøkelsesarbeidet. Fasemodellen er utviklet som et svar på dette. Den første fasen gjennomføres tidlig og med få aktiviteter, og fungerer som «filter» for hvilke saker som går videre til en mer omfattende undersøkelse. I denne studien ser vi på fasemodellens forutsetning for å bli anvendt i praksis. Vi har intervjuet ansatte i to barnevernstjenester som har prøvd ut fasemodellen. Funnene viser at fasemodellen i stor grad oppleves som meningsfull og relevant, men at praktisk bruk avhenger av organisatoriske rammer, profesjonell trygghet og mulighet for lokal tilpasning. Funnene er drøftet med utgangspunkt i kjente begreper fra implementeringsteori (Proctor et al., 2011).

## Mathematics and Culture: Lessons learned from visiting Ethnomathematics Research Community in Brazil
Historikk-ID: 19986
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Solomon A. Tesfamicael

Metadata: {"source": "NVA", "id": "01a29d1bfb29-c270eeef-ff42-4d16-b50a-16ef2ba99503", "doi": "https://journalofmathematicsandculture.wordpress.com/wp-content/uploads/2026/12/tesfamicael-final-201.pdf", "url": "https://api.nva.unit.no/publication/01a29d1bfb29-c270eeef-ff42-4d16-b50a-16ef2ba99503", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:36:26.408989193Z", "modified": "2026-12-22T13:29:17.867753037Z", "authors": ["Solomon A. Tesfamicael"], "institutions": [{"nb": "Institutt for lærerutdanning", "en": "Department of Teacher Education"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

This narrative study reflects on a five-week visit to the ethnomathematics community at São Paulo State University (UNESP) in Rio Claro, Brazil, where Ubiratan D’Ambrosio, founded ethnomathematics, a field of study dedicated to studying Mathematics and Culture. The visit aimed to provide the authors an opportunity to learn more about research in mathematics and culture within the context of indigenous knowledge. Engaging with faculty, graduate students, and community members, the researcher gained several new insights organized into five themes, (i) sharing as a culturally embedded mathematical practice, (ii) the QRS (Quantity-Relationship-Space) framework to study the mathematics and culture model, (iii) the evolution of ethnomathematics from a mathematics learning approach and program to a decolonial stance, (iv) ethnomathematics supported by technology-based festivals, and (v) the existence of a dynamic ethnomathematics community that fosters collaborative learning and research. Based on the lessons learned and the rich experience in a short time, the researcher recommends a visit to this community.

## Administration of Aspirations for the Afterlife. Reassessing the Legal Implications of the Concordat of Tønsberg
Historikk-ID: 19987
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Embla Aae

Metadata: {"source": "NVA", "id": "01a29d1a55ac-ed4f53d3-d749-4ef7-b279-fd51a4bfb72a", "doi": "10.1484/m.as-eb.5.156045", "url": "https://api.nva.unit.no/publication/01a29d1a55ac-ed4f53d3-d749-4ef7-b279-fd51a4bfb72a", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "14"}, "created": "2026-12-22T09:34:38.508698890Z", "modified": "2026-12-22T09:41:15.528500472Z", "authors": ["Embla Aae"], "institutions": [{"nb": "Museum Vest", "en": "Museum Vest"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Practical wisdom and the limits of knowledge
Historikk-ID: 19990
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Inga Bostad

Metadata: {"source": "NVA", "id": "01a29d160e15-d0843ab5-07f2-43f5-93d7-a5c11708bfb2", "url": "https://api.nva.unit.no/publication/01a29d160e15-d0843ab5-07f2-43f5-93d7-a5c11708bfb2", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:29:58.037503121Z", "modified": "2026-12-22T09:32:36.687352478Z", "authors": ["Inga Bostad"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

In her comment on Bornemark’s chapter, Inga Bostad reflects on the tensions between, on the one hand, society becoming more emotional and less fact-based and, on the other hand, the increasing measurability, accountability, and reporting policies dominating education today. She asks whether it is possible to see this apparent tension as two sides of the same coin, as a mutually reinforcing relationship. She argues that it is and that it should be demanding to be reminded of the political and existential impact of practical knowledge.

## Adolescent autonomy and parental trust: The role of deference monitoring for autonomy-supportive mediation of social media in Norway
Historikk-ID: 19991
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Jo Fosby Jaavall, Kristinn Hegna

Metadata: {"source": "NVA", "id": "01a29d14278b-a908222d-e1aa-4798-a8f7-e95978b8cf9d", "doi": "10.7146/mk.157125", "url": "https://api.nva.unit.no/publication/01a29d14278b-a908222d-e1aa-4798-a8f7-e95978b8cf9d", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T09:27:53.483533496Z", "modified": "2026-12-22T09:42:22.246554773Z", "authors": ["Jo Fosby Jaavall", "Kristinn Hegna"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253856365", "doi": "10.7146/mk.157125", "url": "https://doi.org/10.7146/mk.157125", "publication_date": "2026-12-21", "authors": ["Jo Fosby Jaavall", "Kristinn Hegna"], "institutions": ["University of Oslo"], "type": "article", "topics": ["Child Development and Digital Technology", "Impact of Technology on Adolescents", "Child and Adolescent Psychosocial and Emotional Development"], "links": ["https://www.mediekultur.dk/article/download/157125/214972", "https://www.mediekultur.dk/article/download/157125/214972"]}

Norway has a parenting culture that emphasises adolescent independence and autonomy but this is now being challenged by calls for restrictions to adolescents’ social media access. This study examines how Norwegian parents’ deference monitoring relates to adolescents’ perceptions of autonomy-supportive parental mediation of social media (Snapchat, TikTok, Instagram) within a Self-Determination Theory framework. Survey data were collected from 452 adolescents (13-16 years) and 266 parents, yielding 172 adolescent-parent dyads. Measures included a new scale of deference and resigned non-monitoring, and adapted scales for negative parental attitudes and adolescents’ perceptions of restrictive and active autonomy-supportive mediation. Correlations and regression analyses showed that restrictive autonomy-supportive mediation was positively predicted by deference monitoring and negatively by resigned monitoring, whereas active autonomy-supportive mediation increased with adolescent age. Findings suggest that trust-based “hands-off” monitoring should be distinguished from resigned non-monitoring, as only the former is linked to adolescents’ experience of rule discussions as autonomy-supportive.

## Digitale læringsstier i Canvas som forberedelse til ferdighetstrening. Et pedagogisk utviklingsarbeid
Historikk-ID: 19995
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Hege Hovd Faye-Schjøll

Metadata: {"source": "NVA", "id": "01a29d123ed7-1cc4b6c2-0610-4df2-8168-83d39febb4d1", "url": "https://api.nva.unit.no/publication/01a29d123ed7-1cc4b6c2-0610-4df2-8168-83d39febb4d1", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:25:48.375890797Z", "modified": "2026-12-22T09:31:14.763763622Z", "authors": ["Hege Hovd Faye-Schjøll"], "institutions": [{"nb": "Institutt for helse", "en": "Department of Health"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Denne rapporten presenterer utviklingen, implementeringen og evalueringen av tre digitale læringsstier som skal understøtte sykepleierstudenters forberedelser til ferdighetstrening i emnet BASP1035 Sykdomslære og farmakologi ved VID vitenskapelige høgskole. Formålet med det pedagogiske utviklingsarbeidet var å styrke studentenes forberedthet til ferdighetstrening gjennom fleksible og studentaktive læringsaktiviteter. Læringsstiene ble utviklet i læringsplattformen Canvas og består av skriftlig informasjon, prosedyrevideoer, interaktive bilder, quizer og diskusjonsforum. Den pedagogiske forankringen bygger på prinsipper om studentaktiv læring, omvendt undervisning og fleksibel læring, med særlig vekt på sammenhengen mellom teoretisk kunnskap og praktiske sykepleieferdigheter.

Læringsstiene ble implementert i et emne med 263 sykepleierstudenter og er evaluert gjennom spørreskjemaer som undersøkte studentenes opplevelse av læringsstienes innhold, nytteverdi og betydning for deres forberedthet til ferdighetstrening. Totalt 120 studenter evaluerte de to første læringsstiene, mens 74 studenter evaluerte den tredje. Resultatene viste gjennomgående positive vurderinger, med gjennomsnittsskårer fra 4,34 til 4,67 på en fempunkts Likert-skala for opplevd forberedthet og engasjement. Studentenes tilbakemeldinger ble også benyttet til å videreutvikle læringsressursene, blant annet gjennom forbedringer av enkelte prosedyrevideoer. Interaksjonsstatistikken viste høyere deltakelse i quizer enn i diskusjonsforum, men begrensninger ved datagrunnlaget gjør at resultatene må tolkes med forsiktighet. Resultatene tyder på at digitale læringsstier kan være en verdifull pedagogisk tilnærming for å understøtte sykepleierstudenters forberedelser til ferdighetstrening. Utviklingsarbeidet danner også et grunnlag for videre implementering og utvikling av digitale læringsstier i bachelorutdanningen i sykepleie.

## Hannah Arendt and Contemporary Crises in Education
Historikk-ID: 19996
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicMonograph
Forfattere: Inga Bostad, Aurora Jacobsen Evenshaug, Elodie Guillemin

Metadata: {"source": "NVA", "id": "01a29d123e0a-55fff8a0-bbef-4042-9f66-4741570ed0f4", "doi": "10.4324/9781003732976", "url": "https://api.nva.unit.no/publication/01a29d123e0a-55fff8a0-bbef-4042-9f66-4741570ed0f4", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:25:48.170872803Z", "modified": "2026-12-22T09:29:16.760562633Z", "authors": ["Inga Bostad", "Helgard Mahrdt"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Senter for tverrfaglig kjønnsforskning", "en": "Centre for Gender Research"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a29cf708e9-f4899fc4-6e0c-4fa8-9afe-435d0619aa33", "doi": "10.4324/9781003732976", "url": "https://api.nva.unit.no/publication/01a29cf708e9-f4899fc4-6e0c-4fa8-9afe-435d0619aa33", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "24"}, "created": "2026-12-22T08:56:05.096987038Z", "modified": "2026-12-22T09:01:05.326326697Z", "authors": ["Inga Bostad", "Aurora Jacobsen Evenshaug", "Elodie Guillemin"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a28ac61a76-be312637-7dc4-41d3-9f13-1188559d9de4", "doi": "10.4324/9781003732976", "url": "https://api.nva.unit.no/publication/01a28ac61a76-be312637-7dc4-41d3-9f13-1188559d9de4", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-18T20:09:28.438315263Z", "modified": "2026-12-22T09:24:23.463682004Z", "authors": ["Aurora Jacobsen Evenshaug", "Inga Bostad", "Elodie Guillemin"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a289f6ea30-5938c6bd-798b-4640-b8b1-d203caf3cea2", "doi": "10.4324/9781003732976", "url": "https://api.nva.unit.no/publication/01a289f6ea30-5938c6bd-798b-4640-b8b1-d203caf3cea2", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "24"}, "created": "2026-12-18T16:23:10.128543260Z", "modified": "2026-12-22T09:19:19.683484651Z", "authors": ["Inga Bostad", "Aurora Jacobsen Evenshaug", "Elodie Guillemin"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Using Hannah Arendt’s critical 1958 essay ‘The Crisis in Education’ as the framework through which to think with, against, and beyond contemporary challenges faced by education today, this seminal volume argues for provocative, fundamental, and yet hopeful solutions based in the philosophical educational tradition.

The book posits the contemporary relevance of Arendt’s essay, written in the wake of the destruction and societal upheaval caused by the Second World War, in tackling modern-day educational crises such as the climate crisis, authoritarian threats to democracy, and neoliberal ideals of competitiveness. Presenting a Nordic-led, yet internationally varied group of contributors comprising some of the most prominent, contemporary philosophers of education – including leading Arendt scholars – the chapters offer alternatives to the instrumentalization of education, suggesting radical and constructive critiques based on traditions not usually discussed within educational research internationally. Predominantly theoretical in approach, the chapters are unique in their dialogic nature: each contains short, nuanced responses from academics demonstrating how to think with, and beyond, the chapter’s themes, deepening the readers’ understanding, encouraging reflection, and cultivating debate around educational authority.

Ultimately, using Arendt’s essay as a springboard for interdisciplinary, philosophical discussions on current educational crises, this book will be of use to scholars, researchers, and academics in the fields of the philosophy of education, education theory, and critical thinking more broadly.

## Habitatmodell for lirype i Finnmark basert på romlig avstandsmetodikk og fjernmåling
Historikk-ID: 19998
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Eivind Flittie Kleiven, Jane Uhd Jepsen, Stian Normann Anfinsen, Daniel Johansen Trosten

Metadata: {"source": "NVA", "id": "01a29d0f3a1c-5b295af1-b87b-4bf9-91e5-cf72883fbcfa", "url": "https://api.nva.unit.no/publication/01a29d0f3a1c-5b295af1-b87b-4bf9-91e5-cf72883fbcfa", "publication_date": {"month": "1", "year": "2027", "type": "PublicationDate", "day": "5"}, "created": "2026-12-22T09:22:30.556821593Z", "modified": "2026-12-22T09:29:03.185127601Z", "authors": ["Eivind Flittie Kleiven", "Jane Uhd Jepsen", "Stian Normann Anfinsen", "Daniel Johansen Trosten"], "institutions": [{"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Norsk institutt for naturforskning", "en": "Norwegian Institute for Nature Research"}, {"nb": "Teknologi og digitale systemer", "en": "Technology and Digital Systems"}, {"nb": "Teknologi og digitale systemer", "en": "Technology and Digital Systems"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Rapporten publiseres i januar 2027

## Coupled Spiking Neural Network–Extra Trees Framework for Daily Streamflow Imputation with ERA5-Land Integration
Historikk-ID: 20000
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Sirimon Pinthong, Nureehan Salaeh, Quoc Bao Pham, Md. Abdullah Al Mamun Hridoy, Chiara Bordin, Pakorn Ditthakit

Metadata: {"source": "NVA", "id": "01a29d0c8c0c-88de0760-1329-4aeb-81ec-4a08be2c5784", "doi": "10.30919/es2204", "url": "https://api.nva.unit.no/publication/01a29d0c8c0c-88de0760-1329-4aeb-81ec-4a08be2c5784", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:19:34.924219272Z", "modified": "2026-12-22T10:03:50.773169902Z", "authors": ["Sirimon Pinthong", "Nureehan Salaeh", "Quoc Bao Pham", "Md. Abdullah Al Mamun Hridoy", "Chiara Bordin", "Pakorn Ditthakit"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## A Closer Look at Statistical Uncertainty in Forest Ecosystem Surveys Using Remotely Sensed Data and Model-Based Inference
Historikk-ID: 20001
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Göran Ståhl, Luna Gozé, Emanuele Papucci, Terje Gobakken, Svetlana Saarela, Magnus Ekström, Sean P. Healey, Zhiqiang Yang, James R. Kellner, Zhengyang Hou, Qing Xu, Hans Ole Ørka, Erik Næsset, Ronald E. McRoberts

Metadata: {"source": "NVA", "id": "01a29d0c7e0d-213903aa-ec4e-418d-910a-3601a2e9c778", "doi": "10.1080/07038992.2026.2756829", "url": "https://api.nva.unit.no/publication/01a29d0c7e0d-213903aa-ec4e-418d-910a-3601a2e9c778", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "6"}, "created": "2026-12-22T09:19:31.341439930Z", "modified": "2026-12-22T12:42:33.154636838Z", "authors": ["Göran Ståhl", "Luna Gozé", "Emanuele Papucci", "Terje Gobakken", "Svetlana Saarela", "Magnus Ekström", "Sean P. Healey", "Zhiqiang Yang", "James R. Kellner", "Zhengyang Hou", "Qing Xu", "Hans Ole Ørka", "Erik Næsset", "Ronald E. McRoberts"], "institutions": [{"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}, {"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}, {"nb": "Miljøvitenskap og naturforvaltning", "en": "Faculty of Environmental Sciences and Natural Resource Management"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Over 80% of Svalbard's cultural heritage faces retrogressive thaw slump (RTS) exposure by 2100 under high-emissions scenarios
Historikk-ID: 20007
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Ionut Cristi Nicu, Hualiang Zhu, Xianwei Zhang, Luigi Lombardo

Metadata: {"source": "NVA", "id": "01a29d08e02a-4cec7041-9947-4c29-b0d4-10f4f30e9b07", "doi": "10.1016/j.crm.2026.100935", "url": "https://api.nva.unit.no/publication/01a29d08e02a-4cec7041-9947-4c29-b0d4-10f4f30e9b07", "publication_date": {"month": "3", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:15:34.314741943Z", "modified": "2026-12-22T09:24:11.419278001Z", "authors": ["Ionut Cristi Nicu", "Hualiang Zhu", "Xianwei Zhang", "Luigi Lombardo"], "institutions": [{"nb": "Nordområdeavdelingen", "en": "High North"}, {"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}, {"nb": "University of Chinese Academy of Sciences", "en": "University of Chinese Academy of Sciences"}, {"nb": "Universiteit Twente", "en": "University of Twente, Enschede"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Rapid Arctic warming accelerates permafrost degradation, increasing the frequency and magnitude of retrogressive thaw slumps (RTSs) in cold regions. These are dynamic thermokarst landslides and pose growing threats to cultural heritage sites in cold regions, especially in Svalbard. Here, we develop a machine learning framework to model RTS susceptibility in Svalbard, using the SvalCryo inventory and a set of permafrost, terrain, and climatic predictors. Our model is then used to simulate RTS probabilities according to CMIP6 climate scenarios (SSP1–2.6 to SSP5–8.5), which we compare against the current baseline. Overlaying these results with cultural heritage sites in Svalbard, we reveal that over 80% of them will be exposed to very high RTS susceptibility (>0.8) in a high-emission climate by 2100. Nordenskiöld Land emerges as the primary heritage risk hotspot. Our framework provides scalable projections of RTS risk to cultural heritage unveiling climatic effects, crucial information for planning conservation strategies in rapidly changing permafrost landscapes. This study offers a transferable framework for projecting how Arctic permafrost hazards will reshape exposure of irreplaceable cultural heritage under various climate change scenarios.

## Characterizing decision optimization strategies for managing climate change impacts on aquatic ecosystems and public health in Asia
Historikk-ID: 20012
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Md. Abdullah Al Mamun Hridoy, Chiara Bordin, Md. Saiful Islam, Matteo Bodini, Azeez Olalekan Baki, S. M. Sertaz Islam, Niraj Bohora, Md Masum Reza, Mohtasim Fowad Jamee, Dewan Hasan Al Mostakim, Riazul Islam, Andleeb Masood, Gift Samuel David, Leonardo Goliatt

Metadata: {"source": "NVA", "id": "01a29d054a4c-3967bc94-0ca4-45af-b21a-89b5b91210f1", "doi": "10.1007/s00027-026-01347-7", "url": "https://api.nva.unit.no/publication/01a29d054a4c-3967bc94-0ca4-45af-b21a-89b5b91210f1", "publication_date": {"month": "8", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T09:11:39.340465810Z", "modified": "2026-12-22T10:00:18.316919896Z", "authors": ["Md. Abdullah Al Mamun Hridoy", "Chiara Bordin", "Md. Saiful Islam", "Matteo Bodini", "Azeez Olalekan Baki", "S. M. Sertaz Islam", "Niraj Bohora", "Md Masum Reza", "Mohtasim Fowad Jamee", "Dewan Hasan Al Mostakim", "Riazul Islam", "Andleeb Masood", "Gift Samuel David", "Leonardo Goliatt"], "institutions": [{"nb": "Institutt for informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Norsk treningskunst: et innblikk i topptrenernes rolle. En scoping review
Historikk-ID: 20014
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Frank Eirik Abrahamsen

Metadata: {"source": "NVA", "id": "01a29d020365-c69abb38-d2cc-4297-b1eb-d37687bbb72d", "doi": "10.23865/cdf.282.ch4", "url": "https://api.nva.unit.no/publication/01a29d020365-c69abb38-d2cc-4297-b1eb-d37687bbb72d", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T09:08:04.581264848Z", "modified": "2026-12-22T09:10:02.439397199Z", "authors": ["Frank Eirik Abrahamsen"], "institutions": [{"nb": "Institutt for idrett og samfunnsvitenskap", "en": "Department of Sport and Social Sciences"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Norway’s success in elite sports is particularly notable given its population size and Olympic medal count, making it a unique case study in this field. Thus, the following scoping review examines the unique aspects of coaching in elite sports in Norway, offering insights into the cultural and organizational conditions that shape coaching practices in this context. The aim was to explore how Norwegian elite sports coaches perceive and operate within their roles, with emphasis on the cultural and organizational influences specific to Norway. This review examines literature on the unique aspects of Norwegian elite sports coaching, highlighting distinct coaching methods, Norwegian cultural influences, and the organizational frameworks prevalent in Norway. Drawing on Bronfenbrenner’s ecological framework, this review analyzes the societal levels that uniquely influence coaching in Norway, including Norway’s macro-level cultural values, specific exosystem factors within Norwegian sports organizations, and mesosystem interactions among stakeholders in the Norwegian context. The findings illustrate that the coaching culture in Norway is characterized by an egalitarian and developmental approach that reflects the country’s values and traditions. Sources were identified through systematic literature searches across multiple databases, with specific search strings related to coaching in Norway, Scandinavia, and the Nordics. The existing literature suggests a predominantly egalitarian coaching style in Norway, emphasizing mentorship over authoritarian leadership. This review ultimately aims to address critical research gaps concerning Norwegian coaching culture and contribute to a deeper understanding of how it shapes elite sports practices within Norway’s unique social and cultural framework.

## Predicting Heritage-Language Use Within the Family: A Two-Year Longitudinal Study of Norwegian Multilingual Preschoolers
Historikk-ID: 20019
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Siri Steffensen Bratlie, Veslemøy Rydland

Metadata: {"source": "NVA", "id": "01a29cfef5ce-a4d874c7-ab6d-4d5a-9ba8-c132ca45816d", "doi": "10.3390/bs16122460", "url": "https://api.nva.unit.no/publication/01a29cfef5ce-a4d874c7-ab6d-4d5a-9ba8-c132ca45816d", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T09:04:44.494861153Z", "modified": "2026-12-22T09:16:39.184004791Z", "authors": ["Siri Steffensen Bratlie", "Veslemøy Rydland"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253958936", "doi": "10.3390/bs16122460", "url": "https://doi.org/10.3390/bs16122460", "publication_date": "2026-12-21", "authors": ["Siri Steffensen Bratlie", "Veslemøy Rydland"], "institutions": ["University of Oslo"], "type": "article", "topics": ["Multilingual Education and Policy", "Language Development and Disorders", "Linguistic and Sociocultural Studies"]}

This study examined predictors of children’s heritage-language (HL) use within the family and changes in such use over two years. Participants were 252 multilingual children aged 2–5 years attending early childhood education and care (ECEC) settings in Oslo, Norway. Parents reported information about children’s HL use within the family, home HL resources, family HL composition, and Norwegian exposure. Children’s HL use, defined as the relative amount of HL used in parent-to-child, child-to-parent, and sibling interactions, was modelled as a latent construct at baseline (T1) and two years later (T2). HL use at T2 was regressed on HL use at T1. Home HL resources, family HL composition, and Norwegian exposure were included as predictors of HL use at T1 and T2. Availability of HL resources (books and media) and positive parental attitudes towards HL maintenance predicted greater HL use. Controlling for baseline HL use, higher parental Norwegian fluency and having one native Norwegian-speaking parent were associated with relatively lower HL use at T2. Interestingly, earlier ECEC entry and higher parental education were associated with relatively greater HL use at T2, although these associations were less robust across sensitivity analyses. These findings shed light on factors that support HL use among multilingual children attending ECEC in Norway.

## Bildung between becoming and being : An educational triangle of Bildung, natality and responsibility
Historikk-ID: 20022
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Aurora Jacobsen Evenshaug

Metadata: {"source": "NVA", "id": "01a29cfcb979-a7772915-30ab-4c0b-bcbd-67c4e34cba86", "doi": "10.4324/9781003732976-7", "url": "https://api.nva.unit.no/publication/01a29cfcb979-a7772915-30ab-4c0b-bcbd-67c4e34cba86", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "11"}, "created": "2026-12-22T09:02:17.977716213Z", "modified": "2026-12-22T09:05:27.690519725Z", "authors": ["Aurora Jacobsen Evenshaug"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "links": ["https://www.taylorfrancis.com/chapters/edit/10.4324/9781003732976-7/bildung-becoming-being-aurora-jacobsen-evenshaug?context=ubx&refId=6924f3ba-e655-46f2-b52b-2d894ed06b9b"], "retrieved_via": "published_since"}

In Arendt’s article, ‘The Crisis in Education’, the two concepts  natality and responsibility are central to her understanding of the educational relation

## Bayesian estimation of causal effects in Bayesian networks with local structure
Historikk-ID: 20025
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Vera Haugen Kvisgaard, Johan Pensar

Metadata: {"source": "NVA", "id": "01a29cfa8bd8-28855253-18b6-4c1d-9e2a-52b09149be69", "url": "https://api.nva.unit.no/publication/01a29cfa8bd8-28855253-18b6-4c1d-9e2a-52b09149be69", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T08:59:55.224182888Z", "modified": "2026-12-22T09:02:11.449250367Z", "authors": ["Vera Haugen Kvisgaard", "Johan Pensar"], "institutions": [{"nb": "Statistikk og Data Science", "en": "Statistics and Data Science"}, {"nb": "Statistikk og Data Science", "en": "Statistics and Data Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://proceedings.mlr.press/v343/kvisgaard26a.html"], "retrieved_via": "published_since"}

Sammendrag mangler.

## Constrained Random Forest for Domain-Generalizable Classification
Historikk-ID: 20030
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Camilla Lingjærde, Geir Kjetil Ferkingstad Sandve, Arnoldo Frigessi, Sylvia Therese Richardson, Johan Pensar

Metadata: {"source": "NVA", "id": "01a29cf16bd4-f4c92c80-2d44-4b6d-9c55-f1727a6e2223", "url": "https://api.nva.unit.no/publication/01a29cf16bd4-f4c92c80-2d44-4b6d-9c55-f1727a6e2223", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T08:49:57.204345125Z", "modified": "2026-12-22T08:58:08.844301577Z", "authors": ["Camilla Lingjærde", "Geir Kjetil Ferkingstad Sandve", "Arnoldo Frigessi", "Sylvia Therese Richardson", "Johan Pensar"], "institutions": [{"nb": "Statistikk og Data Science", "en": "Statistics and Data Science"}, {"nb": "Vitenskapelige beregninger og maskinlæring", "en": "Scientific Computing and Machine Learning"}, {"nb": "Avdeling for statistisk analyse og maskinlæring for brukermotiverte anvendelser SAMBA", "en": "Department of Statistical Analysis and Machine Learning for User-motivated Applications SAMBA"}, {"nb": "Avdeling for biostatistikk", "en": "Department of Biostatistics"}, {"nb": "INTEGREAT-MI", "en": "INTEGREAT-MI"}, {"nb": "Statistikk og Data Science", "en": "Statistics and Data Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://proceedings.mlr.press/v337/lingjaerde26a.html"], "retrieved_via": "published_since"}

Sammendrag mangler.

## 1. Fra tungt og mettet til tomt og lett. En idéhistorisk undersøkelse av Fagfornyelsens danningsbegrep
Historikk-ID: 20031
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Aurora Jacobsen Evenshaug

Metadata: {"source": "NVA", "id": "01a29ceeefc8-0c9ad29d-4f07-4b87-b32f-e789598e184d", "doi": "10.18261/9788215075112-26-01", "url": "https://api.nva.unit.no/publication/01a29ceeefc8-0c9ad29d-4f07-4b87-b32f-e789598e184d", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "13"}, "created": "2026-12-22T08:47:14.376594550Z", "modified": "2026-12-22T09:28:39.056777024Z", "authors": ["Aurora Jacobsen Evenshaug"], "institutions": [{"nb": "Institutt for pedagogikk", "en": "Department of Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Danning er et begrep som bærer i seg sin egen historie. I norsk tradisjon har danning stått sentralt i utviklingen av fellesskolen, samt i nasjonsbyggings- og demokratiseringsprosesser på 1800-tallet. Danning er fortsatt viktig i Læreplanverket for Kunnskapsløftet 2020 (LK20), men hva slags danningsbegrep er dette? Jeg presenterer først danningsbegrepets utvikling i Norge, med særlig vekt på 1800-tallets diskusjoner om dets meningsinnhold. Dette utgjør bakgrunnen for min påfølgende kritiske analyse av danningsbegrepet i LK20s Overordnet del gjennom en komparativ undersøkelse av begrepets bruk i Generell del av Læreplanverket for den 10-årige grunnskolen (L97). Jeg argumenterer for at danningsbegrepet i Generell del bærer i seg de nasjonsbyggende og demokratibevarende idealene som var rådende i oppbygningen av Norge som nasjonalstat og velferdsstat på 1800- og 1900-tallet. Slik kan 1990-tallets danningsbegrep sies å være mettet med et flerdimensjonalt meningsinnhold utformet gjennom nærmere 200 år. Danningsbegrepet i Overordnet del, derimot, fremstår som løsrevet fra samfunnet det har stått i vekselvirkning med, og tømt for mye av dets tidligere iboende innhold. Det gjør at danningsbegrepet mister viktige kritiske, politiske og refleksive aspekter.

## Storying aesthetic methodologies in higher education: Challenging the concept of academic knowledge
Historikk-ID: 20033
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Tove Lafton, Nina Odegard

Metadata: {"source": "NVA", "id": "01a29ce780b9-fd41642c-cb08-43b9-a8f7-b138877dace8", "doi": "10.1344/jnmr.v12i.49376", "url": "https://api.nva.unit.no/publication/01a29ce780b9-fd41642c-cb08-43b9-a8f7-b138877dace8", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T08:39:07.192405034Z", "modified": "2026-12-23T08:36:24.481295512Z", "authors": ["Tove Lafton", "Nina Odegard"], "institutions": [{"nb": "Institutt for barnehagelærerutdanning", "en": "Department of Early Childhood Education"}, {"nb": "Institutt for barnehagelærerutdanning", "en": "Department of Early Childhood Education"}, {"nb": "Institutt for pedagogikk", "en": "Department of Educational Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://revistes.ub.edu/index.php/matter/article/view/49376?utm_id=97757_v0_s00_e0_tv2&fbclid=IwY2xjawWXE3NleHRuA2FlbQIxMQBwZG9mBXNydGMGYXBwX2lkEDIyMjAzOTE3ODgyMDA4OTIAAR-OrNrTKczrhczrTFFHMzLnThIXdXe5mfEnG93oaqKHhPNCsVuBVcHrWist9Q_aem_jEz9PZQBJukm4MMn6B7iwQ"], "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253962021", "doi": "10.1344/jnmr.v12i.49376", "url": "https://hdl.handle.net/11250/5615386", "publication_date": "2026-12-21", "authors": ["Tove Lafton", "Nina Odegard"], "institutions": ["University of South-Eastern Norway"], "type": "article", "topics": ["Posthumanist Ethics and Activism", "Artistic and Creative Research", "Art Education and Development"]}

This article examines how aesthetic methodologies help master's students in early childhood education develop their academic and professional knowledge using recycled materials and immaterial cultural resources. Responding to UNESCO's (2015) call to reassess education quality, the study employs new materialism and aesthetic approaches to promote creative and sensory learning. Through a three-stage workshop with recycled materials, digital tools, and writing exercises, the research explores the sensory, aesthetic, and cognitive dimensions of learning. The findings suggest that material-affective intra-actions can transform education, helping students recognize their identities and experiences, thereby enriching their professional development and fostering innovative pedagogical practices.

## Design and Systems Engineering for Reliable Robots: A Training System for Robot Perception in Agricultural Robots
Historikk-ID: 20037
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Beatriz Lopez Rodriguez, Erik Kyrkjebø

Metadata: {"source": "NVA", "id": "01a29cd9032c-d437fc2c-b2c5-4fb3-9be7-a02439552a4b", "doi": "10.1109/eras69098.2026.11564263", "url": "https://api.nva.unit.no/publication/01a29cd9032c-d437fc2c-b2c5-4fb3-9be7-a02439552a4b", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-22T08:23:17.548103168Z", "modified": "2026-12-22T08:27:18.299227019Z", "authors": ["Beatriz Lopez Rodriguez", "Erik Kyrkjebø"], "institutions": [{"nb": "Inst. for data- elektrotekn. og realfag"}, {"nb": "Inst. for data- elektrotekn. og realfag"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## 2026 IEEE Engineering Reliable Autonomous Systems (ERAS)
Historikk-ID: 20038
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: IEEE

Metadata: {"source": "NVA", "id": "01a29cd6b985-4bbfff55-23bb-4734-a3f5-5c68ad929657", "doi": "10.1109/eras69098.2026", "url": "https://api.nva.unit.no/publication/01a29cd6b985-4bbfff55-23bb-4734-a3f5-5c68ad929657", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T08:20:47.621516395Z", "modified": "2026-12-22T08:22:23.515411533Z", "authors": ["IEEE"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## På sporet av nordisk a/r/tografi
Historikk-ID: 20041
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Ingrid Skarprud

Metadata: {"source": "NVA", "id": "01a29ccd5bb0-384ad94e-62c8-4ef3-9575-1dad276c9e7d", "doi": "10.7577/ar.6538", "url": "https://api.nva.unit.no/publication/01a29ccd5bb0-384ad94e-62c8-4ef3-9575-1dad276c9e7d", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "20"}, "created": "2026-12-22T08:10:33.776869847Z", "modified": "2026-12-22T08:13:28.521296398Z", "authors": ["Ingrid Skarprud"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253849655", "doi": "10.7577/ar.6538", "url": "https://doi.org/10.7577/ar.6538", "publication_date": "2026-12-20", "authors": ["Ingrid Skarprud"], "institutions": ["Western Norway University of Applied Sciences"], "type": "article", "topics": ["Artistic and Creative Research", "Art Education and Development", "Posthumanist Ethics and Activism"]}

Denne artikkelen er ei kartografisk lesing av temanummeret Å leve som a/r/tograf – et nordisk perspektiv, Del I og II (Vist, Waterhouse, Jensen, Danbolt (Red.), 2024/2025). Den framhevar og utforskar det som trår fram som a/r/tografiske tendensar i Norden. I kartograferinga blir lesinga til gjennom tre ulike omgrep; rhizomatiske prosessar (Deleuze & Guattari, 1987), wayfaring (Ingold, 2011) og topoi (Nyrnes, 2006). Desse omgrepa blir nytta som orienteringspunkt i lesinga, saman med visuelle framstillingar av kart.  Ei orientering i utviklinga av metodologien knytast opp mot tendensar som kjem fram i dei ulike artiklane i temanummera. I lesinga blir det sett på ulike a/r/tografiske retningar, til dømes, kva som står fram av A, R og/eller T – med fokus på kunstariske, filosofiske og teoretiske bidrag, individuelle og kollektive prosessar og ulik omtale av a/r/tografi. Dei nordiske artiklane ser ut til å bidra til utvikling av a/r/tografi-metodologien gjennom ei potensiell utviding av perspektiv.
Foto: Ingrid Skarprud

## Visning av «Kva er varast?» Særleg om eksistensielle dimensjonar i Kjartan Hatløys kattedikting
							| Norsk Litterær Årbok
Historikk-ID: 20044
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Stein Arnold Hevrøy

Metadata: {"source": "NVA", "id": "01a29cba8758-d4b5ced8-33f5-42d1-a9bd-ef0397784540", "url": "https://api.nva.unit.no/publication/01a29cba8758-d4b5ced8-33f5-42d1-a9bd-ef0397784540", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T07:49:59.768078716Z", "modified": "2026-12-22T07:55:56.181452201Z", "authors": ["Stein Arnold Hevrøy"], "institutions": [{"nb": "Nynorsk kultursentrum", "en": "Centre for Norwegian Language and Literature"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://ojs.novus.no/index.php/NLAA/article/view/2596/2598"], "retrieved_via": "published_since"}

Mange av Kjartan Hatløys kattedikt kan bli forståtte som vidareførande tolkingar
av Olav H. Hauges kanoniserte «Katten» frå Dropar i austavind (1966). I boka Vere
og døy – døy og vere. Dødslære, som kom i 2022, overraskar Hatløy med å motseie
Hauges kjende kattedikt: Der er det lyriske eget varast, medan katten er nest varast.
Artikkelen freistar å tenke gjennom kva som ligg bak dette skiftet, og ser det i
samanheng med at diktboka er særleg påverka av filosofien til Martin Heidegger.

## Scandinavian nurse anaesthetists’ perspectives on their role after completing a post-registration program in paediatric anaesthesia: a qualitative study | BMC Nursing | Springer Nature Link
Historikk-ID: 20047
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Magdalena Maria Röper, Ann-Chatrin Linqvist Leonardsen, Axel Wolf, Nilsson, Ulrica, Fiona M. Flynn

Metadata: {"source": "NVA", "id": "01a29cacfb54-ed67434e-c334-47a5-8031-f91398c93359", "doi": "10.1186/s12912-026-05570-3", "url": "https://api.nva.unit.no/publication/01a29cacfb54-ed67434e-c334-47a5-8031-f91398c93359", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "23"}, "created": "2026-12-22T07:35:11.956805304Z", "modified": "2026-12-22T07:37:42.357427217Z", "authors": ["Magdalena Maria Röper", "Ann-Chatrin Linqvist Leonardsen", "Axel Wolf", "Nilsson, Ulrica", "Fiona M. Flynn"], "institutions": [{"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Avdeling for anestesileger", "en": "Department of Anaesthesiology"}, {"nb": "Fakultet for helse, velferd og organisasjon", "en": "Faculty of Health, Welfare and Organisation"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}, {"nb": "Institutt for sykepleie og helsefremmende arbeid", "en": "Department of Nursing and Health Promotion"}, {"nb": "Institutt for sykepleie- og helsevitenskap", "en": "Department of Nursing and Health Sciences"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://link.springer.com/article/10.1186/s12912-026-05570-3"], "retrieved_via": "published_since"}

Paediatric anaesthesia requires specialised competence to address the unique physiological, psychological, and developmental needs of children. The Nordic post-registration program in paediatric anaesthesia was established to support the development of such competence among nurse anaesthetists. A descriptive qualitative study was conducted using individual semi-structured interviews with 18 nurse anaesthetists from Sweden, Denmark and Norway who had completed the Nordic post-registration program in paediatric anaesthesia. Data were analysed inductively using Braun and Clarke’s reflexive thematic analysis. Three themes were identified: (1) Developing a new professional identity (2) Making a real difference for children, and (3) Internalizing knowledge and expertise – working intuitively. Participants described a process of professional transformation in which specialised paediatric competence became integrated into their professional identity. Expertise was characterised by growing confidence, enhanced non-technical skills, and the ability to make intuitive and context-sensitive clinical judgements. The Nordic post-registration program in paediatric anaesthesia appears to accelerate the development of specialised paediatric anaesthesia competence and a distinct professional identity. Competence extended beyond technical skills and involved the internalisation of knowledge and expertise that supported intuitive practice, professional legitimacy, and child-centred care within paediatric anaesthesia teams. These competencies may be important for maintaining patient safety in complex paediatric anaesthesia practice.

## Svalbards kulturarv kan gå tapt - SINTEF
Historikk-ID: 20048
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ProfessionalArticle
Forfattere: Kathrine Nitter, Anatoly Sinitsyn

Metadata: {"source": "NVA", "id": "01a29caa6f73-b1468fbb-5f7f-488f-8d39-c369aafe7336", "doi": "https://www.sintef.no/siste-nytt/2026/svalbards-kulturarv-kan-ga-tapt/", "url": "https://api.nva.unit.no/publication/01a29caa6f73-b1468fbb-5f7f-488f-8d39-c369aafe7336", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T07:32:25.075123127Z", "modified": "2026-12-22T07:36:57.072908802Z", "authors": ["Kathrine Nitter", "Anatoly Sinitsyn"], "institutions": [{"nb": "Kunnskapsformidling og sertifisering"}, {"nb": "Infrastruktur", "en": "Infrastructure"}], "type": "ProfessionalArticle", "status": "PUBLISHED", "links": ["https://www.sintef.no/siste-nytt/2026/svalbards-kulturarv-kan-ga-tapt/"], "retrieved_via": "published_since"}

Permafrosten tiner, treverk råtner og gamle bygninger begynner å synke. Nå må vi prioritere riktige tiltak, før skadene blir for omfattende, advarer forskere. Her er deres råd.

## Truth, Visions, Sets, and Element Theory
Historikk-ID: 20062
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Frode Alfson Bjørdal

Metadata: {"source": "NVA", "id": "01a29b167d34-c370d220-e9c8-4445-8340-293867e1fb69", "url": "https://api.nva.unit.no/publication/01a29b167d34-c370d220-e9c8-4445-8340-293867e1fb69", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T00:11:12.049563444Z", "modified": "2026-12-22T01:10:28.686951568Z", "authors": ["Frode Alfson Bjørdal"], "institutions": [{"nb": "Institutt for filosofi, idé- og kunsthistorie og klassiske språk", "en": "Department of Philosophy, Classics, History of Art and Ideas"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Multi-analytical characterisation of bucket-shaped wares from Iron Age Norway: implications for pottery production
Historikk-ID: 20418
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: article
Forfattere: Kristoffer Hillesland, Kidane Fanta Gebremariam

Metadata: {"source": "OpenAlex", "id": "https://openalex.org/W7253810473", "doi": "10.1038/s40494-026-03220-0", "url": "https://doi.org/10.1038/s40494-026-03220-0", "publication_date": "2026-12-21", "authors": ["Kristoffer Hillesland", "Kidane Fanta Gebremariam"], "institutions": ["University of Stavanger"], "type": "article", "topics": ["Cultural Heritage Materials Analysis", "Metallurgy and Cultural Artifacts", "Archaeological and Geological Studies"], "links": ["https://www.nature.com/articles/s40494-026-03220-0_reference.pdf", "https://www.nature.com/articles/s40494-026-03220-0_reference.pdf"]}
Metadata: {"source": "NVA", "id": "01a29e0f0594-f5d8a42c-9395-470b-b353-c2360b91caaf", "doi": "https://www.nature.com/articles/s40494-026-03220-0", "url": "https://api.nva.unit.no/publication/01a29e0f0594-f5d8a42c-9395-470b-b353-c2360b91caaf", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T14:01:54.324277702Z", "modified": "2026-12-23T07:40:27.535852593Z", "authors": ["Kristoffer Hillesland", "Kidane Fanta Gebremariam"], "institutions": [{"nb": "Avdeling fornminner", "en": "Department of Cultural Heritage"}, {"nb": "Avdeling konservering", "en": "Department of Conservation"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

In this study, we examine how archaeometric characterisation, combined with archaeological contextual evidence, can inform identification and interpretation of prehistoric pottery production. We apply an integrated archaeometric approach to investigate soapstone-rich bucket-shaped wares from the Early Iron Age site of Tjugadal (c. AD 400–500), western Norway. The assemblage comprises 52 sherds representing three to five vessels, alongside unworked soapstone fragments and associated domestic materials. Analyses using XRF, XRD, FTIR, and SEM–EDS demonstrate clear compositional and mineralogical correspondence between ceramic fabrics and associated soapstone, including talc, chlorite, tremolite (amphibole), and chromite. As no natural soapstone sources are known on Utsira, the material was likely imported. Although these findings cannot securely establish the location of manufacture, the association of raw materials, ceramic vessels, and potential production-related artefacts makes on-site production plausible. The study highlights both the potential and limitations of integrated archaeometric and contextual approaches for investigating prehistoric craft production.

## Utilising mixed methods in randomised controlled trials: examples from Norwegian upper secondary schools
Historikk-ID: 20495
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Sigrun K. Ertesvåg, Pamela Sammons

Metadata: {"source": "NVA", "id": "01a2a2d1481a-150cb229-a11a-49d8-b291-711ab757c147", "doi": "10.4337/9781035326785.00029", "url": "https://api.nva.unit.no/publication/01a2a2d1481a-150cb229-a11a-49d8-b291-711ab757c147", "publication_date": {"month": "2", "year": "2026", "type": "PublicationDate", "day": "17"}, "created": "2026-12-23T12:12:34.202770289Z", "modified": "2026-12-23T12:15:01.297806843Z", "authors": ["Sigrun K. Ertesvåg", "Pamela Sammons"], "institutions": [{"nb": "Nasjonalt senter for læringsmiljø og atferdsforskning", "en": "Norwegian Centre for Learning Environment and Behavioral Research in Education"}, {"nb": "University of Oxford"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Mixed methods (MM) design is gaining popularity in educational research, yet MM randomised control trial (MMRCT) studies are rare. Based on an evaluation of a coaching intervention (INTERACT) in Norwegian upper secondary schools, this chapter demonstrates how ‘purposive plurality’-deliberate mixing from the outset-can enhance the credibility of RCTs in classroom settings. MMRCT designs can increase the robustness of findings and their relevance for policy and practice. They address traditional RCT shortcomings while retaining their strengths. High-quality impact evaluations using MMRCTs answer diverse research questions, informing intervention design, implementation, and external validity. MM design’s flexibility is well-suited to the complexities of classroom practices, such as teacher-student interactions and relationships.

## Handbook of Mixed Methods Research in Education
Historikk-ID: 20496
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Keith Morrison

Metadata: {"source": "NVA", "id": "01a2a2ce19ce-356cb4de-1819-4862-b969-5cd66799acd6", "url": "https://api.nva.unit.no/publication/01a2a2ce19ce-356cb4de-1819-4862-b969-5cd66799acd6", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T12:09:05.742936309Z", "modified": "2026-12-23T12:11:13.953124265Z", "authors": ["Keith Morrison"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## When Systems Meet People : A National Strategy and Local Implementation
Historikk-ID: 20501
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Elaine Munthe

Metadata: {"source": "NVA", "id": "01a2a2be4873-4924dc5f-3a0b-40ac-9c71-a630d3b446df", "doi": "10.4324/9781003793182-18", "url": "https://api.nva.unit.no/publication/01a2a2be4873-4924dc5f-3a0b-40ac-9c71-a630d3b446df", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "9"}, "created": "2026-12-23T11:51:49.107942715Z", "modified": "2026-12-23T11:52:50.587718881Z", "authors": ["Elaine Munthe"], "institutions": [{"nb": "Kunnskapssenter for utdanning", "en": "Knowledge Centre for Education"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This chapter examines how a national policy initiative in Norway sought to institutionalize partnerships between universities and schools as a systemic strategy for school development and professional learning. Drawing on the author’s experiences as a teacher education dean and on emerging research, the chapter analyzes how the 2017 decentralized competence development scheme attempted to bridge long-standing divides between research, teacher education, and school practice. The analysis highlights the opportunities created by stable funding, shared governance structures, and local ownership, while also revealing tensions between policy intentions and partnership realities – particularly the decision to frame collaboration as development rather than research. Implementation required new roles, negotiation of expertise, and sustained trust-building across municipalities, schools, and universities. The Norwegian case illustrates both the potential and fragility of scaling partnership models through national policy and underscores the importance of reintegrating collaborative research to achieve meaningful, sustainable educational change.

## Co-Creating Educational Solutions through Researcher-Practitioner Partnerships
Historikk-ID: 20504
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Yuri Uesaka, Emmanuel Manalo, Hsueh-Hua Chuang, Satomi Shiba

Metadata: {"source": "NVA", "id": "01a2a2b9fa3c-6d99b490-62ab-4f2b-88ee-9465d7227a37", "doi": "10.4324/9781003793182", "url": "https://api.nva.unit.no/publication/01a2a2b9fa3c-6d99b490-62ab-4f2b-88ee-9465d7227a37", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "9"}, "created": "2026-12-23T11:47:06.940621288Z", "modified": "2026-12-23T11:51:35.030683111Z", "authors": ["Yuri Uesaka", "Emmanuel Manalo", "Hsueh-Hua Chuang", "Satomi Shiba"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Bodø Hovedflystasjon og verden rundt: Sverige og Sovjetunionen/Russland
Historikk-ID: 20505
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ProfessionalArticle
Forfattere: Karl Lorentz Kleve

Metadata: {"source": "NVA", "id": "01a2a2b89116-bbfff1d8-1859-4b10-b4b6-f2debda288d2", "url": "https://api.nva.unit.no/publication/01a2a2b89116-bbfff1d8-1859-4b10-b4b6-f2debda288d2", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-23T11:45:34.486000433Z", "modified": "2026-12-23T11:49:34.268471025Z", "authors": ["Karl Lorentz Kleve"], "institutions": [{"nb": "Norsk luftfartsmuseum", "en": "Norwegian Aviation Museum"}], "type": "ProfessionalArticle", "status": "PUBLISHED", "links": ["https://digitaltmuseum.no/0211817385093/bodo-hovedflystasjon-og-verden-rundt-sverige-og-sovjetunionen-russland"], "retrieved_via": "published_since"}

Bodø Hovedflystasjon åpnet i 1952. Flystasjonen er Forsvarets største fotavtrykk i Bodø, men byen var og er også åsted for en rekke andre militære enheter og tjenester, i tillegg til å være kommandosenter for det norske Forsvaret og for NATO-alliansen i nord. Den internasjonale dimensjonen ble årsak til Bodø Hovedflystasjons og Bodøs enorme militarisering under den kalde krigen, og jeg vil over to artikler se nærmere på hvordan denne dimensjonen artet seg. Først og fremst i forhold til de 4 mest sentrale av våre naboer: Våre stormaktsbeskyttere Storbritannia og USA, vår nærmeste nabo Sverige og grunnen til at Bodø Hovedflystasjon i det hele tatt vokste frem: Nærheten til Fienden i Øst: Sovjetunionen. Dette er Del 2 og fokuserer på vår nærmeste nabo Sverige og på grunnen til at Nord-Norge ble et såpass sentralt geostrategisk militært område: Nærheten til Sovjetunionen/Russland. Del 1 ser på våre to stormaktsallierte Storbritannia og USA.

## Pursuing Wisdom in Riddles: Practicing Philosophy with Poetry on the Puzzle of Our Existence
Historikk-ID: 20524
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Sebastian Rehnman

Metadata: {"source": "NVA", "id": "01a2a29e9b3b-ef530751-8d23-4e6c-b5f2-b010ce04ee9c", "url": "https://api.nva.unit.no/publication/01a2a29e9b3b-ef530751-8d23-4e6c-b5f2-b010ce04ee9c", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T11:17:13.147242009Z", "modified": "2026-12-23T11:19:16.991388066Z", "authors": ["Sebastian Rehnman"], "institutions": [{"nb": "Avdeling for omsorg og etikk", "en": "Department of Caring and Ethics"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## The Arts in Philosophical Practice : Prospects, Perspectives and Practices
Historikk-ID: 20525
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Jeanette Bresson Ladegaard Knox

Metadata: {"source": "NVA", "id": "01a2a29c62e4-be2ffbb5-24b2-43b5-b43e-f1c22e85bf63", "url": "https://api.nva.unit.no/publication/01a2a29c62e4-be2ffbb5-24b2-43b5-b43e-f1c22e85bf63", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T11:14:47.652891860Z", "modified": "2026-12-23T11:16:58.135901925Z", "authors": ["Jeanette Bresson Ladegaard Knox"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Assessing Environmental Impact of Universities
Historikk-ID: 20535
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Frida Layti

Metadata: {"source": "NVA", "id": "01a2a27ce473-9f4eddb9-93b8-4a0c-af52-49ddf9fb74e8", "doi": "10.4324/9781003660996-10", "url": "https://api.nva.unit.no/publication/01a2a27ce473-9f4eddb9-93b8-4a0c-af52-49ddf9fb74e8", "publication_date": {"month": "5", "year": "2026", "type": "PublicationDate", "day": "26"}, "created": "2026-12-23T10:40:23.666969800Z", "modified": "2026-12-23T10:48:23.945704978Z", "authors": ["Frida Layti"], "institutions": [{"nb": "Institutt for sikkerhet, økonomi og planlegging", "en": "Department of Safety, Economics and Planning"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

There is increasing pressure on universities to contribute to sustainability and the green transition. While efforts such as integrating sustainability into curricula, developing sustainability strategies and implementing green campus initiatives have been widely studied, the environmental impact of universities’ core activities, particularly research and education, remains underexplored. This chapter addresses this gap by examining the environmental impact of Norway’s University of Stavanger (UiS) through five university modalities: education, knowledge production, service delivery, public debate and campus operations. The findings reveal both positive and negative impacts across all modalities. Moreover, the chapter discusses the challenges of balancing these impacts, the role of university leadership and the connections to regional green transitions.

## Critical sports journalism, soft power, and the politics of sporting mega-events
Historikk-ID: 20549
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Nathalie Hyde-Clarke, Anders Graver Knudsen, Harald Hornmoen

Metadata: {"source": "NVA", "id": "01a2a264c89f-55dc3619-3d29-4c41-a7ed-fa1e95cb1d2f", "doi": "10.1080/17430437.2026.2763996", "url": "https://api.nva.unit.no/publication/01a2a264c89f-55dc3619-3d29-4c41-a7ed-fa1e95cb1d2f", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "2"}, "created": "2026-12-23T10:14:03.679579213Z", "modified": "2026-12-23T10:17:40.099658917Z", "authors": ["Nathalie Hyde-Clarke", "Anders Graver Knudsen", "Harald Hornmoen"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## AI-Assisted Formative Assessment in Programming Education: Comparing LLM-Based and Teaching Assistants
Historikk-ID: 20555
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Eleni A. Dimitriadou, Sondre Aune Stokke, Sebastian Hegreberg, Andy Nguyen, Michail Giannakos

Metadata: {"source": "NVA", "id": "01a2a2519f5a-36394ee0-ca9d-471b-85aa-c0364459846e", "doi": "10.1007/978-3-032-42074-9_6", "url": "https://api.nva.unit.no/publication/01a2a2519f5a-36394ee0-ca9d-471b-85aa-c0364459846e", "publication_date": {"month": "10", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-23T09:53:07.930207715Z", "modified": "2026-12-23T09:57:51.658448995Z", "authors": ["Eleni A. Dimitriadou", "Sondre Aune Stokke", "Sebastian Hegreberg", "Andy Nguyen", "Michail Giannakos"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Can LLMs Support Formative Assessment? LLM-Based and Teaching Assistant–Based Assessment in Programming Education
Historikk-ID: 20557
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Eleni A. Dimitriadou, Sondre Aune Stokke, Sebastian Hegreberg, Andy Nguyen, Michail Giannakos

Metadata: {"source": "NVA", "id": "01a2a24de4be-7e633275-94fe-4207-a6bb-d9e033687a4a", "doi": "10.1007/978-3-032-29770-9_11", "url": "https://api.nva.unit.no/publication/01a2a24de4be-7e633275-94fe-4207-a6bb-d9e033687a4a", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "27"}, "created": "2026-12-23T09:49:03.550277202Z", "modified": "2026-12-23T09:51:58.349128457Z", "authors": ["Eleni A. Dimitriadou", "Sondre Aune Stokke", "Sebastian Hegreberg", "Andy Nguyen", "Michail Giannakos"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Barnerevmatologi
Historikk-ID: 20565
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Anna-Birgitte Aga, Helga Sanner, Vibke Lilleby, Anne Regine Skogen, Berit Flatø, Jens Vikse, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a23d5ec9-bd27ee8d-b418-4055-a666-af11ad5e6915", "url": "https://api.nva.unit.no/publication/01a2a23d5ec9-bd27ee8d-b418-4055-a666-af11ad5e6915", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:31:00.681488918Z", "modified": "2026-12-23T09:33:46.443515810Z", "authors": ["Anna-Birgitte Aga", "Helga Sanner", "Vibke Lilleby", "Anne Regine Skogen", "Berit Flatø", "Jens Vikse", "Øyvind Molberg"], "institutions": [{"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Klinikk for kirurgi og spesialisert medisin", "en": "Division of Surgery and Specialized Medicine"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Systemiske autoinflammatoriske sykdommer
Historikk-ID: 20567
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Pernille Bøyesen, Vibke Lilleby, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a23baea9-64f75954-5107-4652-a984-aeac872a085a", "url": "https://api.nva.unit.no/publication/01a2a23baea9-64f75954-5107-4652-a984-aeac872a085a", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:29:10.057281449Z", "modified": "2026-12-23T09:30:31.910302833Z", "authors": ["Jens Vikse", "Pernille Bøyesen", "Vibke Lilleby", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Eosinofil fasciitt
Historikk-ID: 20569
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Karen Agnete Irgens, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2372928-19ef8d43-ea28-43f7-b262-e2d9ab948cc6", "url": "https://api.nva.unit.no/publication/01a2a2372928-19ef8d43-ea28-43f7-b262-e2d9ab948cc6", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:24:13.736138135Z", "modified": "2026-12-23T09:25:35.387086582Z", "authors": ["Jens Vikse", "Karen Agnete Irgens", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Klinikk for kreftbehandling og rehabilitering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Residiverende polykondritt
Historikk-ID: 20570
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Marianne Angelshaug, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a23457bd-1602bc82-f665-47e1-a0c9-25b2539f8aa1", "url": "https://api.nva.unit.no/publication/01a2a23457bd-1602bc82-f665-47e1-a0c9-25b2539f8aa1", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:21:09.053123401Z", "modified": "2026-12-23T09:24:01.955396044Z", "authors": ["Jens Vikse", "Marianne Angelshaug", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avd. for revmatologi, hud og infeksjon", "en": "Department of Rheumatology, Dermatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## IgG4-relatert sykdom
Historikk-ID: 20571
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Midtvedt, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a231fcf8-3a08a27c-d420-4414-932a-20e0860ebfc8", "url": "https://api.nva.unit.no/publication/01a2a231fcf8-3a08a27c-d420-4414-932a-20e0860ebfc8", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:18:34.744666111Z", "modified": "2026-12-23T09:20:20.626920650Z", "authors": ["Jens Vikse", "Øyvind Midtvedt", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Antifosfolipidsyndrom
Historikk-ID: 20575
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Ellen Elisabeth Brodin, Marianne Wallenius, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a22d04de-afa2d412-b42e-4baf-9b57-41a6b08b976b", "url": "https://api.nva.unit.no/publication/01a2a22d04de-afa2d412-b42e-4baf-9b57-41a6b08b976b", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:13:09.086195856Z", "modified": "2026-12-23T09:18:17.552918290Z", "authors": ["Jens Vikse", "Ellen Elisabeth Brodin", "Marianne Wallenius", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Klinikk for ortopedi, revmatologi og hudsykdommer", "en": "Clinic of Orthopaedy, Rheumatology and Dermatology"}, {"nb": "Institutt for nevromedisin og bevegelsesvitenskap", "en": "Department of Neuromedicine and Movement Science"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Cogans syndrom
Historikk-ID: 20577
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Midtvedt, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a22a8cc3-a0db1ca9-8f9b-4fda-938c-b269a15ca032", "url": "https://api.nva.unit.no/publication/01a2a22a8cc3-a0db1ca9-8f9b-4fda-938c-b269a15ca032", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:10:27.264331453Z", "modified": "2026-12-23T09:12:46.656549062Z", "authors": ["Jens Vikse", "Øyvind Midtvedt", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Behçets sykdom
Historikk-ID: 20579
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Marthe Thoresen Mæhlen, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2277bee-81f58364-a610-4252-86bd-b80aa40d411d", "url": "https://api.nva.unit.no/publication/01a2a2277bee-81f58364-a610-4252-86bd-b80aa40d411d", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:07:06.350533280Z", "modified": "2026-12-23T09:10:07.667958303Z", "authors": ["Jens Vikse", "Marthe Thoresen Mæhlen", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Anti-GBM sykdom
Historikk-ID: 20581
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Marit Dahl Solbu, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a225ee3e-e109b408-e74d-4e04-a32d-fabe89dbe324", "url": "https://api.nva.unit.no/publication/01a2a225ee3e-e109b408-e74d-4e04-a32d-fabe89dbe324", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:05:24.542437629Z", "modified": "2026-12-23T09:06:42.528398141Z", "authors": ["Jens Vikse", "Marit Dahl Solbu", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Medisinsk klinikk", "en": "Division of Internal Medicine"}, {"nb": "Metabolisme og nyremedisin"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Hypokomplementemisk urtikariell vaskulitt
Historikk-ID: 20582
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Ragnar Gunnarsson, Asad Chaudhary, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2230f31-105b2dfb-0b71-46bb-8a93-860b19191e70", "url": "https://api.nva.unit.no/publication/01a2a2230f31-105b2dfb-0b71-46bb-8a93-860b19191e70", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T09:02:16.369912330Z", "modified": "2026-12-23T09:05:04.278652784Z", "authors": ["Jens Vikse", "Ragnar Gunnarsson", "Asad Chaudhary", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avd. for revmatologi, hud og infeksjon", "en": "Department of Rheumatology, Dermatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Kryoglobulinemisk vaskulitt
Historikk-ID: 20585
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Asad Chaudhary, Ragnar Gunnarsson, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2205dfb-c291bad7-5ed3-4ee9-bede-b7c801546e8a", "url": "https://api.nva.unit.no/publication/01a2a2205dfb-c291bad7-5ed3-4ee9-bede-b7c801546e8a", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:59:19.931363669Z", "modified": "2026-12-23T09:01:39.220574088Z", "authors": ["Jens Vikse", "Asad Chaudhary", "Ragnar Gunnarsson", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avd. for revmatologi, hud og infeksjon", "en": "Department of Rheumatology, Dermatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## IgA-vaskulitt
Historikk-ID: 20587
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Marit Dahl Solbu, Lucius Immanuel Bader, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a21e80c4-c688c751-2f6a-404e-8f4b-c85938eff77f", "url": "https://api.nva.unit.no/publication/01a2a21e80c4-c688c751-2f6a-404e-8f4b-c85938eff77f", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:57:17.764498153Z", "modified": "2026-12-23T08:58:52.263327372Z", "authors": ["Jens Vikse", "Marit Dahl Solbu", "Lucius Immanuel Bader", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Medisinsk klinikk", "en": "Division of Internal Medicine"}, {"nb": "Metabolisme og nyremedisin"}, {"nb": "Revmatologisk avdeling", "en": "Dept. of Rheumatology"}, {"nb": "Klinisk institutt 2", "en": "Department of Clinical Science"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## ANCA-assosierte vaskulitter
Historikk-ID: 20588
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Ragnar Gunnarsson, Karin Kilian, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a21c851f-a0a3d877-cde8-4123-9a05-077273fd599b", "url": "https://api.nva.unit.no/publication/01a2a21c851f-a0a3d877-cde8-4123-9a05-077273fd599b", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:55:07.807759843Z", "modified": "2026-12-23T08:56:56.334255248Z", "authors": ["Jens Vikse", "Ragnar Gunnarsson", "Karin Kilian", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Polyarteritis nodosa
Historikk-ID: 20590
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Palm, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a21ac8a8-82e64477-0191-4b91-a523-1d10288dd0ab", "url": "https://api.nva.unit.no/publication/01a2a21ac8a8-82e64477-0191-4b91-a523-1d10288dd0ab", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:53:14.024214919Z", "modified": "2026-12-23T08:54:56.062767066Z", "authors": ["Jens Vikse", "Øyvind Palm", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Machining operation optimization in turning of Al6061 using response surface methodology and desirability function analysis
Historikk-ID: 20593
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: J B Chali, Hirpa G. Lemu, M Gopal

Metadata: {"source": "NVA", "id": "01a2a2157378-dea4c9ad-aee7-4ca6-920d-a5c722e5258b", "doi": "10.1088/1742-6596/3355/1/012046", "url": "https://api.nva.unit.no/publication/01a2a2157378-dea4c9ad-aee7-4ca6-920d-a5c722e5258b", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T08:47:24.536305044Z", "modified": "2026-12-23T08:50:06.116830038Z", "authors": ["J B Chali", "Hirpa G. Lemu", "M Gopal"], "institutions": [{"nb": "Etiopia", "en": "Ethiopia"}, {"nb": "Institutt for maskin, bygg og materialteknologi", "en": "Department of Mechanical and Structural Engineering and Materials Science"}, {"nb": "Etiopia", "en": "Ethiopia"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

In computer numerical control (CNC) metal-cutting operations such as turning, surface quality is a critical factor and is influenced by many parameters. In this study, the aluminum alloy Al6061 was used as the workpiece material, and response surface methodology (RSM) with a central composite design was optimized using a desirability function analysis (DFA) in Design-Expert software. Cutting speed (Vc), feed rate (f), and depth of cut (d) were also treated as process parameters, while material removal rate (MRR) and surface quality were selected as output responses. The experiments were conducted in a dry machining environment. The optimum surface roughness (Ra) and MRR were obtained at Vc = 200 m/min, f = 0.1 mm/rev, and d = 0.598 mm. The ideal MRR and Ra achieved in this study are and 48.7 mm 3 /s and 0.67386 µm, respectively. The study’s outcomes include reduced Ra, improving product quality and performance.

## Making the abstract concrete in object-oriented programming through use of a serious game with narrative and visualization
Historikk-ID: 20596
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Rolando Gonzalez, Bogdan Marculescu, Marcus Alexander Dahl, Omid Mirmotahari

Metadata: {"source": "NVA", "id": "01a2a20e92ee-dd02355a-6058-4d14-a8eb-bcdda02e7a31", "doi": "10.5324/th4wh495", "url": "https://api.nva.unit.no/publication/01a2a20e92ee-dd02355a-6058-4d14-a8eb-bcdda02e7a31", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "23"}, "created": "2026-12-23T08:39:53.838518919Z", "modified": "2026-12-23T08:46:38.328088016Z", "authors": ["Rolando Gonzalez", "Bogdan Marculescu", "Marcus Alexander Dahl", "Omid Mirmotahari"], "institutions": [{"nb": "School of Economics, Innovation, and Technology", "en": "School of Economics, Innovation, and Technology"}, {"nb": "Institutt for teknologi", "en": "Department of Technology"}, {"nb": "Institutt for teknologi", "en": "Department of Technology"}, {"nb": "Læringsteknologi og innovasjon", "en": "Learning Technology and Innovation"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Object-oriented programming (OOP) is central to comput-
ing curricula, but students have difficulty grasping its more abstract as-
pects. A key reason is that the runtime behavior of an OOP program is
hidden: in a conventional development environment, students see code
and console output, but not the objects, references, and state changes
they are asked to reason about. This study examines a proof-of-concept
serious game in which first-year students write Java code within a narra-
tive, and in which the resulting objects, their properties, and the relation-
ships between them are made directly observable. Rather than measur-
ing learning gains, we ask how this observability shapes the way students
reason about abstract OOP concepts. The prototype was evaluated with
23 participants – four individual in-depth interviews in June 2023 and
three focus groups with 19 participants in May 2024 – and the material
was analyzed thematically. Participants used the visual representation
to connect the execution of a line of code with the creation of an ob-
ject and with subsequent changes to its state, and the narrative supplied
a domain vocabulary through which they discussed and reasoned about
those operations. The findings suggest that making object creation, state,
and relationships observable can reveal discrepancies in students’ mental
models that remain hidden in conventional programming environments.

## Takayasus arteritt
Historikk-ID: 20598
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Birgir Mar Gudbrandsson, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a205fcb2-a3afa6b6-83c5-442d-88dc-03e360b109eb", "url": "https://api.nva.unit.no/publication/01a2a205fcb2-a3afa6b6-83c5-442d-88dc-03e360b109eb", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:30:31.090101394Z", "modified": "2026-12-23T08:53:04.771029977Z", "authors": ["Jens Vikse", "Birgir Mar Gudbrandsson", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Polymyalgia rheumatica og kjempecellearteritt
Historikk-ID: 20599
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Stig Tengesdal, Lene Kristin Brekke, Andreas P Diamantopoulos, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a203f6e4-e0cc1f3e-0133-412f-82fc-6dc0162e3821", "url": "https://api.nva.unit.no/publication/01a2a203f6e4-e0cc1f3e-0133-412f-82fc-6dc0162e3821", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:28:18.532358788Z", "modified": "2026-12-23T08:30:22.172541917Z", "authors": ["Jens Vikse", "Stig Tengesdal", "Lene Kristin Brekke", "Andreas P Diamantopoulos", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Forskningsenheten"}, {"nb": "Haugesund Sanitetsforenings Revmatismesykehus AS", "en": "Haugesund Rheumatism Hospital"}, {"nb": "Infeksjonsmedisinsk avdeling"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Vaskulittsykdommer : en oversikt
Historikk-ID: 20601
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2026b6b-fdca5538-b644-47e0-956d-d5d7b207c6ea", "url": "https://api.nva.unit.no/publication/01a2a2026b6b-fdca5538-b644-47e0-956d-d5d7b207c6ea", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:26:37.290949638Z", "modified": "2026-12-23T08:27:46.425100074Z", "authors": ["Jens Vikse", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Blandet bindevevssykdom (mixed connective tissue disease)
Historikk-ID: 20602
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Siri Opsahl Hetlevik, Ragnar Gunnarsson, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a2009ab3-23cabad1-3344-4a76-9d62-96dd8867d6b4", "url": "https://api.nva.unit.no/publication/01a2a2009ab3-23cabad1-3344-4a76-9d62-96dd8867d6b4", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:24:38.323777758Z", "modified": "2026-12-23T08:26:22.538876146Z", "authors": ["Jens Vikse", "Siri Opsahl Hetlevik", "Ragnar Gunnarsson", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Idiopatiske inflammatoriske myopatier
Historikk-ID: 20603
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Anna Helena Andersson, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1ff470e-30a4ded7-b497-4b03-a1a9-e97015de6a34", "url": "https://api.nva.unit.no/publication/01a2a1ff470e-30a4ded7-b497-4b03-a1a9-e97015de6a34", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:23:11.374091166Z", "modified": "2026-12-23T08:24:27.410376118Z", "authors": ["Jens Vikse", "Anna Helena Andersson", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Systemisk sklerose
Historikk-ID: 20605
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Midtvedt, Håvard Halland Fretheim, Anna-Maria Hoffmann-Vold, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1fd1577-d8467fd6-58a9-4b4c-91fe-029140bef599", "url": "https://api.nva.unit.no/publication/01a2a1fd1577-d8467fd6-58a9-4b4c-91fe-029140bef599", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:20:47.607665499Z", "modified": "2026-12-23T08:23:04.344455273Z", "authors": ["Jens Vikse", "Øyvind Midtvedt", "Håvard Halland Fretheim", "Anna-Maria Hoffmann-Vold", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Revmatismesykehuset AS", "en": "Lillehammer Hospital for Rheumatic Diseases"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Avd. for revmatologi, hud og infeksjon", "en": "Department of Rheumatology, Dermatology and Infectious Diseases"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Sjögrens syndrom
Historikk-ID: 20606
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Katrine Brække Norheim, Øyvind Palm, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1fabc7e-f758ae19-d9b1-425b-950a-350f70b0f022", "url": "https://api.nva.unit.no/publication/01a2a1fabc7e-f758ae19-d9b1-425b-950a-350f70b0f022", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:18:13.758942591Z", "modified": "2026-12-23T08:20:27.100510294Z", "authors": ["Jens Vikse", "Katrine Brække Norheim", "Øyvind Palm", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Forskningsavdelingen"}, {"nb": "Klinisk institutt 2", "en": "Department of Clinical Science"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Systemisk lupus erythematosus
Historikk-ID: 20608
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Karoline Lerang, Gudrun Norby, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1f455e0-35f4f024-09f3-4c5d-b86d-52a0c4b3001f", "url": "https://api.nva.unit.no/publication/01a2a1f455e0-35f4f024-09f3-4c5d-b86d-52a0c4b3001f", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:11:14.272675189Z", "modified": "2026-12-23T08:17:53.578627031Z", "authors": ["Jens Vikse", "Karoline Lerang", "Gudrun Norby", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for nyremedisin", "en": "Department of Nephrology Rikshospitalet"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Systemiske bindevevssykdommer : en oversikt
Historikk-ID: 20609
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Anna Helena Andersson, Marianne Wallenius, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1f2048a-5d6b3b33-96a7-428e-881a-7ef64f346d3f", "url": "https://api.nva.unit.no/publication/01a2a1f2048a-5d6b3b33-96a7-428e-881a-7ef64f346d3f", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:08:42.378047687Z", "modified": "2026-12-23T08:11:02.285114499Z", "authors": ["Jens Vikse", "Anna Helena Andersson", "Marianne Wallenius", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for ortopedi, revmatologi og hudsykdommer", "en": "Clinic of Orthopaedy, Rheumatology and Dermatology"}, {"nb": "Institutt for nevromedisin og bevegelsesvitenskap", "en": "Department of Neuromedicine and Movement Science"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Raynauds fenomen
Historikk-ID: 20611
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Øyvind Midtvedt, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1ef07bb-7c616df7-389c-469b-8382-1e1df77f710d", "url": "https://api.nva.unit.no/publication/01a2a1ef07bb-7c616df7-389c-469b-8382-1e1df77f710d", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:05:26.587708134Z", "modified": "2026-12-23T08:06:42.633020661Z", "authors": ["Jens Vikse", "Øyvind Midtvedt", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Øyemanifestasjoner ved revmatiske sykdommer
Historikk-ID: 20612
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Jon Roger Eidet, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1ed4a2f-225b08d2-ec2d-4a81-9d29-43aa7b12c60f", "url": "https://api.nva.unit.no/publication/01a2a1ed4a2f-225b08d2-ec2d-4a81-9d29-43aa7b12c60f", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:03:32.527542807Z", "modified": "2026-12-23T08:05:09.268517519Z", "authors": ["Jens Vikse", "Jon Roger Eidet", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Øyeavdeling", "en": "Department of Ophtalmology"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Hudmanifestasjoner ved revmatisk sykdom
Historikk-ID: 20613
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Kristine Bø, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1eb6ddc-6906e16d-31c7-4aa0-abe2-979ba31a53e9", "url": "https://api.nva.unit.no/publication/01a2a1eb6ddc-6906e16d-31c7-4aa0-abe2-979ba31a53e9", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T08:01:30.588165312Z", "modified": "2026-12-23T08:03:01.885069932Z", "authors": ["Jens Vikse", "Kristine Bø", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Manifestasjoner fra nervesystemet ved revmatisk sykdom
Historikk-ID: 20616
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Christian Alexander Vedeler, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1e77695-73b17d0d-e619-42dc-a93e-6177ad869c6a", "url": "https://api.nva.unit.no/publication/01a2a1e77695-73b17d0d-e619-42dc-a93e-6177ad869c6a", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T07:57:10.677252344Z", "modified": "2026-12-23T08:00:43.314674628Z", "authors": ["Jens Vikse", "Christian Alexander Vedeler", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Nevroklinikken", "en": "Neuro Clinic"}, {"nb": "Klinisk institutt 1", "en": "Department of Clinical Medicine"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Nyremanifestasjoner ved revmatisk sykdom
Historikk-ID: 20617
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Trond Jenssen, Melinda Raki, Gudrun Norby, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1e4f60d-9e88b1fd-152d-47ad-9aea-9db0116387c2", "url": "https://api.nva.unit.no/publication/01a2a1e4f60d-9e88b1fd-152d-47ad-9aea-9db0116387c2", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T07:54:26.701425095Z", "modified": "2026-12-23T07:56:42.199257417Z", "authors": ["Jens Vikse", "Trond Jenssen", "Melinda Raki", "Gudrun Norby", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Seksjon for nyremedisin", "en": "Department of Nephrology Rikshospitalet"}, {"nb": "Avdeling for transplantasjonsmedisin", "en": "Department of Transplantation"}, {"nb": "Avdeling for immunologi og transfusjonmedisin", "en": "Department of Immunology"}, {"nb": "Seksjon for nyremedisin", "en": "Department of Nephrology Rikshospitalet"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Hjertemanifestasjoner ved revmatisk sykdom
Historikk-ID: 20618
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Kaspar Broch, Einar Gude, Øyvind Midtvedt, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1e1deb8-bddcb4a5-ae41-4ad4-9d1d-e54704c62915", "url": "https://api.nva.unit.no/publication/01a2a1e1deb8-bddcb4a5-ae41-4ad4-9d1d-e54704c62915", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T07:51:04.120595658Z", "modified": "2026-12-23T07:53:09.130373504Z", "authors": ["Jens Vikse", "Kaspar Broch", "Einar Gude", "Øyvind Midtvedt", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Kardiologisk avdeling", "en": "Deparment of Cardiology"}, {"nb": "Kardiologisk avdeling", "en": "Deparment of Cardiology"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Lungemanifestasjoner ved revmatisk sykdom
Historikk-ID: 20619
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionChapter
Forfattere: Jens Vikse, Phuong Phuong Diep, Trond Mogens Aaløkken, Anna-Maria Hoffmann-Vold, Håvard Halland Fretheim, Emily Violette Eng Langballe, Øyvind Molberg

Metadata: {"source": "NVA", "id": "01a2a1de3739-be76e5fd-35a8-4bc2-854a-2ba2aeb707d1", "url": "https://api.nva.unit.no/publication/01a2a1de3739-be76e5fd-35a8-4bc2-854a-2ba2aeb707d1", "publication_date": {"year": "2024", "type": "PublicationDate"}, "created": "2026-12-23T07:47:04.633570200Z", "modified": "2026-12-23T07:49:55.366862879Z", "authors": ["Jens Vikse", "Phuong Phuong Diep", "Trond Mogens Aaløkken", "Anna-Maria Hoffmann-Vold", "Håvard Halland Fretheim", "Emily Violette Eng Langballe", "Øyvind Molberg"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}, {"nb": "Helse Møre og Romsdal HF", "en": "Møre og Romsdal Hospital Trust"}, {"nb": "Avdeling for radiologi og nukleærmedisin", "en": "Department of Radiology and Nuclear Medicine"}, {"nb": "Avd. for revmatologi, hud og infeksjon", "en": "Department of Rheumatology, Dermatology and Infectious Diseases"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Revmatismesykehuset AS", "en": "Lillehammer Hospital for Rheumatic Diseases"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Seksjon for revmatologi (b/v)"}, {"nb": "Klinikk for revmatologi poliklinikk og forskning", "en": "Clinic for Rheumatology Outpatient Clinic and Research"}, {"nb": "Avdeling for revmatologi og infeksjonsmedisin", "en": "Department of Rheumatology and Infectious Diseases"}], "type": "NonFictionChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Patterns of Mycobacterium tuberculosis genotypes and resistance mutations in patients with pulmonary multidrug-resistant tuberculosis in Sverdlovsk Oblast, Russia
Historikk-ID: 20626
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Tatiana Umpeleva, Elena Mazurina, Leonid Lavrenchuk, Sven Gudmund Hinderaker, Einar Heldal, Andrei Mariandyshev, Diana Vakhrusheva, Irina Vasilieva

Metadata: {"source": "NVA", "id": "01a2a1bd2a34-ad005e2d-7e81-4aa3-9887-568b96f42a98", "doi": "10.3389/ftubr.2025.1406536", "url": "https://api.nva.unit.no/publication/01a2a1bd2a34-ad005e2d-7e81-4aa3-9887-568b96f42a98", "publication_date": {"month": "5", "year": "2025", "type": "PublicationDate", "day": "23"}, "created": "2026-12-23T07:10:58.612310823Z", "modified": "2026-12-23T07:26:28.757327090Z", "authors": ["Tatiana Umpeleva", "Elena Mazurina", "Leonid Lavrenchuk", "Sven Gudmund Hinderaker", "Einar Heldal", "Andrei Mariandyshev", "Diana Vakhrusheva", "Irina Vasilieva"], "institutions": [{"nb": "Russland", "en": "Russia"}, {"nb": "Russland", "en": "Russia"}, {"nb": "Russland", "en": "Russia"}, {"nb": "Institutt for global helse og samfunnsmedisin", "en": "Department of Global Public Health and Primary Care"}, {"nb": "Ukjent", "en": "Unknown"}, {"nn": "Northern (Arctic) Federal University named after M.V. Lomonosov", "nb": "Northern (Arctic) Federal University named after M.V. Lomonosov", "en": "Northern (Arctic) Federal University named after M.V. Lomonosov"}, {"nb": "Northern State Medical University", "en": "Northern State Medical University"}, {"nb": "Russland", "en": "Russia"}, {"nb": "Russland", "en": "Russia"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Background Nearly half of new tuberculosis patients in Sverdlovsk Oblast were diagnosed with multidrug-resistant tuberculosis (MDR-TB) and often exhibited fluoroquinolone resistance (FQ-R). This study aimed to (1) determine the number of MDR-TB patients who had Mycobacterium tuberculosis exhibiting the same genetic patterns (a unique combination of genotypes and mutations in genes associated with drug resistance) using the Russian microarray assay TB-TEST and (2) assess the correlation between these patterns and patient characteristics. Materials and methods We analyzed 345 MDR-TB DNA samples from patients with pulmonary TB in Sverdlovsk Oblast between 2017 and 2020 using the TB-TEST. We assumed that isolates with unique patterns, which were seen in only one patient, indicated minimal transmission of M. tuberculosis , while the presence of more isolates with the same pattern suggested a more recent transmission. All patients were categorized into three groups to ensure that each group was approximately of the same size: Group 1 consisted of unique patterns; Group 2 (the low-frequency patterns group) included patterns shared by 2–6 patients; and Group 3, (the high-frequency patterns group, “dominant”) included patterns shared by 7–18 patients. Results In total, 174 distinct genetic patterns were identified: Group 1 included unique patterns, accounting for 36.8%; Group 2 included low-frequency patterns, accounting for 31.0%; and Group 3 included high-frequency patterns, accounting for 32.2%. The Beijing B0/W148 genotype was found in 72.4% of cases, and it was significantly less frequent in patients with unique patterns (59.1% vs. 66.4% vs. 93.7%). Mutations in gyrA/B genes were found in 50.4% of all samples; however, these mutations were significantly more common in the group with unique patterns (73% vs. 43.9% and 30.6%). This suggests that the mutations in gyrA/B genes may have developed over the years because of inadequate chemotherapy regimens. Nevertheless, these mutations have not yet spread widely, possibly due to lower transmission potential or recent emergence. Patients with M. tuberculosis –positive sputum who had undergone treatment for more than 12 months demonstrated a significantly higher proportion of unique patterns and a higher rate of fluoroquinolone resistance. Conclusion Patients with unique patterns were found to have MDR-TB. However, a higher proportion of M. tuberculosis with mutations in gyrA/B genes in the group with unique patterns may indicate reduced transmissibility.

## Navigating the Intersection of Heritage and Second Language Acquisition Research: Toward a Deeper Understanding of Bilingualism
Historikk-ID: 20677
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Fatih Bayram, Brechje Antonet van Osch, Selim Tiryakiol

Metadata: {"source": "NVA", "id": "01a29f4a6858-d27d4115-8501-4e71-a810-7fbf4b119371", "doi": "https://www.multilingual-matters.com/page/detail/context-matters-in-sla/?sf1=work_id&st1=cview-6985f1bb551a6", "url": "https://api.nva.unit.no/publication/01a29f4a6858-d27d4115-8501-4e71-a810-7fbf4b119371", "publication_date": {"month": "7", "year": "2026", "type": "PublicationDate", "day": "23"}, "created": "2026-12-22T19:46:23.445007580Z", "modified": "2026-12-22T20:11:05.468331106Z", "authors": ["Fatih Bayram", "Brechje Antonet van Osch", "Selim Tiryakiol"], "institutions": [{"nb": "Lancaster University"}, {"nb": "Institutt for kultur- og språkvitenskap", "en": "Department of Cultural Studies and Languages"}, {"nb": "Institutt for språk og kultur", "en": "Department of Language and Culture"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}
Metadata: {"source": "NVA", "id": "01a29e999757-f5f7c87f-b876-47ea-9a9b-385eb647d4fe", "doi": "https://www.multilingual-matters.com/page/detail/context-matters-in-sla/?sf1=work_id&st1=cview-6985f1bb551a6", "url": "https://api.nva.unit.no/publication/01a29e999757-f5f7c87f-b876-47ea-9a9b-385eb647d4fe", "publication_date": {"month": "7", "year": "2026", "type": "PublicationDate", "day": "23"}, "created": "2026-12-22T16:33:15.607860563Z", "modified": "2026-12-22T19:46:06.015438676Z", "authors": ["Clare Wright", "Pauliina Peltonen", " Anja Steinlen", " Thorsten Piske"], "institutions": [{"nb": "University of Leeds"}, {"nb": "Turun yliopisto", "en": "University of Turku"}, {"nb": "Friedrich-Alexander-Universität Erlangen-Nürnberg", "en": "Friedrich Alexander University of Erlangen-Nuremberg"}, {"nb": "Friedrich-Alexander-Universität Erlangen-Nürnberg", "en": "Friedrich Alexander University of Erlangen-Nuremberg"}], "type": "AcademicMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## CUFF-CALIBRATION STABILITY IN A CUFFLESS UPPER ARM DEVICE
Historikk-ID: 20679
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Christine Hove, Trine M. Seeberg, Kasper Gade Bøtker-Rsmussen, Espen Westgaard, Sondre Heimark, Bård Waldum-Grevbo, Anne Cecilie Kjeldsen Larstorp

Metadata: {"source": "NVA", "id": "01a29f2eeb71-550d9306-daa5-4966-b8bc-baa9790b617c", "doi": "10.1097/01.hjh.0001195368.87360.3c", "url": "https://api.nva.unit.no/publication/01a29f2eeb71-550d9306-daa5-4966-b8bc-baa9790b617c", "publication_date": {"month": "5", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-22T19:16:22.001234228Z", "modified": "2026-12-23T10:41:45.157125916Z", "authors": ["Christine Hove", "Trine M. Seeberg", "Kasper Gade Bøtker-Rsmussen", "Espen Westgaard", "Sondre Heimark", "Bård Waldum-Grevbo", "Anne Cecilie Kjeldsen Larstorp"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Nocturnal blood pressure dipping in adults: a comparison between cuffless and ambulatory blood pressure monitoring
Historikk-ID: 20680
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Christine Hove, Trine M Seeberg, Kasper G Bøtker-Rasmussen, Espen Westgaard, Sondre Heimark, Bård Waldum-Grevbo, Anne Cecilie K Larstorp

Metadata: {"source": "NVA", "id": "01a29f278e6d-4e315249-5abe-468f-9428-c26c29addb9c", "doi": "10.1093/ajh/hpag115", "url": "https://api.nva.unit.no/publication/01a29f278e6d-4e315249-5abe-468f-9428-c26c29addb9c", "publication_date": {"month": "9", "year": "2026", "type": "PublicationDate", "day": "21"}, "created": "2026-12-22T19:08:19.436613282Z", "modified": "2026-12-23T10:38:54.670984877Z", "authors": ["Christine Hove", "Trine M Seeberg", "Kasper G Bøtker-Rasmussen", "Espen Westgaard", "Sondre Heimark", "Bård Waldum-Grevbo", "Anne Cecilie K Larstorp"], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Abstract Background Cuffless BP devices have demonstrated potential in estimating daytime BP but have not been able to predict nocturnal BP precisely, creating difficulties when the intended use is ambulatory BP monitoring (ABPM). We evaluated the ability of a photoplethysmography-based cuffless BP device, with the intended use of 24-hour ABPM, to estimate nocturnal BP compared to a cuff-based oscillometric device. Methods Participants underwent 24-hour ABPM with the cuffless device placed on the non-dominant upper arm and a validated cuff-based oscillometric device on the dominant arm. The difference between mean awake and asleep BP (awake-asleep BP change) was calculated for both devices and used in the analyses. The statistical analyses were guided by the Awake/Asleep test (European Society of Hypertension 2023 Recommendations); however, there were methodological deviances from these recommendations. Most importantly, we used only cuffless BP values that were obtained simultaneously with the reference device. Results Data from 50 participants, aged 18-80 years, with mean (SD) inclusion office SBP/DBP 120.1 (11.5)/75.3 (7.9), were analyzed. The cuffless device achieved a mean difference [95% limits of agreement] of 1.6 [−8.0, 11.2] mm Hg for SBP and 1.2 [−6.7, 9.1] mm Hg for DBP in awake-asleep BP changes compared to the reference. Pearson correlation coefficients (95% CI) for SBP/DBP were 0.75 (0.59, 0.85)/0.74 (0.58, 0.84). Our population had an overrepresentation of normal and low BP. Conclusion Although the cuffless device shows promise in successfully tracking nocturnal BP, full validation is required before clinical use.

## NorTrials drives growth in Norwegian clinical trials
Historikk-ID: 20681
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Peder Langeland Myhre, Åslaug Helland, Kjell-Morten Myhr, Jan Gunnar Skogås, Thomas Langø, Rasmus Goll, Jens Vikse, Signe Øien Fretland

Metadata: {"source": "NVA", "id": "01a29f0c2c43-89f281ca-b7c3-4ce5-ba78-c2a8ae361b3e", "doi": "10.4045/tidsskr.25.0685", "url": "https://api.nva.unit.no/publication/01a29f0c2c43-89f281ca-b7c3-4ce5-ba78-c2a8ae361b3e", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "5"}, "created": "2026-12-22T18:38:24.834646380Z", "modified": "2026-12-22T18:40:06.852914174Z", "authors": ["Peder Langeland Myhre", "Åslaug Helland", "Kjell-Morten Myhr", "Jan Gunnar Skogås", "Thomas Langø", "Rasmus Goll", "Jens Vikse", "Signe Øien Fretland"], "institutions": [{"nb": "Mottaksklinikken"}, {"nb": "Institutt for kjemi, biovitenskap og miljøteknologi", "en": "Department of Chemistry, Bioscience and Environmental Engineering"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Augmenting, Not Replacing, Instructor Judgment: Generative AI for Assessment and Feedback in Programming Education
Historikk-ID: 20682
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Christian Garmann Sørli, Trond Aalberg, Michail Giannakos

Metadata: {"source": "NVA", "id": "01a29ecd651f-49e02478-0de8-41a5-8c44-30ab84bbda62", "doi": "10.5324/dknge524", "url": "https://api.nva.unit.no/publication/01a29ecd651f-49e02478-0de8-41a5-8c44-30ab84bbda62", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "23"}, "created": "2026-12-22T17:29:50.623334894Z", "modified": "2026-12-22T17:32:49.203788303Z", "authors": ["Christian Garmann Sørli", "Trond Aalberg", "Michail Giannakos"], "institutions": [{"nb": "Institutt for datateknologi og informatikk", "en": "Department of Computer Science"}, {"nb": "Institutt for datateknologi og informatikk", "en": "Department of Computer Science"}, {"nb": "Institutt for datateknologi og informatikk", "en": "Department of Computer Science"}], "type": "AcademicArticle", "status": "PUBLISHED", "links": ["https://www.ntnu.no/ojs/index.php/nikt/article/view/6811"], "retrieved_via": "published_since"}

Generative AI (GenAI) is increasingly being explored for assessment and feedback in higher education, yet the instructor perspective remains underrepresented in the literature. To address this gap, we investigate how instructors perceive the challenges and opportunities of using GenAI for assessment and feedback in programming education. We conducted an exploratory qualitative study based on eight semi-structured interviews with course coordinators and teaching assistants at two universities in Canada and Norway, analysed with a hybrid thematic analysis (challenges) and deductive coding (opportunities). We identified 11 challenges and 21 opportunities. All participants expressed concerns about the capabilities and reliability of current GenAI systems, particularly regarding hallucinations and factual errors, which put at risk a fair and trustworthy assessment. Participants also consistently raised concerns about loss of control and the potential transfer of assessment authority away from educators. In contrast, perceived opportunities were considerably more diverse, with only five identified by more than one participant. Overall, instructors predominantly proposed uses in which AI augments their work while they stay involved and retain responsibility for final decisions. We discuss the implications for the design and adoption of GenAI in programming assessment and feedback.

## Exploring translation (un)awareness: Regocnizing the role of translation in society
Historikk-ID: 20698
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Tanya Escudero, Päivi Kuusi, Tuija Kinnunen

Metadata: {"source": "NVA", "id": "01a29e2e3505-d46cb77c-110f-4a7b-8909-c3e77bb1420e", "url": "https://api.nva.unit.no/publication/01a29e2e3505-d46cb77c-110f-4a7b-8909-c3e77bb1420e", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T14:35:58.085492675Z", "modified": "2026-12-23T09:06:42.906333501Z", "authors": ["Tanya Escudero", "Päivi Kuusi", "Tuija Kinnunen"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## RV 706 MOHOLTLIA, Resultater fra beregning og måling av veitrafikkstøy for Omkjøringsvegen: Parsell 3: Nardo trafo - Brøsetvegen.
Historikk-ID: 20699
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Truls Svenn Berge

Metadata: {"source": "NVA", "id": "01a29e2aa31c-a9cb4713-8b02-455e-814b-d91a42ddf930", "url": "https://api.nva.unit.no/publication/01a29e2aa31c-a9cb4713-8b02-455e-814b-d91a42ddf930", "publication_date": {"year": "1991", "type": "PublicationDate"}, "created": "2026-12-22T14:32:04.109286035Z", "modified": "2026-12-22T14:37:15.937586315Z", "authors": ["Truls Svenn Berge"], "institutions": [{"nb": "Sustainable Communication Technologies", "en": "Sustainable Communication Technologies"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

I rapporten presenteres kort resultater fra beregninger (framtidig prognose-situasjon) og målinger (eksisterende situasjon) av vegtrafikkstøy for RV 706, parsell Nardo trafo - Brøsetvegen. Resultatene omfatter også Jonsvannsvegen v/Bomøbler og Othilienborgveien 69 - 73

## Education and COVID-19. Published in Development aid in the time of  the coronavirus pandemic, Norad discussion paper 7/2020
Historikk-ID: 20700
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportBasic
Forfattere: Silje Sjøvaag Skeie, Randi Gramshaug, Gerd-Hanne Fosen

Metadata: {"source": "NVA", "id": "01a29e1dd1db-032ee640-dadc-46dc-a9c1-374614ff9f1d", "doi": "https://www.norad.no/contentassets/794814c8cb4c48c899a614ea62513d12/development-aid-corona.pdf", "url": "https://api.nva.unit.no/publication/01a29e1dd1db-032ee640-dadc-46dc-a9c1-374614ff9f1d", "publication_date": {"year": "2020", "type": "PublicationDate"}, "created": "2026-12-22T14:18:04.119681314Z", "modified": "2026-12-22T14:23:15.799637766Z", "authors": ["Silje Sjøvaag Skeie", "Randi Gramshaug", "Gerd-Hanne Fosen"], "institutions": [{"nb": "Institutt for internasjonale studier og tolkeutdanning", "en": "Department of International Studies and Interpreting"}], "type": "ReportBasic", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## The Ethics of Carelessness: Inattention in Kazuo Ishiguro's Never Let Me Go
Historikk-ID: 20703
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Alice Christine Bennett

Metadata: {"source": "NVA", "id": "01a29e14ffa1-683089dd-45ee-4b01-8682-73d228e12525", "url": "https://api.nva.unit.no/publication/01a29e14ffa1-683089dd-45ee-4b01-8682-73d228e12525", "publication_date": {"year": "2025", "type": "PublicationDate"}, "created": "2026-12-22T14:08:26.017798589Z", "modified": "2026-12-23T07:20:16.337436663Z", "authors": ["Alice Christine Bennett"], "institutions": [{"nb": "Liverpool Hope University"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## The Ethics of (In-)Attention in Contemporary Anglophone Narrative
Historikk-ID: 20704
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionMonograph
Forfattere: Jean-Michel Ganteau, Susana Onega

Metadata: {"source": "NVA", "id": "01a29e13165f-a215f5a5-dd65-4362-8fe5-7d40bb7f9f2c", "url": "https://api.nva.unit.no/publication/01a29e13165f-a215f5a5-dd65-4362-8fe5-7d40bb7f9f2c", "publication_date": {"year": "2025", "type": "PublicationDate"}, "created": "2026-12-22T14:06:20.767116074Z", "modified": "2026-12-22T14:12:41.678553026Z", "authors": ["Jean-Michel Ganteau", "Susana Onega"], "type": "NonFictionMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Warching and Waking: Between Critical Attention Studies and Critical Sleep Studies
Historikk-ID: 20707
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Alice Christine Bennett

Metadata: {"source": "NVA", "id": "01a29e0f7eb4-d998ec86-f624-4e33-b0da-d13397dbf96f", "doi": "10.7551/mitpress/15590.003.0005", "url": "https://api.nva.unit.no/publication/01a29e0f7eb4-d998ec86-f624-4e33-b0da-d13397dbf96f", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T14:02:25.332604844Z", "modified": "2026-12-23T07:31:00.916344382Z", "authors": ["Alice Christine Bennett"], "institutions": [{"nb": "Institutt for fremmedspråk", "en": "Department of Foreign Languages"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Sleep and its Meanings: Sociocultural Investigations from Critical Sleep Studies
Historikk-ID: 20710
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Diletta De Cristofaro

Metadata: {"source": "NVA", "id": "01a29e0c12d3-1afd6a96-1cb8-4b42-b1c3-8cfe44335590", "doi": "10.7551/mitpress/15590.001.0001", "url": "https://api.nva.unit.no/publication/01a29e0c12d3-1afd6a96-1cb8-4b42-b1c3-8cfe44335590", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T13:58:41.107214429Z", "modified": "2026-12-23T07:28:40.294903491Z", "authors": ["Diletta De Cristofaro"], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Registered nurses and what may constitute their leadership in the home healthcare context
Historikk-ID: 20718
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Trude Furunes, Margareth Kristoffersen, Malene Søiland

Metadata: {"source": "NVA", "id": "01a29e02234c-fa8d9f56-eb4c-4d8f-8819-864c26eb0936", "doi": "10.1186/s12912-025-03171-0", "url": "https://api.nva.unit.no/publication/01a29e02234c-fa8d9f56-eb4c-4d8f-8819-864c26eb0936", "publication_date": {"month": "05", "year": "2025", "type": "PublicationDate", "day": "26"}, "created": "2026-12-22T13:47:49.964014251Z", "modified": "2026-12-22T13:51:34.047250833Z", "authors": ["Trude Furunes", "Margareth Kristoffersen", "Malene Søiland"], "institutions": [{"nb": "Avd. for innovasjon, led. og mark.føring", "en": "Department of Innovation, Management and Marketing"}, {"nb": "Avdeling for omsorg og etikk", "en": "Department of Caring and Ethics"}, {"nb": "Avdeling for omsorg og etikk", "en": "Department of Caring and Ethics"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Registered nurses who are not employed in formal leadership positions are assumed to practice leadership, yet there is limited knowledge of what this entails. This study aimed to identify what may be recognised as critical aspects constituting leadership in registered nurses’ daily interactions in the home healthcare context. A qualitative study design with a hermeneutical approach was employed. Data were collected through individual interviews with registered nurses working in three home healthcare contexts in three Norwegian municipalities. Data were analysed using thematic analysis. The results are presented as three critical aspects that seem to be recognised as constituting leadership in the home healthcare context: (1) Negotiating accountability for nursing activities, (2) Gaining an overview of nursing activities, and (3) Managing nursing activities within a limited time. In this study, leadership appears to emerge when the registered nurses act as meaning-makers in daily interactions with their colleagues. The nurses act as meaning-makers to achieve a specific goal: to accomplish nursing activities to care for patients needing help. Acting as meaning-makers involves the nurses being aware of and actively recognising negotiating accountability for nursing activities, gaining an overview of nursing activities, and managing nursing activities within a limited time. These are critical aspects that may constitute leadership in their daily interactions.

## Vennskap som livsstil. En queerteoretisk analyse av Geoffroy de Lagasneries vennskapsbegrep
Historikk-ID: 20719
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Kjerstin Aukrust, Vebjørn Negård Kløgetvedt

Metadata: {"source": "NVA", "id": "01a29dff9e90-63700a3e-346a-416b-ace1-79040915a0e7", "doi": "10.18261/tfk.50.3.3", "url": "https://api.nva.unit.no/publication/01a29dff9e90-63700a3e-346a-416b-ace1-79040915a0e7", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "2"}, "created": "2026-12-22T13:45:04.912382047Z", "modified": "2026-12-23T07:39:07.414925439Z", "authors": ["Kjerstin Aukrust", "Vebjørn Negård Kløgetvedt"], "institutions": [{"nb": "Fransk litteratur og kulturkunnskap", "en": "French Literature and Culture"}, {"nb": "Senter for tverrfaglig kjønnsforskning", "en": "Centre for Gender Research"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Vi analyserer den franske sosiologen Geoffroy de Lagasneries essay 3. Une aspiration au dehors med forfatterens vennskapsbegrep og det politiske prosjektet han bygger rundt dette, i fokus. Med utgangspunkt i vennskapet med Didier Eribon og Édouard Louis beskriver Lagasnerie la vie-à-trois som et radikalt alternativ til familien og parforholdet, orientert rundt prinsipper som synkroniseringspraksis, tilgjengelighetsetikk og lojalitet. Vennskapet forstås som en antiinstitusjonell og antikonservativ relasjon som åpner for sosial mobilitet og større personlig autonomi. Gjennom en queerteoretisk nærlesing belyser vi både det frigjørende potensialet og de problematiske blindsonene i Lagasneries tenkning, som i liten grad forholder seg til queerteoretiske innganger til vennskap. Det blir særlig rettet kritikk mot hans stringente skille mellom vennskap og familie samt mot hvordan en ensidig vektlegging av autonomi på bekostning av omsorg og sårbarhet kan virke ekskluderende. Ved å anvende perspektiver fra skeive slektskapsstudier drøfter vi om Lagasneries vektlegging av autonomi og det offentlige rom i konstruksjonen av vennskapsrelasjonen kan reprodusere maskuline og klassebaserte idealer. Vi konkluderer med at Lagasneries vennskapsprosjekt har et skeivt potensial, og at det, tross sine begrensninger, bidrar til å belyse relasjonell makt og selvbestemmelse utenfor statens og familiens definisjonsmakt.

## Kommunale avløp 2025: Ressursinnsats, gebyrer, utslipp, rensing og slamdisponering
Historikk-ID: 20720
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportBasic
Forfattere: Gisle Berge, Alexander David Ritell 

Metadata: {"source": "NVA", "id": "01a29dfd5538-f3d70a3a-e440-418f-9218-d5bf9337ae98", "url": "https://api.nva.unit.no/publication/01a29dfd5538-f3d70a3a-e440-418f-9218-d5bf9337ae98", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "18"}, "created": "2026-12-22T13:42:35.064873696Z", "modified": "2026-12-22T13:49:57.028158859Z", "authors": ["Gisle Berge", "Alexander David Ritell "], "institutions": [{"nb": "Avdeling for nærings- og miljøstatistikk", "en": "Department for business and environmental statistics"}], "type": "ReportBasic", "status": "PUBLISHED", "links": ["https://www.ssb.no/natur-og-miljo/vann-og-avlop/artikler/kommunale-avlop-2025"], "retrieved_via": "published_since"}

Rapporten omhandler status og utvikling innenfor norsk avløpssektor på temaene: Ressursinnsats, kommunale avløpsgebyrer, oppfyllelse av rensekrav, utslipp av fosfor, nitrogen, organisk materiale, tungmetaller og utvalgte organiske miljøgifter, renseeffekter, antall avløpsanlegg, kapasitet på anlegg, tilknytning til kommunalt ledningsnett samt disponering og innhold av tungmetall i disponert avløpsslam.

## Att märka ut vår mest värdefulla tillgång – Nationell säkerhet i tre EU-länders arbete med tillgängliggörandet av geodata som öppna data
Historikk-ID: 20734
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Åsa Davidsson, Alexander Stagnell

Metadata: {"source": "NVA", "id": "01a29dd19b65-75c02a2b-ba60-4f0a-bd1b-8bd1b6505fe1", "doi": "https://foi.se/rapporter/rapportsammanfattning.html?reportno=foi-r--5930--se", "url": "https://api.nva.unit.no/publication/01a29dd19b65-75c02a2b-ba60-4f0a-bd1b-8bd1b6505fe1", "publication_date": {"month": "5", "year": "2026", "type": "PublicationDate", "day": "25"}, "created": "2026-12-22T12:54:49.445603534Z", "modified": "2026-12-22T13:06:44.331963556Z", "authors": ["Åsa Davidsson", "Alexander Stagnell"], "institutions": [{"nb": "Totalförsvarets forskningsinstitut", "en": "Swedish Defence Research Agency"}, {"nb": "Totalförsvarets forskningsinstitut", "en": "Swedish Defence Research Agency"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Totalförsvarets forskningsinstitut (FOI) har på uppdrag av Lantmäteriet genomfört intervjuer med företrädare för civila och militära myndigheter från Estland, Finland och Tjeckien under 2025 och 2026. Syftet har varit att fördjupa förståelsen av öppna datadirektivets implementering i respektive land samt om länderna utför riskbedömningar innan geodata tillgängliggörs som öppna data. Studien visar att öppenhet fortfarande är den vägledande principen i alla tre länder, även om samtliga länder bedömer att det finns risker med öppna geodata. I Finland och Tjeckien lyfts nationella säkerhetsrisker medan det i Estland framför allt finns en stor oro för medborgares integritet. En gemensam utmaning är aggregeringsproblemet, det vill säga svårigheten att förutse risker som uppstår när olika datamängder kombineras. Tre exempel på riskbedömningsmetoder presenteras, samtliga från Finland. Studien pekar sammantaget på behovet av förbättrad nationell samordning för att balansera öppna geodata, innovation, transparens och nationell säkerhet. Samtidigt väcker ökade säkerhetsutmaningar frågor om ansvarsfördelningen mellan nationell nivå och EU, samt hur en likvärdig hantering av öppna geodata mellan EU-länder ska kunna uppnås. Studien konstaterar att det finns likheter mellan Sverige och de studerade länderna, det gäller tillvaratagandet av möjligheterna med öppna geodata, men också svårigheterna att bedöma de risker som kan uppstå för nationell säkerhet. 

## National security in liminal spaces: Sweden's psychological defence and public diplomacy
Historikk-ID: 20736
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Alicia Fjällhed, Alexander Stagnell

Metadata: {"source": "NVA", "id": "01a29dcc20c9-b325b673-81ea-4c16-ab40-57776dd92179", "doi": "https://foi.se/rapporter/rapportsammanfattning.html?reportno=foi-r--5942--se", "url": "https://api.nva.unit.no/publication/01a29dcc20c9-b325b673-81ea-4c16-ab40-57776dd92179", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "10"}, "created": "2026-12-22T12:48:50.377077564Z", "modified": "2026-12-22T13:07:28.049820469Z", "authors": ["Alicia Fjällhed", "Alexander Stagnell"], "institutions": [{"nb": "Totalförsvarets forskningsinstitut", "en": "Swedish Defence Research Agency"}, {"nb": "Totalförsvarets forskningsinstitut", "en": "Swedish Defence Research Agency"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

International relations is a field in continuous transformation, generating new conceptions and frameworks for both academic inquiry and policy discussions. This report contributes to that field through a longitudinal review of the development of key concepts tied to Swedish state functions at the intersection of psychological defence and public diplomacy, tracing their evolution across periods of war and peace. This historical review serves as a genealogical foundation from which the report proceeds to a closer analysis of the concepts framing this system within Swedish agencies today, focusing on the use of vocabularies for the information environment as used by the Swedish Institute and the Psychological Defence Agency. Taken as a whole, the report illuminates the emergence of tensions between logics in international relations within the liminal space between a realist and an internationalist perspectives, and how these in turn have shaped Swedish agencies' continuous discourse on the role of public diplomacy in relation to the nation's psychological defence. 

## Pårørende opplever bedre samarbeid ved personsentrert praksis på sykehjem | Sykepleien
Historikk-ID: 20737
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ProfessionalArticle
Forfattere: Camilla Anker-Hansen, Ann Karin Helgesen

Metadata: {"source": "NVA", "id": "01a29dcb8720-9fc4cdf6-5fcf-4ed2-926a-e166fc025fd4", "doi": "https://sykepleien.no/fag/2026/04/parorende-opplever-bedre-samarbeid-ved-personsentrert-praksis-pa-sykehjem", "url": "https://api.nva.unit.no/publication/01a29dcb8720-9fc4cdf6-5fcf-4ed2-926a-e166fc025fd4", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-22T12:48:11.040462790Z", "modified": "2026-12-22T12:51:37.434100879Z", "authors": ["Camilla Anker-Hansen", "Ann Karin Helgesen"], "institutions": [{"nb": "Institutt for sykepleie, helse og bioingeniørfag", "en": "Department of Nursing, Health and laboratory science"}, {"nb": "Institutt for sykepleie, helse og bioingeniørfag", "en": "Department of Nursing, Health and laboratory science"}], "type": "ProfessionalArticle", "status": "PUBLISHED", "links": ["https://sykepleien.no/fag/2026/04/parorende-opplever-bedre-samarbeid-ved-personsentrert-praksis-pa-sykehjem"], "retrieved_via": "published_since"}

Mange pårørende føler seg oversett når en nærstående med demens flytter på sykehjem. Personsentrert praksis kan gi tryggere omsorg for både beboere og pårørende.

## RTV Trend Report 2026: Right-Wing Terrorism and Violence in Western Europe, 1990–2025
Historikk-ID: 20743
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportResearch
Forfattere: Jacob Aasland Ravndal, Kristine Herfjord Feragen, Lily Hallam, Ulrik Wattne Lindland

Metadata: {"source": "NVA", "id": "01a29dc2c285-eb35c470-d8f0-4eb7-b540-586433207647", "doi": "https://www.sv.uio.no/c-rex/english/resources/rtv-dataset/rtv-trend-report-2026.pdf", "url": "https://api.nva.unit.no/publication/01a29dc2c285-eb35c470-d8f0-4eb7-b540-586433207647", "publication_date": {"month": "1", "year": "2026", "type": "PublicationDate", "day": "16"}, "created": "2026-12-22T12:38:36.421950458Z", "modified": "2026-12-22T13:10:25.685741653Z", "authors": ["Jacob Aasland Ravndal", "Kristine Herfjord Feragen", "Lily Hallam", "Ulrik Wattne Lindland"], "institutions": [{"nb": "Politihøgskolen", "en": "Norwegian Police University College"}, {"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}, {"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}, {"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}, {"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}], "type": "ReportResearch", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## 21st International Workshop on Atmospheric Icing of Structures (IWAIS 2026) Conference Proceedings
Historikk-ID: 20983
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Toshihiro Ozeki, Takahiro Chiba

Metadata: {"source": "NVA", "id": "01a2a77dd48e-7e239db1-c01b-4ecd-bdb8-ab0897cf8948", "doi": "https://sites.google.com/view/iwais2026/", "url": "https://api.nva.unit.no/publication/01a2a77dd48e-7e239db1-c01b-4ecd-bdb8-ab0897cf8948", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T09:59:31.198442698Z", "modified": "2026-12-24T10:34:02.458977943Z", "authors": ["Toshihiro Ozeki", "Takahiro Chiba"], "institutions": [{"nb": "Hokkaido Kyoiku Daigaku", "en": "Hokkaido University of Education"}, {"nb": "Hokkaido University", "en": "Hokkaido University"}], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Studia Manichaica: Papers from the Tenth International Association of Manichaean Studies Conference held at Århus, 8.-11. August 202
Historikk-ID: 20989
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: BookAnthology
Forfattere: Nils Arne Pedersen, Gunner B. Mikkelsen, René Falkenberg

Metadata: {"source": "NVA", "id": "01a2a7337a3c-2e647385-889f-4dc2-82bd-1bdb99bfb3eb", "doi": "https://www.brepols.net/products/is-9782503621678-1", "url": "https://api.nva.unit.no/publication/01a2a7337a3c-2e647385-889f-4dc2-82bd-1bdb99bfb3eb", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T08:38:18.424427754Z", "modified": "2026-12-24T08:50:35.426664363Z", "authors": ["Nils Arne Pedersen", "Gunner B. Mikkelsen", "René Falkenberg"], "institutions": [{"nb": "Aarhus Universitet", "en": "Aarhus University"}], "type": "BookAnthology", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Souls in the Rain: The Cycle of Transmigration in the Coptic Manichaica and its Indic Roots
Historikk-ID: 20990
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Håkon Steinar Fiane Teigen

Metadata: {"source": "NVA", "id": "01a2a72431d1-5b3f8deb-6883-4c1e-b521-f8e5fd14312d", "url": "https://api.nva.unit.no/publication/01a2a72431d1-5b3f8deb-6883-4c1e-b521-f8e5fd14312d", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T08:21:36.845753629Z", "modified": "2026-12-24T08:52:19.257865981Z", "authors": ["Håkon Steinar Fiane Teigen"], "institutions": [{"nb": "Det teologiske fakultet", "en": "Faculty of Theology"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

This study aims to elucidate certain under-appreciated aspects of Manichaean individual eschatology relating to the process of transmigration, or ‘transfusion’. Specifically, it examines the cosmic geography of transmigration, the intermediary path that the souls of catechumens and sinners took from one body to the next, drawing principally on the Coptic Manichaean texts from Medinet Madi. It is argued that these texts conceive of transmigration as a cycle of interlocking movements through specific cosmic locations, involving the sphere of the stars and weather phenomena. It concludes with an explorative discussion of the origin of this ‘soul cycle’, suggesting that its background must be sought in India.

## Insomnia and sleep patterns among mothers of young children in Nepal
Historikk-ID: 21026
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Mari Hysing, Børge Sivertsen, Suman Ranjitkar, Manjeswori Ulak, Ingrid Kvestad, Ram Krishna Chandyo, Tor Strand

Metadata: {"source": "NVA", "id": "01a2a670f3a2-9a570540-860e-4f5d-a455-0352ed64a313", "doi": "10.1016/j.sleepe.2026.100192", "url": "https://api.nva.unit.no/publication/01a2a670f3a2-9a570540-860e-4f5d-a455-0352ed64a313", "publication_date": {"month": "12", "year": "2027", "type": "PublicationDate", "day": "1"}, "created": "2026-12-24T05:05:49.985831592Z", "modified": "2026-12-24T05:07:31.432122022Z", "authors": ["Mari Hysing", "Børge Sivertsen", "Suman Ranjitkar", "Manjeswori Ulak", "Ingrid Kvestad", "Ram Krishna Chandyo", "Tor Strand"], "institutions": [{"nb": "Avdeling for helsefremmende arbeid", "en": "Health Promotion"}, {"nb": "Forsknings- og innovasjonsavdelingen", "en": "Department of Research and Innovation"}, {"nb": "Det psykologiske fakultet", "en": "Faculty of Psychology"}, {"nb": "RKBU", "en": "RKBU"}, {"nb": "Avd Gyn/føde Lillehammer"}, {"nb": "Forskning og innovasjon"}, {"nb": "Institutt for global helse og samfunnsmedisin", "en": "Department of Global Public Health and Primary Care"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Konklusjon: Høyreekstremisme som sikkerhetstrussel og samfunnsutfordring
Historikk-ID: 21029
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Anders Ravik Jupskås

Metadata: {"source": "NVA", "id": "01a2a4c44b7f-6196478d-2f66-4553-afa6-e1aae88c807e", "doi": "https://www.scup.com/doi/10.18261/9788294167333-26-16", "url": "https://api.nva.unit.no/publication/01a2a4c44b7f-6196478d-2f66-4553-afa6-e1aae88c807e", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-23T21:17:37.531868125Z", "modified": "2026-12-23T21:20:36.815545303Z", "authors": ["Anders Ravik Jupskås"], "institutions": [{"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

I dette konklusjonskapittelet skal vi utdype disse poengene ved å oppsummere sentrale funn fra bokens fire deler og diskutere hvilken betydning 22. juli har hatt for utviklingen av det høyreekstreme landskapet. Kapittelet avslutter med en samlet vurdering av hva slags trussel høyreekstremismen utgjør mot det norske demokratiet generelt og mot ulike minoritetsgrupper spesielt.

## «Ingen rasister i våre gater!» – lokale responser på høyreekstreme protester i Norge
Historikk-ID: 21032
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicChapter
Forfattere: Iris Beau Segers, Anders Ravik Jupskås, Christopher Rettedal Fardan

Metadata: {"source": "NVA", "id": "01a2a4b27fa3-041fc137-4d2d-42da-bd6c-3dde9b65b4c9", "doi": "https://www.scup.com/doi/10.18261/9788294167333-26-15", "url": "https://api.nva.unit.no/publication/01a2a4b27fa3-041fc137-4d2d-42da-bd6c-3dde9b65b4c9", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "22"}, "created": "2026-12-23T20:58:11.231536982Z", "modified": "2026-12-23T21:07:39.036921124Z", "authors": ["Iris Beau Segers", "Anders Ravik Jupskås", "Christopher Rettedal Fardan"], "institutions": [{"nb": "Senter for tverrfaglig kjønnsforskning", "en": "Centre for Gender Research"}, {"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}], "type": "AcademicChapter", "status": "PUBLISHED", "retrieved_via": "published_since"}

Kapittelet undersøker hvordan norske lokalsamfunn møter SIANs høyreekstreme mobilisering, basert på et bredt kildetilfang: et hendelsesdatasett over SIANs protester fra 2009–2025 (N = 162), etnografiske feltobservasjoner av 14 demonstrasjoner (2016–2022) og semistrukturerte intervjuer med 17 nøkkelaktører fra sivilsamfunn, lokale myndigheter, politi, media og trossamfunn. Analysen viser at responsene fordeler seg langs tre hovedstrategier: ignorering, direkte konfrontasjon og avstandsmarkering. Direkte konfrontasjon er mest utbredt, særlig blant antirasistiske aktivister, ytre venstre, fagforeninger og deler av kommunen, som ønsker å vise tydelig motstand mot SIAN, støtte til minoriteter og sikre at også minoritetsungdom kan ta i bruk sin ytringsfrihet. Avstandsmarkering og ignorering brukes oftere av bredere lokale koalisjoner og religiøse ledere, som vektlegger å begrense SIANs synlighet og forebygge eskalering. Teoretisk videreutvikler kapittelet et rammeverk fra partiforskningen ved å skille analytisk mellom direkte konfrontasjon og avstandsmarkering, og ved å koble strategivalg til normative mål om ytringsfrihet, minoritetsbeskyttelse, ro og orden og demokratisk deltakelse. Studien viser hvordan «demokratisk grensesetting» for hatefulle ytringer og høyreekstrem aktivisme forhandles mellom aktører i både majoritets- og minoritetsbefolkningen, og argumenterer for at det ikke finnes én «riktig» strategi. I stedet må lokale aktører kontinuerlig navigere en dobbel utfordring: å redusere rekkevidden av høyreekstrem og hatefull aktivisme, og samtidig sikre et aktivt, inkluderende og demokratisk, men samtidig konfliktfylt offentlig rom.

## Youth Wings of the Populist Radical Right
Historikk-ID: 21033
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicMonograph
Forfattere: Duncan McDonnell, Sofia Ammassari, Ann-Cathrine Jungar, Anders Ravik Jupskås, Cas Mudde

Metadata: {"source": "NVA", "id": "01a2a4a82031-c3ce6430-da89-4ee1-b6f9-150cc2b95cd9", "doi": "https://academic.oup.com/book/62992", "url": "https://api.nva.unit.no/publication/01a2a4a82031-c3ce6430-da89-4ee1-b6f9-150cc2b95cd9", "publication_date": {"month": "6", "year": "2026", "type": "PublicationDate", "day": "15"}, "created": "2026-12-23T20:46:51.421931887Z", "modified": "2026-12-23T20:54:45.911576879Z", "authors": ["Duncan McDonnell", "Sofia Ammassari", "Ann-Cathrine Jungar", "Anders Ravik Jupskås", "Cas Mudde"], "institutions": [{"nb": "Senter for ekstremismeforskning: høyreekstremisme, hatkriminalitet og politisk vold", "en": "Center for Research on Extremism: the Extreme Right, Hate Crime and Political Violence"}], "type": "AcademicMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Many of today’s populist radical right (PRR) leaders in Europe came through their party’s youth wings. Yet, we know little about these organizations and how they support their parties. This book, which is not only the first to examine PRR youth wings, but is the first in English to look at youth wings of any ideological type, offers an in-depth investigation of their structures (organizational features, relationships with the senior party, and international networks) and agents (leaders and grassroots members). Covering ten PRR youth wings from across Europe and based on extensive interviews with over fifty PRR youth wing officials, original survey data, and document analysis, it finds that PRR youth wings are not merely peripheral future-oriented entities, but are central components of their parties in the here and now, acting as motors of mobilization, socialization, internationalization, professionalization, and normalization. The book thus offers a unique window on how PRR youth wings function as Janus-faced institutions, supporting the populist radical right today and helping build the PRR of tomorrow.

## Unraveling the cryptic Neoproterozoic tectonic evolution of the western margin of Baltica
Historikk-ID: 21035
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Trond Slagstad, Deta Gasser, Christopher L. Kirkland, Evgeniy V. Kulakov

Metadata: {"source": "NVA", "id": "01a2a486986c-7e2df3d7-1a7f-4373-b4d7-30086bc98096", "doi": "10.1080/29932092.2026.2709962", "url": "https://api.nva.unit.no/publication/01a2a486986c-7e2df3d7-1a7f-4373-b4d7-30086bc98096", "publication_date": {"month": "8", "year": "2026", "type": "PublicationDate", "day": "13"}, "created": "2026-12-23T20:10:13.996176505Z", "modified": "2026-12-23T20:14:03.520491443Z", "authors": ["Trond Slagstad", "Deta Gasser", "Christopher L. Kirkland", "Evgeniy V. Kulakov"], "institutions": [{"nb": "Mineralressurser", "en": "Mineral Resources"}, {"nb": "Fastfjellsgeologi", "en": "Solid Earth Geology"}, {"nb": "Inst. for bygg-, miljø- og naturvitskap"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Maternal Depression Symptom Trajectories and Adolescent Social Competence: A longitudinal Study in the Norwegian Mother, Father and Child Cohort Study
Historikk-ID: 21036
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: StudyProtocol
Forfattere: Camilla Roza Sadrai Rolijordet, Vibeke Moe, Yuan Fang

Metadata: {"source": "NVA", "id": "01a2a478dc2d-841c823b-ebfc-418a-bc68-3769d7faa170", "url": "https://api.nva.unit.no/publication/01a2a478dc2d-841c823b-ebfc-418a-bc68-3769d7faa170", "publication_date": {"month": "11", "year": "2026", "type": "PublicationDate", "day": "25"}, "created": "2026-12-23T19:55:13.823628767Z", "modified": "2026-12-23T20:03:22.738282055Z", "authors": ["Camilla Roza Sadrai Rolijordet", "Vibeke Moe", "Yuan Fang"], "institutions": [{"nb": "Psykologisk institutt", "en": "Department of Psychology"}, {"nb": "PROMENTA", "en": "PROMENTA"}], "type": "StudyProtocol", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Jürgen Habermas’ teknokratikritikk: en kritikk
Historikk-ID: 21040
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Cathrine Holst

Metadata: {"source": "NVA", "id": "01a2a426c558-7d4b89c9-d1af-4606-b857-f5fb0568e3a1", "url": "https://api.nva.unit.no/publication/01a2a426c558-7d4b89c9-d1af-4606-b857-f5fb0568e3a1", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T18:25:34.037104579Z", "modified": "2026-12-23T18:27:07.724018719Z", "authors": ["Cathrine Holst"], "institutions": [{"nb": "Filosofi", "en": "Philosophy"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Modernitet og mennneskesyn. Kant og andre tenkere om frihet, fornuft og fornuftskritikk
Historikk-ID: 21056
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: NonFictionMonograph
Forfattere: Truls Egil Wyller

Metadata: {"source": "NVA", "id": "01a2a355c9aa-99566306-8332-48d2-9d58-2424b6253325", "url": "https://api.nva.unit.no/publication/01a2a355c9aa-99566306-8332-48d2-9d58-2424b6253325", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-23T14:37:18.122924979Z", "modified": "2026-12-23T14:40:38.404265596Z", "authors": ["Truls Egil Wyller"], "institutions": [{"nb": "Institutt for filosofi og religionsvitenskap", "en": "Department of Philosophy and Religious Studies"}], "type": "NonFictionMonograph", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Strategisk fremsyn i norsk politikk
Historikk-ID: 21071
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: ReportPolicy
Forfattere: Cathrine Holst

Metadata: {"source": "NVA", "id": "01a2a32e32cc-d1ee7ef7-e64d-436c-bdc2-9db0bef70eb3", "url": "https://api.nva.unit.no/publication/01a2a32e32cc-d1ee7ef7-e64d-436c-bdc2-9db0bef70eb3", "publication_date": {"month": "12", "year": "2026", "type": "PublicationDate", "day": "1"}, "created": "2026-12-23T13:54:03.592296606Z", "modified": "2026-12-23T13:56:29.357082996Z", "authors": ["Cathrine Holst"], "institutions": [{"nn": "Institutt for samfunnsforsking", "nb": "Institutt for samfunnsforskning", "en": "Norwegian Institute for Social Research"}, {"nb": "Filosofi", "en": "Philosophy"}], "type": "ReportPolicy", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.

## Stressful, aggressive cities? Population-based urban tiers in cycling stress, anger expression, and risky riding behaviors
Historikk-ID: 21257
Kategori: B – Ny NVA-registrering
Nøkkelordscore: 0
Type: AcademicArticle
Forfattere: Sergio A. Useche, Steve O'Hern, Fransico Alfonso, Maria Ballester, Javier Gene-Morales, Mette Møller, Trond Nordfjærn, Felix Siebert, Amanda Stephens, Christopher Cherry

Metadata: {"source": "NVA", "id": "01a2aa111f79-1894f98d-c895-4a5c-a0cf-eef50f7afa65", "url": "https://api.nva.unit.no/publication/01a2aa111f79-1894f98d-c895-4a5c-a0cf-eef50f7afa65", "publication_date": {"year": "2026", "type": "PublicationDate"}, "created": "2026-12-24T21:59:38.613942509Z", "modified": "2026-12-24T22:06:23.286536389Z", "authors": ["Sergio A. Useche", "Steve O'Hern", "Fransico Alfonso", "Maria Ballester", "Javier Gene-Morales", "Mette Møller", "Trond Nordfjærn", "Felix Siebert", "Amanda Stephens", "Christopher Cherry"], "institutions": [{"nb": "Institutt for psykologi", "en": "Department of Psychology"}], "type": "AcademicArticle", "status": "PUBLISHED", "retrieved_via": "published_since"}

Sammendrag mangler.
