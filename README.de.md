# Hallo, ich bin Nhan

[EN](https://github.com/christopherohit/christopherohit/blob/main/README.md "English") | [VI](https://github.com/christopherohit/christopherohit/blob/main/README.vi.md "Tiếng Việt") | [GE](https://github.com/christopherohit/christopherohit/blob/main/README.de.md "Deutsch")

Ich bin Senior AI Engineer und Forscher in Ho-Chi-Minh-Stadt. Ich arbeite an Computer Vision und multimodalen Systemen: Ich animiere 3D-Gesichter anhand von Sprache und erkenne Fahrzeugschäden auf Fotos.

[Portfolio](https://christopherohit.github.io/portfolio/) · [Kaggle](https://www.kaggle.com/hendrichscullen) · [LinkedIn](https://www.linkedin.com/in/nhanht/) · [Google Scholar](https://scholar.google.com/citations?user=N6YqBnUAAAAJ&hl=en&oi=ao)

## Projekte

**[Hybrid-3DGS](https://christopherohit.github.io/Hybrid-3DGS/)** — Ein 3D-Gesicht, das sich passend zur Sprache bewegt. [Code](https://github.com/christopherohit/Hybrid-3DGS)

**[VehiDE](https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection)** — Fahrzeugfotos mit markierten Schäden zum Trainieren von Erkennungsmodellen. [Publikation](https://doi.org/10.1109/KSE59128.2023.10299490) · [Code](https://github.com/christopherohit/CarInspectionDamage)

**[Kaggle research lab](https://github.com/christopherohit/kaggle-grandmaster-lab)** — Baseline-Notebooks für Kaggle mit den zugehörigen Datensätzen.

## Meine Open-Source-Beiträge

<p align="center">
  <strong>48</strong> Pull Requests &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Amerged&type=pullrequests"><strong>20</strong> übernommen</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Aopen&type=pullrequests"><strong>28</strong> offen</a> &nbsp;·&nbsp;
  <strong>37</strong> Projekte
</p>
<p align="center"><sub>Stand 02.01.2027</sub></p>

### Highlights

| Projekt | Was ich behoben habe | Ergebnis |
| :--- | :--- | :--- |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | Hintergrundprüfung belastet die CPU nicht mehr | CPU **100 % → 0,1 %** |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Schnellere BF16/Q8-GPU-Kernel | **1,17–2,56×** schneller |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Absturz bei fehlerhaftem Batch-Job behoben | **37** Prüfungen bestanden, 1 übersprungen |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | CharXiv-Prompts korrigiert | **234 → 1.000** von 1.000 Treffern |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Schnellere Szenenerkennung auf der CPU | **23,1 → 4,6 s** |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Ungültigen Shader-Code in 5 Backends verhindert | **727** Tests grün |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Ecken gedrehter Boxen korrigiert | Tests **8/11 → 11/11** |

<sub>Die Zahlen stammen aus den Tests im jeweiligen PR. 🟡 Offen = noch im Review.</sub>

### Alle Beiträge

<details>
<summary><strong>LLM-Inferenz und Betrieb</strong> · 10 Projekte · 16 PRs · 6 übernommen</summary>

| Projekt | PR | Was es macht | Status |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | Keine Neuzeichnung in inaktiven Tabs · Speicherzuwachs **886 MB → 4,8 MB** | ✅ Übernommen |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | Verbindungsüberwachung läuft nicht mehr in Dauerschleife · CPU **100 % → 0,1 %** | ✅ Übernommen |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | Breite BF16/Q8-Kernel auf 4 Warps verteilt · **1,17–2,56×** schneller | ✅ Übernommen |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | AVX-512: quantisierte Gewichte einmal für mehrere Token dekodieren · **1,8–2,5 %** weniger CPU-Zeit, gleiche Ausgabe | ✅ Übernommen |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | Prompt-Lookup bei Seed oder nachweislich nicht gezogenen Drafts zulassen, Schutz vor Stichprobenverzerrung beibehalten · Maintainer-ABBA mit gesetztem Seed, Mistral-5 und RTX 5090: Text **256,3 → 490,3 tok/s**, Tools **252,8 → 304,7 tok/s**, identische Antworten; unabhängiger Windows-Test: Textkopie **512 → 863 tok/s**, Tools **543 → 680**, neue Tests innerhalb der Laufstreuung; CI grün | ✅ Übernommen |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Eingereichte Batch-Jobs vor der Fehlerweitergabe abwarten, um Zugriffe auf freigegebenen Speicher zu vermeiden · **37** Prüfungen bestanden, 1 übersprungen | ✅ Übernommen |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | Keine verlorenen Tool-Aufrufe bei kaputtem JSON · **273** Tests grün; DCO-Trailer ergänzt, CI-Freigabe ausstehend | 🟡 Offen |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | Kein versehentlicher „Thinking“-Modus durch Nutzertext · **173** Tests grün; DCO-Trailer ergänzt, CI-Freigabe ausstehend | 🟡 Offen |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | Tool-Aufrufe in der Ollama-kompatiblen Chat-API erhalten · **65** Tests grün; DCO-Trailer ergänzt, CI-Freigabe ausstehend | 🟡 Offen |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | Zuletzt genutzte Prefix-Cache-Replikate nach Lastspitzen bevorzugen · 51 Nicht-Actor-Tests laut Autor; CPU-Simulation mit 4 Replikaten **2,1 → 1,0 Replikate/Dokument**, Ray-Actor-Tests ausstehend | 🟡 Offen |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | API-Schlüssel aus Datei statt Argumenten oder Umgebung lesen; bei zu offenen Dateirechten warnen · CI wartet auf Maintainer-Freigabe | 🟡 Offen |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | LoRA-Metadaten in einem Schritt hochladen · **0,91 → 0,21 ms** isoliert; 8K-Offload-E2E gleichauf (`±0,5 %`, `15–30 %` der Schritte) | 🟡 Offen |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | Grenz- und Layoutprüfungen für das KV-Cache-Umsortieren | 🟡 Offen |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | Vektor-LUTs ohne großes Zwischenarray entpacken · **5,0 → 2,0 ms**, Speicher **37 → 2,2 MiB** | 🟡 Offen |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | Benchmark schlägt fehl, wenn keine Messwerte vorliegen, statt Erfolg zu melden | 🟡 Offen |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | Bilder im richtigen Format an LiteLLM senden · **21/21** Tests grün | ✅ Übernommen |

</details>

<details>
<summary><strong>Computer Vision, Video und 3D</strong> · 11 Projekte · 16 PRs · 8 übernommen</summary>

| Projekt | PR | Was es macht | Status |
| :--- | :--- | :--- | :--- |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | HTTP-, Anmelde- und Antwortformatfehler beim Abrufen der Avatare melden statt abzustürzen · Autor prüfte 7 Stub-Fälle; finale CI grün | ✅ Übernommen |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Richtiges Feld für CharXiv-Prompts · Treffer **234 → 1.000** von 1.000 | ✅ Übernommen |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | Untertitel für .MP4- und .mkv-Videos erhalten | ✅ Übernommen |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | Szenenzeiten dem richtigen Video zuordnen · korrekt **5/24 → 24/24** | ✅ Übernommen |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Schwere Bibliotheken erst bei Bedarf laden · **23,1 → 4,6 s**, Speicher **320 → 81 MiB** | ✅ Übernommen |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | JPEG-Frames gebündelt extrahieren · **17,8 → 4,0 s**, identische Bilder | ✅ Übernommen |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | Letzten Frame behalten, wenn keine Ansichtsgrenze gesetzt ist | 🟡 Offen |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | Alle vier Ecken beim Zusammenfassen von Boxen erhalten · Tests **8/11 → 11/11** | ✅ Übernommen |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | Division durch null bei identischen Punkten behoben · Fehler **30 → 0** | ✅ Übernommen |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | Trainingsausschnitte niedriger und hoher Auflösung deckungsgleich · **0** Versätze in 768 Läufen | 🟡 Offen |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | Ganzen Batch auswerten statt eines Elements · **113 → 900** Videos | 🟡 Offen |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | Geprüfte Polygone wiederverwenden · **85,5 → 27,0 ms**, gleiche Werte | 🟡 Offen |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | Überlappungen nur einmal berechnen · **2,6–2,8×** schneller, gleiche Ergebnisse | 🟡 Offen |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | Sensor-ID nicht mehr als Stream-ID zwischenspeichern | 🟡 Offen |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | KAFKA_ENABLED=false für Nachrichten-/Fehlerbus beachten, Redis unverändert · 9/9 isolierte Fälle laut Autor; Compose/Doku angepasst, CI-Freigabe ausstehend | 🟡 Offen |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | Abschluss gleichnamiger Lektionen per Index markieren · Regression laut Autor geprüft; kein vollständiger Upload-Test | 🟡 Offen |

</details>

<details>
<summary><strong>Sprache, Audio und Retrieval</strong> · 6 Projekte · 6 PRs · 2 übernommen</summary>

| Projekt | PR | Was es macht | Status |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | Unnötiges Tagging bei der Tokenisierung weglassen · **71,2 → 68,2 ms** | ✅ Übernommen |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | Schnellere Echobewertung mit sortierten Intervallen · **202 → 36 ms** | ✅ Übernommen |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | Annotationen außerhalb der Aufnahme nach dem Kürzen entfernen | 🟡 Offen |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | Sprachsegmente mit genau der Mindestlänge behalten | 🟡 Offen |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | Schlankere WER-Berechnung · **713 → 496 ms**, gleiche Ergebnisse | 🟡 Offen |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | Satzzeichenmenge wiederverwenden · **448 → 114 ms**, gleiche Ausgabe | 🟡 Offen |

</details>

<details>
<summary><strong>Wissenschaftliches Rechnen und ML-Werkzeuge</strong> · 7 Projekte · 7 PRs · 1 übernommen</summary>

| Projekt | PR | Was es macht | Status |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | Gemeinsame Zwischenergebnisse für Prognosemetriken · **14,7 → 7,4 ms** | ✅ Übernommen |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | Arrow-Spalten mit einem Chunk nicht kopieren · **138 → 90 ms** | 🟡 Offen |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | Moran’s I blockweise berechnen · **497 → 18 ms**, exakt gleich | 🟡 Offen |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | Entropie für Fenster mit 1 und 2 Werten korrigiert | 🟡 Offen |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | Kein neues Array pro Schritt · Schritte **~11–13 %** schneller | 🟡 Offen |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | Zeitlimit auch ohne Logging einhalten | 🟡 Offen |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | Falsche STOPPED-Erkennung in der Landwirtschaftsdemo vermeiden · laut Autor 13/13 Fälle; keine ROS2-Simulation; CI wartet auf Freigabe | 🟡 Offen |

</details>

<details>
<summary><strong>Entwicklungswerkzeuge</strong> · 3 Projekte · 3 PRs · 2 übernommen</summary>

| Projekt | PR | Was es macht | Status |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | Ungültige Aufrufe reservierter Namen in 5 Shader-Backends abweisen · **727** Tests grün | ✅ Übernommen |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | Gitpod-Konfiguration, damit das Projekt mit einem Klick startet | 🟡 Offen |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | Dokumentierte CLI-Optionen exakt abgleichen · Regression laut Autor mit Stub geprüft; kein vollständiger CLI-Test; CI erfolgreich | ✅ Übernommen |

</details>

## KI auf Vietnamesisch lernen

[AI4E](https://christopherohit.github.io/ai4e/) verbindet Erklärungen mit interaktiven Experimenten, die direkt im Browser laufen.

[Zuletzt aktualisierte Repositorys](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
