# 06. Đánh giá mô hình (Model Evaluation)

Nguồn: `notebooks/04_model_evaluation.ipynb`, bảng `reports/tables/04_*.csv`, hình `reports/figures/fig5_roc_hieu_chuan.png`.

> Đối chiếu với mẫu học phần: **Hiệu năng / Chỉ số phù hợp** → mục 1; **Bất định** → mục 1–2 (KTC 95% bootstrap theo cụm);
> **Chẩn đoán giả định** → mục 1b; **Hiệu chuẩn** → mục 2; **Hệ quả của sai lầm** và **Giới hạn** → mục 3.

## 0. Bối cảnh

Mục tiêu chính là **giải thích** (ước lượng aOR), nên tiêu chí chính của mô hình là ước lượng không chệch và KTC đúng (docs/05).
Đánh giá dự đoán dưới đây trả lời câu hỏi phụ: *chỉ với các thông tin nhân khẩu và tiền sử đơn giản, ta phân biệt được người khô mắt đến đâu?*
Mô hình được đánh giá: **MH3** (kết cục gộp, n = 5.329, 1.270 ca) và **MH1** (được chẩn đoán, n = 5.341, 720 ca). Mọi chỉ số có trọng số `wt_itvex`.

## 1. Chỉ số hiệu năng (Metrics)

Lý do chọn chỉ số: kết cục nhị phân, tỷ lệ bệnh 11–21% (mất cân bằng vừa) → dùng AUROC (phân biệt), AUPRC (nhạy với lớp hiếm), Brier (độ chính xác xác suất),
và độ nhạy/độ đặc hiệu/PPV/NPV tại ngưỡng cụ thể (ý nghĩa lâm sàng). Không dùng accuracy vì gây hiểu lầm khi lớp mất cân bằng.

| Chỉ số | MH3 biểu kiến (KTC 95%) | MH3 hiệu chỉnh lạc quan | MH1 biểu kiến (KTC 95%) | MH1 hiệu chỉnh lạc quan |
|---|---|---|---|---|
| AUROC | 0,662 (0,641–0,684) | 0,650 | 0,694 (0,671–0,716) | 0,682 |
| AUPRC | 0,319 (0,294–0,350) | 0,308 | 0,215 (0,191–0,243) | 0,202 |
| Brier | 0,158 (0,150–0,167) | 0,159 | 0,096 (0,089–0,104) | 0,097 |
| O/E (calibration-in-the-large) | 1,00 (0,93–1,07) | — | 1,00 (0,91–1,10) | — |
| Độ dốc hiệu chuẩn | 1,00 (biểu kiến) | 0,93 | 1,00 (biểu kiến) | 0,93 |
| Ngưỡng (= tỷ lệ hiện mắc có trọng số) | 0,211 | | 0,114 | |
| Độ nhạy | 0,705 (0,673–0,738) | | 0,715 (0,675–0,753) | |
| Độ đặc hiệu | 0,532 (0,515–0,549) | | 0,576 (0,557–0,594) | |
| PPV | 0,286 (0,266–0,309) | | 0,178 (0,160–0,197) | |
| NPV | 0,871 (0,852–0,890) | | 0,940 (0,930–0,951) | |

Mức tham chiếu: AUROC 0,5 = ngẫu nhiên; Brier của mô hình "chỉ dùng tỷ lệ nền" cho MH3 = 0,211 × 0,789 ≈ 0,167 (mô hình chỉ cải thiện nhẹ).

## 1b. Chẩn đoán giả định của hồi quy logistic

Nguồn: `notebooks/03_inference.ipynb` mục kiểm tra giả định, bảng `reports/tables/03_kiem_tra_gia_dinh.csv`, `03_vif.csv`, `03_do_nhay.csv`.

| Giả định / kiểm tra | Kết quả | Kết luận |
|---|---|---|
| Đủ số ca trên mỗi tham số (EPV) | MH1: 720 ca / 16 tham số → EPV 45,0; MH2: 71,9; MH3: 79,4 | Vượt xa ngưỡng 10–20, ít nguy cơ quá khớp |
| Tách biệt hoàn toàn (separation) | Ô nhỏ nhất (mức biến × kết cục) = 51 (MH1), 106 (MH2), 113 (MH3) | Không có ô rỗng, không có tách biệt |
| Đa cộng tuyến | VIF lớn nhất 3,04 (nhóm tuổi 70+), 3,02 (đại học trở lên) | Dưới 5, chấp nhận được |
| Dạng hàm của tuổi | S3: tuổi liên tục + bậc hai thay cho nhóm tuổi | Quan hệ không đơn điệu → giữ tuổi dạng nhóm như SAP |
| Ảnh hưởng của trọng số cực trị | S4: cắt trọng số tại P99 | aOR chính gần như không đổi |
| Bỏ qua thiết kế mẫu | S1: logistic không trọng số; DEFF của hệ số MH3 từ 1,1 đến 2,3 | Bỏ qua thiết kế làm KTC hẹp giả tạo → dùng phương sai Taylor, df = 167 |
| Dữ liệu thiếu | Complete-case (mất ~11%); thiếu kết cục liên quan tuổi (`01_co_che_thieu_ket_cuc.csv`) | Giả định MAR theo tuổi/giới; nêu trong giới hạn |

Mô hình đánh giá trên **chính dữ liệu đã khớp** (biểu kiến), nên nhóm báo cáo thêm chỉ số đã hiệu chỉnh lạc quan bằng bootstrap ở mục 2.

## 2. Độ bất định & Hiệu chuẩn (Uncertainty & Calibration)

- **KTC 95%**: bootstrap theo cụm (chọn lại PSU có hoàn lại trong mỗi tầng, B = 500, seed = 42), để tôn trọng tương quan trong cụm.
- **Lạc quan (optimism)**: khớp lại mô hình trên mỗi mẫu bootstrap rồi đánh giá trên dữ liệu gốc; lạc quan của AUROC ≈ 0,012, độ dốc hiệu chuẩn sau hiệu chỉnh 0,93
  (gần 1 → quá khớp nhẹ, chấp nhận được với EPV ≥ 45).
- **Đường cong hiệu chuẩn** (Hình 5, phải; `04_hieu_chuan_thap_phan_vi.csv`): các điểm thập phân vị nằm sát đường chéo; KTC 95% của tỷ lệ quan sát chứa
  giá trị dự đoán ở 9/10 thập phân vị của MH3 (thập phân vị thấp nhất: dự đoán 10,0% so với quan sát 6,8%, KTC 4,8–9,5%, tức mô hình **dự đoán hơi cao ở nhóm nguy cơ thấp nhất**).
  MH1 hiệu chuẩn tốt ở mọi thập phân vị.
- Không dùng kiểm định Hosmer–Lemeshow (không phù hợp với dữ liệu mẫu phức hợp và không được khuyến nghị, Van Calster và cs., 2019).

## 3. Đánh giá rủi ro & Giới hạn (Risk Assessment)

Bảng ngưỡng cho MH3 (`04_nguong_fn_fp.csv`, tính trên 1.000 người trưởng thành):

| Ngưỡng | Độ nhạy | Độ đặc hiệu | PPV | Âm tính giả /1.000 | Dương tính giả /1.000 | % dân số bị gắn cờ |
|---|---|---|---|---|---|---|
| 0,10 | 0,98 | 0,06 | 0,22 | 4 | 741 | 95% |
| 0,15 | 0,80 | 0,43 | 0,27 | 42 | 448 | 62% |
| 0,21 | 0,71 | 0,53 | 0,29 | 62 | 370 | 52% |
| 0,30 | 0,29 | 0,86 | 0,36 | 149 | 112 | 17% |
| 0,40 | 0,06 | 0,97 | 0,39 | 197 | 20 | 3% |

**Hậu quả lâm sàng**

- **Âm tính giả (bỏ sót)**: người khô mắt không được khuyến nghị đi khám → triệu chứng kéo dài, giảm chất lượng sống và năng suất làm việc,
  nguy cơ viêm/tổn thương biểu mô giác mạc; đặc biệt nguy hiểm ở người sắp/đã phẫu thuật khúc xạ, đục thủy tinh thể. Ở ngưỡng 0,21, cứ 1.000 người thì
  62 người khô mắt bị bỏ sót.
- **Dương tính giả (báo nhầm)**: người không bệnh được khuyên đi khám → tốn chi phí khám, lo lắng, có thể dùng nước mắt nhân tạo không cần thiết (ít hại).
  Ở ngưỡng 0,21 có 370 người/1.000 bị báo nhầm, PPV chỉ 29%.
- Vì khô mắt hiếm khi đe dọa thị lực cấp tính và chi phí khám/sàng lọc bằng câu hỏi thấp, **âm tính giả đáng lo hơn dương tính giả**; nếu dùng mô hình
  để ưu tiên truyền thông, nên chọn ngưỡng thấp (0,15: độ nhạy 0,80).
- **Kết luận**: AUROC ≈ 0,65–0,69 là mức phân biệt khiêm tốn. Mô hình **không đủ để sàng lọc hay chẩn đoán cá nhân**; chỉ hữu ích để mô tả nhóm nguy cơ ở cấp
  quần thể. Một ngưỡng chung gây chênh lệch độ nhạy rất lớn giữa nam và nữ (docs/07).
- **Giới hạn**: chỉ kiểm định nội bộ (cùng năm 2012); kết cục tự khai; thiếu yếu tố dự báo mạnh (thời gian dùng màn hình, kính áp tròng, xét nghiệm phim nước mắt).
  Cần kiểm định ngoài (ví dụ KNHANES năm khác) trước khi dùng cho bất kỳ mục đích nào.
