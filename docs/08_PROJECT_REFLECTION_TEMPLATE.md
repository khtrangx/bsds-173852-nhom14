# 08. Tổng kết & Bài học kinh nghiệm (Project Reflection)

> Phần dưới gồm (A) bài học rút ra từ quá trình kiểm toán và tái lập mà nhóm có thể dùng ngay, và (B) phần **nhóm bắt buộc tự viết** bằng trải nghiệm thật của mình.
> Giảng viên chấm phần này dựa trên sự phản tư cá nhân; đừng để nguyên mẫu.

> Tương ứng mẫu học phần: **Khó khăn và cách vượt qua** → mục A và B2; **Quyết định sẽ làm khác** → B2 mục 3; **Hướng phát triển** → mục C.

## A. Bài học kỹ thuật (đã ghi nhận trong dự án)

| Thách thức | Cách xử lý | Bài học |
|---|---|---|
| Nhãn tiếng Hàn trong `.sav` bị lỗi font (CP949) và lệch cột CSV ở 6 biến trọng số | Đọc `latin1` → giải mã `cp949` → lưu `utf-8-sig`; dùng `csv.reader` | Kiểm tra mã hóa ký tự ngay khi nhập dữ liệu |
| Mã 8/9 vừa là mã thiếu (câu hỏi) vừa là mã thật (`region` = Gyeonggi/Gangwon) | Danh sách trắng theo từng biến thay vì thay thế mã toàn cục | Không bao giờ thay mã thiếu "đại trà" |
| Dữ liệu khảo sát có trọng số, tầng, cụm | Phương sai tuyến tính hóa Taylor, df = 167, phân tích miền con | Bỏ qua thiết kế làm KTC hẹp giả tạo (DEFF hệ số 1,1–2,3) |
| Biến "lần khám mắt gần nhất" có vẻ là yếu tố nguy cơ | Loại khỏi mô hình (đảo ngược nhân quả, Hình 3: 65% người có cả chẩn đoán và triệu chứng đã khám trong 1 năm so với 25% người không bệnh) | Nghĩ về chiều nhân quả trước khi chọn biến |
| Báo cáo ghi n = 5.160 nhưng mô hình thật có n = 5.341/5.329; vài con số trong lời văn lệch bảng | Pipeline tự đối chiếu với bảng gốc bằng `assert`; claim register | Viết số liệu từ bảng do code sinh ra, không gõ tay |
| Mô hình "tốt về trung bình" nhưng bất công theo giới khi áp ngưỡng | Đánh giá theo phân nhóm | Luôn đánh giá hiệu năng theo nhóm nhạy cảm |

## B. Phần nhóm tự viết.

### B1. Bài học kinh nghiệm cá nhân

- **TV1**: Trong khoa học dữ liệu y sinh, độ tin cậy của kết luận thống kê được quyết định ngay ở bước kiểm toán ngữ nghĩa dữ liệu và tôn trọng thiết kế mẫu ban đầu, chứ không nằm ở độ phức tạp của thuật toán chạy ở bước cuối.
- **TV2**: Trong dịch tễ học y sinh, "tỷ lệ được chẩn đoán" phản ánh hành vi tiếp cận dịch vụ y tế chứ không đồng nhất với gánh nặng bệnh thực tế — vì vậy việc thiết kế nhiều tầng biến kết cục và kiểm soát thiên lệch nhân quả quan trọng hơn việc chạy một mô hình đơn lẻ.

### B2. Làm việc nhóm và quy trình GitHub

### Quản trị Dự án, Cộng tác Nhóm và Quy trình GitHub

#### 1. Phân công thực tế (Actual Task Allocation)
Dự án của **Nhóm 14** được chia thành 3 nhóm đầu việc chuyên môn gắn với từng giai đoạn của pipeline khoa học dữ liệu y sinh, đảm bảo mỗi sản phẩm đầu ra đều có người chịu trách nhiệm chính và người đối chiếu chéo:
* **Phụ trách Kiến trúc dữ liệu & Tiền xử lý (`data/`, `notebooks/` giai đoạn đầu):** Thực hiện kiểm toán 190 biến thô (`kiem_tra_du_lieu_tho.py`), giải mã tệp SPSS tiếng Hàn (`doc_du_lieu.py`, `sua_font_csv.py`), lọc đối tượng trưởng thành $\ge 19$ tuổi (`lam_sach_du_lieu.py`, `chot_du_lieu_moi.py`) và xuất bộ từ điển biến (`tao_codebook.py`).
* **Phụ trách Phân tích thống kê mẫu phức hợp & Trực quan hóa (`notebooks/` giai đoạn sau, `reports/`):** Cài đặt thuật toán ước lượng tỷ lệ và hồi quy logistic đa biến có trọng số (`phan_tich_co_trong_so.py`), xuất hệ thống 5 bảng thống kê mô tả và 6 biểu đồ độ phân giải cao (`bang_bieu_do_thi.py`).
* **Phụ trách Tài liệu khoa học mở & Kiểm chứng bằng chứng (`docs/`, `claims/`, `prompts/`):** Biên tập báo cáo tổng hợp (`Bao_Cao_Tong_Hop_KNHANES_2012.docx`), hoàn thiện 8 biểu mẫu thiết kế, lập Sổ đăng ký tuyên bố khoa học (`CLAIM_REGISTER.md`), ghi nhật ký prompt (`prompts/PROMPT_LOG.md`) và rà soát tuân thủ đạo đức/ẩn danh hóa dữ liệu.

#### 2. Cách sử dụng Issues, Pull Requests (PR) và Quy trình Review
* **Quản lý công việc qua GitHub Issues:** Các đầu việc lớn được tách thành từng Issue cụ thể theo tiến độ (thiết lập cấu trúc 7 thư mục chuẩn; kiểm toán mã đặc biệt `8/9` trên `hn12_eye.sav`; chạy mô hình hồi quy có trọng số; hoàn thiện bộ biểu mẫu `docs/` và `CLAIM_REGISTER.md`) để theo dõi trạng thái từ lúc mở đến khi đóng gói hoàn tất.
* **Phân nhánh và Pull Requests (PR):** Sau giai đoạn khởi tạo khung thư mục ban đầu, các cập nhật về tài liệu thiết kế (`docs/01`–`08`), sổ đăng ký tuyên bố (`claims/`) và nhật ký AI (`prompts/`) được tách ra nhánh chức năng riêng (feature branch) và tạo Pull Request trước khi gộp (merge) vào nhánh chính `main`, tránh ghi đè trực tiếp gây xung đột phiên bản.
* **Quy trình Review chéo (Peer & Cross-Verification Review):** Trước khi chấp nhận hợp nhất PR và đóng gói bản phát hành `v1.0.0`, toàn bộ nội dung đều được rà soát theo 3 tiêu chí:
  1. *Khớp số liệu tuyệt đối:* Đối chiếu từng con số trong báo cáo và `CLAIM_REGISTER.md` ($n = 5.990$; tỷ lệ hiện mắc $11,4\%$, $19,5\%$, $21,1\%$; khoảng trống chẩn đoán $9,7\%$; các giá trị $\text{aOR}$ và $95\%\text{ CI}$) với tệp đầu ra `ket_qua_ty_le_2012.csv` và `ket_qua_hoi_quy_2012.csv`.
  2. *Tính tái lập của mã nguồn:* Kiểm tra lại thứ tự thực thi 8 kịch bản Python trong `README.md` (đảm bảo `phan_tich_co_trong_so.py` chạy trước `bang_bieu_do_thi.py` để sinh đủ dữ liệu vẽ biểu đồ Forest plot).
  3. *Tuân thủ bảo mật:* Xác nhận không đưa tệp dữ liệu thô chưa cấp phép hay thông tin định danh cá nhân lên kho công khai.

#### 3. Điều sẽ làm khác đi trong các dự án tiếp theo (What We Would Do Differently)
* **Áp dụng GitHub Workflow ngay từ ngày đầu tiên:** Trong dự án này, nhóm tập trung hoàn thiện phần lớn mã nguồn xử lý và phân tích trên máy cục bộ trước rồi mới tổ chức lại lên GitHub theo chuẩn 7 thư mục ở giai đoạn sau, dẫn đến lịch sử commit ban đầu chưa phản ánh hết quá trình thử nghiệm từng bước. Ở dự án tiếp theo, nhóm sẽ khởi tạo kho lưu trữ chuẩn, bật quy tắc bảo vệ nhánh `main` (Branch Protection), tạo Milestones và bảng Kanban ngay từ tuần đầu tiên.
* **Chốt Kế hoạch Phân tích Thống kê (SAP) và quy ước đặt tên tệp trước khi lập trình:** Việc chốt sớm quy ước đánh số thứ tự kịch bản và danh sách biến/mức tham chiếu ngay trên `05_STATISTICAL_ANALYSIS_PLAN.md` sẽ giúp tránh phải điều chỉnh lại thứ tự gọi tệp đầu vào/đầu ra giữa các script phân tích và vẽ đồ thị.
* **Bổ sung kịch bản điều phối tự động (`run_all.py`) và kiểm thử tự động (Automated Assertions):** Thay vì chạy thủ công từng tệp lệnh rời rạc, nhóm sẽ viết thêm một tệp điều phối trung tâm kèm các câu lệnh kiểm tra tự động (`assert`) về cỡ mẫu sau lọc, tổng trọng số và tỷ lệ khuyết để bất kỳ thành viên nào hay giảng viên cũng có thể tái lập 100% kết quả chỉ bằng một lệnh duy nhất.

### B3. Sử dụng AI

### Đánh giá Việc Sử dụng AI trong Dự án

* **AI đã hỗ trợ những gì:** Gợi ý mã nguồn Python đọc tệp SPSS (`pyreadstat`) và xử lý lỗi font tiếng Hàn (`CP949` sang `UTF-8-SIG`); hỗ trợ cài đặt công thức ước lượng mẫu phức hợp (tuyến tính hóa Taylor theo `wt_itvex`, `kstrata`, `psu`), tự động hóa kiểm toán 190 biến thô và chuẩn hóa định dạng tài liệu Markdown.
* **Những điểm AI sai sót / hạn chế:** (1) Gợi ý thay thế hàng loạt mã `8, 9` sang `NaN` ở bản nháp đầu có nguy cơ xóa nhầm mã thật của biến tỉnh/thành (`region`) hoặc tuổi (`age`); (2) Đề xuất đặt tên file và thứ tự thực thi ban đầu chưa khớp với tên script thực tế của nhóm, chưa đặt `phan_tich_co_trong_so.py` chạy trước `bang_bieu_do_thi.py` để tạo sẵn dữ liệu vẽ biểu đồ Forest plot.
* **Cách nhóm kiểm chứng:** Đối chiếu thủ công toàn bộ nhãn và mã biến với từ điển KNHANES (`codebook_2012.xlsx`), bổ sung danh sách bảo vệ `BO_QUA_MA` trong `kiem_tra_du_lieu_tho.py`, chạy thực tế toàn bộ 8 script Python trên máy cục bộ để đối chiếu chéo số liệu đầu ra, đồng thời chủ động loại biến khám mắt gần nhất (`E_Q_EX`) khỏi mô hình nhằm tránh thiên lệch đảo ngược nhân quả.
* **Tài liệu chi tiết:** Xem tuyên bố minh bạch tại [`docs/AI_USAGE_DECLARATION.md`](./AI_USAGE_DECLARATION.md) và lịch sử câu lệnh tại [`prompts/PROMPT_LOG.md`](../prompts/PROMPT_LOG.md).

## C. Hướng phát triển tiếp theo

1. **Dữ liệu**: gộp KNHANES 2010–2012 (cùng câu hỏi khô mắt) để tăng cỡ mẫu và kiểm định ngoài theo năm; ghép các biến từ `HN12_ALL` (bệnh tuyến giáp, trầm cảm/stress,
   hút thuốc, kính áp tròng nếu có) để giảm nhiễu sót.
2. **Phương pháp**: điền khuyết nhiều lần (MICE) cho biến độc lập; hồi quy logistic đa thức cho 4 kiểu hình (`khomat_4nhom`); mô hình có tương tác giới × tuổi.
3. **Mô hình dự đoán**: thử thêm biến, ngưỡng riêng theo giới, kiểm định ngoài; so sánh với mô hình học máy (gradient boosting) nhưng ưu tiên hiệu chuẩn.
4. **Chuyển giao**: bảng câu hỏi triệu chứng chuẩn hóa (ví dụ OSDI) cho nhóm nguy cơ cao tại phòng khám đa khoa; thiết kế nghiên cứu tương tự ở Việt Nam.
