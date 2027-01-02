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

### Highlights (Übernommen)

| Projekt | Vorher | Was ich getan habe | Ergebnis |
| :--- | :--- | :--- | :--- |
| [Basalt #5984](https://github.com/jesdga95/basalt/pull/5984) | Ein Schutz gegen Stichprobenverzerrung blockierte Prompt-Lookup selbst dann, wenn gar keine Zufalls-Drafts gezogen wurden, und halbierte nahezu die Mistral-5-Nano-Dekodiergeschwindigkeit. | Erfasst, ob tatsächlich Zufalls-Drafts gezogen wurden (`last_drafts_drawn()`), und `lookup_needs_guard()` gezielt eingeschränkt, sodass der Schutz erhalten bleibt, aber deterministische/ungezogene Läufe schnell bleiben. | Maintainer-ABBA auf RTX 5090: Text **256,3 → 490,3 tok/s**, Tools **252,8 → 304,7 tok/s** bei identischen Antworten; unabhängiger Windows-RTX-5090-Test: Textkopie **512 → 863 tok/s**, Tools **543 → 680 tok/s**; alle CI-Checks grün. |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | Lagen während der Generierung ungelesene Bytes im Socket-Puffer, lief die Verbindungsüberwachung (`_watch_client`) in einer Dauerschleife und lastete einen CPU-Kern zu 100 % aus. | Auf `selectors` umgestellt und bei erkannten ungelesenen Bytes kurz auf `wake_r` gewartet, ohne die Bytes aus dem Puffer zu entfernen. | CPU-Last der Überwachung sank im 1-Sekunden-Test von **100 % → 0,1 %** eines Kerns. |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Breite BF16- und Q8-`window_gemm`-CUDA-Kernel (`T = 33..64`) nutzten nur 2 Spalten-Warps (8 Warps/Block) und ließen GPU-Parallelität ungenutzt. | Breite BF16/Q8-Kernel auf 4 Spalten-Warps (`NT=2, CS=4`, 16 Warps/Block) umgestellt und die Kernel-Spezifikation angepasst. | **1,17–2,56× schneller** über 14 gemessene Formen bei bitidentischer Ausgabe. |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Trat beim Einreichen mehrerer synchroner Batches mitten im Ablauf ein Fehler auf, liefen bereits gestartete Worker weiter, nachdem der Aufrufer Speicher freigab (Use-after-Free). | Vor dem Weiterreichen der Ausnahme in `ReplicaPool::post_examples` und den Batch-Sammlern auf alle bereits gestarteten Futures gewartet. | Use-after-Free-Abstürze behoben; **37** CI-Prüfungen bestanden (1 übersprungen). |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Der CharXiv-Prompt-Builder las das Autorenfeld statt des Antworttyps, wodurch Modelle nach einer Zahl statt eines Textlabels gefragt wurden. | Auswahl der Anweisung auf `reasoning_a_type` umgestellt, Bewertung unverändert gelassen. | Exakte Übereinstimmungen mit dem offiziellen CharXiv-Builder stiegen von **234 → 1.000 / 1.000**. |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Die CPU-Szenenerkennung importierte `qwen_vl_utils` (samt PyTorch-Initialisierung) bereits beim Start, obwohl nur die Caption-Vorverarbeitung `fetch_video` nutzt. | Import von `qwen_vl_utils` in `process_video` verschoben, damit die CPU-Szenen-CLI PyTorch überspringt. | Laufzeit sank **23,1 → 4,6 s** und Peak-RSS **320 → 81 MiB** (2 Clips warm: **11,02 → 2,01 s**, **317 → 77 MiB**). |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Fünf Shader-Backends (`metal`, `directx`, `slang`, `wgsl`, `mojo`) gaben undeklarierte Aufrufe mit reserviertem `__`-Präfix still aus, statt sie wie OpenGL/SPIR-V/Rust abzulehnen. | Validierung gegen undeklarierte `__`-Aufrufe in allen 5 Backends ergänzt. | Ungültige reservierte Aufrufe werden in allen 5 Backends sauber blockiert; **727** Tests und Corpus-CI grün. |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Beim Kombinieren gerader und gedrehter Boxen übergaben gerade Boxen nur 2 diagonale Ecken an das umschließende Rechteck und wurden teils abgeschnitten. | Zweipunkt-Boxen vor der Berechnung des gedrehten Rechtecks auf alle 4 Ecken erweitert. | Gezielte Geometrietests verbesserten sich von **8/11 → 11/11** bestanden. |

<sub>Die Zahlen stammen aus den Tests und Benchmarks im jeweiligen PR. 🟡 Offen = noch im Review.</sub>

### Alle Beiträge

<details>
<summary><strong>LLM-Inferenz und Betrieb</strong> · 10 Projekte · 16 PRs · 7 übernommen</summary>

| Projekt | PR | Vorher · Änderung · Ergebnis | Status |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | **Vorher:** Inaktive Konsolen-Tabs zeichneten weiter neu und starteten bis zu 576 SVG-CSS-Übergänge neu. **Änderung:** Neuzeichnung und Experts-Map-Übergänge bei `document.hidden` pausiert. **Ergebnis:** Speicherzuwachs sank **886 MB → 4,8 MB**. | ✅ Übernommen |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | **Vorher:** `_watch_client` lief bei ungelesenen Socket-Bytes während der Generierung in Dauerschleife. **Änderung:** Umstellung auf `selectors` mit kurzem Backoff auf `wake_r`, ohne Bytes zu verbrauchen. **Ergebnis:** CPU-Last sank **100 % → 0,1 %** eines Kerns. | ✅ Übernommen |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | **Vorher:** Breite BF16/Q8-CUDA-Kernel (`T = 33..64`) liefen mit nur 2 Spalten-Warps (8 Warps/Block). **Änderung:** `window_gemm` k8 auf 4 Spalten-Warps (16 Warps/Block) aufgeteilt. **Ergebnis:** **1,17–2,56× schneller** über 14 Formen, bitidentische Ausgabe. | ✅ Übernommen |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | **Vorher:** Auf AVX-512-CPUs fielen K-Quant- und `IQ4_XS`-Pfade auf AVX2 oder Einzel-Token-Dots zurück und dekodierten Gewichte pro Token neu. **Änderung:** AVX-512-Multi-Token-Zeilen ergänzt, die Gewichte einmal für mehrere Token dekodieren. **Ergebnis:** **1,8–2,5 %** weniger CPU-Zeit bei gleicher Ausgabe. | ✅ Übernommen |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | **Vorher:** Der Schutz gegen Stichprobenverzerrung deaktivierte Prompt-Lookup auch ohne gezogene Zufalls-Drafts und halbierte nahezu den Durchsatz. **Änderung:** `ModelSession::last_drafts_drawn()` ergänzt und `SuffixDrafter::lookup_needs_guard()` gezielt eingeschränkt. **Ergebnis:** Maintainer-RTX-5090-ABBA: Text **256,3 → 490,3 tok/s**, Tools **252,8 → 304,7 tok/s**; unabhängiger Windows-Test: Textkopie **512 → 863 tok/s**, Tools **543 → 680 tok/s**; CI grün. | ✅ Übernommen |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | **Vorher:** Brach ein synchroner Multi-Batch-Aufruf mit Fehler ab, liefen eingereichte Worker weiter (Use-after-Free). **Änderung:** Eingereichte Futures vor Fehlerweitergabe abgewartet. **Ergebnis:** **37** CI-Prüfungen bestanden (1 übersprungen). | ✅ Übernommen |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | **Vorher:** `LiteLLMPlugin` reichte interne Bild-Dicts mit rohen `bytes` direkt an `litellm.acompletion()` weiter, wodurch die JSON-Serialisierung fehlschlug. **Änderung:** Bildnachrichten vor `acompletion()` ins OpenAI/LiteLLM-Data-URL-Format konvertiert. **Ergebnis:** **21/21** Tests grün. | ✅ Übernommen |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | **Vorher:** Nach Lastspitzen rotierte `PrefixCacheAffinityRouter` Anfragen dauerhaft über alle doppelten Prefix-Kopien, sodass der Prefill-Aufwand hoch blieb. **Änderung:** Bei gleichwertigem Prefix-Match die zuletzt genutzte Replik bevorzugt (ohne Sub-Block-Suffixrauschen `<= 64` Zeichen). **Ergebnis:** 51/51 `PrefixTree`-Tests grün; Simulation senkte Post-Burst-Prefill um **8,0–8,2×** (`617k/640k → 76,8k/78,4k` Token, `1,00` Replik/Dok); DCO grün. | 🟡 Offen |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | **Vorher:** Kaputtes JSON ließ den Funktionsparser die öffnende `{` des nächsten gültigen Tool-Aufrufs überspringen. **Änderung:** Öffnende Klammer bei der Wiederherstellung erhalten. **Ergebnis:** **273** Tests grün; Bug vom Maintainer-Bot bestätigt, DCO grün. | 🟡 Offen |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | **Vorher:** Nutzertext mit Thinking-Start-Token konnte den Reasoning-Modus versehentlich aktivieren. **Änderung:** Erkennung auf gerenderte Prompts beschränkt. **Ergebnis:** **173** Tests grün; Bug vom Maintainer-Bot bestätigt, DCO grün. | 🟡 Offen |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | **Vorher:** Die Ollama-kompatible `/api/chat`-Route verwarf `tools` und lieferte keine `tool_calls`. **Änderung:** `tools` weitergeleitet und `tool_calls` zurückgegeben. **Ergebnis:** **65** Tests grün; Bug vom Maintainer-Bot bestätigt, DCO grün. | 🟡 Offen |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | **Vorher:** API-Schlüssel mussten über CLI-Argumente oder Umgebungsvariablen übergeben werden. **Änderung:** `--api-key-file` mit Warnung bei zu offenen Dateirechten ergänzt. **Ergebnis:** Lokale Tests grün; CI wartet auf Freigabe. | 🟡 Offen |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | **Vorher:** LoRA-Mapping-Metadaten wurden in getrennten Schritten hochgeladen. **Änderung:** UVA-Upload in einem Kernel zusammengefasst. **Ergebnis:** Komponente **0,91 → 0,21 ms**; 8K-Offload-E2E gleichauf (`±0,5 %`, `15–30 %` der Schritte). | 🟡 Offen |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | **Vorher:** `shuffle_5d_cache` fehlten Prüfungen für negative Slots, int64-Offsets und Single-KV-Head-Constexpr. **Änderung:** Grenz-, Offset- und Layoutprüfungen samt Regressionstests ergänzt. | 🟡 Offen |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | **Vorher:** Vektor-LUT-Entpackung legte ein großes Zwischenarray an. **Änderung:** Direkter Blockzugriff ohne Zwischenarray. **Ergebnis:** **5,0 → 2,0 ms**, Speicher **37 → 2,2 MiB**. | 🟡 Offen |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | **Vorher:** Scheduler-Benchmark meldete Erfolg selbst ohne aufgezeichnete Messdaten. **Änderung:** Expliziter Fehler bei fehlenden Log-Daten. | 🟡 Offen |

</details>

<details>
<summary><strong>Computer Vision, Video und 3D</strong> · 11 Projekte · 16 PRs · 8 übernommen</summary>

| Projekt | PR | Vorher · Änderung · Ergebnis | Status |
| :--- | :--- | :--- | :--- |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | **Vorher:** CharXiv-Prompts nutzten das Autorenfeld statt des Antworttyps. **Änderung:** Auswahl auf `reasoning_a_type` umgestellt. **Ergebnis:** Treffer **234 → 1.000 / 1.000**. | ✅ Übernommen |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | **Vorher:** Video-MME fand `.MP4`/`.mkv`-Dateien, doch der Untertitel-Sampler öffnete nur kleingeschriebenes `.mp4` und verlor Untertitel. **Änderung:** Einheitlicher Pfad-Resolver für Video und Untertitel. **Ergebnis:** `.MP4` und `.mkv` behalten Untertitel identisch zu `.mp4`. | ✅ Übernommen |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | **Vorher:** Die Szenenerkennung verarbeitete Worker-Ergebnisse in Abschluss- statt Eingabereihenfolge und vertauschte Zeitstempel zwischen Videos. **Änderung:** Jedes Future direkt seinem Quellvideo zugeordnet. **Ergebnis:** Korrekte Zuordnung **5/24 → 24/24**. | ✅ Übernommen |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | **Vorher:** CPU-Szenenerkennung importierte `qwen_vl_utils` samt PyTorch schon beim Start. **Änderung:** Import in `process_video` verschoben. **Ergebnis:** **23,1 → 4,6 s**, Speicher **320 → 81 MiB**. | ✅ Übernommen |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | **Vorher:** VLM-QA-Filterung startete pro JPEG-Frame einen eigenen FFmpeg-Prozess. **Änderung:** Bis zu 8 Seeks pro FFmpeg-Aufruf gebündelt, mit sicherem Einzel-Fallback. **Ergebnis:** **17,8 → 4,0 s**, identische Bilder. | ✅ Übernommen |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | **Vorher:** Gerade Boxen gaben beim Zusammenfassen mit gedrehten Boxen nur 2 diagonale Ecken weiter und wurden beschnitten. **Änderung:** Auf alle 4 Ecken erweitert. **Ergebnis:** Geometrietests **8/11 → 11/11** grün. | ✅ Übernommen |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | **Vorher:** ModelNet-Loader teilten zentrierte Punktwolken auch bei Radius 0, was `NaN`/`Inf` erzeugte. **Änderung:** Skalierung bei Radius 0 in allen 3 Loadern übersprungen. **Ergebnis:** Fehler **30 → 0** (60/60 bestanden). | ✅ Übernommen |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | **Vorher:** `seed_demo.py` stürzte bei HTTP 401/403 oder Nicht-Listen-Antworten mit `TypeError` ab, statt die eigentliche Fehlerursache auszugeben. **Änderung:** HTTP-Status und Antwortformat in `seed_demo.py` geprüft und 7 Unit-Tests in `test_seed_demo.py` ergänzt. **Ergebnis:** Alle aktiven CI-Jobs (Backend Lint, Backend Tests, Backend Audit, Deployment Config, Docker Build) grün und PR übernommen. | ✅ Übernommen |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | **Vorher:** `_resolve_stream_id` konnte eine Sensor-ID als Stream-ID zwischenspeichern. **Änderung:** Sensor-IDs vom Stream-ID-Cache ausgeschlossen. | 🟡 Offen |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | **Vorher:** `KAFKA_ENABLED=false` deaktivierte die Kafka-Nachrichten- und Fehlerbusse in RT-VLM nicht. **Änderung:** `KAFKA_ENABLED=false` für beide Kafka-Busse berücksichtigt (Redis unverändert), in Standalone-Compose durchgereicht und Doku angeglichen. **Ergebnis:** 9/9 Fälle grün; Greptile **5/5** (0 Befunde); CI wartet auf Freigabe. | 🟡 Offen |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | **Vorher:** Ohne Ansichtsgrenze wurde der letzte Frame verworfen. **Änderung:** Letzten Frame beibehalten. | 🟡 Offen |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | **Vorher:** Trainingsausschnitte niedriger und hoher Auflösung konnten gegeneinander verrutschen. **Änderung:** Zuschnittkoordinaten synchronisiert. **Ergebnis:** **0** Versätze in 768 Läufen. | 🟡 Offen |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | **Vorher:** Video-MME wertete bei `batch_size > 1` nur ein Element pro Batch aus. **Änderung:** Alle Batch-Elemente ausgewertet. **Ergebnis:** **113 → 900** ausgewertete Videos. | 🟡 Offen |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | **Vorher:** Erkennungs-Evaluation prüfte Polygone mehrfach erneut. **Änderung:** Bereits geprüfte Polygone wiederverwendet. **Ergebnis:** **85,5 → 27,0 ms**, gleiche Werte. | 🟡 Offen |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | **Vorher:** Überlappungen wurden in der AP-Berechnung redundant berechnet. **Änderung:** Überlappung einmalig berechnet. **Ergebnis:** **2,6–2,8× schneller**, gleiche Ergebnisse. | 🟡 Offen |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | **Vorher:** Gleichnamige Lektionen kollidierten beim Markieren per Titel. **Änderung:** Abschluss per Lektionsindex markiert. **Ergebnis:** Regression lokal bestätigt. | 🟡 Offen |

</details>

<details>
<summary><strong>Sprache, Audio und Retrieval</strong> · 6 Projekte · 6 PRs · 2 übernommen</summary>

| Projekt | PR | Vorher · Änderung · Ergebnis | Status |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | **Vorher:** Ungetaggtes `word_tokenize` erstellte Match-Listen und Tag-Dicts für jeden Token und verwarf die Tags anschließend. **Änderung:** Treffer bei ungetaggten Aufrufen direkt aus dem Regex-Iterator gelesen. **Ergebnis:** CPU-Zeit **71,2 → 68,2 ms** auf 4 vietnamesischen Texten. | ✅ Übernommen |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | **Vorher:** `sweeping_echo_measure` baute pro Steigung eine dichte Zeit-Frequenz-Maske. **Änderung:** Frequenzbereiche für skalare Grenzen direkt in sortierten Bins bestimmt. **Ergebnis:** Median-Laufzeit **202 → 36 ms** bei identischen Werten. | ✅ Übernommen |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | **Vorher:** Nach dem Kürzen blieben Annotationen am oder hinter dem Aufnahmeende erhalten. **Änderung:** Außerhalb liegende Annotationen entfernt. | 🟡 Offen |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | **Vorher:** Strikte Ungleichung verwarf Sprachsegmente mit exakter Mindestlänge. **Änderung:** Segmente an der Mindestgrenze behalten. | 🟡 Offen |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | **Vorher:** WER-Bewertung belegte volle 2D-Edit-Distanz-Matrizen. **Änderung:** Rollierende Zeilen genutzt. **Ergebnis:** **713 → 496 ms**, gleiche Ergebnisse. | 🟡 Offen |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | **Vorher:** Satzzeichenmenge wurde beim Offline-Scoring wiederholt neu erstellt. **Änderung:** Einmalige Satzzeichenmenge wiederverwendet. **Ergebnis:** **448 → 114 ms**, gleiche Ausgabe. | 🟡 Offen |

</details>

<details>
<summary><strong>Wissenschaftliches Rechnen und ML-Werkzeuge</strong> · 7 Projekte · 7 PRs · 1 übernommen</summary>

| Projekt | PR | Vorher · Änderung · Ergebnis | Status |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | **Vorher:** `metric()` berechnete Residuen, MSE und relative Fehler für mehrere Prognosemetriken mehrfach neu. **Änderung:** Zwischenergebnisse im kombinierten Scorer geteilt. **Ergebnis:** ETTh1-CPU-Auswertung sank **14,7 → 7,4 ms**. | ✅ Übernommen |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | **Vorher:** Ein-Chunk-Arrow-Spalten aus pandas wurden unnötig kopiert. **Änderung:** Redundante Kopie übersprungen. **Ergebnis:** **138 → 90 ms**. | 🟡 Offen |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | **Vorher:** Moran’s I lief ungeblockt über große Arrays. **Änderung:** Blockweise berechnet bei unveränderter Summationsreihenfolge. **Ergebnis:** **497 → 18 ms**, exakt gleich. | 🟡 Offen |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | **Vorher:** Entropie schlug bei 1- und 2-Wert-Fenstern fehl. **Änderung:** Grenzfall explizit behandelt. | 🟡 Offen |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | **Vorher:** Skalare Diskontfaktoren legten pro Schritt ein neues Array an. **Änderung:** Wiederholte Array-Erzeugung vermieden. **Ergebnis:** Schritte **~11–13 % schneller**. | 🟡 Offen |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | **Vorher:** Zeitlimit wurde nur bei aktiviertem Fortschritts-Logging geprüft. **Änderung:** Zeitprüfung unabhängig vom Logging. | 🟡 Offen |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | **Vorher:** Teilstring-Vergleich führte in der Landwirtschaftsdemo zu falschen `STOPPED`-Treffern. **Änderung:** Statusabgleich präzisiert. **Ergebnis:** 13/13 Fälle lokal grün; CI wartet auf Freigabe. | 🟡 Offen |

</details>

<details>
<summary><strong>Entwicklungswerkzeuge</strong> · 3 Projekte · 3 PRs · 2 übernommen</summary>

| Projekt | PR | Vorher · Änderung · Ergebnis | Status |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | **Vorher:** Die 5 Backends `metal`, `directx`, `slang`, `wgsl` und `mojo` emittierten undeklarierte `__`-Aufrufe stillschweigend statt abzubrechen. **Änderung:** Reservierte-Präfix-Prüfung in allen 5 Backends ergänzt. **Ergebnis:** **727** Tests und Corpus-CI grün. | ✅ Übernommen |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | **Vorher:** `scripts/check_docs.py` prüfte CLI-Flags per Teilstring-Suche, sodass ungültige Präfixe wie `--no` in `--no-voice` durchgingen. **Änderung:** Vollständige lange Optionsnamen per Regex (`extract_help_flags`) extrahiert und exakt abgeglichen. **Ergebnis:** Stub-Regression und CI grün. | ✅ Übernommen |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | **Vorher:** Kein Ein-Klick-Cloud-Setup vorhanden. **Änderung:** Gitpod-Konfiguration hinzugefügt. | 🟡 Offen |

</details>

## KI auf Vietnamesisch lernen

[AI4E](https://christopherohit.github.io/ai4e/) verbindet Erklärungen mit interaktiven Experimenten, die direkt im Browser laufen.

[Zuletzt aktualisierte Repositorys](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
