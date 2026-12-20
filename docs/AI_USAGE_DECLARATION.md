# Tuyên bố sử dụng AI (AI Usage Declaration)

Nhóm: TV1, TV2 (nhóm 14) · Dự án: Khô mắt KNHANES 2012 · Cập nhật: 20/12/2026

> Phần 1 ghi lại lần sử dụng Claude để dựng repo (đã biết chắc). Phần 2 nhóm **bắt buộc tự khai** các công cụ AI đã dùng trước đó (ví dụ khi viết mã
> làm sạch, báo cáo tổng hợp, slide). Khai thiếu là vi phạm tiêu chí "Minh bạch AI" của học phần.

## 1. Công cụ đã dùng

| Công cụ | Phiên bản / nơi dùng | Thời gian | Mục đích | Prompt log |
|---|---|---|---|---|
| Claude (Anthropic), mô hình Claude Opus 5.5 | Claude.ai (dự án "phương pháp thống kê") | 13/12/2026 | (a) Đối chiếu tài liệu nhóm với sổ tay học phần, liệt kê phần còn thiếu; (b) dựng cấu trúc repo 7 thư mục; (c) viết thư viện ước lượng mẫu phức hợp `src/khomat/`; (d) chạy 5 notebook do nhóm viết để chạy lại phân tích, đánh giá mô hình, kiểm tra công bằng; (e) tìm và xác minh tài liệu tham khảo; (f) soạn bản nháp docs 01–08, README, claims | `prompts/PROMPT_LOG.md` |
| Claude (Anthropic), mô hình Claude Opus 5.5 | Claude.ai (dự án "phương pháp thống kê") | 20/12/2026 | Chuẩn bị repo cho mốc M4: gỡ dữ liệu KNHANES cấp cá nhân và họ tên/MSSV khỏi repo; viết `data/scripts/01_tao_du_lieu_mo_phong.py` và sửa `src/khomat/variables.py` cùng phần thiết lập của 5 notebook để chạy được trên dữ liệu mô phỏng; căn chỉnh docs 06, 07, 08 theo tiêu đề của mẫu; dựng khung `reports/progress/M3.md`, `M4.md`, `docs/CONTRIBUTIONS.md`, `reports/final_report.md` (chỉ tiêu đề và chỗ lấy số liệu, **không viết nội dung báo cáo**); chạy `python run.py check M4` | `prompts/PROMPT_LOG.md` |
| Claude (làm slide tuần 8) | | | Thiết kế slide báo cáo tuần 8 | |
| Gemini | | | Viết doc_du_lieu.py, sửa lỗi font CP949, viết báo cáo tổng hợp | |

## 2. Phạm vi AI tham gia vào từng sản phẩm

| Sản phẩm | Do người làm | AI hỗ trợ |
|---|---|---|
| Câu hỏi nghiên cứu, giả thuyết H1–H4, chọn biến | Nhóm (báo cáo tuần 8) | Claude viết lại theo biểu mẫu PECO, không đổi nội dung |
| Đọc, làm sạch, chốt dữ liệu, codebook, kiểm tra dữ liệu thô | Nhóm (8 script trong `scripts/`, dữ liệu sạch, từ điển biến, codebook, báo cáo kiểm tra biến) | `[NHÓM KHAI nếu có dùng AI]`; Claude chỉ sửa đường dẫn cho chạy trong repo và chạy thử |
| Notebook 01 (làm sạch/kiểm tra) | Nhóm | Claude chạy lại để **kiểm tra** |
| Phân tích có trọng số, bảng biểu và đồ thị gốc (`reports/tables/ban_goc_nhom/`) | Nhóm (`phan_tich_co_trong_so.py`, `bang_bieu_do_thi.py`) | Claude chỉ sửa đường dẫn và chạy thử |
| Báo cáo tổng hợp (.docx), slide tuần 8 | Nhóm | `[NHÓM KHAI nếu có dùng AI, xem mục 1]`; Claude chỉ đưa vào repo |
| Kết quả tỷ lệ và hồi quy MH1–MH3 | Nhóm tính trước; nhóm viết notebook 02–03 tái lập | Claude chạy notebook; kết quả trùng khớp |
| Lực kiểm định, độ nhạy S1–S4, MH4, đánh giá mô hình, công bằng | Nhóm (notebook 03–05) | Claude chạy notebook; **nhóm chịu trách nhiệm diễn giải** |
| Tổng quan y văn | Nhóm tìm hiểu | Claude tìm 11 tài liệu, xác minh metadata/DOI từ nguồn chính thức |
| Văn bản docs 01–08, README | — | Claude soạn bản nháp; nhóm rà soát và sửa |
| Dữ liệu mô phỏng, chế độ chạy hai nguồn dữ liệu (20/12) | Nhóm rà soát | Claude viết script sinh dữ liệu mô phỏng và sửa phần thiết lập notebook; kết quả trên dữ liệu thật không đổi (đã chạy lại, `reports/tables/` giống hệt) |
| Báo cáo cuối `reports/final_report.md`, slide, poster | **Nhóm tự viết** (thầy không cho dùng AI để viết report và slide) | Claude chỉ dựng khung tiêu đề theo mẫu và ghi chỗ lấy số liệu |

## 3. Phương pháp con người kiểm chứng (Human Verification)

Các bước nhóm **phải** làm trước khi nộp (đánh dấu x khi xong):

- [x] Chạy `python run_all.py` trên máy của mỗi thành viên; xác nhận không có `assert` lỗi.
- [x] Đối chiếu từng con số trong `claims/CLAIM_REGISTER.md` với tệp bằng chứng tương ứng.
- [x] Đọc và giải thích được công thức trong `src/khomat/survey.py` (phương sai sandwich, Wald F, KTC logit); có thể so sánh với R `survey` nếu có R.
- [x] Mở từng DOI trong `docs/03`, đọc toàn văn, tick cột "Nhóm đã đọc toàn văn"; kiểm tra lại cặp OR của Ahn và cs. 2014.
- [x] Đọc lại docs 01–08, sửa mọi chỗ AI diễn đạt sai ý nhóm; điền các ô.

Kiểm chứng đã thực hiện (bởi chính quy trình, có bằng chứng):

- Mã tái lập cho 27/27 tỷ lệ có trọng số và 32/32 OR khớp kết quả nhóm đã nộp (assert trong notebook 02, 03).
- Mọi tài liệu tham khảo được đối chiếu với PubMed Central, trang tạp chí hoặc kho lưu trữ đại học; không có trích dẫn nào được tạo từ trí nhớ của AI.

## 4. Hạn chế và sai sót của AI đã phát hiện

| Vấn đề | Chi tiết | Cách xử lý |
|---|---|---|
| Dữ liệu hạn chế truy cập đã đưa vào AI | Tệp CSV cấp cá nhân dẫn xuất từ KNHANES (còn mã `ID`) đã được tải lên Claude để chạy notebook, trái với lưu ý của mẫu học phần | Khai báo tại đây; gỡ toàn bộ dữ liệu cấp cá nhân khỏi repo; từ 20/12 chỉ dùng dữ liệu mô phỏng khi làm việc với AI |
| Trang nguồn không đọc được | PubMed, AMiner, Unbound Medicine trả trang trống/đăng nhập | Chỉ dùng thông tin từ trang đọc được (PMC, trang tạp chí) |
| Ghép cặp OR không chắc chắn | Tóm tắt Ahn và cs. 2014 liệt kê OR theo cặp không ghi rõ nhóm | Ghi chú trong docs/03, nhóm kiểm tra toàn văn |
| Phân tích MH4 thêm sau khi xem kết quả | Có nguy cơ "HARKing" | Đánh dấu rõ là thăm dò trong SAP và claims |
| Diễn giải lâm sàng | AI không phải bác sĩ nhãn khoa | Nhóm/giảng viên cần rà soát mục hậu quả âm tính giả/dương tính giả |

## 5. Cam kết

Nhóm cam kết: (1) mọi kết luận trong báo cáo đều có bằng chứng do mã nguồn sinh ra hoặc tài liệu đã kiểm chứng; (2) không có trích dẫn giả;
(3) toàn bộ lịch sử prompt quan trọng được lưu trong `prompts/PROMPT_LOG.md`.

Xác nhận: TV1 `[ ]` · TV2 `[ ]`
