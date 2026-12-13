# 05. Kế hoạch phân tích thống kê (Statistical Analysis Plan, SAP)

| Mục | Nội dung |
|---|---|
| Phiên bản SAP | 1.0 |
| Ngày khóa SAP | `[NHÓM ĐIỀN: ngày thật nhóm chốt kế hoạch, TRƯỚC khi chạy mô hình chính thức]` |
| Lịch sử thay đổi | v1.0 (13/12/2026): bổ sung tính lực kiểm định, mục 5 đánh giá mô hình và mục 6 phân tích độ nhạy để khớp sổ tay học phần. Phân tích MH4 được thêm **sau** khi xem kết quả và được đánh dấu là thăm dò |

> Ghi chú trung thực: các mô hình MH1–MH3 đã được nhóm chạy trước khi tài liệu này được viết lại thành biểu mẫu. Danh sách biến, mức tham chiếu và
> phương pháp dưới đây là đúng như nhóm đã dùng (đối chiếu với `ket_qua_hoi_quy_2012.csv`); không thêm/bớt biến sau khi xem p-value.

## 1. Định nghĩa biến

| Vai trò | Biến | Mã hóa / tham chiếu |
|---|---|---|
| **Kết cục chính** | `khomat_cd_hoac_tc` | 1 nếu `E_DES_dg` = 1 HOẶC `E_DES_ds` = 1; 0 nếu cả hai = 0 |
| Kết cục phụ 1 | `E_DES_dg` (được chẩn đoán) | 0/1 |
| Kết cục phụ 2 | `E_DES_ds` (có triệu chứng) | 0/1 |
| Biến độc lập (phơi nhiễm quan tâm) | `E_PEO`, `E_Q_FAM`, `E_Q_SUN` | Không / Không / < 2 giờ |
| Biến độc lập kiêm biến gây nhiễu | `sex`, `nhom_tuoi` | Nam / 19–29 |
| Biến gây nhiễu kinh tế–xã hội | `edu`, `ho_incm` | Tiểu học trở xuống / Thấp |
| Chỉ mô tả, **không đưa vào mô hình** | `E_Q_EX` (lần khám mắt gần nhất) | Đảo ngược nhân quả: người khô mắt đi khám nhiều hơn (Hình 3) |
| Chỉ dùng trong độ nhạy | `town_t`, `occp` | Thành thị / Không có việc làm |
| Thiết kế mẫu (không phải biến giải thích) | `kstrata`, `psu`, `wt_itvex` | — |

Sơ đồ nhân quả giả định (DAG rút gọn): tuổi, giới → (học vấn, thu nhập) → phẫu thuật mắt, phơi nắng → khô mắt; học vấn, thu nhập → tiếp cận khám → *được chẩn đoán*.
Vì vậy học vấn/thu nhập là biến gây nhiễu cho phẫu thuật mắt và là yếu tố quyết định trực tiếp của *được chẩn đoán*.

## 2. Phương pháp và giả định

| Mục tiêu | Phương pháp | Giả định / cách kiểm tra |
|---|---|---|
| Tỷ lệ hiện mắc (H1) | Tỷ lệ có trọng số `wt_itvex`; phương sai tuyến tính hóa Taylor (tầng `kstrata`, cụm `psu`, có hoàn lại ở giai đoạn 1); KTC 95% thang logit, t với df = 192 − 25 = 167 | Mỗi tầng ≥ 2 cụm (kiểm tra: 2–24); phân tích miền con giữ nguyên thiết kế |
| Liên quan đơn biến | Hồi quy logistic mẫu phức hợp 1 biến → OR thô; Wald F hiệu chỉnh thiết kế F = (d − k + 1)/(d·k)·W, df = (k, d − k + 1) | Như trên |
| Yếu tố độc lập (H2–H4) | Hồi quy logistic đa biến mẫu phức hợp (pseudo-likelihood có trọng số, IRLS; phương sai sandwich theo thiết kế), 3 mô hình MH1–MH3 cùng 7 biến | (a) Kết cục nhị phân; (b) tương quan trong cụm xử lý bằng phương sai theo PSU; (c) tuyến tính logit: không cần vì mọi biến là phân loại (kiểm tra tuổi liên tục ở S3); (d) không đa cộng tuyến: VIF < 5; (e) đủ sự kiện: EPV ≥ 10, mọi ô mức × kết cục > 0 (không tách biệt) |
| So sánh MH1 vs MH2 (H3) | So sánh hướng và KTC của aOR học vấn/thu nhập; Wald F tổng thể cho biến | Không phải kiểm định chính thức vì 2 kết cục trên cùng người |
| Phân tích thăm dò MH4 | Logistic mẫu phức hợp cho `E_DES_dg` trong miền con `E_DES_ds = 1` | Thêm sau khi xem kết quả: chỉ mang tính thăm dò |

Công cụ: Python, mã tự viết trong `src/khomat/survey.py` (cùng công thức với `survey::svyglm`, `svyciprop(method = "logit")` của R; Lumley, 2004).
Kết quả tái lập trùng khớp kết quả nhóm đã tính trước đó bằng công cụ khác.

## 3. Mức ý nghĩa và đa so sánh

- α = 0,05, hai phía. Báo cáo **mọi** ước lượng kèm KTC 95%, không chỉ p-value.
- Giả thuyết chính được xác định trước: H1–H4 trên kết cục gộp (MH3) và hai kết cục phụ. Không hiệu chỉnh Bonferroni cho các mức trong cùng một biến
  (dùng Wald F tổng thể cho biến nhiều mức); kết quả của kết cục phụ và MH4 được diễn giải là hỗ trợ/thăm dò.

## 4. Cỡ mẫu và lực kiểm định (Sample Size & Power)

Dữ liệu thứ cấp, cỡ mẫu cố định (n ≈ 5.680 có kết cục). Tính **OR tối thiểu phát hiện được** cho phơi nhiễm nhị phân, α = 0,05 hai phía, lực 1 − β = 0,80,
dùng cỡ mẫu hiệu dụng n/DEFF với DEFF = 1,65 (Kish do trọng số) (`reports/tables/03_luc_kiem_dinh.csv`):

| Phơi nhiễm | n | Tỷ lệ phơi nhiễm | Tỷ lệ bệnh ở nhóm không phơi nhiễm | OR tối thiểu (lực 80%) |
|---|---|---|---|---|
| Nữ vs nam | 5.684 | 58,5% | 15,0% | 1,30 |
| Từng phẫu thuật mắt | 5.683 | 16,8% | 21,6% | 1,35 |
| Tiền sử gia đình | 5.681 | 20,7% | 22,8% | 1,31 |
| Phơi nắng ≥ 5 giờ | 5.674 | 10,0% | 23,9% | 1,43 |

**Cỡ ảnh hưởng kỳ vọng**: OR ≈ 1,5–2,5 dựa trên y văn (Ahn và cs., 2014: nữ 2,8; phẫu thuật mắt 2,6). Với OR = 1,5 cho phẫu thuật mắt, lực kiểm định ≈ 0,97.
Kết luận: nghiên cứu đủ lực cho các ảnh hưởng cỡ vừa; **không đủ lực** để khẳng định "không có liên quan" với OR < 1,3–1,4 (ví dụ thu nhập, phơi nắng).
Hạn chế: DEFF thực của các hệ số MH3 là 1,1–2,3 (trung vị 1,73), nên OR tối thiểu thực tế có thể lớn hơn một chút.

## 5. Đánh giá mô hình (chi tiết ở docs/06)

AUROC, AUPRC, Brier, O/E, độ dốc hiệu chuẩn; KTC 95% bằng bootstrap theo cụm (B = 500, seed 42); hiệu chỉnh lạc quan Harrell; đường cong hiệu chuẩn theo thập phân vị;
độ nhạy/độ đặc hiệu/PPV/NPV và số âm tính giả/dương tính giả trên 1.000 người ở nhiều ngưỡng; hiệu năng theo phân nhóm giới, tuổi, khu vực, thu nhập.

## 6. Phân tích thay thế và độ nhạy (Alternative / Sensitivity Analyses)

| Mã | Tình huống / vi phạm giả định | Phân tích thay thế | Kết quả (`03_do_nhay.csv`) |
|---|---|---|---|
| S1 | Trọng số làm tăng phương sai, nghi ngờ ảnh hưởng của thiết kế | Logistic thường không trọng số | Hướng và độ lớn giữ nguyên (nữ 2,60; phẫu thuật 1,76) |
| S2 | Nhiễu còn sót do nơi ở, nghề nghiệp | Thêm `town_t`, `occp` | Giữ nguyên (nữ 2,70; phẫu thuật 1,87) |
| S3 | Phân nhóm tuổi tùy ý | Tuổi liên tục + bậc hai | Giữ nguyên các biến khác; tuổi không ý nghĩa dạng bậc hai (p = 0,29 / 0,44) |
| S4 | Trọng số cực trị | Cắt trọng số tại P99 | Giữ nguyên |
| S5 (đề xuất v2.0) | Dữ liệu thiếu không MCAR | Điền khuyết nhiều lần (MICE, m = 20) | Chưa thực hiện |
| — | Dữ liệu liên tục lệch (không áp dụng vì không có kết cục liên tục) | Mann–Whitney/Kruskal–Wallis, biến đổi log | Không cần |

Kết luận được coi là bền vững khi hướng tác động và ý nghĩa thống kê giữ nguyên qua S1–S4.
