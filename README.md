<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg" />
  <img src="assets/header-light.svg" alt="Nhan Huynh — Senior AI Engineer & AI Researcher" width="100%" />
</picture>

<p align="left">
  <a href="https://christopherohit.github.io/portfolio/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://christopherohit.github.io/ai4e/">AI4E Interactive Lab</a> &nbsp;·&nbsp;
  <a href="https://www.kaggle.com/hendrichscullen">Kaggle</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/nhanht/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:nhanht.18@grad.uit.edu.vn">Email</a>
</p>

Senior AI Engineer (POC Lead) at **FPT Software** and AI Researcher based in Ho Chi Minh City (M.S. in Mathematics & Data Science, UIT VNU-HCM). My work focuses on **Enterprise Generative AI & LLM Systems**, **3D Gaussian Splatting for digital humans**, **applied Computer Vision**, and open interactive AI education through [**AI4E**](https://christopherohit.github.io/ai4e/).

## Flagship Work

| Project | Domain | Summary | Links |
| :--- | :--- | :--- | :--- |
| **AI4E** | Open AI Education | Open Vietnamese interactive AI knowledge & research platform — 53 explainers, 45 interactive visual labs, and MedLab 3D. | [Live](https://christopherohit.github.io/ai4e/) · [Repo](https://github.com/christopherohit/ai4e) |
| **Hybrid-3DGS** | 3DGS · Digital Humans | Artifact-free speech-driven 3D Gaussian Splatting talking-head synthesis (*MAPR 2026*). | [Code](https://github.com/christopherohit/Hybrid-3DGS) · [Page](https://christopherohit.github.io/Hybrid-3DGS/) |
| **CarInspectionDamage** | Computer Vision | Automated vehicle damage detection and repair-cost estimation at `97.69%` accuracy (24★ · *Top 10 AI Award 2022*). | [Code](https://github.com/christopherohit/CarInspectionDamage) · [Page](https://christopherohit.github.io/CarInspectionDamage/) |
| **U-Net Chest CT Segmentation** | Medical AI · U-Net | Improved Attention U-Net for COVID-19 chest CT lesion segmentation at `99.61%` accuracy (*SOMET 2022 Best Paper*). | [Code](https://github.com/christopherohit/unet-lung-segmentation) · [DOI](https://doi.org/10.3233/FAIA220288) |
| **Kaggle Grandmaster Lab** | Open Datasets · Benchmarks | Public GitHub ↔ Kaggle mirror: **5/5 Kaggle Datasets (`10.00/10` Usability)** & **5/5 Public Notebooks** spanning VehiDE v2.0, Name That LLM Forensics, Santa 2026 Algebraic Atlas, Google QCC Quantum Verifier Atlas, and PLE/GGA Agent Harness Atlas. | [Repo](https://github.com/christopherohit/kaggle-grandmaster-lab) · [Kaggle](https://www.kaggle.com/hendrichscullen) |
| **OSS Systems Contributions** | CUDA · Triton · LLM Serving | **4 PRs Merged** across [`jesdga95/basalt`](https://github.com/jesdga95/basalt/pull/2760) (`#2642`, `#2660`, `#2760` Blackwell `sm_120` BF16/Q8 GEMM) & [`Lynpoint/CyberVerse#64`](https://github.com/Lynpoint/CyberVerse/pull/64) (`LiteLLMPlugin` multimodal fix), root-cause adopted in [`huggingface/peft#4290`](https://github.com/huggingface/peft/issues/4290), and open Triton/serving PRs in [`sglang#57757`](https://github.com/sgl-project/sglang/pull/57757) & [`vllm#74081`](https://github.com/vllm-project/vllm/pull/74081). | [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) · [CyberVerse #64](https://github.com/Lynpoint/CyberVerse/pull/64) |

## Kaggle Datasets & Public Benchmarks

| Asset | Type | Verified Highlights | Link |
| :--- | :--- | :--- | :--- |
| **VehiDE Dataset v2.0** | Dataset (`10.0/10`) | `13,622` clean RGB JPEGs, `35,487` verified masks (7 classes), `0` leakage + `YOLO11s-seg` GPU benchmark (`0.4248` Box / `0.3857` Mask mAP@50). | [Dataset](https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection) · [Notebook](https://www.kaggle.com/code/hendrichscullen/vehide-v2-complete-eda-coco-masks-yolo11-seg-b) |
| **Name That LLM — 18-Model Stylometry Suite** | Dataset (`10.0/10`) | `132` forensic typography/discourse features + `GroupKFold(prompt_id)` CPU orthogonal baseline (`0.3671` Balanced Acc). | [Dataset](https://www.kaggle.com/datasets/hendrichscullen/name-that-llm-18-model-forensic-stylometry-suite) · [Notebook](https://www.kaggle.com/code/hendrichscullen/name-that-llm-stylometry-eda-prior-shift-oof) |
| **Santa 2026 — Algebraic Complexity Atlas** | Dataset (`10.0/10`) | 64-bit Pollard-Rho prime factorizations + 91.0% CV family classifier + C++20 verified `320,224`-op baseline (`4.65×` vs sample). | [Dataset](https://www.kaggle.com/datasets/hendrichscullen/santa-2026-1000-puzzle-algebraic-complexity-atlas) · [Notebook](https://www.kaggle.com/code/hendrichscullen/santa-2026-algebraic-anatomy-c-20-solver) |
| **Google QCC — Quantum Verifier Atlas & Salt Ledger** | Dataset (`10.0/10`) | `7,278` exact analytical rows mapping DQI Clopper-Pearson `R(ε⁺)·Q²·T`, InvSqrt `Q·C` tolerance frontiers, and `FeMoCo76o113e` DFTHC-SOS `λ_eff` surfaces. | [Dataset](https://www.kaggle.com/datasets/hendrichscullen/google-qcc-verifier-atlas-salt-ledger) · [Notebook](https://www.kaggle.com/code/hendrichscullen/qcc-verifier-anatomy-cost-salt-eda) |
| **PLE & GGA — Agent Harness Benchmark Atlas** | Dataset (`10.0/10`) | Structured 29-task Physical-Engineering Last Exam (`G=0` cliff surface) + 20 fps / 200 ms Generalist Gaming Agent latency-action budget benchmarks. | [Dataset](https://www.kaggle.com/datasets/hendrichscullen/ple-gga-agent-harness-benchmark-atlas) · [Notebook](https://www.kaggle.com/code/hendrichscullen/ple-gga-agent-harness-eda-benchmark) |

## Selected Publications

| Year | Paper | Venue | Links |
| :--- | :--- | :--- | :--- |
| 2026 | *Integrating Temporal Supervision and Self-Attention for Audio-Driven Head Synthesis* | MAPR 2026 | [Code](https://github.com/christopherohit/Hybrid-3DGS) · [Page](https://christopherohit.github.io/Hybrid-3DGS/) |
| 2024 | *Powering AI-driven car damage identification based on the VeHIDE dataset* | Journal of Information & Telecommunication | [DOI](https://doi.org/10.1080/24751839.2024.2367387) · [Code](https://github.com/christopherohit/CarInspectionDamage) · [Page](https://christopherohit.github.io/CarInspectionDamage/) |
| 2023 | *VehiDE Dataset: A new dataset for automatic vehicle damage detection in car insurance* | IEEE KSE 2023 | [DOI](https://doi.org/10.1109/KSE59128.2023.10299490) · [Code](https://github.com/christopherohit/KSE-2023) |
| 2022 | *Segmentation on chest CT imaging in COVID-19 based on the improved attention U-Net model* | SOMET 2022 (**Best Paper**) | [DOI](https://doi.org/10.3233/FAIA220288) · [Code](https://github.com/christopherohit/unet-lung-segmentation) |

## Experience & Background

- **Current** — Senior AI Engineer (POC Lead) at **FPT Software** (2026–Present), leading enterprise GenAI architecture and POC-to-production delivery.
- **Previously** — ML Engineer at **Trusting Social** (LLM fine-tuning, COLLIN EVO prompt optimization, latency & cost reduction), AI Researcher at **BnK Solutions** (talking-head synthesis, multimodal LLM recsys, retail CV across ~369 stores), and earlier AI roles at **VTC Academy**, **VinBigData**, and **Ezin Insurtech**.
- **Education & Stack** — M.S. in Mathematics & Data Science (UIT, VNU-HCM) · B.S. in Information Technology (UTC) · Core stack: Python, PyTorch, LLM systems, 3DGS/NeRF, Computer Vision, Linux.

## Recently Updated

<!-- RECENT_REPOS_START -->
- [**kaggle-grandmaster-lab**](https://github.com/christopherohit/kaggle-grandmaster-lab) — Public GitHub <-> Kaggle Grandmaster Lab: VehiDE v2.0 (10.0/10), Name That LLM Stylometry Suite, and Santa 2026 Algebraic Atlas
- [**KSE-2023**](https://github.com/christopherohit/KSE-2023) — Object detection implementation from scratch using a ResNet-101 backbone and region proposals in PyTorch and TensorFlow.
- [**gittimeline**](https://github.com/christopherohit/gittimeline) — Watch any public GitHub repository perform its commit history live in your browser
- [**portfolio**](https://github.com/christopherohit/portfolio) (9★) — Personal developer portfolio showcasing AI, Computer Vision, and software engineering projects.
- [**SyncFace**](https://github.com/christopherohit/SyncFace) (1★) — SynthFace: Hybrid Approach based on Collapse NeRF and 3DGS to Achieve High Performance
<!-- RECENT_REPOS_END -->

## GitHub Overview

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-overview-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/profile-overview-light.svg" />
  <img src="assets/profile-overview-light.svg" alt="GitHub Overview for christopherohit" width="100%" />
</picture>
