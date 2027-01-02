# Chào bạn, tôi là Nhân

[EN](https://github.com/christopherohit/christopherohit/blob/main/README.md "English") | [VI](https://github.com/christopherohit/christopherohit/blob/main/README.vi.md "Tiếng Việt") | [GE](https://github.com/christopherohit/christopherohit/blob/main/README.de.md "Deutsch")

Tôi là kỹ sư AI cao cấp và nhà nghiên cứu ở TP. Hồ Chí Minh. Tôi làm về thị giác máy tính và các hệ thống đa phương thức, từ tái tạo khuôn mặt 3D chuyển động theo tiếng nói đến phát hiện hư hỏng của xe qua ảnh.

[Portfolio](https://christopherohit.github.io/portfolio/) · [Kaggle](https://www.kaggle.com/hendrichscullen) · [LinkedIn](https://www.linkedin.com/in/nhanht/) · [Google Scholar](https://scholar.google.com/citations?user=N6YqBnUAAAAJ&hl=en&oi=ao)

## Dự án

**[Hybrid-3DGS](https://christopherohit.github.io/Hybrid-3DGS/)** — Khuôn mặt 3D chuyển động theo tiếng nói. [Mã nguồn](https://github.com/christopherohit/Hybrid-3DGS)

**[VehiDE](https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection)** — Bộ ảnh xe kèm nhãn hư hỏng để huấn luyện mô hình phát hiện. [Bài báo](https://doi.org/10.1109/KSE59128.2023.10299490) · [Mã nguồn](https://github.com/christopherohit/CarInspectionDamage)

**[Kaggle research lab](https://github.com/christopherohit/kaggle-grandmaster-lab)** — Notebook mô hình cơ sở và bộ dữ liệu đi kèm.

## Những đóng góp của tôi

<p align="center">
  <strong>48</strong> pull request &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Amerged&type=pullrequests"><strong>20</strong> đã gộp</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Aopen&type=pullrequests"><strong>28</strong> đang mở</a> &nbsp;·&nbsp;
  <strong>37</strong> dự án
</p>
<p align="center"><sub>Cập nhật 02/01/2027</sub></p>

### Nổi bật

| Dự án | Tôi đã sửa gì | Kết quả |
| :--- | :--- | :--- |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | Sửa vòng kiểm tra chạy nền làm CPU luôn bận | CPU **100% → 0,1%** |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Kernel GPU BF16/Q8 nhanh hơn | nhanh hơn **1,17–2,56×** |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Sửa lỗi crash khi một tác vụ trong lô bị lỗi | **37** kiểm tra đạt, 1 bỏ qua |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Sửa prompt CharXiv cho đúng bản chuẩn | khớp **234 → 1.000** / 1.000 |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Tách cảnh trên CPU nhanh hơn | **23,1 → 4,6 s** |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Chặn mã shader không hợp lệ ở 5 backend | **727** test đạt |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Sửa lỗi mất góc khung xoay | test đạt **8/11 → 11/11** |

<sub>Số liệu lấy từ phép thử trong từng PR. 🟡 Đang mở = đang chờ review.</sub>

### Tất cả đóng góp

<details>
<summary><strong>Suy luận và phục vụ LLM</strong> · 10 dự án · 16 PR · 6 đã gộp</summary>

| Dự án | PR | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | Dừng vẽ lại bảng điều khiển khi tab bị ẩn · bộ nhớ tăng **886 MB → 4,8 MB** | ✅ Đã gộp |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | Sửa vòng theo dõi ngắt kết nối chạy liên tục · CPU **100% → 0,1%** | ✅ Đã gộp |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | Chia kernel BF16/Q8 cửa sổ rộng cho 4 warp · nhanh hơn **1,17–2,56×** | ✅ Đã gộp |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | AVX-512: giải mã trọng số một lần cho nhiều token · giảm **1,8–2,5%** thời gian CPU, đầu ra không đổi | ✅ Đã gộp |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | Cho phép dùng prompt-lookup với draft có seed hoặc xác nhận không lấy mẫu, giữ cơ chế tránh sai lệch · maintainer đo ABBA Mistral-5 có seed trên RTX 5090: văn bản **256,3 → 490,3 tok/s**, công cụ **252,8 → 304,7 tok/s**, phản hồi khớp; kiểm tra độc lập trên Windows: chép văn bản **512 → 863 tok/s**, công cụ **543 → 680**, tốc độ sinh test mới trong dao động giữa các lần chạy; CI đạt | ✅ Đã gộp |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Chờ tác vụ đã gửi chạy xong rồi mới báo lỗi, tránh truy cập bộ nhớ đã giải phóng · **37** kiểm tra đạt, 1 bỏ qua | ✅ Đã gộp |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | Không mất lời gọi công cụ khi gặp JSON lỗi · **273** test đạt; đã thêm DCO, CI chờ duyệt | 🟡 Đang mở |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | Không bật nhầm chế độ “thinking” vì nội dung người dùng · **173** test đạt; đã thêm DCO, CI chờ duyệt | 🟡 Đang mở |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | Giữ lời gọi công cụ trong API chat kiểu Ollama · **65** test đạt; đã thêm DCO, CI chờ duyệt | 🟡 Đang mở |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | Ưu tiên replica dùng gần đây sau đợt tăng tải · tác giả kiểm tra 51 test không dùng actor; mô phỏng CPU 4 replica **2,1 → 1,0 replica/tài liệu** sau đợt tải, test Ray actor chưa chạy | 🟡 Đang mở |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | Đọc API key từ tệp thay cho tham số hoặc biến môi trường; cảnh báo quyền tệp quá rộng · CI chờ maintainer duyệt | 🟡 Đang mở |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | Gộp việc nạp metadata LoRA thành một bước · **0,91 → 0,21 ms** mức thành phần; E2E offload 8K khớp block ngang nhau (`±0,5%`, chạy `15–30%` số step) | 🟡 Đang mở |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | Thêm kiểm tra biên và bố cục bộ nhớ cho bước xáo KV cache | 🟡 Đang mở |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | Giải nén LUT không cần mảng tạm lớn · **5,0 → 2,0 ms**, bộ nhớ **37 → 2,2 MiB** | 🟡 Đang mở |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | Benchmark báo lỗi khi không có dữ liệu đo, thay vì báo thành công | 🟡 Đang mở |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | Gửi ảnh cho LiteLLM đúng định dạng · **21/21** test đạt | ✅ Đã gộp |

</details>

<details>
<summary><strong>Thị giác máy tính, video và 3D</strong> · 11 dự án · 16 PR · 8 đã gộp</summary>

| Dự án | PR | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | Báo rõ lỗi HTTP, xác thực và định dạng phản hồi khi lấy danh sách avatar thay vì crash · tác giả kiểm tra 7 trường hợp giả lập; CI cuối đạt | ✅ Đã gộp |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Dùng đúng trường dữ liệu cho prompt CharXiv · khớp **234 → 1.000** / 1.000 | ✅ Đã gộp |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | Giữ phụ đề cho video .MP4 và .mkv | ✅ Đã gộp |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | Gắn mốc cảnh vào đúng video · đúng **5/24 → 24/24** | ✅ Đã gộp |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Chỉ nạp thư viện nặng khi cần · **23,1 → 4,6 s**, bộ nhớ **320 → 81 MiB** | ✅ Đã gộp |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | Trích ảnh JPEG theo lô · **17,8 → 4,0 s**, ảnh giống hệt | ✅ Đã gộp |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | Giữ khung hình cuối khi tắt giới hạn số khung | 🟡 Đang mở |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | Giữ đủ 4 góc khi gộp khung · test đạt **8/11 → 11/11** | ✅ Đã gộp |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | Sửa lỗi chia cho 0 khi các điểm trùng nhau · lỗi **30 → 0** | ✅ Đã gộp |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | Căn khớp vùng cắt ảnh độ phân giải thấp và cao · **0** lần lệch trong 768 lần thử | 🟡 Đang mở |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | Đánh giá cả batch thay vì một mẫu · **113 → 900** video được đánh giá | 🟡 Đang mở |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | Tái dùng đa giác đã kiểm tra khi đánh giá · **85,5 → 27,0 ms**, điểm không đổi | 🟡 Đang mở |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | Chỉ tính độ trùng một lần · nhanh hơn **2,6–2,8×**, kết quả không đổi | 🟡 Đang mở |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | Không lưu nhầm mã cảm biến thành mã luồng | 🟡 Đang mở |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | Tôn trọng KAFKA_ENABLED=false cho bus thông báo/lỗi, Redis không đổi · tác giả kiểm tra 9/9 trường hợp tách riêng đạt; đã sửa Compose/tài liệu, CI chờ duyệt | 🟡 Đang mở |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | Sửa cập nhật bài học trùng tiêu đề theo chỉ số · tác giả kiểm tra ca hồi quy; chưa chạy tải video thực tế | 🟡 Đang mở |

</details>

<details>
<summary><strong>Tiếng nói, ngôn ngữ và truy hồi</strong> · 6 dự án · 6 PR · 2 đã gộp</summary>

| Dự án | PR | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | Bỏ bước gán nhãn thừa khi tách từ · **71,2 → 68,2 ms** | ✅ Đã gộp |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | Chấm tiếng vọng nhanh hơn bằng bin đã sắp xếp · **202 → 36 ms** | ✅ Đã gộp |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | Loại nhãn nằm ngoài bản ghi sau khi cắt | 🟡 Đang mở |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | Giữ đoạn nói dài đúng bằng ngưỡng tối thiểu | 🟡 Đang mở |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | Chấm WER nhẹ hơn · **713 → 496 ms**, kết quả không đổi | 🟡 Đang mở |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | Dùng chung một tập dấu câu khi chấm · **448 → 114 ms**, kết quả không đổi | 🟡 Đang mở |

</details>

<details>
<summary><strong>Tính toán khoa học và công cụ ML</strong> · 7 dự án · 7 PR · 1 đã gộp</summary>

| Dự án | PR | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | Dùng chung phần tính lặp giữa các chỉ số dự báo · **14,7 → 7,4 ms** | ✅ Đã gộp |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | Không sao chép cột Arrow một chunk · **138 → 90 ms** | 🟡 Đang mở |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | Tính Moran’s I theo khối · **497 → 18 ms**, kết quả khớp tuyệt đối | 🟡 Đang mở |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | Sửa entropy cho cửa sổ 1 và 2 mẫu | 🟡 Đang mở |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | Không tạo mảng mới ở mỗi bước · mỗi bước nhanh hơn **~11–13%** | 🟡 Đang mở |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | Vẫn dừng đúng giờ khi tắt log | 🟡 Đang mở |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | Tránh nhận nhầm trạng thái STOPPED trong demo nông nghiệp · tác giả báo 13/13 ca; chưa chạy ROS2; CI chờ duyệt | 🟡 Đang mở |

</details>

<details>
<summary><strong>Công cụ phát triển</strong> · 3 dự án · 3 PR · 2 đã gộp</summary>

| Dự án | PR | Nội dung | Trạng thái |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | Chặn lời gọi tên dành riêng không hợp lệ ở 5 backend shader · **727** test đạt | ✅ Đã gộp |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | Thêm cấu hình Gitpod để mở dự án chỉ với một cú nhấp | 🟡 Đang mở |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | Kiểm tra cờ CLI trong tài liệu theo tên đầy đủ · tác giả kiểm tra hồi quy giả lập; chưa chạy CLI đầy đủ; CI đã đạt | ✅ Đã gộp |

</details>

## Học AI bằng tiếng Việt

[AI4E](https://christopherohit.github.io/ai4e/) kết hợp bài giải thích với thí nghiệm tương tác mà bạn có thể chạy ngay trên trình duyệt.

[Các kho mã vừa cập nhật](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
