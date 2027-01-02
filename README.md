# Hi, I'm Nhan

[EN](https://github.com/christopherohit/christopherohit/blob/main/README.md "English") | [VI](https://github.com/christopherohit/christopherohit/blob/main/README.vi.md "Tiếng Việt") | [GE](https://github.com/christopherohit/christopherohit/blob/main/README.de.md "Deutsch")

I'm a senior AI engineer and researcher based in Ho Chi Minh City. I work on computer vision and multimodal systems, from animating 3D faces with speech to spotting vehicle damage in photos.

[Portfolio](https://christopherohit.github.io/portfolio/) · [Kaggle](https://www.kaggle.com/hendrichscullen) · [LinkedIn](https://www.linkedin.com/in/nhanht/) · [Google Scholar](https://scholar.google.com/citations?user=N6YqBnUAAAAJ&hl=en&oi=ao)

## Projects

**[Hybrid-3DGS](https://christopherohit.github.io/Hybrid-3DGS/)** — A 3D face that moves with speech. [Code](https://github.com/christopherohit/Hybrid-3DGS)

**[VehiDE](https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection)** — Vehicle photos and damage annotations for training detection models. [Paper](https://doi.org/10.1109/KSE59128.2023.10299490) · [Code](https://github.com/christopherohit/CarInspectionDamage)

**[Kaggle research lab](https://github.com/christopherohit/kaggle-grandmaster-lab)** — Baseline notebooks and their corresponding datasets.

## What I’ve contributed

<p align="center">
  <strong>48</strong> pull requests &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Amerged&type=pullrequests"><strong>20</strong> merged</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Aopen&type=pullrequests"><strong>28</strong> open</a> &nbsp;·&nbsp;
  <strong>37</strong> projects
</p>
<p align="center"><sub>Updated 2 Jan 2027</sub></p>

### Highlights

| Project | What I fixed | Result |
| :--- | :--- | :--- |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | Stopped a background check from spinning the CPU | CPU **100% → 0.1%** |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Faster BF16/Q8 GPU kernels | **1.17–2.56×** faster |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Fixed a crash when a batch job fails | **37** checks passed, 1 skipped |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Fixed CharXiv prompts | **234 → 1,000** of 1,000 match |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Faster scene detection on CPU | **23.1 → 4.6 s** |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Blocked invalid shader code in 5 backends | **727** tests pass |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Fixed rotated box corners | tests **8/11 → 11/11** |

<sub>Numbers come from the tests in each PR. 🟡 Open = still under review.</sub>

### All contributions

<details>
<summary><strong>LLM inference & serving</strong> · 10 projects · 16 PRs · 6 merged</summary>

| Project | PR | What it does | Status |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | Pause dashboard redraws in hidden tabs · memory growth **886 MB → 4.8 MB** | ✅ Merged |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | Stop the disconnect watcher from busy-looping · CPU **100% → 0.1%** | ✅ Merged |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | Split wide BF16/Q8 kernels across 4 warps · **1.17–2.56×** faster | ✅ Merged |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | AVX-512: decode quantized weights once for several tokens · **1.8–2.5%** less CPU time, same output | ✅ Merged |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | Allow prompt-lookup adoption for seeded or known undrawn drafts, retain sampling-bias guard · maintainer RTX 5090 seeded Mistral-5 ABBA: text **256.3 → 490.3 tok/s**, tool **252.8 → 304.7 tok/s**, matching replies; Windows independent check: copy text **512 → 863 tok/s**, tool **543 → 680**, new-test throughput within run variation; CI passed | ✅ Merged |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Wait for submitted batch jobs before propagating errors to prevent use-after-free · **37** checks passed, 1 skipped | ✅ Merged |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | Don't lose tool calls after broken JSON · **273** tests pass; DCO trailer added, CI approval pending | 🟡 Open |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | Don't switch on “thinking” mode because of user text · **173** tests pass; DCO trailer added, CI approval pending | 🟡 Open |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | Keep tool calls in the Ollama-style chat API · **65** tests pass; DCO trailer added, CI approval pending | 🟡 Open |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | Prefer recent prefix-cache replicas after load spikes · author 51 non-actor tests; standalone 4-replica simulation after burst **2.1 → 1.0 replicas/doc**, Ray actor tests pending | 🟡 Open |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | Read API keys from a file instead of args or env; warn on open permissions · CI awaiting maintainer approval | 🟡 Open |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | Upload LoRA metadata in one fused step · **0.91 → 0.21 ms** component; matched 8K offload E2E flat (`±0.5%`, `15–30%` step trigger rate) | 🟡 Open |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | Add bounds and memory-layout checks to the KV-cache shuffle | 🟡 Open |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | Decompress vector LUTs without a large temp array · **5.0 → 2.0 ms**, memory **37 → 2.2 MiB** | 🟡 Open |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | Make the benchmark fail when no data was logged instead of reporting success | 🟡 Open |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | Send images to LiteLLM in the right format · **21/21** tests pass | ✅ Merged |

</details>

<details>
<summary><strong>Computer vision, video & 3D</strong> · 11 projects · 16 PRs · 8 merged</summary>

| Project | PR | What it does | Status |
| :--- | :--- | :--- | :--- |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | Report avatar-list HTTP/auth and response-format errors instead of crashing · author tested 7 stubbed cases; final CI passed | ✅ Merged |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Use the right field for CharXiv prompts · matches **234 → 1,000** of 1,000 | ✅ Merged |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | Keep subtitles for .MP4 and .mkv videos | ✅ Merged |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | Attach scene timestamps to the right video · correct **5/24 → 24/24** | ✅ Merged |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Load heavy libraries only when needed · **23.1 → 4.6 s**, memory **320 → 81 MiB** | ✅ Merged |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | Extract JPEG frames in batches · **17.8 → 4.0 s**, identical images | ✅ Merged |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | Keep the last frame when the view cap is off | 🟡 Open |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | Keep all four corners when merging boxes · tests **8/11 → 11/11** | ✅ Merged |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | Fix divide-by-zero for clouds of identical points · failures **30 → 0** | ✅ Merged |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | Keep low- and high-res training crops aligned · **0** misalignments in 768 runs | 🟡 Open |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | Evaluate the whole batch, not just one item · **113 → 900** videos evaluated | 🟡 Open |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | Reuse already-checked polygons in evaluation · **85.5 → 27.0 ms**, same scores | 🟡 Open |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | Compute overlaps only once · **2.6–2.8×** faster, same results | 🟡 Open |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | Don't cache a sensor ID as a stream ID | 🟡 Open |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | Respect KAFKA_ENABLED=false for message/error buses; Redis unchanged · author 9/9 extracted cases pass, full suite pending; Compose/docs revised, CI approval pending | 🟡 Open |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | Fix duplicate-title lesson completion by index · author verified regression fixture; full upload not tested | 🟡 Open |

</details>

<details>
<summary><strong>Speech, language & retrieval</strong> · 6 projects · 6 PRs · 2 merged</summary>

| Project | PR | What it does | Status |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | Skip unused tagging work in tokenization · **71.2 → 68.2 ms** | ✅ Merged |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | Faster echo scoring with sorted bins · **202 → 36 ms** | ✅ Merged |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | Drop labels that fall outside the recording after trimming | 🟡 Open |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | Keep speech segments that are exactly the minimum length | 🟡 Open |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | Lighter WER scoring · **713 → 496 ms**, same results | 🟡 Open |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | Reuse one punctuation set when scoring · **448 → 114 ms**, same output | 🟡 Open |

</details>

<details>
<summary><strong>Scientific computing & ML tools</strong> · 7 projects · 7 PRs · 1 merged</summary>

| Project | PR | What it does | Status |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | Share repeated work across forecast metrics · **14.7 → 7.4 ms** | ✅ Merged |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | Skip copying single-chunk Arrow columns · **138 → 90 ms** | 🟡 Open |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | Compute Moran’s I in blocks · **497 → 18 ms**, exact match | 🟡 Open |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | Fix entropy for 1- and 2-sample windows | 🟡 Open |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | Stop building a new array every step · steps **~11–13%** faster | 🟡 Open |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | Respect the time limit even when logging is off | 🟡 Open |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | Avoid false STOPPED matches in an agriculture demo · author reports 13/13 cases; ROS2 simulation not run; CI awaits approval | 🟡 Open |

</details>

<details>
<summary><strong>Developer tooling</strong> · 3 projects · 3 PRs · 2 merged</summary>

| Project | PR | What it does | Status |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | Reject invalid reserved-name calls in 5 shader backends · **727** tests pass | ✅ Merged |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | Add a Gitpod setup so the project opens in one click | 🟡 Open |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | Check documented CLI options as whole flags · author verified stubbed regression; full CLI not run; CI passed | ✅ Merged |

</details>

## Learn AI in Vietnamese

[AI4E](https://christopherohit.github.io/ai4e/) pairs explanations with interactive experiments you can try in your browser.

<details>
<summary>Recently updated repositories</summary>

<!-- RECENT_REPOS_START -->
- [**artifact-frame-check**](https://github.com/christopherohit/artifact-frame-check) — Verify checkpoint sizes and SHA-256 digests offline and find the first mismatched frame between two video renders.
- [**labfield**](https://github.com/christopherohit/labfield) — Offline Python tools for Vietnamese speech, synchronized audio and video clips, segmentation masks and aggregate zone-crossing counts.
- [**contest-solution-atlas**](https://github.com/christopherohit/contest-solution-atlas) — Explore 301 C++ and Python contest submissions across 32 practice sets with a generated index and parallel syntax checks.
- [**mask-pair-check**](https://github.com/christopherohit/mask-pair-check) — Check PNG image and mask pairs, preserve binary labels during resizing and measure Dice overlap before segmentation training.
- [**speech-corpus-ledger**](https://github.com/christopherohit/speech-corpus-ledger) — Build speech training manifests from Common Voice TSV files and audit clip duration, duplicates and votes per speaker.
<!-- RECENT_REPOS_END -->

</details>
