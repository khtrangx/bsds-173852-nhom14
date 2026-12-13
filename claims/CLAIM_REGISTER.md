# Sổ đăng ký tuyên bố khoa học (Claim Register)

Nguyên tắc: **không có tuyên bố nào đứng một mình**. Mỗi kết luận trong báo cáo cuối kỳ và slide phải trỏ tới một ID dưới đây; mỗi ID trỏ tới tệp bằng chứng
do mã nguồn sinh ra (chạy `python run_all.py` để tạo lại) và mức tin cậy (KTC 95%, p-value). Bản máy đọc được: [`claims.csv`](claims.csv).

Quy ước trạng thái: *Xác nhận* (bằng chứng ủng hộ), *Không bác bỏ H0* (không đủ bằng chứng có liên quan, không có nghĩa là chứng minh không liên quan),
*Thăm dò* (phân tích thêm sau khi xem dữ liệu), *Sửa báo cáo* (báo cáo cũ cần chỉnh).

| ID | Tuyên bố | GT | Ước lượng (KTC 95%) | p | Bằng chứng | Mức tin cậy | Trạng thái |
|---|---|---|---|---|---|---|---|
| C-01 | Tỷ lệ người trưởng thành Hàn Quốc từng được bác sĩ chẩn đoán khô mắt năm 2012 là 11,4% | H1 | 11.4% (10.2–12.7) | — | `notebooks/02_eda.ipynb`<br>`reports/tables/02_ty_le_hien_mac.csv` | Cao (ước lượng có trọng số; n = 5.698) | Xác nhận |
| C-02 | Tỷ lệ có triệu chứng khô mắt thường xuyên là 19,5% | H1 | 19.5% (17.8–21.4) | — | `reports/tables/02_ty_le_hien_mac.csv` | Cao (n = 5.684) | Xác nhận |
| C-03 | Tỷ lệ khô mắt gộp (chẩn đoán hoặc triệu chứng) là 21,1% | H1 | 21.1% (19.5–22.9) | — | `reports/tables/02_ty_le_hien_mac.csv` | Cao | Xác nhận |
| C-04 | Tỷ lệ có triệu chứng cao gấp 1,71 lần tỷ lệ được chẩn đoán; KTC của hai tỷ lệ không chồng nhau | H1 | 1.71 lần (11,4 (10,2–12,7) vs 19,5 (17,8–21,4)) | — | `reports/tables/02_ty_le_hien_mac.csv` | Cao | Xác nhận (bác bỏ H0 của H1) |
| C-05 | 9,7% dân số trưởng thành có triệu chứng nhưng chưa từng được chẩn đoán | H1 | 9.7% (8.4–11.2) | — | `reports/tables/02_bon_kieu_hinh.csv` | Cao | Xác nhận |
| C-06 | Khoảng một nửa (49,7%) số người có triệu chứng chưa từng được bác sĩ chẩn đoán | H1 | 49.7% (44.7–54.6) | — | `reports/tables/02_khoang_trong_chan_doan.csv` | Cao (n = 1.226 người có triệu chứng) | Xác nhận |
| C-07 | Nữ có odds khô mắt gộp cao gấp 2,64 lần nam sau hiệu chỉnh | H2 | aOR 2.64 (2.13–3.26) | <0.001 | `reports/tables/03_hoi_quy_da_bien.csv (MH3)` | Cao; bền vững qua S1–S4 | Xác nhận |
| C-08 | Nữ có odds được chẩn đoán cao gấp 3,09 lần và có triệu chứng cao gấp 2,65 lần nam | H2 | aOR 3.09 / 2.65 (2.39–3.98 / 2.13–3.30) | <0.001 / <0.001 | `reports/tables/03_hoi_quy_da_bien.csv (MH1`<br>`MH2)` | Cao | Xác nhận |
| C-09 | Nhóm 60–69 tuổi có odds khô mắt gộp cao hơn nhóm 19–29 (aOR 1,75); tuổi liên quan chung với khô mắt | H2 | aOR 1.75; Wald F(5;163) = 4.44 (1.26–2.42) | 0.001 (nhóm 60–69); 0.0008 (Wald) | `reports/tables/03_hoi_quy_da_bien.csv`<br>`03_wald_f_da_bien.csv` | Trung bình: quan hệ không đơn điệu; tuổi liên tục ở S3 không ý nghĩa | Xác nhận một phần |
| C-10 | Học vấn liên quan đến được chẩn đoán (MH1) nhưng không đến có triệu chứng (MH2) | H3 | Đại học+: aOR 2.09 (MH1) vs 1.19 (MH2) (1.34–3.24 vs 0.81–1.74) | Wald học vấn: 0.010 (MH1) vs 0.758 (MH2) | `reports/tables/03_hoi_quy_da_bien.csv`<br>`03_wald_f_da_bien.csv`<br>`reports/figures/fig4_forest_mh1_mh2.png` | Trung bình: so sánh hai mô hình không phải kiểm định chính thức | Xác nhận |
| C-11 | Trong số người có triệu chứng, học vấn từ THCS trở lên liên quan đến khả năng được chẩn đoán cao gấp khoảng 2 lần | H3 (thăm dò) | aOR 1.91 / 2.10 / 2.06 (THCS / THPT / ĐH+) (1.09–3.34 / 1.31–3.37 / 1.09–3.91) | Wald F(3;165) = 3.40; p = 0.019 | `reports/tables/03_mh4_tiep_can_chan_doan.csv` | Thấp–trung bình: phân tích thêm sau khi xem kết quả | Thăm dò |
| C-12 | Thu nhập hộ không liên quan đến khô mắt ở cả ba mô hình | H3 | Wald p = 0.40 / 0.79 / 0.78 | >0.39 | `reports/tables/03_wald_f_da_bien.csv` | Trung bình: chỉ đủ lực phát hiện OR ≥ ~1.3 | Không bác bỏ H0 |
| C-13 | Từng phẫu thuật mắt liên quan đến khô mắt gộp (aOR 1,88), chẩn đoán (1,93) và triệu chứng (1,85) | H4 | aOR 1.88 (1.52–2.31) | <0.001 | `reports/tables/03_hoi_quy_da_bien.csv`<br>`03_do_nhay.csv` | Cao; bền vững S1–S4; cơ chế phù hợp Gomes và cs. 2017 | Xác nhận |
| C-14 | Tiền sử gia đình mắc bệnh mắt liên quan đến khô mắt gộp (aOR 1,37) | H4 | aOR 1.37 (1.10–1.72) | 0.006 | `reports/tables/03_hoi_quy_da_bien.csv` | Trung bình–cao | Xác nhận |
| C-15 | Thời gian tiếp xúc ánh nắng không liên quan có ý nghĩa đến khô mắt | H4 | Wald F(2;166) MH3 = 0.87 | 0.42 | `reports/tables/03_wald_f_da_bien.csv` | Trung bình: tự khai thô; lực hạn chế (OR tối thiểu 1.43) | Không bác bỏ H0 |
| C-16 | Cỡ mẫu mô hình đa biến là 5.341 (MH1) và 5.329 (MH2, MH3); con số 5.160 trong báo cáo cũ không tái lập được | — | 5.341 / 5.329 | — | `reports/tables/01_luu_do_chon_mau.csv` | Cao | Sửa báo cáo |
| C-17 | Tỷ lệ có trọng số và OR của nhóm tái lập chính xác bằng mã mở | — | 27/27 tỷ lệ; 32/32 OR (Sai lệch tối đa 0.0) | — | `notebooks/02_eda.ipynb`<br>`notebooks/03_inference.ipynb`<br>`reports/tables/02_doi_chieu_ty_le_voi_ban_goc.csv` | Cao (assert tự động) | Xác nhận |
| C-18 | Mô hình MH3 có khả năng phân biệt khiêm tốn (AUROC 0,66) và hiệu chuẩn tốt | — | AUROC 0.662 (hiệu chỉnh 0.650); slope hiệu chỉnh 0.93 (0.641–0.684) | — | `reports/tables/04_hieu_nang_mo_hinh.csv`<br>`04_hieu_chuan_thap_phan_vi.csv`<br>`reports/figures/fig5_roc_hieu_chuan.png` | Trung bình: chỉ kiểm định nội bộ | Xác nhận |
| C-19 | Ở ngưỡng bằng tỷ lệ hiện mắc, mô hình bỏ sót khoảng 62/1.000 người (độ nhạy 0,71) và báo nhầm 370/1.000 (PPV 0,29): không dùng để sàng lọc cá nhân | — | Độ nhạy 0.705; PPV 0.286 (0.673–0.738; 0.266–0.309) | — | `reports/tables/04_hieu_nang_mo_hinh.csv`<br>`04_nguong_fn_fp.csv` | Trung bình | Xác nhận |
| C-20 | Dùng một ngưỡng chung, mô hình bỏ sót 90% nam giới khô mắt (độ nhạy 0,10) nhưng gắn cờ 96% phụ nữ không bệnh | — | Độ nhạy nam 0.10; độ đặc hiệu nữ 0.04 (xem tệp) | — | `reports/tables/05_hieu_nang_theo_nhom.csv`<br>`reports/figures/fig6_cong_bang_theo_nhom.png` | Cao | Xác nhận |
| C-21 | Người khô mắt đi khám mắt trong năm nhiều hơn (64,7% ở nhóm có cả chẩn đoán và triệu chứng so với 25,3% ở nhóm không bệnh), nên E_Q_EX không được dùng làm yếu tố nguy cơ | — | 64.7% vs 25.3% (59.8–69.3 vs 23.5–27.2) | — | `reports/tables/02_kham_mat_1_nam_theo_kieu_hinh.csv`<br>`reports/figures/fig3_kham_mat_theo_kieu_hinh.png` | Cao | Xác nhận |
| C-22 | Kết quả phù hợp với nghiên cứu KNHANES 2010–2011: triệu chứng cao gần gấp đôi chẩn đoán; nữ và phẫu thuật mắt là yếu tố nguy cơ | — | 8.0% vs 14.4% (Ahn 2014) (7.3–8.7 vs 13.1–15.7) | — | `docs/03_LITERATURE_REVIEW_TEMPLATE.md (Ahn và cs. 2014`<br>`Um và cs. 2014)` | Trung bình (khác năm và định nghĩa tuổi) | Xác nhận (y văn) |

## Tổng kết theo giả thuyết

| Giả thuyết | Kết luận | Claims |
|---|---|---|
| H1: có khoảng trống chẩn đoán | Bác bỏ H0. Triệu chứng 19,5% vs chẩn đoán 11,4%; một nửa người có triệu chứng chưa được chẩn đoán | C-01 – C-06 |
| H2: giới nữ, tuổi cao | Bác bỏ H0 cho giới (mạnh, bền vững). Tuổi: liên quan chung có ý nghĩa, rõ nhất ở 60–69, không tăng đơn điệu | C-07 – C-09 |
| H3: học vấn/thu nhập ảnh hưởng chẩn đoán hơn triệu chứng | Ủng hộ cho học vấn (MH1 có, MH2 không; MH4 thăm dò ủng hộ). Không ủng hộ cho thu nhập | C-10 – C-12 |
| H4: phẫu thuật mắt, tiền sử gia đình, phơi nắng | Bác bỏ H0 cho phẫu thuật mắt và tiền sử gia đình; không bác bỏ cho phơi nắng | C-13 – C-15 |

## Hướng dẫn cập nhật

1. Thêm kết luận mới → thêm dòng vào `claims.csv` → chạy lại đoạn Python tạo bảng này (hoặc sửa tay cả hai tệp cho khớp).
2. Khi số liệu thay đổi do sửa mã: chạy `python run_all.py`, cập nhật cột Ước lượng/KTC/p và ghi vào `releases/CHANGELOG.md`.
3. Mỗi PR thay đổi kết quả phải cập nhật claims (có trong checklist PR).
