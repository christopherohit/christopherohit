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

### Nổi bật (Đã gộp)

| Dự án | Tình trạng trước đó | Tôi đã làm gì | Kết quả |
| :--- | :--- | :--- | :--- |
| [Basalt #5984](https://github.com/jesdga95/basalt/pull/5984) | Cơ chế chống sai lệch lấy mẫu chặn nhầm prompt-lookup ngay cả khi không có draft ngẫu nhiên nào được rút, khiến tốc độ sinh Mistral 5 Nano giảm gần một nửa. | Theo dõi xem bộ sinh draft có thực sự lấy mẫu ngẫu nhiên không (`last_drafts_drawn()`) và thu hẹp điều kiện chặn (`lookup_needs_guard()`), giữ nguyên bảo vệ chống sai lệch. | Maintainer đo ABBA trên RTX 5090: văn bản **256,3 → 490,3 tok/s**, công cụ **252,8 → 304,7 tok/s** (phản hồi khớp); kiểm tra độc lập trên Windows RTX 5090: chép văn bản **512 → 863 tok/s**, công cụ **543 → 680 tok/s**; toàn bộ CI xanh. |
| [Basalt #2660](https://github.com/jesdga95/basalt/pull/2660) | Khi bộ đệm socket của client còn byte chưa đọc trong lúc đang sinh văn bản, vòng theo dõi ngắt kết nối (`_watch_client`) quay liên tục làm nghẽn 100% một nhân CPU. | Chuyển cơ chế theo dõi sang `selectors` và tạm lùi ngắn trên `wake_r` khi phát hiện byte chưa đọc mà không làm mất dữ liệu trong bộ đệm. | Tải CPU của vòng theo dõi giảm từ **100% → 0,1%** một nhân trong phép thử 1 giây. |
| [Basalt #2760](https://github.com/jesdga95/basalt/pull/2760) | Các kernel CUDA BF16 và Q8 cửa sổ rộng (`T = 33..64`) chỉ chia cho 2 warp theo cột (8 warp/block), chưa tận dụng hết song song trên GPU. | Chia lại kernel `window_gemm` k8 cho 4 warp theo cột (`NT=2, CS=4`, 16 warp/block) và cập nhật đặc tả kernel tương ứng. | Nhanh hơn **1,17–2,56×** trên 14 kích thước đo với đầu ra giống hệt từng bit. |
| [CTranslate2 #2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | Khi gửi nhiều batch đồng bộ mà phát sinh lỗi giữa chừng, các tác vụ đã gửi trước đó vẫn chạy nền sau khi hàm gọi thoát, dễ gây crash truy cập bộ nhớ đã giải phóng (use-after-free). | Chờ toàn bộ future đã gửi hoàn tất trong `ReplicaPool::post_examples` và các bộ thu kết quả batch rồi mới ném lại ngoại lệ. | Loại bỏ crash use-after-free; **37** kiểm tra CI đạt (1 bỏ qua). |
| [LongVT #28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | Bộ tạo prompt CharXiv đọc nhầm trường người viết câu hỏi thay vì trường kiểu đáp án, khiến mô hình bị yêu cầu trả về số dù câu hỏi cần nhãn chữ. | Chuyển sang dùng trường `reasoning_a_type` để chọn câu hướng dẫn, giữ nguyên phần chấm điểm. | Số prompt khớp chính xác với bộ tạo CharXiv chuẩn tăng **234 → 1.000 / 1.000**. |
| [LongVT #31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | Công cụ tách cảnh trên CPU nạp sẵn `qwen_vl_utils` (khởi chạy cả PyTorch) ngay lúc import dù chỉ bước tiền xử lý caption mới dùng `fetch_video`. | Dời lệnh import `qwen_vl_utils` vào trong `process_video` để CLI tách cảnh CPU bỏ qua bước khởi tạo PyTorch. | Thời gian chạy giảm **23,1 → 4,6 s** và RAM đỉnh tiến trình cha giảm **320 → 81 MiB** (chạy 2 clip nóng: **11,02 → 2,01 s**, **317 → 77 MiB**). |
| [CrossTL #5839](https://github.com/CrossGL/crosstl/pull/5839) | Năm backend sinh mã shader (`metal`, `directx`, `slang`, `wgsl`, `mojo`) âm thầm xuất lời gọi tên dành riêng bắt đầu bằng `__` chưa khai báo thay vì từ chối như OpenGL/SPIR-V/Rust. | Bổ sung kiểm tra từ chối lời gọi `__` chưa khai báo đồng bộ cho cả 5 backend. | Chặn sạch mã shader không hợp lệ ở cả 5 backend; **727** test và toàn bộ Corpus CI đạt. |
| [docTR #2287](https://github.com/mindee/doctr/pull/2287) | Khi gộp khung thẳng với khung xoay, khung thẳng chỉ truyền 2 góc chéo vào hàm tính hình chữ nhật bao nhỏ nhất, làm cắt hụt một phần khung thẳng. | Mở rộng khung thẳng 2 điểm thành đủ 4 góc trước khi tính khung xoay bao ngoài. | Bộ test hình học mục tiêu tăng từ **8/11 → 11/11** đạt. |

<sub>Số liệu lấy từ phép thử và benchmark trong từng PR. 🟡 Đang mở = đang chờ review.</sub>

### Tất cả đóng góp

<details>
<summary><strong>Suy luận và phục vụ LLM</strong> · 10 dự án · 16 PR · 7 đã gộp</summary>

| Dự án | PR | Trước đó · Tôi đã làm gì · Kết quả | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Basalt](https://github.com/jesdga95/basalt) | [#2642](https://github.com/jesdga95/basalt/pull/2642) | **Trước đó:** Tab console bị ẩn vẫn liên tục vẽ lại và khởi động lại tới 576 hiệu ứng CSS SVG. **Đã làm:** Tạm dừng vẽ lại và hiệu ứng bản đồ Experts khi `document.hidden` là true. **Kết quả:** Mức tăng bộ nhớ nền giảm **886 MB → 4,8 MB**. | ✅ Đã gộp |
|  | [#2660](https://github.com/jesdga95/basalt/pull/2660) | **Trước đó:** `_watch_client` quay vòng liên tục khi socket còn byte chưa đọc lúc đang sinh văn bản. **Đã làm:** Dùng `selectors` kết hợp tạm lùi ngắn trên `wake_r` mà không tiêu thụ byte chưa đọc. **Kết quả:** CPU giảm **100% → 0,1%** một nhân. | ✅ Đã gộp |
|  | [#2760](https://github.com/jesdga95/basalt/pull/2760) | **Trước đó:** Kernel CUDA BF16/Q8 cửa sổ rộng (`T = 33..64`) chỉ dùng 2 warp theo cột (8 warp/block). **Đã làm:** Chia `window_gemm` k8 cho 4 warp theo cột (16 warp/block). **Kết quả:** Nhanh hơn **1,17–2,56×** trên 14 kích thước, đầu ra khớp từng bit. | ✅ Đã gộp |
|  | [#4307](https://github.com/jesdga95/basalt/pull/4307) | **Trước đó:** Trên CPU AVX-512, nhánh K-quant và `IQ4_XS` phải rơi về AVX2 hoặc dot từng token nên giải mã lặp trọng số mỗi token. **Đã làm:** Viết kernel hàng đa token AVX-512 giải mã trọng số một lần cho nhiều token. **Kết quả:** Giảm **1,8–2,5%** thời gian CPU, đầu ra không đổi. | ✅ Đã gộp |
|  | [#5984](https://github.com/jesdga95/basalt/pull/5984) | **Trước đó:** Cơ chế chống sai lệch lấy mẫu chặn cả prompt-lookup khi draft chạy tất định hoặc không rút ngẫu nhiên, làm giảm gần nửa tốc độ. **Đã làm:** Thêm `ModelSession::last_drafts_drawn()` và thu hẹp `SuffixDrafter::lookup_needs_guard()`, giữ nguyên bảo vệ chống sai lệch. **Kết quả:** Maintainer đo RTX 5090 ABBA: văn bản **256,3 → 490,3 tok/s**, công cụ **252,8 → 304,7 tok/s**; Windows độc lập: chép văn bản **512 → 863 tok/s**, công cụ **543 → 680 tok/s**; CI xanh. | ✅ Đã gộp |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) | [#2300](https://github.com/OpenNMT/CTranslate2/pull/2300) | **Trước đó:** Lỗi giữa chừng khi gửi nhiều batch đồng bộ để mặc worker chạy nền sau khi thoát hàm, gây use-after-free. **Đã làm:** Chờ các future đã gửi hoàn tất trước khi ném lại lỗi. **Kết quả:** **37** kiểm tra CI đạt (1 bỏ qua). | ✅ Đã gộp |
| [CyberVerse](https://github.com/dsd2077/CyberVerse) | [#64](https://github.com/dsd2077/CyberVerse/pull/64) | **Trước đó:** `LiteLLMPlugin` truyền thẳng dict chứa ảnh dạng `bytes` thô vào `litellm.acompletion()`, làm lỗi tuần tự hóa JSON. **Đã làm:** Chuyển ảnh sang định dạng data-URL chuẩn OpenAI/LiteLLM trước khi gọi `acompletion()`. **Kết quả:** **21/21** test đạt. | ✅ Đã gộp |
| [Ray](https://github.com/ray-project/ray) | [#69701](https://github.com/ray-project/ray/pull/69701) | **Trước đó:** Sau đợt tải cao, `PrefixCacheAffinityRouter` tiếp tục chia đều request qua mọi bản sao prefix nên bản sao thừa không bị đào thải, khiến prefill cao kéo dài. **Đã làm:** Ưu tiên replica vừa truy cập gần nhất khi cùng độ dài khớp hiệu dụng (bỏ qua nhiễu đuôi dưới 1 block `<= 64` ký tự). **Kết quả:** 51/51 test `PrefixTree` đạt; mô phỏng giảm **8,0–8,2×** token prefill sau burst (`617k/640k → 76,8k/78,4k`, về `1,00` replica/doc); DCO xanh. | 🟡 Đang mở |
| [LocalAI](https://github.com/mudler/LocalAI) | [#14196](https://github.com/mudler/LocalAI/pull/14196) | **Trước đó:** Một chuỗi JSON lỗi khiến bộ phân tích hàm bỏ qua dấu `{` mở của lời gọi công cụ hợp lệ ngay sau đó. **Đã làm:** Giữ lại dấu `{` khi khôi phục từ JSON hỏng. **Kết quả:** **273** test đạt; bot maintainer xác nhận bug, DCO xanh. | 🟡 Đang mở |
|  | [#14197](https://github.com/mudler/LocalAI/pull/14197) | **Trước đó:** Nội dung người dùng chứa token bắt đầu suy luận có thể bật nhầm chế độ “thinking”. **Đã làm:** Chỉ kiểm tra token mở đầu suy luận ở cuối prompt đã render. **Kết quả:** **173** test đạt; bot maintainer xác nhận bug, DCO xanh. | 🟡 Đang mở |
|  | [#14206](https://github.com/mudler/LocalAI/pull/14206) | **Trước đó:** Endpoint `/api/chat` kiểu Ollama làm rơi `tools` và không trả `tool_calls`. **Đã làm:** Chuyển tiếp `tools` và trả về `tool_calls` đầy đủ. **Kết quả:** **65** test đạt; bot maintainer xác nhận bug, DCO xanh. | 🟡 Đang mở |
| [Splash](https://github.com/incoai/splash) | [#1451](https://github.com/incoai/splash/pull/1451) | **Trước đó:** API key phải truyền qua tham số dòng lệnh hoặc biến môi trường. **Đã làm:** Thêm `--api-key-file` kèm cảnh báo quyền tệp quá rộng. **Kết quả:** Test cục bộ đạt; CI chờ maintainer duyệt. | 🟡 Đang mở |
| [vLLM](https://github.com/vllm-project/vllm) | [#74081](https://github.com/vllm-project/vllm/pull/74081) | **Trước đó:** Metadata ánh xạ LoRA được nạp qua nhiều bước rời. **Đã làm:** Gộp bước nạp UVA vào một kernel duy nhất. **Kết quả:** Thành phần giảm **0,91 → 0,21 ms**; E2E offload 8K ngang nhau (`±0,5%`, chạy `15–30%` số step). | 🟡 Đang mở |
| [SGLang](https://github.com/sgl-project/sglang) | [#57757](https://github.com/sgl-project/sglang/pull/57757) | **Trước đó:** `shuffle_5d_cache` thiếu chặn slot âm, tràn offset 32-bit và lỗi constexpr khi chỉ có 1 KV head. **Đã làm:** Bổ sung kiểm tra biên, offset int64, bố cục bộ nhớ và test hồi quy. | 🟡 Đang mở |
| [Core ML Tools](https://github.com/apple/coremltools) | [#2967](https://github.com/apple/coremltools/pull/2967) | **Trước đó:** Giải nén vector LUT cấp phát mảng tạm rất lớn. **Đã làm:** Tra cứu khối trực tiếp không cần mảng trung gian. **Kết quả:** Thời gian **5,0 → 2,0 ms**, bộ nhớ **37 → 2,2 MiB**. | 🟡 Đang mở |
| [Stream2LLM](https://github.com/rajveerb/stream2llm) | [#3](https://github.com/rajveerb/stream2llm/pull/3) | **Trước đó:** Benchmark lập lịch vẫn báo thành công dù không có dữ liệu log nào. **Đã làm:** Báo lỗi rõ ràng khi không thu được bản ghi đo. | 🟡 Đang mở |

</details>

<details>
<summary><strong>Thị giác máy tính, video và 3D</strong> · 11 dự án · 16 PR · 8 đã gộp</summary>

| Dự án | PR | Trước đó · Tôi đã làm gì · Kết quả | Trạng thái |
| :--- | :--- | :--- | :--- |
| [LongVT](https://github.com/EvolvingLMMs-Lab/LongVT) | [#28](https://github.com/EvolvingLMMs-Lab/LongVT/pull/28) | **Trước đó:** Prompt CharXiv đọc nhầm trường tác giả câu hỏi thay vì kiểu đáp án. **Đã làm:** Dùng đúng trường `reasoning_a_type`. **Kết quả:** Khớp bản chuẩn **234 → 1.000 / 1.000**. | ✅ Đã gộp |
|  | [#29](https://github.com/EvolvingLMMs-Lab/LongVT/pull/29) | **Trước đó:** Video-MME nhận diện được video `.MP4`/`.mkv` nhưng bộ lấy mẫu phụ đề chỉ mở đường dẫn `.mp4` chữ thường nên rơi phụ đề. **Đã làm:** Dùng chung hàm phân giải đường dẫn cho cả hai nhánh. **Kết quả:** Video `.MP4` và `.mkv` giữ phụ đề giống hệt `.mp4`. | ✅ Đã gộp |
|  | [#30](https://github.com/EvolvingLMMs-Lab/LongVT/pull/30) | **Trước đó:** CLI tách cảnh đọc kết quả worker theo thứ tự hoàn thành như thể thứ tự gửi vào, làm gắn nhầm mốc cảnh sang video khác. **Đã làm:** Ánh xạ từng future với đúng video đầu vào ở cả hai pool. **Kết quả:** Gắn đúng video tăng **5/24 → 24/24**. | ✅ Đã gộp |
|  | [#31](https://github.com/EvolvingLMMs-Lab/LongVT/pull/31) | **Trước đó:** Tách cảnh trên CPU nạp sẵn `qwen_vl_utils` và khởi chạy PyTorch dù không dùng `fetch_video`. **Đã làm:** Dời import vào trong `process_video`. **Kết quả:** Thời gian **23,1 → 4,6 s**, RAM **320 → 81 MiB**. | ✅ Đã gộp |
|  | [#32](https://github.com/EvolvingLMMs-Lab/LongVT/pull/32) | **Trước đó:** Bộ lọc VLM QA gọi một tiến trình FFmpeg riêng cho từng khung ảnh JPEG. **Đã làm:** Gộp tối đa 8 lần seek trong một tiến trình FFmpeg trên clip đã chuẩn hóa kèm cơ chế dự phòng an toàn. **Kết quả:** Thời gian trích xuất **17,8 → 4,0 s**, ảnh đầu ra giống hệt. | ✅ Đã gộp |
| [docTR](https://github.com/mindee/doctr) | [#2287](https://github.com/mindee/doctr/pull/2287) | **Trước đó:** Gộp khung thẳng với khung xoay chỉ truyền 2 góc chéo của khung thẳng, làm cắt hụt khung. **Đã làm:** Mở rộng khung thẳng thành đủ 4 góc trước khi tìm khung xoay bao ngoài. **Kết quả:** Test hình học đạt **8/11 → 11/11**. | ✅ Đã gộp |
| [DAP-MAE](https://github.com/CVI-SZU/DAP-MAE) | [#4](https://github.com/CVI-SZU/DAP-MAE/pull/4) | **Trước đó:** Các loader ModelNet chia đám mây điểm đã quy tâm cho bán kính ngay cả khi bán kính bằng 0, sinh `NaN`/`Inf`. **Đã làm:** Bỏ qua phép chia tỉ lệ khi bán kính bằng 0 trên cả 3 loader. **Kết quả:** Số ca lỗi giảm **30 → 0** (60/60 đạt). | ✅ Đã gộp |
| [ai-avatar-system](https://github.com/PunithVT/ai-avatar-system) | [#42](https://github.com/PunithVT/ai-avatar-system/pull/42) | **Trước đó:** `seed_demo.py` crash `TypeError` khi gặp lỗi HTTP 401/403 hoặc phản hồi danh sách avatar không phải list thay vì báo nguyên nhân thực. **Đã làm:** Kiểm tra mã HTTP và cấu trúc phản hồi trong `seed_demo.py`, đồng thời bổ sung 7 unit test trong `test_seed_demo.py`. **Kết quả:** Toàn bộ CI chạy (Backend Lint, Backend Tests, Backend Audit, Deployment Config, Docker Build) đều xanh và PR đã được gộp. | ✅ Đã gộp |
| [NVIDIA VSS](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization) | [#2904](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2904) | **Trước đó:** `_resolve_stream_id` có thể lưu nhầm mã cảm biến thành mã luồng trong cache. **Đã làm:** Không cache mã cảm biến vào bộ đệm mã luồng. | 🟡 Đang mở |
|  | [#2912](https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization/pull/2912) | **Trước đó:** Đặt `KAFKA_ENABLED=false` không tắt được bus Kafka sinh thông điệp và bus lỗi trong RT-VLM. **Đã làm:** Tôn trọng `KAFKA_ENABLED=false` cho cả hai bus Kafka (giữ nguyên Redis), truyền biến qua Compose độc lập và đồng bộ tài liệu. **Kết quả:** 9/9 ca trích xuất đạt; Greptile **5/5** (0 lỗi); CI chờ maintainer duyệt. | 🟡 Đang mở |
| [InsTaG](https://github.com/Fictionarry/InsTaG) | [#20](https://github.com/Fictionarry/InsTaG/pull/20) | **Trước đó:** Tắt giới hạn góc nhìn làm rơi mất khung hình cuối. **Đã làm:** Giữ nguyên khung cuối khi không đặt giới hạn. | 🟡 Đang mở |
| [GDNet](https://github.com/Ian0926/GDNet) | [#2](https://github.com/Ian0926/GDNet/pull/2) | **Trước đó:** Vùng cắt huấn luyện độ phân giải thấp và cao có thể bị lệch tọa độ. **Đã làm:** Đồng bộ tọa độ cắt cho cả hai nhánh. **Kết quả:** **0** lần lệch trong 768 lần chạy. | 🟡 Đang mở |
| [HICom](https://github.com/lntzm/HICom) | [#5](https://github.com/lntzm/HICom/pull/5) | **Trước đó:** Đánh giá Video-MME chỉ xử lý 1 mẫu mỗi batch khi `batch_size > 1`. **Đã làm:** Đánh giá đầy đủ mọi mẫu trong batch. **Kết quả:** Số video được đánh giá tăng **113 → 900**. | 🟡 Đang mở |
| [OpenOCR](https://github.com/Topdu/OpenOCR) | [#232](https://github.com/Topdu/OpenOCR/pull/232) | **Trước đó:** Quá trình đánh giá phát hiện chữ kiểm tra hợp lệ đa giác lặp lại nhiều lần. **Đã làm:** Tái sử dụng các đa giác đã kiểm tra. **Kết quả:** **85,5 → 27,0 ms**, điểm số không đổi. | 🟡 Đang mở |
| [SDST](https://github.com/davidpujol/SDST) | [#3](https://github.com/davidpujol/SDST/pull/3) | **Trước đó:** Tính Average Precision cửa sổ đơn tính lặp độ chồng lấp nhiều lần. **Đã làm:** Chỉ tính độ chồng lấp một lần. **Kết quả:** Nhanh hơn **2,6–2,8×**, kết quả giữ nguyên. | 🟡 Đang mở |
| [gemini-youtube-automation](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation) | [#13](https://github.com/ChaitanyaEswarRajeshJakki/gemini-youtube-automation/pull/13) | **Trước đó:** Bài học trùng tiêu đề bị ghi đè nhầm khi đánh dấu hoàn thành theo tên. **Đã làm:** Đánh dấu hoàn thành theo chỉ số bài học. **Kết quả:** Đã xác minh ca hồi quy cục bộ. | 🟡 Đang mở |

</details>

<details>
<summary><strong>Tiếng nói, ngôn ngữ và truy hồi</strong> · 6 dự án · 6 PR · 2 đã gộp</summary>

| Dự án | PR | Trước đó · Tôi đã làm gì · Kết quả | Trạng thái |
| :--- | :--- | :--- | :--- |
| [Underthesea](https://github.com/undertheseanlp/underthesea) | [#1134](https://github.com/undertheseanlp/underthesea/pull/1134) | **Trước đó:** Hàm `word_tokenize` không gán nhãn vẫn dựng danh sách khớp và trích dict nhãn cho từng token rồi mới bỏ đi. **Đã làm:** Đọc trực tiếp token khớp từ iterator regex cho nhánh không gán nhãn, giữ nguyên nhánh có nhãn. **Kết quả:** Thời gian CPU giảm **71,2 → 68,2 ms** trên 4 văn bản tiếng Việt mẫu. | ✅ Đã gộp |
| [pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | [#518](https://github.com/LCAV/pyroomacoustics/pull/518) | **Trước đó:** `sweeping_echo_measure` tạo mặt nạ thời gian-tần số dày đặc cho từng độ dốc. **Đã làm:** Tra trực tiếp khoảng tần số trên các bin đã sắp xếp cho biên vô hướng, giữ nguyên thứ tự khung. **Kết quả:** Trung vị thời gian chấm CPU giảm **202 → 36 ms**, điểm số giữ nguyên. | ✅ Đã gộp |
| [Lhotse](https://github.com/lhotse-speech/lhotse) | [#1701](https://github.com/lhotse-speech/lhotse/pull/1701) | **Trước đó:** Sau khi cắt đoạn ghi âm, các nhãn bắt đầu tại hoặc vượt quá điểm kết thúc vẫn bị giữ lại. **Đã làm:** Loại bỏ các nhãn nằm ngoài bản ghi sau khi cắt. | 🟡 Đang mở |
| [Silero VAD](https://github.com/snakers4/silero-vad) | [#844](https://github.com/snakers4/silero-vad/pull/844) | **Trước đó:** So sánh chặt làm rơi các đoạn tiếng nói dài đúng bằng ngưỡng tối thiểu. **Đã làm:** Giữ lại đoạn đạt đúng ngưỡng độ dài tối thiểu. | 🟡 Đang mở |
| [Spoken Multi-hop RAG](https://github.com/Continuum-AI-Corp/spoken-multihop-rag) | [#1](https://github.com/Continuum-AI-Corp/spoken-multihop-rag/pull/1) | **Trước đó:** Bộ chấm WER cấp phát toàn bộ ma trận khoảng cách chỉnh sửa 2D. **Đã làm:** Đổi sang mảng cuộn theo hàng. **Kết quả:** **713 → 496 ms**, kết quả giữ nguyên. | 🟡 Đang mở |
| [Utility-MRAG](https://github.com/Hcnaeg/utility-mrag) | [#1](https://github.com/Hcnaeg/utility-mrag/pull/1) | **Trước đó:** Bộ chấm Visual-RAG ngoại tuyến tạo lại tập dấu câu liên tục. **Đã làm:** Dùng chung một tập dấu câu cố định. **Kết quả:** **448 → 114 ms**, đầu ra không đổi. | 🟡 Đang mở |

</details>

<details>
<summary><strong>Tính toán khoa học và công cụ ML</strong> · 7 dự án · 7 PR · 1 đã gộp</summary>

| Dự án | PR | Trước đó · Tôi đã làm gì · Kết quả | Trạng thái |
| :--- | :--- | :--- | :--- |
| [TimeFuse](https://github.com/ZhiningLiu1998/TimeFuse) | [#2](https://github.com/ZhiningLiu1998/TimeFuse/pull/2) | **Trước đó:** `metric()` tính lặp lại sai số dư, MSE và sai số tương đối riêng cho từng chỉ số dự báo. **Đã làm:** Tái sử dụng kết quả trung gian trong hàm chấm tổng hợp, giữ nguyên API và thứ tự chỉ số. **Kết quả:** Thời gian chấm ETTh1 trên CPU giảm **14,7 → 7,4 ms**. | ✅ Đã gộp |
| [XGBoost](https://github.com/dmlc/xgboost) | [#13006](https://github.com/dmlc/xgboost/pull/13006) | **Trước đó:** Cột số pandas Arrow chỉ có 1 chunk vẫn bị sao chép thừa. **Đã làm:** Bỏ bước sao chép không cần thiết. **Kết quả:** **138 → 90 ms**. | 🟡 Đang mở |
| [SENDAI Framework](https://github.com/xswzaqnjimko/SENDAI_framework) | [#1](https://github.com/xswzaqnjimko/SENDAI_framework/pull/1) | **Trước đó:** Phép tính Moran’s I chạy không chia khối trên mảng lớn. **Đã làm:** Tính theo khối trong khi giữ nguyên thứ tự cộng dồn. **Kết quả:** **497 → 18 ms**, kết quả khớp tuyệt đối. | 🟡 Đang mở |
| [TSFEL](https://github.com/fraunhoferportugal/tsfel) | [#216](https://github.com/fraunhoferportugal/tsfel/pull/216) | **Trước đó:** Hàm entropy lỗi với cửa sổ chỉ có 1 hoặc 2 mẫu. **Đã làm:** Xử lý tường minh cửa sổ 1 và 2 mẫu. | 🟡 Đang mở |
| [MO-Gymnasium](https://github.com/Farama-Foundation/MO-Gymnasium) | [#201](https://github.com/Farama-Foundation/MO-Gymnasium/pull/201) | **Trước đó:** Hệ số chiết khấu vô hướng tạo mảng mới ở mọi bước chạy. **Đã làm:** Tránh cấp phát mảng lặp lại mỗi bước. **Kết quả:** Mỗi bước nhanh hơn **~11–13%**. | 🟡 Đang mở |
| [Branches](https://github.com/Chaoukia/branches) | [#5](https://github.com/Chaoukia/branches/pull/5) | **Trước đó:** Giới hạn thời gian tìm kiếm chỉ được kiểm tra khi bật log tiến độ. **Đã làm:** Kiểm tra giới hạn thời gian độc lập với trạng thái log. | 🟡 Đang mở |
| [RAI](https://github.com/RobotecAI/rai) | [#913](https://github.com/RobotecAI/rai/pull/913) | **Trước đó:** So khớp chuỗi con gây nhận nhầm trạng thái `STOPPED` trong demo nông nghiệp. **Đã làm:** Siết chặt điều kiện nhận diện trạng thái. **Kết quả:** 13/13 ca hồi quy đạt cục bộ; CI chờ duyệt. | 🟡 Đang mở |

</details>

<details>
<summary><strong>Công cụ phát triển</strong> · 3 dự án · 3 PR · 2 đã gộp</summary>

| Dự án | PR | Trước đó · Tôi đã làm gì · Kết quả | Trạng thái |
| :--- | :--- | :--- | :--- |
| [CrossTL](https://github.com/CrossGL/crosstl) | [#5839](https://github.com/CrossGL/crosstl/pull/5839) | **Trước đó:** 5 backend `metal`, `directx`, `slang`, `wgsl`, `mojo` âm thầm phát mã cho lời gọi `__` chưa khai báo thay vì báo lỗi như OpenGL/SPIR-V/Rust. **Đã làm:** Thêm bước từ chối lời gọi tiền tố dành riêng chưa khai báo ở cả 5 backend. **Kết quả:** **727** test và toàn bộ Corpus CI đạt. | ✅ Đã gộp |
| [localdive](https://github.com/EschatiaLabs/localdive) | [#507](https://github.com/EschatiaLabs/localdive/pull/507) | **Trước đó:** `scripts/check_docs.py` kiểm tra cờ CLI bằng tìm chuỗi con đơn thuần, khiến cờ sai như `--no` vẫn lọt nhờ khớp trong `--no-voice`. **Đã làm:** Trích xuất tên tùy chọn dài nguyên vẹn bằng regex (`extract_help_flags`) và so khớp nguyên tên cờ. **Kết quả:** Kiểm tra hồi quy giả lập và CI đạt. | ✅ Đã gộp |
| [CS50 Rails Seminar](https://github.com/lhofer/CS50_Rails_Seminar) | [#5](https://github.com/lhofer/CS50_Rails_Seminar/pull/5) | **Trước đó:** Dự án chưa có môi trường chạy nhanh trên trình duyệt. **Đã làm:** Thêm cấu hình Gitpod để mở dự án chỉ với một cú nhấp. | 🟡 Đang mở |

</details>

## Học AI bằng tiếng Việt

[AI4E](https://christopherohit.github.io/ai4e/) kết hợp bài giải thích với thí nghiệm tương tác mà bạn có thể chạy ngay trên trình duyệt.

[Các kho mã vừa cập nhật](https://github.com/christopherohit/christopherohit/blob/main/README.md#learn-ai-in-vietnamese)
