# 01. Câu hỏi lâm sàng (Clinical Question)

| Mục | Nội dung |
|---|---|
| Đề tài | Ứng dụng hồi quy logistic đánh giá yếu tố nguy cơ và khoảng trống chẩn đoán Hội chứng khô mắt |
| Dữ liệu | KNHANES V-3 (2012), phân hệ khám mắt, người ≥ 19 tuổi |
| Người thực hiện | Lê Quốc Khánh, Đào Khánh Trang |
| Ngày khóa câu hỏi | `[NHÓM ĐIỀN ngày thật đã chốt câu hỏi, ví dụ tuần 3]` |

## 1. Bối cảnh (Background)

Hội chứng khô mắt (DED) được TFOS DEWS II định nghĩa là bệnh đa yếu tố của bề mặt nhãn cầu, đặc trưng bởi mất cân bằng nội môi màng phim nước mắt,
kèm triệu chứng ở mắt (Craig và cs., 2017). Đây là một trong những lý do đi khám mắt phổ biến nhất; tỷ lệ hiện mắc dao động rộng giữa các nghiên cứu
tùy định nghĩa (triệu chứng hay chẩn đoán) và tăng ở nữ và người cao tuổi (Stapleton và cs., 2017).

Ở Hàn Quốc, các phân tích KNHANES 2010–2011 cho thấy tỷ lệ được chẩn đoán khoảng 8,0% trong khi tỷ lệ có triệu chứng 14,4%
(Ahn và cs., 2014). **Khoảng trống tri thức** mà nhóm giải quyết:

1. Ước lượng có trọng số cho năm 2012 theo cả hai định nghĩa và **định lượng khoảng trống chẩn đoán** (người có triệu chứng nhưng chưa từng được chẩn đoán).
2. So sánh **có hệ thống** hai mô hình (chẩn đoán vs triệu chứng) trên cùng tập biến để tách yếu tố *bệnh sinh* khỏi yếu tố *tiếp cận khám*.

## 2. Các bên liên quan (Stakeholders)

| Bên liên quan | Lợi ích / tác động |
|---|---|
| Bác sĩ nhãn khoa, bác sĩ đa khoa | Biết nhóm nguy cơ cao (nữ, người từng phẫu thuật mắt, 60–69 tuổi) để hỏi triệu chứng chủ động |
| Bệnh nhân, cộng đồng | Người có triệu chứng nhưng chưa đi khám (≈ 1/2 số người có triệu chứng) là đối tượng truyền thông |
| Nhà quản lý y tế, bệnh viện | Ước lượng gánh nặng bệnh thật để lập kế hoạch dịch vụ nhãn khoa, giảm bất bình đẳng tiếp cận theo học vấn |
| Phẫu thuật viên khúc xạ / đục thủy tinh thể | Tư vấn nguy cơ khô mắt trước và sau phẫu thuật |
| Nhà nghiên cứu, sinh viên khóa sau | Quy trình tái lập phân tích mẫu phức hợp bằng Python |

## 3. Khung câu hỏi PECO

| Thành phần | Nội dung |
|---|---|
| **P** (Population) | Người trưởng thành ≥ 19 tuổi tại Hàn Quốc, đại diện bởi mẫu KNHANES 2012 (n = 5.990) |
| **E** (Exposures) | Giới nữ; nhóm tuổi; học vấn; thu nhập hộ; thời gian tiếp xúc nắng; tiền sử phẫu thuật mắt; tiền sử gia đình mắc bệnh mắt |
| **C** (Comparison) | Mức tham chiếu: nam; 19–29 tuổi; tiểu học trở xuống; thu nhập thấp; < 2 giờ nắng/ngày; không phẫu thuật; không tiền sử gia đình |
| **O** (Outcomes) | (1) Được bác sĩ chẩn đoán khô mắt `E_DES_dg`; (2) có triệu chứng khô mắt thường xuyên `E_DES_ds`; (3) gộp `khomat_cd_hoac_tc` |

**Câu hỏi PECO:** *Ở người trưởng thành Hàn Quốc (P), giới nữ, tuổi cao, học vấn/thu nhập, phơi nắng, tiền sử phẫu thuật mắt và tiền sử gia đình (E)
so với các nhóm tham chiếu (C) có liên quan độc lập đến khả năng mắc và được chẩn đoán khô mắt (O) không, và mức độ khác biệt giữa có triệu chứng
với được chẩn đoán là bao nhiêu?*

## 4. Giả thuyết nghiên cứu (H0 / Ha)

| Ký hiệu | Giả thuyết không (H0) | Giả thuyết đối (Ha) | Kiểm định |
|---|---|---|---|
| H1 | Tỷ lệ có triệu chứng = tỷ lệ được chẩn đoán | Tỷ lệ có triệu chứng > tỷ lệ được chẩn đoán (có khoảng trống chẩn đoán) | Tỷ lệ có trọng số + KTC 95% thang logit (df = 167); tỷ lệ "chỉ có triệu chứng" và KTC 95% không chứa 0 |
| H2 | OR(nữ) = 1 và OR(mọi nhóm tuổi) = 1 | OR(nữ) ≠ 1; ít nhất một OR nhóm tuổi ≠ 1 (kỳ vọng > 1 ở 50–69) | Wald F hiệu chỉnh thiết kế, hồi quy logistic mẫu phức hợp |
| H3 | OR học vấn và thu nhập = 1 cho cả chẩn đoán và triệu chứng | Học vấn/thu nhập cao liên quan đến *được chẩn đoán* nhưng không đến *có triệu chứng* | So sánh MH1 và MH2; phân tích thăm dò MH4 (chẩn đoán trong số người có triệu chứng) |
| H4 | OR(phẫu thuật mắt) = OR(tiền sử gia đình) = OR(phơi nắng) = 1 | Ít nhất một OR ≠ 1 (kỳ vọng > 1) | t-test hai phía trên hệ số, df = 167; Wald F cho phơi nắng (2 bậc tự do) |

Mức ý nghĩa α = 0,05 hai phía. Kết quả được ghi trong `claims/CLAIM_REGISTER.md`.

## 5. Tác động kỳ vọng (Expected Impact)

- **Chẩn đoán**: chứng minh rằng thống kê "được chẩn đoán" bỏ sót khoảng một nửa số người có triệu chứng, đề xuất hỏi triệu chứng chủ động (bảng câu hỏi ngắn) ở nhóm nguy cơ.
- **Điều trị và dự phòng**: tư vấn khô mắt có hệ thống trước/sau phẫu thuật mắt.
- **Chính sách**: chỉ ra khác biệt tiếp cận chẩn đoán theo học vấn (người học vấn thấp có triệu chứng nhưng ít được chẩn đoán hơn).
- **Phương pháp**: cung cấp quy trình mở, tái lập được cho phân tích dữ liệu khảo sát quốc gia có trọng số bằng Python.

Tài liệu tham khảo: xem `docs/03_LITERATURE_REVIEW_TEMPLATE.md` (mục Tài liệu tham khảo đã kiểm chứng).
