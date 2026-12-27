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
  <strong>44</strong> Pull request &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Amerged&type=pullrequests"><strong>17</strong> Đã merge</a> &nbsp;·&nbsp;
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3Achristopherohit+-user%3Achristopherohit+is%3Aopen&type=pullrequests"><strong>27</strong> Đang mở</a>
</p>

<p align="center"><sub>34 dự án mã nguồn mở · 27/12/2026</sub></p>

**Một số đóng góp đã được tiếp nhận**

| Dự án | Kết quả đã đo | Chi tiết |
| :--- | :--- | :---: |
| **Basalt** | Theo dõi ngắt kết nối: tải CPU giảm từ **100% xuống 0,1%** của một lõi trong phép thử một giây. | [#2660](https://github.com/jesdga95/basalt/pull/2660) |
| **Basalt** | Kernel BF16 / Q8 với cửa sổ rộng: nhanh gấp **1,17–2,56 lần** trên 14 kích thước thử, đầu ra giống từng bit. | [#2760](https://github.com/jesdga95/basalt/pull/2760) |
| **CTranslate2** | An toàn ngoại lệ khi chạy theo lô: chờ hoàn tất các tác vụ đã gửi trước khi ném lỗi (**435 đạt, 16 bỏ qua, 0 lỗi**; 37/37 tác vụ CI thành công). | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) |
| **LongVT** | Prompt CharXiv: tăng từ **234 lên 1.000 / 1.000** prompt khớp bản chuẩn, bỏ qua khoảng trắng. | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) |
| **LongVT** | Tách cảnh trên CPU: trì hoãn nạp thư viện chú thích giúp thời gian chạy giảm từ **23,10 xuống 4,63 giây**, bộ nhớ RSS đỉnh từ **320 xuống 81 MiB**. | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) |
| **CrossTL** | An toàn sinh mã shader: từ chối lời gọi tiền tố dành riêng chưa chuyển đổi ở 5 backend (**727 ca kiểm thử tập trung đạt**, Corpus CI xanh). | [#5839](https://github.com/CrossGL/crosstl/pull/5839) |
| **docTR** | Khung bao xoay: **11 / 11** ca kiểm thử tập trung đạt sau khi sửa lỗi bỏ sót góc (trước đó 8 / 11). | [#2287](https://github.com/mindee/doctr/pull/2287) |

<sub>Số liệu thuộc từng phép thử của PR. PR đang mở là đề xuất, chưa được gộp. Badge trong các nhóm có thể cập nhật trễ; bấm liên kết để xem trạng thái trực tiếp trên GitHub.</sub>

<details>
<summary><strong>Suy luận LLM và phục vụ mô hình</strong> · 11 dự án · 17 PR</summary>

<details>
<summary>Basalt · 5 PRs</summary>

[jesdga95/basalt](https://github.com/jesdga95/basalt)

- [![PR #2642 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2642?style=flat-square&label=%232642)](https://github.com/jesdga95/basalt/pull/2642) Tab nền vẫn vẽ lại bảng điều khiển. Tôi cho dừng vẽ và chuyển cảnh khi tab bị ẩn; sau 200 lần cập nhật, bộ nhớ tăng 4,8 MB thay vì 886,2 MB.
- [![PR #2660 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2660?style=flat-square&label=%232660)](https://github.com/jesdga95/basalt/pull/2660) Dữ liệu chưa đọc khiến vòng theo dõi ngắt kết nối liên tục thăm dò socket. Dùng selector và giãn nhịp kiểm tra giúp mức dùng một lõi CPU giảm từ 100% xuống 0,1% trong phép đo một giây.
- [![PR #2760 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/2760?style=flat-square&label=%232760)](https://github.com/jesdga95/basalt/pull/2760) Cách chia việc cũ khiến kernel BF16/Q8 cửa sổ rộng không thể nạp trước activation. Tôi chia cột cho bốn warp để bật nạp trước; kernel nhanh gấp 1,17–2,56 lần trên 14 kích thước thử, đầu ra giống từng bit.
- [![PR #4307 (đã gộp, 2026-12-26)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4307?style=flat-square&label=%234307)](https://github.com/jesdga95/basalt/pull/4307) Trọng số lượng tử bị giải mã lặp lại. Dùng AVX-512 để các token dùng chung khối đã giải mã giúp giảm 1,8% thời gian chạy CPU mỗi cửa sổ ở 4 slot và 2,5% ở 8 slot trên máy rảnh (cùng mức tăng thông lượng 6,56% ở lượt đo tải CPU trước đó), với đầu ra giống từng bit.
- [![PR #4311 (đang mở, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/jesdga95/basalt/4311?style=flat-square&label=%234311)](https://github.com/jesdga95/basalt/pull/4311) Nhánh AVX-512 ở [#4307](https://github.com/jesdga95/basalt/pull/4307) cần tập lệnh VBMI. PR kế tiếp này bổ sung nhánh AVX-512 không dùng VBMI với toàn bộ CI đều đạt; cả sáu định dạng lượng tử giống từng bit trong phép thử trực tiếp trên CPU có VBMI, hiện chờ đo toàn hệ thống trên CPU không có VBMI.

</details>

**[CTranslate2](https://github.com/OpenNMT/CTranslate2)**

- [![PR #2300 (đã gộp, 2026-12-26)](https://img.shields.io/github/pulls/detail/state/OpenNMT/CTranslate2/2300?style=flat-square&label=%232300)](https://github.com/OpenNMT/CTranslate2/pull/2300) Các lệnh gọi lô đồng bộ có thể ném ngoại lệ trong khi các tác vụ worker đã gửi vẫn đang chạy. Chờ hoàn tất các future hợp lệ còn lại trước khi ném lại lỗi giúp tránh lỗi truy cập bộ nhớ đã giải phóng; 3 ca kiểm thử hồi quy GTest mới, toàn bộ bộ kiểm thử C++ (435 đạt, 16 bỏ qua, 0 lỗi) và 37/37 tác vụ CI đều đạt.

<details>
<summary>LocalAI · 3 PR</summary>

[mudler/LocalAI](https://github.com/mudler/LocalAI)

- [![PR #14196 (đang mở, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14196?style=flat-square&label=%2314196)](https://github.com/mudler/LocalAI/pull/14196) Tiền tố JSON lỗi có thể làm bộ phân tích bỏ qua dấu ngoặc mở và mất lời gọi công cụ. Tiếp tục từ byte gây lỗi giúp giữ lại dấu ngoặc; PR ghi nhận 273 ca kiểm thử Go đạt và 20.000 ca ngẫu nhiên có kết quả khớp.
- [![PR #14197 (đang mở, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14197?style=flat-square&label=%2314197)](https://github.com/mudler/LocalAI/pull/14197) Thẻ suy luận trong tin nhắn người dùng có thể kích hoạt nhầm chế độ suy luận. Chỉ kiểm tra phần cuối prompt đã kết xuất để tránh lỗi nhưng vẫn giữ hành vi mẫu; PR ghi nhận 173 ca kiểm thử suy luận và 6 ca cấu hình đạt.
- [![PR #14206 (đang mở, 2026-12-25)](https://img.shields.io/github/pulls/detail/state/mudler/LocalAI/14206?style=flat-square&label=%2314206)](https://github.com/mudler/LocalAI/pull/14206) API hội thoại tương thích Ollama bỏ mất định nghĩa và lời gọi công cụ. Chuyển tiếp cả hai trong yêu cầu và phản hồi có hoặc không phát luồng giúp giữ lịch sử lời gọi; PR ghi nhận 65 ca kiểm thử tập trung đạt.

</details>

**[GPUStack](https://github.com/gpustack/gpustack)**

- [![PR #7610 (đang mở, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/gpustack/gpustack/7610?style=flat-square&label=%237610)](https://github.com/gpustack/gpustack/pull/7610) Xóa khóa API trước khi gateway ghi số liệu có thể làm mất định danh khóa và gán nhầm mức sử dụng của tổ chức. Phát định danh khóa đã xác thực ngay lúc xác thực (đi kèm [gpustack-higress-plugin#104](https://github.com/gpustack/gpustack-higress-plugin/pull/104)) giữ đúng phân bổ mà không cần tra DB khi nạp; cả 10 kiểm tra CI đều đạt.

**[GPUStack Higress Plugin](https://github.com/gpustack/gpustack-higress-plugin)**

- [![PR #104 (đang mở, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/gpustack/gpustack-higress-plugin/104?style=flat-square&label=%23104)](https://github.com/gpustack/gpustack-higress-plugin/pull/104) Plugin gateway đi kèm [gpustack#7610](https://github.com/gpustack/gpustack/pull/7610): loại bỏ header giả mạo từ client, chuyển tiếp định danh khóa API đã xác thực từ `gpustack-ext-auth` sang báo cáo của `gpustack-token-usage` và gỡ header nội bộ trước khi chuyển lên upstream; các bài kiểm thử Go đều đạt ở cả hai extension.

**[Splash](https://github.com/incoai/splash)**

- [![PR #1451 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/incoai/splash/1451?style=flat-square&label=%231451)](https://github.com/incoai/splash/pull/1451) Thông tin xác thực máy chủ có thể xuất hiện trong tham số khởi động hoặc biến môi trường. Tôi đề xuất đọc từ tệp có kiểm tra hợp lệ, không ghi bí mật vào log. 126 ca kiểm thử Python đạt; chưa chạy ca cần binary đã biên dịch.

**[vLLM](https://github.com/vllm-project/vllm)**

- [![PR #74081 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/vllm-project/vllm/74081?style=flat-square&label=%2374081)](https://github.com/vllm-project/vllm/pull/74081) Việc nạp bảng ánh xạ LoRA cần nhiều lượt truyền từ CPU sang GPU. Gộp các lượt nạp qua UVA giúp riêng bước này giảm từ 0,912 xuống 0,205 ms với 8.192 token khi không tranh đường truyền; đây không phải độ trễ toàn hệ thống.

**[SGLang](https://github.com/sgl-project/sglang)**

- [![PR #57757 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/sgl-project/sglang/57757?style=flat-square&label=%2357757)](https://github.com/sgl-project/sglang/pull/57757) Phép sắp xếp lại KV cache mặc định chỉ số slot hợp lệ và bố cục bộ nhớ cố định. Tôi bổ sung xử lý biên và bố cục; chín bài kiểm thử GPU cùng ba ca con đều đạt.

**[Core ML Tools](https://github.com/apple/coremltools)**

- [![PR #2967 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/apple/coremltools/2967?style=flat-square&label=%232967)](https://github.com/apple/coremltools/pull/2967) Khi giải nén LUT dạng vector, bước chuyển đổi tạo một mảng trung gian lớn. Tra trực tiếp từng khối giúp phép thử CPU với dữ liệu tổng hợp giảm từ 5,000 xuống 1,974 ms và bộ nhớ đỉnh ghi nhận từ 37,32 xuống 2,20 MiB.

**[Stream2LLM](https://github.com/rajveerb/stream2llm)**

- [![PR #3 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/rajveerb/stream2llm/3?style=flat-square&label=%233)](https://github.com/rajveerb/stream2llm/pull/3) Benchmark bộ lập lịch từng có thể báo thành công dù log không có mẫu đo. Tôi cho trả mã lỗi 2 khi thiếu mẫu; sáu ca đối chứng hợp lệ vẫn chạy như trước.

**[CyberVerse](https://github.com/dsd2077/CyberVerse)**

- [![PR #64 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dsd2077/CyberVerse/64?style=flat-square&label=%2364)](https://github.com/dsd2077/CyberVerse/pull/64) Adapter LiteLLM gửi ảnh dưới dạng byte không đúng định dạng của API. Tôi chuyển sang cấu trúc bản tin ảnh đa phương thức chuẩn; cả 21 bài kiểm thử đạt.

</details>

<details>
<summary><strong>Thị giác máy tính, video và 3D</strong> · 9 dự án · 13 PR</summary>

<details>
<summary>LongVT · 5 PRs</summary>

[EvolvingLMMs-Lab/LongVT](https://github.com/EvolvingLMMs-Lab/LongVT)

- [![PR #28 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/28?style=flat-square&label=%2328)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) Prompt lập luận CharXiv lấy nhầm trường loại tác giả thay vì loại câu trả lời. Đổi đúng trường giúp số prompt khớp bản chuẩn tăng từ 234/1.000 lên 1.000/1.000 khi bỏ qua khoảng trắng; đây không phải độ chính xác của mô hình.
- [![PR #29 (đã gộp, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/29?style=flat-square&label=%2329)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) Video-MME có thể mất phụ đề với tệp `.MP4` và `.mkv`. Tôi sửa cách tìm phụ đề cho khớp với cách tìm tệp video và kiểm tra bằng bốn ca thử.
- [![PR #30 (đã gộp, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/30?style=flat-square&label=%2330)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) Khi các tác vụ tách cảnh kết thúc khác thứ tự gửi, mốc thời gian có thể bị gán sang video khác. Gắn mỗi tác vụ với đúng đầu vào giúp số kết quả khớp khi chạy từng video tăng từ 5/24 lên 24/24.
- [![PR #31 (đã gộp, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/31?style=flat-square&label=%2331)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) Công cụ tách cảnh trên CPU nạp cả thư viện sinh chú thích dù không dùng. Trì hoãn việc nạp giúp thời gian chạy trên clip hai phút giảm từ 23,10 xuống 4,63 giây, bộ nhớ RSS đỉnh từ 320 xuống 81 MiB.
- [![PR #32 (đã gộp, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/EvolvingLMMs-Lab/LongVT/32?style=flat-square&label=%2332)](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) Khâu chuẩn bị ảnh cho hỏi đáp video gọi FFmpeg nhiều lần. Tôi gom các lượt trích JPEG tương thích; với một clip 21 giây, thời gian giảm từ 17,75 xuống 3,95 giây và cả 213 ảnh giống từng byte.

</details>

**[InsTaG](https://github.com/Fictionarry/InsTaG)**

- [![PR #20 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Fictionarry/InsTaG/20?style=flat-square&label=%2320)](https://github.com/Fictionarry/InsTaG/pull/20) Dù đã tắt giới hạn số khung hình, phép cắt danh sách vẫn loại khung cuối. Tôi sửa nhánh này và kiểm tra cả độ khớp giữa khung hình với AU25; sáu ca thử bộ nạp trên CPU đều đạt.

**[docTR](https://github.com/mindee/doctr)**

- [![PR #2287 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/mindee/doctr/2287?style=flat-square&label=%232287)](https://github.com/mindee/doctr/pull/2287) Khi gộp các hộp thẳng trục vào một khung xoay, thuật toán có thể bỏ sót góc. Tôi giữ đủ bốn góc của mỗi hộp; ba ca từng lỗi đã đạt, cả bộ kiểm thử tập trung đạt 11/11.

**[DAP-MAE](https://github.com/CVI-SZU/DAP-MAE)**

- [![PR #4 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/CVI-SZU/DAP-MAE/4?style=flat-square&label=%234)](https://github.com/CVI-SZU/DAP-MAE/pull/4) Chuẩn hóa đám mây điểm có các điểm trùng nhau gây chia cho 0. Tôi xử lý riêng trường hợp bán kính bằng 0; số ca lỗi giảm từ 30/60 xuống 0, các mẫu không suy biến không đổi.

**[GDNet](https://github.com/Ian0926/GDNet)**

- [![PR #2 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Ian0926/GDNet/2?style=flat-square&label=%232)](https://github.com/Ian0926/GDNet/pull/2) Vùng cắt ảnh độ phân giải thấp và cao khi train có thể lệch nhau. Tôi gắn tọa độ gốc vào cùng lưới tỉ lệ; không còn cặp lệch trong 256 seed cho mỗi mức ×2, ×4 và ×8.

**[HICom](https://github.com/lntzm/HICom)**

- [![PR #5 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lntzm/HICom/5?style=flat-square&label=%235)](https://github.com/lntzm/HICom/pull/5) Khâu đánh giá Video-MME chỉ giữ một mẫu mỗi batch. Xử lý toàn bộ batch giúp đánh giá đủ 900 video thay vì 113 khi batch có tám mẫu; đây là độ bao phủ dữ liệu, không phải điểm mô hình.

**[OpenOCR](https://github.com/Topdu/OpenOCR)**

- [![PR #232 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Topdu/OpenOCR/232?style=flat-square&label=%23232)](https://github.com/Topdu/OpenOCR/pull/232) Bộ đánh giá phát hiện chữ dựng lại nhiều lần những đa giác đã hợp lệ. Tái sử dụng chúng giúp DetMetric giảm từ 85,53 xuống 26,95 ms trên mười cảnh có nhãn với 94 dự đoán tổng hợp; điểm số không đổi.

**[SDST](https://github.com/davidpujol/SDST)**

- [![PR #3 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/davidpujol/SDST/3?style=flat-square&label=%233)](https://github.com/davidpujol/SDST/pull/3) Với truy hồi một đoạn tham chiếu, bộ chấm tính lại độ giao nhau nhiều lần. Tính IoU một lần và dùng hạng của kết quả khớp đầu tiên giúp chấm nhanh gấp 2,56–2,76 lần trên 3.720 truy vấn với dự đoán tổng hợp, không đổi điểm.

**[NVIDIA Video Search and Summarization](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization)**

- [![PR #2904 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/NVIDIA-AI-Blueprints/video-search-and-summarization/2904?style=flat-square&label=%232904)](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) Khi gửi cảnh báo, hệ thống có thể lưu nhầm mã cảm biến thành mã luồng. Tôi kiểm tra mã luồng trước khi đưa vào cache; có sáu ca kiểm thử cho bước tra cứu.

</details>

<details>
<summary><strong>Tiếng nói, ngôn ngữ và truy hồi</strong> · 6 dự án · 6 PR</summary>

**[Underthesea](https://github.com/undertheseanlp/underthesea)**

- [![PR #1134 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/undertheseanlp/underthesea/1134?style=flat-square&label=%231134)](https://github.com/undertheseanlp/underthesea/pull/1134) Bước tách từ tiếng Việt không gán nhãn vẫn tạo từ điển nhãn rồi bỏ không. Bỏ bước thừa giúp thời gian CPU của hàm tách từ giảm từ 71,17 xuống 68,17 ms; 2.624 ca đối chiếu cho cùng kết quả.

**[pyroomacoustics](https://github.com/LCAV/pyroomacoustics)**

- [![PR #518 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/LCAV/pyroomacoustics/518?style=flat-square&label=%23518)](https://github.com/LCAV/pyroomacoustics/pull/518) Khi giới hạn là đại lượng vô hướng, bước chấm tiếng vọng vẫn tạo mặt nạ dày đặc. Tra các bin đã sắp thứ tự giúp riêng bước chấm giảm từ 202,389 xuống 36,230 ms trên dữ liệu mô phỏng 44,1 kHz, không tính thời gian mô phỏng.

**[Lhotse](https://github.com/lhotse-speech/lhotse)**

- [![PR #1701 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhotse-speech/lhotse/1701?style=flat-square&label=%231701)](https://github.com/lhotse-speech/lhotse/pull/1701) Một nhãn bắt đầu đúng lúc bản ghi kết thúc có thể còn sót lại sau khi cắt dù không còn thời lượng hợp lệ. Tôi loại các nhãn không giao với bản ghi; ba ca kiểm thử dòng lệnh đã đạt.

**[Silero VAD](https://github.com/snakers4/silero-vad)**

- [![PR #844 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/snakers4/silero-vad/844?style=flat-square&label=%23844)](https://github.com/snakers4/silero-vad/pull/844) Điều kiện ngưỡng loại nhầm cả đoạn nói dài đúng bằng thời lượng tối thiểu. Tôi sửa điều kiện để giữ cả trường hợp bằng ngưỡng; 21/21 ca kiểm thử đạt.

**[Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag)**

- [![PR #1 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Continuum-AI-Corp/spoken-multihop-rag/1?style=flat-square&label=%231)](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) Bộ chấm tỷ lệ lỗi từ giữ toàn bộ ma trận khoảng cách chỉnh sửa. Chỉ giữ các hàng cần cho bước kế tiếp giúp thời gian chấm và lập báo cáo trên CPU giảm từ 713,03 xuống 495,75 ms; 11.996 kết quả không đổi.

**[Utility-MRAG](https://github.com/Hcnaeg/utility-mrag)**

- [![PR #1 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Hcnaeg/utility-mrag/1?style=flat-square&label=%231)](https://github.com/Hcnaeg/utility-mrag/pull/1) Khi chuẩn hóa văn bản để chấm Visual-RAG ngoại tuyến, chương trình tạo lại tập dấu câu cho từng ký tự. Dùng chung một tập giúp một lượt chấm, kể cả khởi động, giảm từ 448,25 xuống 114,24 ms; kết quả JSON không đổi.

</details>

<details>
<summary><strong>Tính toán khoa học và công cụ học máy</strong> · 6 dự án · 6 PR</summary>

**[TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse)**

- [![PR #2 (đã gộp, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/ZhiningLiu1998/TimeFuse/2?style=flat-square&label=%232)](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) Các chỉ số dự báo tính lặp lại cùng một sai số. Dùng chung phần sai số này giúp thời gian chấm 2.785 cửa sổ ETTh1 giảm từ 14,668 xuống 7,404 ms; năm điểm số không đổi.

**[XGBoost](https://github.com/dmlc/xgboost)**

- [![PR #13006 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/dmlc/xgboost/13006?style=flat-square&label=%2313006)](https://github.com/dmlc/xgboost/pull/13006) Các cột số pandas lưu trong một chunk Arrow vẫn bị sao chép. Dùng trực tiếp dữ liệu giúp tạo DMatrix cho bảng tổng hợp 100.000 × 64 giảm từ 138,30 xuống 89,89 ms; kết quả dự đoán không đổi.

**[SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework)**

- [![PR #1 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/xswzaqnjimko/SENDAI_framework/1?style=flat-square&label=%231)](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) Bước tính Moran’s I duyệt lần lượt từng phần tử. Xử lý theo khối nhưng giữ nguyên thứ tự cộng giúp lượt chấm NDVI miền Tây Hoa Kỳ giảm từ 497,236 xuống 18,327 ms; 44 cặp đối chiếu khớp tuyệt đối.

**[TSFEL](https://github.com/fraunhoferportugal/tsfel)**

- [![PR #216 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/fraunhoferportugal/tsfel/216?style=flat-square&label=%23216)](https://github.com/fraunhoferportugal/tsfel/pull/216) Entropy sai với cửa sổ một hoặc hai mẫu. Tôi tách riêng trường hợp một mẫu và áp dụng đúng công thức cho hai mẫu; cả 3.631 ca đều khớp kết quả tham chiếu.

**[MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium)**

- [![PR #201 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Farama-Foundation/MO-Gymnasium/201?style=flat-square&label=%23201)](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) Mỗi bước môi trường tạo một mảng lặp cùng hệ số chiết khấu. Dùng broadcast cho giá trị vô hướng giúp thời gian bước trung vị giảm khoảng 11–13% trên ba môi trường; kết quả theo dõi không đổi ngoài thời gian chạy.

**[Branches](https://github.com/Chaoukia/branches)**

- [![PR #5 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/Chaoukia/branches/5?style=flat-square&label=%235)](https://github.com/Chaoukia/branches/pull/5) Tác vụ tìm kiếm chỉ kiểm tra thời hạn khi ghi tiến độ. Tách kiểm tra đồng hồ khỏi ghi log giúp cơ chế tự dừng vẫn hoạt động khi tắt log; sáu ca từng lỗi đều đạt.

</details>

<details>
<summary><strong>Công cụ phát triển</strong> · 2 dự án · 2 PR</summary>

**[CrossGL / CrossTL](https://github.com/CrossGL/crosstl)**

- [![PR #5839 (đã gộp, 2026-12-27)](https://img.shields.io/github/pulls/detail/state/CrossGL/crosstl/5839?style=flat-square&label=%235839)](https://github.com/CrossGL/crosstl/pull/5839) Lời gọi có tiền tố dành riêng chưa được chuyển đổi lọt qua năm bộ sinh mã đích. Từ chối các lời gọi này nhưng giữ nguyên hàm nội tại CUDA/HIP và hàm đã khai báo để tránh mã không hợp lệ; 727 ca kiểm thử tập trung đạt (14 ca bỏ qua) và toàn bộ CI (bao gồm Corpus) đều thành công.

**[CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar)**

- [![PR #5 (đang mở, 2026-12-24)](https://img.shields.io/github/pulls/detail/state/lhofer/CS50_Rails_Seminar/5?style=flat-square&label=%235)](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) Kho mã của buổi seminar chưa có cấu hình Gitpod. Tôi đề xuất một cấu hình workspace để người đóng góp có thể mở dự án mà không phải dựng lại môi trường cục bộ trước.

</details>

## Học AI bằng tiếng Việt

[AI4E](https://christopherohit.github.io/ai4e/) kết hợp bài giải thích với thí nghiệm tương tác mà bạn có thể chạy ngay trên trình duyệt.

[Các kho mã vừa cập nhật](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
