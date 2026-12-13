# Từ điển dữ liệu (Data Dictionary)

Tệp: `data/processed/du_lieu_kho_mat_phan_tich_2012.csv` (N = 5.990 dòng, p = 27 cột, mã hóa UTF-8 có BOM).
Bảng này khớp 100% với tên cột trong dữ liệu (được kiểm tra tự động ở `notebooks/01_cleaning.ipynb`, mục 1).
Bản đầy đủ có thống kê mô tả: `codebook_bien_2012.csv`, `codebook_gia_tri_2012.csv`, `codebook_2012.xlsx`.

Quy ước thiếu dữ liệu: ô trống = thiếu (mã gốc 8/88 'không áp dụng' và 9/99 'không biết/không trả lời' đã đổi thành trống).

| # | Tên biến | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị đo | Khoảng giá trị hợp lệ | Vai trò | % thiếu |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | Mã định danh cá nhân. Dùng để ghép với các file khác của KNHANES 2012 (ví dụ HN12_ALL). | Định danh (chuỗi) | — | chuỗi ký tự | Định danh | 0.0 |
| 2 | `ID_fam` | Mã định danh hộ gia đình. Nhiều người cùng một hộ nên dữ liệu có tương quan trong hộ; thiết kế mẫu (psu) đã xử lý. | Định danh (chuỗi) | — | chuỗi ký tự | Định danh | 0.0 |
| 3 | `region` | Tỉnh/thành phố nơi sinh sống (16 đơn vị). Các mã 8 và 9 ở đây là mã vùng thật (Gyeonggi, Gangwon), không phải mã thiếu dữ liệu. | Nominal | — | 1–16 (16 tỉnh/thành; 8 = Gyeonggi, 9 = Gangwon là mã thật) | Nhân khẩu học | 0.0 |
| 4 | `town_t` | Khu vực cư trú | Nominal | — | 1 = Dong (phường, đô thị); 2 = Eup/Myeon (thị trấn/xã, nông thôn) | Nhân khẩu học | 0.0 |
| 5 | `sex` | Giới tính | Nominal | — | 1 = Nam; 2 = Nữ | Nhân khẩu học | 0.0 |
| 6 | `age` | Tuổi tính theo năm. Tuổi 80 là tuổi trần: gộp mọi người từ 80 tuổi trở lên (quy định ẩn danh của KNHANES). File này chỉ gồm người từ 19 tuổi trở lên. | Continuous | năm | 19 – 80 (80 = tuổi trần, gộp ≥ 80) | Nhân khẩu học | 0.0 |
| 7 | `incm` | Nhóm thu nhập cá nhân (tứ phân vị). Có thể trống khi không có thông tin thu nhập. | Ordinal | — | 1 = Thấp; 2 = Trung bình thấp; 3 = Trung bình cao; 4 = Cao | Nhân khẩu học | 1.7 |
| 8 | `ho_incm` | Nhóm thu nhập hộ gia đình (tứ phân vị). Có thể trống khi không có thông tin thu nhập. | Ordinal | — | 1 = Thấp; 2 = Trung bình thấp; 3 = Trung bình cao; 4 = Cao | Nhân khẩu học | 1.7 |
| 9 | `edu` | Trình độ học vấn (phân loại lại). Tốt nghiệp tính theo học vấn hiện tại; đang học/nghỉ học tính theo bậc học trước đó. Thiếu dữ liệu nhiều hơn ở người từ 70 tuổi trở lên. | Ordinal | — | 1 = Tiểu học trở xuống; 2 = Trung học cơ sở; 3 = Trung học phổ thông; 4 = Đại học trở lên | Nhân khẩu học | 6.6 |
| 10 | `occp` | Nhóm nghề nghiệp / tình trạng việc làm. Quân nhân không nằm trong phân loại này. Thiếu dữ liệu nhiều hơn ở người từ 70 tuổi trở lên. | Nominal | — | 1 = Quản lý, chuyên gia và nhân viên liên quan; 2 = Nhân viên văn phòng; 3 = Dịch vụ và bán hàng; 4 = Nông, lâm, ngư nghiệp lành nghề; 5 = Thợ thủ công, vận hành máy và lắp ráp; 6 = Lao động giản đơn; 7 = Không có việc làm (nội trợ, sinh viên...) | Nhân khẩu học | 6.7 |
| 11 | `kstrata` | Tầng ước lượng phương sai. Dùng làm biến 'strata' khi phân tích mẫu phức hợp. Không dùng làm biến giải thích. | Mã thiết kế mẫu | — | 25 tầng (501–525) | Thiết kế mẫu | 0.0 |
| 12 | `psu` | Mã khu điều tra (cụm chọn mẫu sơ cấp, PSU). Dùng làm biến 'cluster' khi phân tích mẫu phức hợp, đi cùng kstrata. | Định danh (chuỗi) | — | 192 cụm, dạng chữ + 3 số (ví dụ A108) | Thiết kế mẫu | 0.0 |
| 13 | `wt_itvex` | Trọng số khảo sát sức khỏe + khám sức khỏe. Trọng số đúng để phân tích các mục khám mắt năm 2012. Tổng trọng số của file này xấp xỉ số người trưởng thành đại diện trong dân số. | Continuous (trọng số) | người (số người đại diện) | > 0 (75,66 – 45.812,38) | Thiết kế mẫu | 0.0 |
| 14 | `E_Q_EX` | Thời điểm khám mắt gần nhất. Không nên dùng làm yếu tố nguy cơ của khô mắt: người bị khô mắt thường đi khám nhiều hơn (đảo ngược nhân quả). | Ordinal | — | 1 = Trong vòng 1 tháng; 2 = Hơn 1 tháng đến 1 năm; 3 = Hơn 1 năm đến 3 năm; 4 = Từ 3 năm trở lên; 5 = Chưa bao giờ | Câu hỏi khảo sát (mắt) | 2.2 |
| 15 | `E_Q_SUN` | Thời gian tiếp xúc ánh nắng trung bình mỗi ngày | Ordinal | — | 1 = Dưới 2 giờ; 2 = 2 đến dưới 5 giờ; 3 = Từ 5 giờ trở lên | Câu hỏi khảo sát (mắt) | 2.3 |
| 16 | `E_Q_FAM` | Gia đình có người mắc bệnh về mắt | Nominal (nhị phân) | — | 1 = Có; 0 = Không | Câu hỏi khảo sát (mắt) | 2.2 |
| 17 | `E_PEO` | Từng được phẫu thuật mắt. Gồm các loại phẫu thuật: glôcôm, đục thủy tinh thể, lác, sụp mi, võng mạc, phẫu thuật khúc xạ (LASIK...) và khác. Phẫu thuật khúc xạ có thể liên quan trực tiếp đến khô mắt. | Nominal (nhị phân) | — | 1 = Có; 0 = Không | Câu hỏi khảo sát (mắt) | 4.9 |
| 18 | `E_DES_dg` | Khô mắt: được bác sĩ chẩn đoán. Phụ thuộc việc người đó có đi khám hay không (thiên lệch phát hiện). | Nominal (nhị phân) | — | 1 = Có; 0 = Không | Kết cục | 4.9 |
| 19 | `E_DES_ds` | Khô mắt: có trải qua triệu chứng. Tự khai; triệu chứng thỉnh thoảng không tính (theo cách hỏi của khảo sát). | Nominal (nhị phân) | — | 1 = Có; 0 = Không | Kết cục | 5.1 |
| 20 | `E_VS_MYO` | Cận thị (biến do KNHANES tạo). Ngưỡng định nghĩa không nêu trong hướng dẫn. Cần xem báo cáo KNHANES khi viết phương pháp. | Nominal (nhị phân) | — | 0 = Không; 1 = Có | Bệnh mắt khám được | 7.9 |
| 21 | `E_VS_HYPER` | Viễn thị (biến do KNHANES tạo). Xem ghi chú của E_VS_MYO. | Nominal (nhị phân) | — | 0 = Không; 1 = Có | Bệnh mắt khám được | 7.9 |
| 22 | `E_VS_AST` | Loạn thị (biến do KNHANES tạo). Xem ghi chú của E_VS_MYO. | Nominal (nhị phân) | — | 0 = Không; 1 = Có | Bệnh mắt khám được | 7.9 |
| 23 | `E_VS_TY` | Đục thủy tinh thể (biến do KNHANES tạo). Khác biến E_VS_TY_C (định nghĩa năm 2009, chỉ xét người có thị lực chỉnh kính tối đa dưới 0,8). | Nominal (nhị phân) | — | 0 = Không; 1 = Có | Bệnh mắt khám được | 5.4 |
| 24 | `khomat_cd_hoac_tc` | Khô mắt gộp: được chẩn đoán HOẶC có triệu chứng. Bằng 1 nếu E_DES_dg = 1 hoặc E_DES_ds = 1; bằng 0 nếu cả hai bằng 0; trống nếu chưa đủ thông tin. | Nominal (nhị phân) | — | 0 = Không (cả chẩn đoán và triệu chứng đều không); 1 = Có (chẩn đoán hoặc triệu chứng) | Kết cục (tạo thêm) | 5.1 |
| 25 | `khomat_4nhom` | Khô mắt chia 4 nhóm. Trống nếu thiếu E_DES_dg hoặc E_DES_ds. | Nominal | — | 0 = Không; 1 = Chỉ có triệu chứng; 2 = Chỉ được chẩn đoán; 3 = Cả chẩn đoán và triệu chứng | Kết cục (tạo thêm) | 5.1 |
| 26 | `nhom_tuoi` | Nhóm tuổi (mã số) | Ordinal | — | 1 = 19-29; 2 = 30-39; 3 = 40-49; 4 = 50-59; 5 = 60-69; 6 = 70 trở lên | Nhân khẩu học (tạo thêm) | 0.0 |
| 27 | `nhom_tuoi_nhan` | Nhóm tuổi (nhãn chữ), cùng nội dung với nhom_tuoi. Chỉ để hiển thị bảng; khi chạy mô hình dùng nhom_tuoi. | Nominal (nhãn) | — | 19-29 = 19-29; 30-39 = 30-39; 40-49 = 40-49; 50-59 = 50-59; 60-69 = 60-69; 70+ = 70 trở lên | Nhân khẩu học (tạo thêm) | 0.0 |

## Biến thêm trong `du_lieu_mo_hinh_2012.csv` (do notebook 01 tạo)

| Tên biến | Mô tả | Kiểu | Khoảng hợp lệ |
|---|---|---|---|
| `cc_E_DES_dg` | 1 nếu dòng thuộc mẫu complete-case của MH1 (có E_DES_dg và đủ 7 biến độc lập) | Nhị phân | 0/1 |
| `cc_E_DES_ds` | Tương tự cho MH2 | Nhị phân | 0/1 |
| `cc_khomat_cd_hoac_tc` | Tương tự cho MH3 | Nhị phân | 0/1 |
