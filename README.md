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
  <strong>44</strong> Pull requests &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Amerged&type=pullrequests"><strong>17</strong> Merged</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Aopen&type=pullrequests"><strong>27</strong> Open</a>
</p>

<p align="center"><sub>Across 34 external projects · 27 Dec 2026</sub></p>

**Selected work already merged**

| Project | Measured result | Details |
| :--- | :--- | :---: |
| **Basalt** | Client-disconnect monitor: CPU load fell from **100% to 0.1%** of one core in the one-second test. | [#2660](https://github.com/jesdga95/basalt/pull/2660) |
| **Basalt** | Wide-window BF16 / Q8 kernels: **1.17–2.56×** faster across 14 shapes, with bit-identical output. | [#2760](https://github.com/jesdga95/basalt/pull/2760) |
| **CTranslate2** | Batch exception safety: drains submitted worker jobs before rethrowing (**435 passed, 16 skipped, 0 failed**; all 37 CI jobs passed). | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) |
| **LongVT** | CharXiv prompt fidelity: **234 → 1,000 / 1,000** exact matches, ignoring whitespace. | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) |
| **LongVT** | CPU scene detection: deferred unused imports cut CLI time from **23.10 to 4.63 s** and peak RSS from **320 to 81 MiB**. | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) |
| **CrossTL** | Shader codegen safety: refused unlowered reserved-prefix calls across 5 backends (**727 targeted tests passed**, Corpus CI green). | [#5839](https://github.com/CrossGL/crosstl/pull/5839) |
| **docTR** | Rotated box geometry: **11 / 11** targeted tests passed after a corner-preservation fix (previously 8 / 11). | [#2287](https://github.com/mindee/doctr/pull/2287) |

<sub>Results are scoped to the tests in each linked pull request. Open PRs are proposals, not released changes. Status badges inside the sections may be cached; follow the PR link for the current state.</sub>

<details>
<summary><strong>LLM inference & serving</strong> · 11 projects · 17 PRs</summary>

<details>
<summary>Basalt · 5 PRs</summary>

[jesdga95/basalt](https://github.com/jesdga95/basalt)

- [![PR #2642 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2642?style=flat-square&label=%232642)](https://github.com/jesdga95/basalt/pull/2642) The browser console kept redrawing in a hidden tab. Pausing redraws and transitions cut memory growth over 200 updates from 886.2 MB to 4.8 MB.
- [![PR #2660 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2660?style=flat-square&label=%232660)](https://github.com/jesdga95/basalt/pull/2660) Unread socket data kept a disconnect watcher spinning. A selector with backoff cut its use of one CPU core from 100% to 0.1% in the one-second test.
- [![PR #2760 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2760?style=flat-square&label=%232760)](https://github.com/jesdga95/basalt/pull/2760) Wide BF16/Q8 kernels couldn’t prefetch activations with the old layout. Splitting the columns across four warps enabled prefetching and made the kernel 1.17–2.56× as fast on 14 shapes, with bit-identical output.
- [![PR #4307 (merged, 2026-12-26)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4307?style=flat-square&label=%234307)](https://github.com/jesdga95/basalt/pull/4307) Quantized weights were decoded repeatedly. Reusing each decoded block across tokens with AVX-512 cut per-window CPU run time by 1.8% at four slots and 2.5% at eight slots on an idle host (and raised throughput 6.56% under earlier CPU contention), with bit-identical output.
- [![PR #4311 (open, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4311?style=flat-square&label=%234311)](https://github.com/jesdga95/basalt/pull/4311) The AVX-512 path in [#4307](https://github.com/jesdga95/basalt/pull/4307) requires VBMI. This follow-up adds a VBMI-free AVX-512 path with full CI passing; all six quantization formats were bit-exact in direct tests on a VBMI-capable CPU, and an end-to-end measurement on a non-VBMI CPU is pending.

</details>

**[CTranslate2](https://github.com/OpenNMT/CTranslate2)**

- [![PR #2300 (merged, 2026-12-26)](https://img.shields.io/github/pulls/detail/state/OpenNMT/CTranslate2/2300?style=flat-square&label=%232300)](https://github.com/OpenNMT/CTranslate2/pull/2300) Synchronous batch calls could propagate an exception while submitted worker jobs were still running. Draining remaining valid futures before rethrowing prevents use-after-free; 3 new GTest regression tests, the full C++ suite (435 passed, 16 skipped, 0 failed), and all 37 CI jobs passed.

<details>
<summary>LocalAI · 3 PRs</summary>

[mudler/LocalAI](https://github.com/mudler/LocalAI)

- [![PR #14196 (open, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14196?style=flat-square&label=%2314196)](https://github.com/mudler/LocalAI/pull/14196) Malformed JSON literal prefixes could skip an opening brace and lose a tool call. Resuming at the breaking byte preserves it; the PR reports 273 Go specs passing and randomized parity over 20,000 cases.
- [![PR #14197 (open, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14197?style=flat-square&label=%2314197)](https://github.com/mudler/LocalAI/pull/14197) A thinking tag in a user message could trigger reasoning prefill. Checking only the rendered prompt suffix prevents the false trigger while preserving template behavior; the PR reports 173 reasoning specs and six configuration checks passing.
- [![PR #14206 (open, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14206?style=flat-square&label=%2314206)](https://github.com/mudler/LocalAI/pull/14206) The Ollama-compatible chat endpoint dropped tool definitions and calls. Forwarding both through request conversion and streaming/non-streaming responses preserves tool-call history; the PR reports 65 targeted tests passing.

</details>

**[GPUStack](https://github.com/gpustack/gpustack)**

- [![PR #7610 (open, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/gpustack/gpustack/7610?style=flat-square&label=%237610)](https://github.com/gpustack/gpustack/pull/7610) Deleting an API key before gateway metrics flush could drop key identity and misattribute organization usage. Emitting verified key identity at auth time (paired with [gpustack-higress-plugin#104](https://github.com/gpustack/gpustack-higress-plugin/pull/104)) preserves attribution without ingest DB lookups; all 10 CI checks passed.

**[GPUStack Higress Plugin](https://github.com/gpustack/gpustack-higress-plugin)**

- [![PR #104 (open, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/gpustack/gpustack-higress-plugin/104?style=flat-square&label=%23104)](https://github.com/gpustack/gpustack-higress-plugin/pull/104) Companion gateway plugin for [gpustack#7610](https://github.com/gpustack/gpustack/pull/7610): strips spoofed client headers, relays verified API key identity from `gpustack-ext-auth` into `gpustack-token-usage` reports, and removes internal headers before upstream forwarding; Go tests passed in both extensions.

**[Splash](https://github.com/incoai/splash)**

- [![PR #1451 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/incoai/splash/1451?style=flat-square&label=%231451)](https://github.com/incoai/splash/pull/1451) Server credentials could appear in process startup arguments or the environment. I proposed validated file-based loading without logging secrets. 126 Python checks passed; the compiled-binary check was not run.

**[vLLM](https://github.com/vllm-project/vllm)**

- [![PR #74081 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/vllm-project/vllm/74081?style=flat-square&label=%2374081)](https://github.com/vllm-project/vllm/pull/74081) LoRA mapping metadata took several host-to-device transfers. A fused upload via UVA reduced the metadata step from 0.912 to 0.205 ms at 8,192 tokens without competing transfers; this is not end-to-end latency.

**[SGLang](https://github.com/sgl-project/sglang)**

- [![PR #57757 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/sgl-project/sglang/57757?style=flat-square&label=%2357757)](https://github.com/sgl-project/sglang/pull/57757) The KV-cache shuffle assumed valid slot indices and a fixed memory layout. I added bounds and layout checks; nine GPU tests plus three subtests passed.

**[Core ML Tools](https://github.com/apple/coremltools)**

- [![PR #2967 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/apple/coremltools/2967?style=flat-square&label=%232967)](https://github.com/apple/coremltools/pull/2967) Vector LUT decompression materialized a large intermediate array. Looking up blocks directly reduced a synthetic CPU conversion step from 5.000 to 1.974 ms and traced peak memory from 37.32 to 2.20 MiB.

**[Stream2LLM](https://github.com/rajveerb/stream2llm)**

- [![PR #3 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/rajveerb/stream2llm/3?style=flat-square&label=%233)](https://github.com/rajveerb/stream2llm/pull/3) A scheduler benchmark with no log observations could still report success. I made missing observations a failed run (exit code 2); six valid controls kept their behavior.

**[CyberVerse](https://github.com/dsd2077/CyberVerse)**

- [![PR #64 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dsd2077/CyberVerse/64?style=flat-square&label=%2364)](https://github.com/dsd2077/CyberVerse/pull/64) The LiteLLM adapter passed image bytes in a format the API did not accept. I formatted them as standard multimodal image messages; all 21 tests passed.

</details>

<details>
<summary><strong>Computer vision, video & 3D</strong> · 9 projects · 13 PRs</summary>

<details>
<summary>LongVT · 5 PRs</summary>

[EvolvingLMMs-Lab/LongVT](https://github.com/EvolvingLMMs-Lab/LongVT)

- [![PR #28 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/28?style=flat-square&label=%2328)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) CharXiv reasoning prompts used the question author’s type instead of the expected answer type. Switching fields raised agreement with the official prompts from 234/1,000 to 1,000/1,000, ignoring whitespace; this checks prompts, not accuracy.
- [![PR #29 (merged, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/29?style=flat-square&label=%2329)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) Video-MME could drop subtitles for `.MP4` and `.mkv` files. I aligned the subtitle lookup with the video resolver; four focused tests covered the change.
- [![PR #30 (merged, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/30?style=flat-square&label=%2330)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) Scene detection could attach timestamps to the wrong video when jobs finished out of order. Mapping each job to its input raised agreement with single-video runs from 5/24 to 24/24.
- [![PR #31 (merged, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/31?style=flat-square&label=%2331)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) The CPU scene detector loaded captioning libraries it didn’t use. Delaying those imports cut CLI time on a two-minute clip from 23.10 to 4.63 s and peak RSS from 320 to 81 MiB.
- [![PR #32 (merged, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/32?style=flat-square&label=%2332)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) Preparing frames for video QA launched many FFmpeg processes. Batching compatible JPEG seeks reduced preparation from 17.75 to 3.95 s on one 21-second clip; all 213 JPEGs were byte-identical.

</details>

**[InsTaG](https://github.com/Fictionarry/InsTaG)**

- [![PR #20 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Fictionarry/InsTaG/20?style=flat-square&label=%2320)](https://github.com/Fictionarry/InsTaG/pull/20) With the view cap off, slicing removed the final frame. I kept it in the uncapped path and checked frame/AU25 alignment: all six CPU loader cases passed.

**[docTR](https://github.com/mindee/doctr)**

- [![PR #2287 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/mindee/doctr/2287?style=flat-square&label=%232287)](https://github.com/mindee/doctr/pull/2287) Combining axis-aligned boxes into a rotated enclosure could drop corners. I kept all four corners per box; three failing cases turned green and all eleven targeted tests passed.

**[DAP-MAE](https://github.com/CVI-SZU/DAP-MAE)**

- [![PR #4 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/CVI-SZU/DAP-MAE/4?style=flat-square&label=%234)](https://github.com/CVI-SZU/DAP-MAE/pull/4) Normalizing a point cloud of identical points divided by zero. I guarded the zero-radius case: failures fell from 30/60 to zero, and nondegenerate examples stayed identical.

**[GDNet](https://github.com/Ian0926/GDNet)**

- [![PR #2 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Ian0926/GDNet/2?style=flat-square&label=%232)](https://github.com/Ian0926/GDNet/pull/2) Low- and high-resolution training crops could start at different locations. I tied their origins to the same scale grid: no misalignments across 256 seeds at each of ×2, ×4 and ×8.

**[HICom](https://github.com/lntzm/HICom)**

- [![PR #5 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lntzm/HICom/5?style=flat-square&label=%235)](https://github.com/lntzm/HICom/pull/5) Video-MME evaluation retained only one item per batch. Processing the entire batch restored 900 evaluated videos instead of 113 at batch size eight; this changes coverage, not a model score.

**[OpenOCR](https://github.com/Topdu/OpenOCR)**

- [![PR #232 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Topdu/OpenOCR/232?style=flat-square&label=%23232)](https://github.com/Topdu/OpenOCR/pull/232) Detection evaluation repeatedly rebuilt validated polygons. Reusing them reduced DetMetric from 85.53 to 26.95 ms on ten annotated scenes with 94 synthetic predictions; the scores matched.

**[SDST](https://github.com/davidpujol/SDST)**

- [![PR #3 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/davidpujol/SDST/3?style=flat-square&label=%233)](https://github.com/davidpujol/SDST/pull/3) For single-window moment retrieval, the evaluator recalculated overlaps. Computing IoU once and using the rank of the first match made evaluation 2.56–2.76× as fast on 3,720 queries with synthetic predictions; results matched.

**[NVIDIA Video Search and Summarization](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization)**

- [![PR #2904 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/NVIDIA-AI-Blueprints/video-search-and-summarization/2904?style=flat-square&label=%232904)](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) An alert could cache a sensor ID as if it were a stream ID. I validated the resolved stream ID before caching; six tests cover the lookup.

</details>

<details>
<summary><strong>Speech, language & retrieval</strong> · 6 projects · 6 PRs</summary>

**[Underthesea](https://github.com/undertheseanlp/underthesea)**

- [![PR #1134 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/undertheseanlp/underthesea/1134?style=flat-square&label=%231134)](https://github.com/undertheseanlp/underthesea/pull/1134) Plain Vietnamese tokenization built tag dictionaries it never used. Skipping that work reduced the public tokenizer’s CPU time from 71.17 to 68.17 ms; 2,624 comparison cases matched.

**[pyroomacoustics](https://github.com/LCAV/pyroomacoustics)**

- [![PR #518 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/LCAV/pyroomacoustics/518?style=flat-square&label=%23518)](https://github.com/LCAV/pyroomacoustics/pull/518) Echo scoring with scalar bounds built a dense mask. Using sorted bins reduced scoring from 202.389 to 36.230 ms in a 44.1 kHz simulation benchmark, excluding simulation time.

**[Lhotse](https://github.com/lhotse-speech/lhotse)**

- [![PR #1701 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhotse-speech/lhotse/1701?style=flat-square&label=%231701)](https://github.com/lhotse-speech/lhotse/pull/1701) A supervision starting exactly where a recording ended could survive trimming with no valid duration. I dropped annotations with no overlap; three CLI regression cases passed.

**[Silero VAD](https://github.com/snakers4/silero-vad)**

- [![PR #844 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/snakers4/silero-vad/844?style=flat-square&label=%23844)](https://github.com/snakers4/silero-vad/pull/844) A strict threshold dropped speech segments that exactly met the minimum duration. Making that boundary inclusive recovered those segments; all 21 tests passed.

**[Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag)**

- [![PR #1 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Continuum-AI-Corp/spoken-multihop-rag/1?style=flat-square&label=%231)](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) Word-error scoring kept a full edit-distance matrix. Rolling rows reduced CPU scoring and reporting from 713.03 to 495.75 ms; all 11,996 outputs matched.

**[Utility-MRAG](https://github.com/Hcnaeg/utility-mrag)**

- [![PR #1 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Hcnaeg/utility-mrag/1?style=flat-square&label=%231)](https://github.com/Hcnaeg/utility-mrag/pull/1) Offline Visual-RAG scoring rebuilt the punctuation set for each character it normalized. Reusing one set reduced a scoring run including startup from 448.25 to 114.24 ms, with identical JSON.

</details>

<details>
<summary><strong>Scientific computing & ML tooling</strong> · 6 projects · 6 PRs</summary>

**[TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse)**

- [![PR #2 (merged, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/ZhiningLiu1998/TimeFuse/2?style=flat-square&label=%232)](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) Forecast metrics recalculated the same residuals. Sharing them reduced evaluation from 14.668 to 7.404 ms over 2,785 ETTh1 windows, with the same five scores.

**[XGBoost](https://github.com/dmlc/xgboost)**

- [![PR #13006 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dmlc/xgboost/13006?style=flat-square&label=%2313006)](https://github.com/dmlc/xgboost/pull/13006) Numeric pandas columns backed by a single Arrow chunk were copied. Using them directly cut DMatrix creation from 138.30 to 89.89 ms on a synthetic 100,000 × 64 table; predictions matched.

**[SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework)**

- [![PR #1 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/xswzaqnjimko/SENDAI_framework/1?style=flat-square&label=%231)](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) Moran’s I scoring iterated element by element. Processing blocks without changing the accumulation order reduced the Western US NDVI scoring run from 497.236 to 18.327 ms, with exact agreement in 44 pairs.

**[TSFEL](https://github.com/fraunhoferportugal/tsfel)**

- [![PR #216 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/fraunhoferportugal/tsfel/216?style=flat-square&label=%23216)](https://github.com/fraunhoferportugal/tsfel/pull/216) Entropy was incorrect for one- and two-sample windows. Handling the singleton separately and applying the formula to two samples brought all 3,631 reference cases into agreement.

**[MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium)**

- [![PR #201 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Farama-Foundation/MO-Gymnasium/201?style=flat-square&label=%23201)](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) Every step built an array of repeated scalar discounts. Broadcasting the scalar reduced median step time about 11–13% across three environments, without changing the tracked outcomes apart from elapsed time.

**[Branches](https://github.com/Chaoukia/branches)**

- [![PR #5 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Chaoukia/branches/5?style=flat-square&label=%235)](https://github.com/Chaoukia/branches/pull/5) The search checked its time limit only when it logged progress. Checking the clock separately preserved the cooperative timeout even without logging; six failing cases passed.

</details>

<details>
<summary><strong>Developer tooling</strong> · 2 projects · 2 PRs</summary>

**[CrossGL / CrossTL](https://github.com/CrossGL/crosstl)**

- [![PR #5839 (merged, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/CrossGL/crosstl/5839?style=flat-square&label=%235839)](https://github.com/CrossGL/crosstl/pull/5839) Unlowered reserved-prefix calls slipped through five target code generators. Refusing those calls while retaining native CUDA/HIP intrinsics and declared helpers prevents invalid code output; 727 targeted tests passed (14 skipped) and all CI checks (including Corpus) passed.

**[CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar)**

- [![PR #5 (open, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhofer/CS50_Rails_Seminar/5?style=flat-square&label=%235)](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) The seminar repo had no Gitpod setup. I proposed a workspace configuration so contributors could open the project without first reproducing the local setup.

</details>

## Learn AI in Vietnamese

[AI4E](https://christopherohit.github.io/ai4e/) pairs explanations with interactive experiments you can try in your browser.

<details>
<summary>Recently updated repositories</summary>

<!-- RECENT_REPOS_START -->
- [**Hybrid-3DGS**](https://github.com/christopherohit/Hybrid-3DGS) — Hybrid-3DGS: A Framework for High-Fidelity, Speech-Driven Talking Head Synthesis Free of Visual Artifacts
- [**nerf_data_preprocessing**](https://github.com/christopherohit/nerf_data_preprocessing) (11★) — Audiovisual feature extraction, face tracking, and bundle adjustment preprocessing pipeline for NeRF.
- [**kaggle-grandmaster-lab**](https://github.com/christopherohit/kaggle-grandmaster-lab) — Public Kaggle Grandmaster Lab mirror: 5 open datasets (Usability 10/10), reproducible builders, leakage audits & CPU/GPU benchmark notebooks.
- [**KSE-2023**](https://github.com/christopherohit/KSE-2023) — Object detection implementation from scratch using a ResNet-101 backbone and region proposals in PyTorch and TensorFlow.
- [**gittimeline**](https://github.com/christopherohit/gittimeline) — Watch any public GitHub repository perform its commit history live in your browser
<!-- RECENT_REPOS_END -->

</details>
