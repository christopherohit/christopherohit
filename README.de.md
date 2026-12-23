# Hallo, ich bin Nhan

[EN](https://github.com/christopherohit/christopherohit/blob/main/README.md "English") | [VI](https://github.com/christopherohit/christopherohit/blob/main/README.vi.md "Tiếng Việt") | [GE](https://github.com/christopherohit/christopherohit/blob/main/README.de.md "Deutsch")

Ich bin Senior AI Engineer und Forscher in Ho-Chi-Minh-Stadt. Ich arbeite an Computer Vision und multimodalen Systemen: Ich animiere 3D-Gesichter anhand von Sprache und erkenne Fahrzeugschäden auf Fotos.

[Portfolio](https://christopherohit.github.io/portfolio/) · [Kaggle](https://www.kaggle.com/hendrichscullen) · [LinkedIn](https://www.linkedin.com/in/nhanht/)

## Projekte

**[Hybrid-3DGS](https://christopherohit.github.io/Hybrid-3DGS/)** — Ein 3D-Gesicht, das sich passend zur Sprache bewegt. [Code](https://github.com/christopherohit/Hybrid-3DGS)

**[VehiDE](https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection)** — Fahrzeugfotos mit markierten Schäden zum Trainieren von Erkennungsmodellen. [Publikation](https://doi.org/10.1109/KSE59128.2023.10299490) · [Code](https://github.com/christopherohit/CarInspectionDamage)

**[Kaggle research lab](https://github.com/christopherohit/kaggle-grandmaster-lab)** — Baseline-Notebooks für Kaggle mit den zugehörigen Datensätzen.

## Meine Open-Source-Beiträge

Zwei Änderungen, die bereits übernommen wurden:

- **[Basalt](https://github.com/jesdga95/basalt/pull/2660):** Die Verbindungsüberwachung fragte den Socket ständig ab. Im Test sank ihre Last von einem vollen CPU-Kern auf 0,1 % eines Kerns.
- **[LongVT](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28):** Ich korrigierte das CharXiv-Feld für die Antwortanweisung. Abgesehen von Leerraum stimmten danach alle 1.000 Validierungsprompts mit der Referenz überein, zuvor nur 234.

[Öffentliche Pull Requests für andere Projekte](https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit&type=pullrequests) · Stand 24.12.2026: **39 eingereichte PRs für 30 Projekte** (8 übernommen, 28 offen, 3 ohne Merge geschlossen).

Offene PRs sind Vorschläge, keine bereits übernommenen Änderungen. Die Messwerte gelten für den jeweiligen Patch unter den verlinkten Testbedingungen, nicht für das gesamte Projekt. Status-Badges beziehen ihre Daten von GitHub und können zwischengespeichert sein; ein Klick zeigt den aktuellen Stand.

<details>
<summary><strong>LLM-Inferenz, Betrieb und Modellkonvertierung</strong></summary>

<details>
<summary>Basalt · 6 PRs</summary>

[jesdga95/basalt](https://github.com/jesdga95/basalt)

- [![PR #2642 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2642?style=flat-square&label=%232642)](https://github.com/jesdga95/basalt/pull/2642) Die Konsole zeichnete auch in inaktiven Tabs weiter. Seit Zeichnen und Animationen dort pausieren, stieg der Speicherbedarf im Test über 200 Updates um 4,8 statt 886,2 MB.
- [![PR #2660 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2660?style=flat-square&label=%232660)](https://github.com/jesdga95/basalt/pull/2660) Bei ungelesenen Socket-Daten lief die Verbindungsüberwachung in einer Schleife. Mit Selector und Warteintervallen sank die Last eines CPU-Kerns im Ein-Sekunden-Test von 100 % auf 0,1 %.
- [![PR #2760 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2760?style=flat-square&label=%232760)](https://github.com/jesdga95/basalt/pull/2760) Bei breiten BF16/Q8-Fenstern verhinderte die alte Aufteilung das Vorladen der Aktivierungen. Vier Warps teilen sich nun die Spalten. Mit Vorladen war der Kernel bei 14 getesteten Formen 1,17- bis 2,56-mal so schnell, bei bitgleicher Ausgabe.
- [![PR #4307 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4307?style=flat-square&label=%234307)](https://github.com/jesdga95/basalt/pull/4307) Quantisierte Gewichte wurden mehrfach dekodiert. Mit AVX-512 nutzen mehrere Token denselben dekodierten Block. Bei vier Slots stieg der Gesamtdurchsatz im CPU-lastigen Qwen-Test um 6,56 %, bei identischen Ausgabetoken.
- [![PR #4311 (offener Entwurf, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4311?style=flat-square&label=%234311)](https://github.com/jesdga95/basalt/pull/4311) Diesen Folgepatch habe ich als Entwurf eingereicht. Der AVX-512-Pfad aus [#4307](https://github.com/jesdga95/basalt/pull/4307) setzt VBMI voraus. Dieser Folgepatch ergänzt eine Variante ohne VBMI. Alle sechs Quantisierungsformate lieferten im direkten Test auf einer VBMI-fähigen CPU bitgleiche Ergebnisse; eine End-to-End-Messung auf Hardware ohne VBMI steht noch aus.
- [![PR #4003 (ohne Merge geschlossen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4003?style=flat-square&label=%234003)](https://github.com/jesdga95/basalt/pull/4003) Erste Fassung der AVX-512-Änderung. Nach einem Rebase durch [#4307](https://github.com/jesdga95/basalt/pull/4307) ersetzt; das ist keine zweite Optimierung.

</details>

**[vLLM](https://github.com/vllm-project/vllm)**

- [![PR #74081 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/vllm-project/vllm/74081?style=flat-square&label=%2374081)](https://github.com/vllm-project/vllm/pull/74081) Die LoRA-Zuordnungsdaten erforderten mehrere Transfers vom Host zur GPU. Ein gebündelter Upload über UVA verkürzte diesen Schritt bei 8.192 Token ohne konkurrierende Transfers von 0,912 auf 0,205 ms, nicht die gesamte Anfrage.

**[SGLang](https://github.com/sgl-project/sglang)**

- [![PR #57757 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/sgl-project/sglang/57757?style=flat-square&label=%2357757)](https://github.com/sgl-project/sglang/pull/57757) Die Umsortierung des KV-Caches setzte gültige Slot-Indizes und ein festes Speicherlayout voraus. Ich ergänzte die Behandlung von Grenzen und Speicherlayouts; neun GPU-Tests und drei Untertests bestanden.

**[PEFT](https://github.com/huggingface/peft)**

- [![PR #4330 (ohne Merge geschlossen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/huggingface/peft/4330?style=flat-square&label=%234330)](https://github.com/huggingface/peft/pull/4330) Bei der Konvertierung für Transformers v5 enthielten im Qwen2-VL-Test alle fünf `lora_B`-Gewichtstensoren nur Nullen. Mit der Konvertierungstabelle des Modells und den tatsächlichen Zielschlüsseln enthielten alle fünf wieder von null verschiedene Gewichte. Das Projekt wählte stattdessen [#4333](https://github.com/huggingface/peft/pull/4333).

**[Core ML Tools](https://github.com/apple/coremltools)**

- [![PR #2967 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/apple/coremltools/2967?style=flat-square&label=%232967)](https://github.com/apple/coremltools/pull/2967) Bei der Dekompression einer Vektor-LUT entstand ein großes Zwischenarray. Der direkte Blockzugriff verkürzte den synthetischen CPU-Konvertierungstest von 5,000 auf 1,974 ms; die erfasste Speicherspitze sank von 37,32 auf 2,20 MiB.

**[Stream2LLM](https://github.com/rajveerb/stream2llm)**

- [![PR #3 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/rajveerb/stream2llm/3?style=flat-square&label=%233)](https://github.com/rajveerb/stream2llm/pull/3) Der Scheduler-Benchmark konnte ohne Messwerte im Log Erfolg melden. Mein Vorschlag beendet solche Läufe mit Fehlercode 2; sechs gültige Kontrollfälle verhielten sich unverändert.

**[CyberVerse](https://github.com/dsd2077/CyberVerse)**

- [![PR #64 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dsd2077/CyberVerse/64?style=flat-square&label=%2364)](https://github.com/dsd2077/CyberVerse/pull/64) Der LiteLLM-Adapter übergab Bilddaten in einem Format, das die API nicht akzeptierte. Ich stellte auf das vorgesehene multimodale Nachrichtenformat um; alle 21 Tests bestanden.

</details>

<details>
<summary><strong>Computer Vision, Video und 3D</strong></summary>

<details>
<summary>LongVT · 5 PRs</summary>

[EvolvingLMMs-Lab/LongVT](https://github.com/EvolvingLMMs-Lab/LongVT)

- [![PR #28 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/28?style=flat-square&label=%2328)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) Bei CharXiv wurde der Prompt anhand des Autorentyps statt des erwarteten Antworttyps gewählt. Nach dem Feldwechsel stimmten 1.000 von 1.000 Prompts bis auf Leerraum mit der Referenz überein, zuvor 234. Das ist keine Messung der Modellgüte.
- [![PR #29 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/29?style=flat-square&label=%2329)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) Video-MME konnte Untertitel für `.MP4` und `.mkv` verlieren. Ich glich die Untertitelsuche an die Videosuche an und prüfte die Änderung mit vier gezielten Tests.
- [![PR #30 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/30?style=flat-square&label=%2330)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) Endeten Aufträge in anderer Reihenfolge, konnten Szenenzeiten beim falschen Video landen. Mit einer Zuordnung jedes Auftrags zu seiner Eingabe stimmten 24 von 24 Ergebnissen mit Einzelläufen überein, zuvor 5.
- [![PR #31 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/31?style=flat-square&label=%2331)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) Die CPU-Szenenerkennung lud unbenutzte Bibliotheken für Bildbeschreibungen. Spätere Imports senkten die Laufzeit beim Zwei-Minuten-Clip von 23,10 auf 4,63 s und den maximalen RSS von 320 auf 81 MiB.
- [![PR #32 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/32?style=flat-square&label=%2332)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) Die Vorbereitung von Bildern für Video-QA startete viele FFmpeg-Prozesse. Gebündelte, kompatible JPEG-Zugriffe senkten die Vorbereitung bei einem 21-Sekunden-Clip von 17,75 auf 3,95 s; alle 213 JPEGs blieben bytegleich.

</details>

**[InsTaG](https://github.com/Fictionarry/InsTaG)**

- [![PR #20 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Fictionarry/InsTaG/20?style=flat-square&label=%2320)](https://github.com/Fictionarry/InsTaG/pull/20) Ohne Begrenzung der Ansichten schnitt der Lader den letzten Frame ab. Ich behielt ihn bei und prüfte die Zuordnung von Frames zu AU25; alle sechs CPU-Ladertests bestanden.

**[docTR](https://github.com/mindee/doctr)**

- [![PR #2287 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/mindee/doctr/2287?style=flat-square&label=%232287)](https://github.com/mindee/doctr/pull/2287) Beim Zusammenfassen achsenparalleler Boxen in ein gedrehtes Rechteck konnten Ecken fehlen. Ich berücksichtigte alle vier Ecken jeder Box; die drei Fehlerfälle und damit alle elf Tests bestanden.

**[DAP-MAE](https://github.com/CVI-SZU/DAP-MAE)**

- [![PR #4 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/CVI-SZU/DAP-MAE/4?style=flat-square&label=%234)](https://github.com/CVI-SZU/DAP-MAE/pull/4) Bei einer Punktwolke aus identischen Punkten führte die Normalisierung zur Division durch null. Die Sonderbehandlung für Radius null beseitigte alle 30 Fehler in 60 Fällen; reguläre Beispiele blieben unverändert.

**[GDNet](https://github.com/Ian0926/GDNet)**

- [![PR #2 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Ian0926/GDNet/2?style=flat-square&label=%232)](https://github.com/Ian0926/GDNet/pull/2) Trainingsausschnitte niedriger und hoher Auflösung konnten versetzt sein. Ich koppelte die Startkoordinaten an dasselbe Skalierungsraster; bei je 256 Seeds für ×2, ×4 und ×8 gab es keinen Versatz mehr.

**[HICom](https://github.com/lntzm/HICom)**

- [![PR #5 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lntzm/HICom/5?style=flat-square&label=%235)](https://github.com/lntzm/HICom/pull/5) Die Video-MME-Auswertung behielt nur ein Element pro Batch. Die Verarbeitung des ganzen Batches erfasste bei Batchgröße acht 900 statt 113 Videos. Das misst die Abdeckung, nicht die Modellqualität.

**[OpenOCR](https://github.com/Topdu/OpenOCR)**

- [![PR #232 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Topdu/OpenOCR/232?style=flat-square&label=%23232)](https://github.com/Topdu/OpenOCR/pull/232) Die Detektionsauswertung baute bereits geprüfte Polygone mehrfach auf. Ihre Wiederverwendung senkte DetMetric bei zehn annotierten Szenen mit 94 synthetischen Vorhersagen von 85,53 auf 26,95 ms, bei gleichen Ergebnissen.

**[SDST](https://github.com/davidpujol/SDST)**

- [![PR #3 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/davidpujol/SDST/3?style=flat-square&label=%233)](https://github.com/davidpujol/SDST/pull/3) Bei der Suche nach einem einzelnen Zeitfenster berechnete die Auswertung Überlappungen mehrfach. Einmalige IoU-Berechnung und der Rang des ersten Treffers machten sie bei 3.720 Anfragen mit synthetischen Vorhersagen 2,56- bis 2,76-mal so schnell; die Ergebnisse blieben gleich.

**[NVIDIA Video Search and Summarization](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization)**

- [![PR #2904 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/NVIDIA-AI-Blueprints/video-search-and-summarization/2904?style=flat-square&label=%232904)](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) Ein Alarm konnte eine Sensor-ID als Stream-ID zwischenspeichern. Ich prüfe die aufgelöste Stream-ID vor dem Speichern; sechs Tests decken die Suche ab.

</details>

<details>
<summary><strong>Sprache, Audio und Retrieval</strong></summary>

**[Underthesea](https://github.com/undertheseanlp/underthesea)**

- [![PR #1134 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/undertheseanlp/underthesea/1134?style=flat-square&label=%231134)](https://github.com/undertheseanlp/underthesea/pull/1134) Die vietnamesische Wortsegmentierung ohne Tagging baute ungenutzte Tag-Wörterbücher auf. Ohne diese Arbeit sank die CPU-Zeit des öffentlichen Tokenizers von 71,17 auf 68,17 ms; 2.624 Vergleichsfälle stimmten überein.

**[pyroomacoustics](https://github.com/LCAV/pyroomacoustics)**

- [![PR #518 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/LCAV/pyroomacoustics/518?style=flat-square&label=%23518)](https://github.com/LCAV/pyroomacoustics/pull/518) Die Echobewertung mit skalaren Grenzen erzeugte eine dichte Maske. Sortierte Intervalle senkten die reine Auswertungszeit bei simulierten 44,1-kHz-Daten von 202,389 auf 36,230 ms; die Simulation selbst ist nicht eingerechnet.

**[Lhotse](https://github.com/lhotse-speech/lhotse)**

- [![PR #1701 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhotse-speech/lhotse/1701?style=flat-square&label=%231701)](https://github.com/lhotse-speech/lhotse/pull/1701) Eine Annotation, die exakt am Aufnahmeende begann, konnte das Kürzen ohne gültige Dauer überstehen. Ich verwarf Annotationen ohne Überlappung; drei CLI-Regressionstests bestanden.

**[Silero VAD](https://github.com/snakers4/silero-vad)**

- [![PR #844 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/snakers4/silero-vad/844?style=flat-square&label=%23844)](https://github.com/snakers4/silero-vad/pull/844) Eine strikte Schwelle verwarf auch Sprachsegmente, die genau die Mindestdauer erreichten. Mit inklusiver Grenze blieben diese Segmente erhalten; alle 21 Tests bestanden.

**[Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag)**

- [![PR #1 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Continuum-AI-Corp/spoken-multihop-rag/1?style=flat-square&label=%231)](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) Die Wortfehlerrate benötigte eine vollständige Editierdistanzmatrix. Mit fortlaufend wiederverwendeten Zeilen sanken Auswertung und Bericht auf der CPU von 713,03 auf 495,75 ms; alle 11.996 Ausgaben stimmten überein.

**[Utility-MRAG](https://github.com/Hcnaeg/utility-mrag)**

- [![PR #1 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Hcnaeg/utility-mrag/1?style=flat-square&label=%231)](https://github.com/Hcnaeg/utility-mrag/pull/1) Bei der Textnormalisierung für die Offline-Auswertung von Visual-RAG wurde die Satzzeichenmenge für jedes einzelne Zeichen neu aufgebaut. Eine gemeinsame Menge verkürzte einen Lauf einschließlich Startzeit von 448,25 auf 114,24 ms, bei identischem JSON.

</details>

<details>
<summary><strong>Wissenschaftliches Rechnen, Zeitreihen und ML-Werkzeuge</strong></summary>

**[TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse)**

- [![PR #2 (übernommen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/ZhiningLiu1998/TimeFuse/2?style=flat-square&label=%232)](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) Mehrere Prognosemetriken berechneten dieselben Residuen erneut. Mit gemeinsam genutzten Residuen sank die Auswertung von 2.785 ETTh1-Fenstern von 14,668 auf 7,404 ms; alle fünf Kennzahlen blieben gleich.

**[XGBoost](https://github.com/dmlc/xgboost)**

- [![PR #13006 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dmlc/xgboost/13006?style=flat-square&label=%2313006)](https://github.com/dmlc/xgboost/pull/13006) Numerische pandas-Spalten mit einem einzelnen Arrow-Chunk wurden kopiert. Der direkte Zugriff senkte den Aufbau der DMatrix für eine synthetische Tabelle mit 100.000 × 64 Werten von 138,30 auf 89,89 ms; die Vorhersagen stimmten überein.

**[SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework)**

- [![PR #1 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/xswzaqnjimko/SENDAI_framework/1?style=flat-square&label=%231)](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) Die Berechnung von Moran’s I lief elementweise. Blockverarbeitung bei unveränderter Summationsreihenfolge verkürzte die NDVI-Auswertung für den Westen der USA von 497,236 auf 18,327 ms; alle 44 Vergleichspaare waren identisch.

**[TSFEL](https://github.com/fraunhoferportugal/tsfel)**

- [![PR #216 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/fraunhoferportugal/tsfel/216?style=flat-square&label=%23216)](https://github.com/fraunhoferportugal/tsfel/pull/216) Bei Fenstern mit ein oder zwei Werten war die Entropie falsch. Mit einem Sonderfall für Einzelwerte und der regulären Formel für zwei Werte stimmten alle 3.631 Referenzfälle überein.

**[MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium)**

- [![PR #201 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Farama-Foundation/MO-Gymnasium/201?style=flat-square&label=%23201)](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) Jeder Schritt erzeugte ein Array aus identischen Diskontfaktoren. Broadcasting des Skalars senkte die mediane Schrittzeit in drei Umgebungen um etwa 11–13 %; außer der Laufzeit blieben die erfassten Ergebnisse gleich.

**[RelBench](https://github.com/stanford-star/relbench)**

- [![PR #448 (ohne Merge geschlossen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/stanford-star/relbench/448?style=flat-square&label=%23448)](https://github.com/stanford-star/relbench/pull/448) Für kurze Listen ganzzahliger Empfehlungen ersetzte ich die wiederholte Vorbereitung von Mitgliedschaftstests durch direkte Vergleiche. Das senkte die CPU-Zeit bei 74.575 Zeilen mit synthetischen Top-12-Vorhersagen von 522,057 auf 145,919 ms, bei identischer MAP. Der Maintainer hielt die Änderung nicht für nötig.

**[Branches](https://github.com/Chaoukia/branches)**

- [![PR #5 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Chaoukia/branches/5?style=flat-square&label=%235)](https://github.com/Chaoukia/branches/pull/5) Die Suche prüfte ihr Zeitlimit nur bei einer Fortschrittsmeldung. Ein unabhängiger Zeitcheck erhielt den kooperativen Abbruch auch ohne Logging; sechs zuvor fehlschlagende Fälle bestanden.

</details>

<details>
<summary><strong>Entwicklungswerkzeuge</strong></summary>

**[CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar)**

- [![PR #5 (offen, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhofer/CS50_Rails_Seminar/5?style=flat-square&label=%235)](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) Dem Seminarprojekt fehlte eine Gitpod-Konfiguration. Ich schlug einen Workspace vor, mit dem Mitwirkende das Projekt ohne vorherige lokale Einrichtung öffnen könnten.

</details>

## KI auf Vietnamesisch lernen

[AI4E](https://christopherohit.github.io/ai4e/) verbindet Erklärungen mit interaktiven Experimenten, die direkt im Browser laufen.

[Zuletzt aktualisierte Repositorys](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
