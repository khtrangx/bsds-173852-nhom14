# Case study: "Một nửa người khô mắt chưa từng được chẩn đoán". Phân tích dữ liệu khảo sát quốc gia có trọng số

Tài liệu học tập cho sinh viên khóa sau, biên tập từ dự án nhóm 14, lớp 173852 (HUST, 2026). Thời lượng gợi ý: 2 buổi × 90 phút.

## 1. Bối cảnh bài toán

Một sở y tế muốn biết gánh nặng khô mắt ở người trưởng thành để lập kế hoạch dịch vụ nhãn khoa. Họ có thống kê "số người được bác sĩ chẩn đoán",
nhưng nghi ngờ con số này thấp hơn thực tế vì nhiều người có triệu chứng không đi khám. Dữ liệu sẵn có là khảo sát quốc gia KNHANES 2012 của Hàn Quốc,
có hai câu hỏi: *đã từng được bác sĩ chẩn đoán khô mắt?* và *có thường xuyên bị triệu chứng khô mắt?*. Khảo sát chọn mẫu phân tầng theo cụm và có trọng số,
nên không thể tính tỷ lệ bằng cách đếm thông thường.

Mục tiêu học tập: (1) phân biệt tỷ lệ mẫu và tỷ lệ dân số; (2) dùng trọng số, tầng, cụm đúng cách; (3) xây và diễn giải hồi quy logistic đa biến;
(4) nhận ra thiên lệch phát hiện và đảo ngược nhân quả; (5) đánh giá mô hình dự đoán theo hiệu chuẩn và công bằng, không chỉ AUROC.

## 2. Dữ liệu cho người học

Dữ liệu KNHANES cấp cá nhân phải đăng ký với KDCA nên không phát kèm case study. Người học có hai lựa chọn:

- Tự đăng ký và tải `hn12_eye.sav` theo [`data/README.md`](../data/README.md), rồi chạy pipeline của nhóm để có kết quả thật.
- Dùng tệp **mô phỏng** `data/processed/du_lieu_mo_phong_2012.csv` (5.990 dòng × 27 cột, cùng tên biến và thiết kế mẫu 25 tầng / 192 cụm,
  sinh bởi `data/scripts/01_tao_du_lieu_mo_phong.py`) để luyện mã. Con số sẽ khác bản thật; các câu hỏi dưới đây dẫn số thật từ `reports/tables/`.

Ý nghĩa biến: `data/dictionary/DATA_DICTIONARY.md`. Thiết kế mẫu: `kstrata` (tầng), `psu` (cụm), `wt_itvex` (trọng số).

## 3. Câu hỏi thảo luận

1. Tỷ lệ chưa trọng số của "được chẩn đoán" là 13,5%, có trọng số là 11,4%. Vì sao khác nhau? Mẫu lấy dư nhóm nào?
2. Nếu bỏ qua tầng và cụm (chỉ dùng trọng số), khoảng tin cậy sẽ rộng hơn hay hẹp hơn? Thử và so sánh.
3. Có nên đưa "lần khám mắt gần nhất" (`E_Q_EX`) vào mô hình yếu tố nguy cơ không? Dùng Hình 3 để lập luận.
4. Học vấn cao liên quan đến *được chẩn đoán* (aOR ≈ 2) nhưng không liên quan đến *có triệu chứng*. Giải thích bằng sơ đồ nhân quả. Điều này nói gì về công bằng y tế?
5. Vì sao "chẩn đoán hoặc triệu chứng" được chọn làm kết cục chính? Ưu, nhược điểm?
6. Mô hình MH3 có AUROC 0,66 và hiệu chuẩn tốt. Có nên dùng để sàng lọc khô mắt tại phòng khám không? Nhìn bảng âm tính giả/dương tính giả và hiệu năng theo giới.
7. O/E = 1,00 ở mọi nhóm giới và tuổi. Đó có phải bằng chứng mô hình công bằng không? (Gợi ý: phương trình điểm của hồi quy logistic.)
8. Thiết kế cắt ngang cho phép kết luận "phẫu thuật mắt gây khô mắt" không? Cần thiết kế gì để trả lời câu hỏi nhân quả?

## 4. Hướng dẫn giải bằng mã nguồn

| Câu | Notebook / hàm | Gợi ý |
|---|---|---|
| 1 | `02_eda.ipynb`, `svy_prop()` | So sánh cột "Tỷ lệ chưa trọng số" và "có trọng số" trong `02_ty_le_hien_mac.csv`; nhìn Bảng 1 (mẫu dư người ≥ 60 tuổi và nữ) |
| 2 | `src/khomat/survey.py` | Tạo `SurveyDesign` với một tầng giả và mỗi người là một cụm; so sánh SE. Notebook 03 in DEFF của hệ số (1,1–2,3) |
| 3 | `02_eda.ipynb` mục 6 | 64,7% người có cả chẩn đoán và triệu chứng đã khám trong năm so với 25,3% người không bệnh |
| 4 | `03_inference.ipynb` mục 3, 6; Hình 4 | So sánh Wald F học vấn MH1 (p = 0,010) với MH2 (p = 0,76); MH4 trong số người có triệu chứng |
| 5 | `01_cleaning.ipynb` mục 4 | Xem cách tạo biến gộp và các ca thiếu một nửa thông tin |
| 6 | `04_model_evaluation.ipynb`, `05_subgroup_fairness.ipynb` | Độ nhạy nam 0,10, nữ 0,98 ở ngưỡng chung |
| 7 | `05_subgroup_fairness.ipynb` | Chỉ nhóm khu vực (không có trong mô hình) cho O/E khác 1 |
| 8 | `docs/05`, `docs/07` | Thảo luận DAG, nghiên cứu thuần tập trước–sau phẫu thuật |

Đáp số tham khảo: `claims/CLAIM_REGISTER.md`. Chạy toàn bộ: `python run_all.py`.

Đọc thêm: Lumley (2004) về phân tích mẫu phức hợp; Van Calster và cs. (2019) về hiệu chuẩn; Stapleton và cs. (2017) về dịch tễ khô mắt (DOI trong `docs/03`).
