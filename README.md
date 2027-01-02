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

### Highlights (Merged)

| Project | Before | What I did | Result |
| :--- | :--- | :--- | :--- |
| [Basalt #5984](https://github.com/jesdga95/basalt/pull/5984) | A sampling-bias guard blocked prompt-lookup decoding even when no random drafts were drawn, nearly halving Mistral 5 Nano decode speed. | Tracked whether drafts were actually drawn (`last_drafts_drawn()`) and narrowed `lookup_needs_guard()` so deterministic or undrawn runs keep prompt-lookup while retaining the bias guard. | Maintainer RTX 5090 ABBA: text **256.3 → 490.3 tok/s**, tool **252.8 → 304.7 tok/s** with matching replies; independent Windows RTX 5090 check: copy text **512 → 863 tok/s**, tool **543 → 680 tok/s**; all CI green. |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | When unread bytes stayed in a client socket buffer during generation, the disconnect watcher (`_watch_client`) busy-looped and pegged a full CPU core. | Switched disconnect monitoring to `selectors` and backed off briefly on `wake_r` when unread bytes are peeked without consuming them. | Disconnect-watcher CPU load dropped **100% → 0.1%** of one core in the 1-second test. |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Wide-window (`T = 33..64`) BF16 and Q8 `window_gemm` CUDA kernels only used 2 column warps (8 warps/block), under-utilizing GPU parallelism. | Split the wide-window BF16/Q8 kernels across 4 column warps (`NT=2, CS=4`, 16 warps/block) and updated the kernel specs. | **1.17–2.56× faster** across 14 benchmarked shapes with bit-identical output. |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | When a multi-batch submission threw partway through, already-submitted worker jobs kept running after the caller unwound, risking use-after-free crashes. | Waited for all already-submitted futures in `ReplicaPool::post_examples` and batch result collectors before rethrowing the exception. | Eliminated worker use-after-free crashes; **37** CI checks passed (1 skipped). |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | The CharXiv prompt builder read the question-author field instead of the answer-type field, instructing models to return a number when a text label was expected. | Switched instruction selection to `reasoning_a_type` while keeping evaluation grading unchanged. | Exact matches against the official CharXiv prompt builder jumped **234 → 1,000 / 1,000**. |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | CPU scene detection eagerly imported `qwen_vl_utils` (initializing PyTorch) at startup even though only caption preprocessing uses `fetch_video`. | Deferred the `qwen_vl_utils` import into `process_video` so CPU scene detection skips PyTorch initialization. | Wall time fell **23.1 → 4.6 s** and parent peak RSS fell **320 → 81 MiB** (2-clip warm run: **11.02 → 2.01 s**, **317 → 77 MiB**). |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Five shader codegen backends (`metal`, `directx`, `slang`, `wgsl`, `mojo`) silently emitted undeclared `__`-prefixed calls instead of rejecting unknown reserved names. | Added undeclared `__`-prefixed call validation across all 5 backends to match OpenGL, SPIR-V, and Rust behavior. | Invalid reserved calls are refused cleanly across all 5 backends; **727** tests and full Corpus CI pass. |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Mixing straight and rotated boxes passed only 2 diagonal corners for straight boxes to the minimum-area rectangle, clipping part of the box. | Expanded two-point straight boxes to all 4 corners before computing the rotated enclosing rectangle. | Targeted geometry tests improved **8/11 → 11/11** passing. |

<sub>Numbers come from the tests and benchmarks in each PR. 🟡 Open = still under review.</sub>

### All contributions

<details>
<summary><strong>LLM inference & serving</strong> · 10 projects · 16 PRs · 7 merged</summary>

| Project | PR | Before · What I did · Result | Status |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | **Before:** Hidden console tabs kept redrawing and restarting up to 576 SVG CSS transitions. **Fix:** Paused redraws and Experts map transitions while `document.hidden` is true. **Result:** Background memory growth dropped **886 MB → 4.8 MB**. | ✅ Merged |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | **Before:** `_watch_client` busy-spun on unread socket bytes during generation. **Fix:** Switched to `selectors` with a brief backoff on `wake_r` without consuming unread bytes. **Result:** CPU load dropped **100% → 0.1%** of one core. | ✅ Merged |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | **Before:** Wide-window (`T = 33..64`) BF16/Q8 CUDA kernels used only 2 column warps (8 warps/block). **Fix:** Split `window_gemm` k8 across 4 column warps (16 warps/block). **Result:** **1.17–2.56× faster** across 14 shapes, bit-identical output. | ✅ Merged |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | **Before:** On AVX-512 CPUs, K-quant and `IQ4_XS` expert tiers fell back to AVX2 or single-token dots that re-decoded weights per token. **Fix:** Added AVX-512 multi-token rows decoding quantized weights once across multiple tokens. **Result:** **1.8–2.5%** less CPU time with identical output. | ✅ Merged |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | **Before:** The sampling-bias guard disabled prompt-lookup even when drafts were deterministic or never drawn, cutting decode speed in half. **Fix:** Added `ModelSession::last_drafts_drawn()` and narrowed `SuffixDrafter::lookup_needs_guard()` while retaining the bias guard. **Result:** Maintainer RTX 5090 ABBA: text **256.3 → 490.3 tok/s**, tool **252.8 → 304.7 tok/s**; independent Windows check: copy text **512 → 863 tok/s**, tool **543 → 680 tok/s**; CI green. | ✅ Merged |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | **Before:** Throwing partway through a synchronous multi-batch call left submitted worker jobs running after stack unwind (use-after-free). **Fix:** Waited for already-submitted futures before propagating exceptions. **Result:** **37** CI checks passed (1 skipped). | ✅ Merged |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | **Before:** `LiteLLMPlugin` forwarded CyberVerse's raw `bytes` image dicts directly to `litellm.acompletion()`, failing JSON serialization. **Fix:** Formatted multimodal image messages into OpenAI/LiteLLM data-URL parts before calling `acompletion()`. **Result:** **21/21** tests pass. | ✅ Merged |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | **Before:** After a load spike, `PrefixCacheAffinityRouter` kept rotating requests across all duplicate prefix copies, keeping prefill high. **Fix:** Preferred the most recently accessed replica on tied prefix matches (ignoring sub-block suffix overlap `<= 64` chars). **Result:** 51/51 `PrefixTree` tests pass; standalone simulation cut post-burst prefill **8.0–8.2×** (`617k/640k → 76.8k/78.4k` tokens, `1.00` replica/doc); DCO green. | 🟡 Open |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | **Before:** A malformed JSON literal caused the function parser to skip the opening `{` of the next valid tool call. **Fix:** Preserved the opening brace when recovering from broken JSON. **Result:** **273** tests pass; bug confirmed by maintainer bot, DCO green. | 🟡 Open |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | **Before:** User text containing a thinking start token could accidentally trigger reasoning mode. **Fix:** Restricted trailing thinking-token detection to rendered prompts. **Result:** **173** tests pass; bug confirmed by maintainer bot, DCO green. | 🟡 Open |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | **Before:** Ollama-compatible `/api/chat` dropped `tools` and omitted `tool_calls` in responses. **Fix:** Forwarded tools and returned `tool_calls` on `/api/chat`. **Result:** **65** tests pass; bug confirmed by maintainer bot, DCO green. | 🟡 Open |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | **Before:** API keys had to be passed via CLI argv or env vars. **Fix:** Added `--api-key-file` with open-permission warnings. **Result:** Local tests pass; CI awaiting maintainer approval. | 🟡 Open |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | **Before:** LoRA mapping metadata was uploaded in separate steps. **Fix:** Fused UVA upload into a single kernel. **Result:** Component latency **0.91 → 0.21 ms**; matched 8K offload E2E flat (`±0.5%`, `15–30%` step trigger rate). | 🟡 Open |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | **Before:** `shuffle_5d_cache` lacked negative-slot guards, int64 offset protection, and single-KV-head constexpr handling. **Fix:** Added bounds, int64 offset, and layout checks with regression tests. | 🟡 Open |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | **Before:** Vector LUT decompression allocated a large temporary array. **Fix:** Used direct block lookup. **Result:** Time **5.0 → 2.0 ms**, memory **37 → 2.2 MiB**. | 🟡 Open |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | **Before:** Scheduler benchmark reported success even when no log observations were recorded. **Fix:** Failed the benchmark explicitly when no data is logged. | 🟡 Open |

</details>

<details>
<summary><strong>Computer vision, video & 3D</strong> · 11 projects · 16 PRs · 8 merged</summary>

| Project | PR | Before · What I did · Result | Status |
| :--- | :--- | :--- | :--- |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | **Before:** CharXiv prompts selected instructions using the question-author field instead of answer type. **Fix:** Switched prompt selection to `reasoning_a_type`. **Result:** Exact prompt matches **234 → 1,000 / 1,000**. | ✅ Merged |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | **Before:** Video-MME found `.MP4`/`.mkv` videos, but the subtitle sampler only opened lowercase `.mp4`, silently dropping subtitles. **Fix:** Shared the same path resolver for both video and subtitle sampling. **Result:** `.MP4` and `.mkv` clips preserve subtitles identically to `.mp4`. | ✅ Merged |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | **Before:** Scene-detection workers consumed futures in completion order as if submission order, mixing timestamps across videos. **Fix:** Mapped each submitted future directly to its source video in both worker pools. **Result:** Correct video attribution **5/24 → 24/24**. | ✅ Merged |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | **Before:** CPU scene detection eagerly imported `qwen_vl_utils` and initialized PyTorch even though it never calls `fetch_video`. **Fix:** Deferred the import into `process_video`. **Result:** Wall time **23.1 → 4.6 s**, memory **320 → 81 MiB**. | ✅ Merged |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | **Before:** VLM QA filtering spawned one FFmpeg process per JPEG frame. **Fix:** Batched up to 8 seeks per FFmpeg call on normalized crops with safe single-seek fallback. **Result:** Extraction time **17.8 → 4.0 s**, identical JPEG images. | ✅ Merged |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | **Before:** Merging straight and rotated boxes passed only 2 diagonal corners for straight boxes, clipping corners in the rotated enclosure. **Fix:** Expanded two-point straight boxes to all 4 corners before enclosing. **Result:** Geometry tests **8/11 → 11/11** pass. | ✅ Merged |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | **Before:** ModelNet loaders divided centered point clouds by radius unconditionally, producing `NaN`/`Inf` when all points coincided (radius 0). **Fix:** Skipped rescaling when computed radius is zero across all 3 loaders. **Result:** Synthetic subcase failures **30 → 0** (60/60 pass). | ✅ Merged |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | **Before:** `seed_demo.py` crashed with a `TypeError` on HTTP 401/403 or non-list avatar responses instead of showing the actual error. **Fix:** Validated HTTP status and response shape in `seed_demo.py` and added 7 unit tests in `test_seed_demo.py`. **Result:** All active CI jobs (Backend Lint, Backend Tests, Backend Audit, Deployment Config, Docker Build) passed and PR merged. | ✅ Merged |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | **Before:** `_resolve_stream_id` could cache a sensor ID as a stream ID. **Fix:** Prevented caching sensor IDs in the stream-ID cache. | 🟡 Open |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | **Before:** Setting `KAFKA_ENABLED=false` did not disable Kafka message/error buses in RT-VLM. **Fix:** Honored `KAFKA_ENABLED=false` for both Kafka buses (leaving Redis unchanged), forwarded it in standalone Compose, and synced docs. **Result:** 9/9 extracted cases pass; Greptile **5/5** (0 findings); CI awaiting maintainer approval. | 🟡 Open |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | **Before:** Disabling the view cap dropped the last frame. **Fix:** Preserved the final frame when the view cap is off. | 🟡 Open |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | **Before:** Low- and high-resolution training crops could drift out of alignment. **Fix:** Kept both crop coordinates synchronized. **Result:** **0** misalignments across 768 runs. | 🟡 Open |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | **Before:** Video-MME evaluation processed only one item per batch when batch size > 1. **Fix:** Evaluated every sample in the batch. **Result:** Evaluated videos **113 → 900**. | 🟡 Open |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | **Before:** Detection evaluation re-validated polygons repeatedly. **Fix:** Reused already-validated polygons. **Result:** **85.5 → 27.0 ms**, identical scores. | 🟡 Open |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | **Before:** Single-window average precision recomputed interval overlaps redundantly. **Fix:** Computed overlaps once. **Result:** **2.6–2.8× faster**, identical results. | 🟡 Open |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | **Before:** Lessons with duplicate titles collided when marked complete by title. **Fix:** Tracked completion by lesson index. **Result:** Regression fixture verified locally. | 🟡 Open |

</details>

<details>
<summary><strong>Speech, language & retrieval</strong> · 6 projects · 6 PRs · 2 merged</summary>

| Project | PR | Before · What I did · Result | Status |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | **Before:** Untagged `word_tokenize` built a match list and extracted a tag dictionary for every token, then discarded the tags. **Fix:** Read matched tokens directly from the regex iterator for untagged calls while keeping tagged calls unchanged. **Result:** CPU time **71.2 → 68.2 ms** on 4 bundled Vietnamese texts. | ✅ Merged |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | **Before:** `sweeping_echo_measure` allocated a dense time-frequency mask for every slope. **Fix:** Located frequency ranges directly in sorted bins for scalar bounds while preserving frame order. **Result:** Median CPU scoring time **202 → 36 ms** with identical scores. | ✅ Merged |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | **Before:** Trimming could leave supervisions starting at or past the recording end. **Fix:** Dropped out-of-bounds supervisions after trimming. | 🟡 Open |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | **Before:** Strict inequality dropped speech segments whose duration equaled the minimum threshold. **Fix:** Kept segments meeting the minimum length exactly. | 🟡 Open |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | **Before:** WER scoring allocated full 2D edit-distance matrices. **Fix:** Used rolling edit-distance rows. **Result:** **713 → 496 ms**, identical results. | 🟡 Open |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | **Before:** Offline Visual-RAG scoring rebuilt the punctuation set repeatedly. **Fix:** Reused a single punctuation set. **Result:** **448 → 114 ms**, identical output. | 🟡 Open |

</details>

<details>
<summary><strong>Scientific computing & ML tools</strong> · 7 projects · 7 PRs · 1 merged</summary>

| Project | PR | Before · What I did · Result | Status |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | **Before:** `metric()` recomputed residuals, MSE, and relative errors separately for each forecast metric. **Fix:** Shared intermediate arrays inside the combined scorer while keeping helper APIs and order unchanged. **Result:** ETTh1 CPU scoring dropped **14.7 → 7.4 ms**. | ✅ Merged |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | **Before:** Single-chunk pandas Arrow numeric columns were copied unnecessarily. **Fix:** Skipped the redundant copy. **Result:** **138 → 90 ms**. | 🟡 Open |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | **Before:** Moran's I computation ran unblocked over large arrays. **Fix:** Computed Moran's I in blocks preserving accumulation order. **Result:** **497 → 18 ms**, exact match. | 🟡 Open |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | **Before:** Entropy failed or misbehaved on 1- and 2-sample windows. **Fix:** Handled 1- and 2-sample windows explicitly. | 🟡 Open |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | **Before:** Scalar episode discounts allocated a new array on every environment step. **Fix:** Reused scalar discount handling. **Result:** Steps **~11–13% faster**. | 🟡 Open |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | **Before:** Search time limits were only checked when progress logging was enabled. **Fix:** Checked the time limit independently of logging. | 🟡 Open |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | **Before:** Substring matching caused false `STOPPED` detections in the agriculture demo. **Fix:** Tightened status matching. **Result:** 13/13 regression cases pass locally; CI awaiting approval. | 🟡 Open |

</details>

<details>
<summary><strong>Developer tooling</strong> · 3 projects · 3 PRs · 2 merged</summary>

| Project | PR | Before · What I did · Result | Status |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | **Before:** `metal`, `directx`, `slang`, `wgsl`, and `mojo` backends silently emitted undeclared `__`-prefixed calls instead of failing like OpenGL/SPIR-V/Rust. **Fix:** Added reserved-prefix validation in all 5 backends. **Result:** **727** tests and full Corpus CI pass. | ✅ Merged |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | **Before:** `scripts/check_docs.py` checked documented flags via plain substring search, letting invalid prefixes like `--no` match `--no-voice`. **Fix:** Extracted whole long-option names via regex (`extract_help_flags`) and matched full flag names. **Result:** Stubbed regression checks and CI pass. | ✅ Merged |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | **Before:** Project lacked a one-click cloud dev environment. **Fix:** Added Gitpod configuration. | 🟡 Open |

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
