# 03. Tổng quan y văn (Literature Review)

## 1. Chiến lược tìm kiếm (Search Strategy)

| Mục | Nội dung |
|---|---|
| Cơ sở dữ liệu | PubMed/PubMed Central, Google Scholar, Semantic Scholar; trang tạp chí (Elsevier, BMC, Oxford Academic, JSS) để xác minh |
| Thời gian | Không giới hạn năm bắt đầu; tìm đến tháng 12/2026 |
| Ngôn ngữ | Tiếng Anh |
| Ngày tìm | 13/12/2026 (lượt tìm do Claude hỗ trợ, xem `prompts/`) + `[NHÓM ĐIỀN các lượt tìm trước đó của nhóm]` |

Chuỗi tìm kiếm (PubMed):

```
("dry eye"[tiab] OR "dry eye syndromes"[MeSH] OR "dry eye disease"[tiab])
AND ("Korea National Health and Nutrition Examination Survey"[tiab] OR KNHANES[tiab])
AND (prevalence[tiab] OR "risk factors"[MeSH] OR "logistic models"[MeSH])
```

```
("dry eye"[tiab]) AND (definition[tiab] OR epidemiology[tiab] OR sex[tiab] OR iatrogenic[tiab]) AND ("TFOS DEWS II"[tiab])
```

```
("complex survey"[tiab] OR "survey weights"[tiab]) AND ("logistic regression"[tiab])
("calibration"[tiab] AND "prediction model*"[tiab])
```

Tiêu chí chọn: (1) nghiên cứu dịch tễ khô mắt dùng KNHANES; (2) báo cáo đồng thuận quốc tế về định nghĩa/dịch tễ/yếu tố nguy cơ (TFOS DEWS II);
(3) tài liệu phương pháp cho phân tích mẫu phức hợp, đánh giá hiệu chuẩn và nguyên tắc dữ liệu FAIR.

## 2. Sử dụng AI có kiểm soát (AI Review)

- Công cụ: Claude (Anthropic) dùng công cụ tìm kiếm web để tìm ứng viên và đọc trang tóm tắt.
- **Quy tắc xác minh**: mỗi tài liệu dưới đây chỉ được đưa vào khi tên bài, tác giả, tạp chí, năm, tập/số/trang và DOI được đọc trực tiếp từ ít nhất một nguồn
  chính thức (PubMed/PMC, trang tạp chí, kho lưu trữ đại học). Cột "Nguồn xác minh" ghi nơi đã đối chiếu.
- Số liệu trong cột "Kết quả chính" lấy từ tóm tắt/toàn văn trên PMC, **không** do AI suy diễn. Chỗ nào chưa đọc được toàn văn được ghi rõ.
- **Việc nhóm còn phải làm**: mở từng DOI, đọc toàn văn và tick cột "Nhóm đã đọc toàn văn" trước khi nộp (yêu cầu xác minh thủ công 100% của học phần).
- Sai sót AI đã phát hiện trong quá trình này: một số trang (PubMed, AMiner, Unbound Medicine) trả về trang trống/đăng nhập; không dùng thông tin từ các trang đó.
  Với Ahn và cs. 2014, tóm tắt liệt kê OR theo cặp nhưng trang tóm tắt không nói rõ cặp nào ứng với nhóm nào, nên cách ghép cặp dưới đây cần kiểm tra lại trong toàn văn.

## 3. Ma trận bằng chứng (Evidence Matrix)

| # | Tác giả / Năm | Thiết kế nghiên cứu | Cỡ mẫu | Phương pháp thống kê / Mô hình | Kết quả chính | Hạn chế | Nguồn xác minh | Nhóm đã đọc toàn văn |
|---|---|---|---|---|---|---|---|---|
| 1 | Ahn và cs., 2014 | Cắt ngang, KNHANES 2010–2011 | 11.666 người ≥ 19 tuổi | Hồi quy logistic đa biến có trọng số khảo sát | Được chẩn đoán 8,0% (7,3–8,7); có triệu chứng 14,4% (13,1–15,7). Yếu tố chung: tuổi, nữ, phẫu thuật mắt, stress, bệnh tuyến giáp, học vấn cao (OR theo tóm tắt: nữ 2,8 và 1,9; phẫu thuật mắt 2,6 và 2,2). Tác giả cho rằng nhiều người khô mắt chưa được chẩn đoán | Tự khai; cắt ngang | Danh mục thư viện (bib-bvb.de), trích dẫn trong PMC4625453 | ☐ |
| 2 | Um và cs., 2014 | Cắt ngang, KNHANES 2010–2012, phân tích không gian | 15.538 (chẩn đoán), 15.034 (triệu chứng), ≥ 30 tuổi | Hồi quy logistic có trọng số, hiệu chỉnh giới, tuổi, năm; bản đồ GIS | Chẩn đoán 10,4%, triệu chứng 17,7%; nữ 12,7% vs nam 4,6% (chẩn đoán). Đô thị lớn vs nông thôn: OR 1,68 (1,30–2,17) cho chẩn đoán; độ ẩm thấp, SO₂ liên quan | Tự khai, chưa hiệu chỉnh kinh tế–xã hội | PMC4139141 | ☐ |
| 3 | Lee và cs., 2015 | Cắt ngang, KNHANES 2010–2012 | 6.023 người lao động 25–65 tuổi | Chi-bình phương có trọng số, 2 mô hình logistic | Triệu chứng 16,0% (nam 10,7%, nữ 21,6%). Nhân viên văn phòng OR 1,70 (1,18–2,45) so với lao động nông nghiệp | Một câu hỏi có/không; loại người không có việc làm | PMC4625453 | ☐ |
| 4 | Craig và cs., 2017 (TFOS DEWS II Definition) | Báo cáo đồng thuận | — | Đồng thuận chuyên gia | Định nghĩa DED là bệnh đa yếu tố của bề mặt nhãn cầu, mất cân bằng nội môi phim nước mắt kèm triệu chứng | Không phải nghiên cứu thực nghiệm | Trích dẫn trong PMC7423530; healthpartners.com | ☐ |
| 5 | Stapleton và cs., 2017 (TFOS DEWS II Epidemiology) | Tổng quan hệ thống | Nhiều nghiên cứu | Tổng hợp dịch tễ | Tỷ lệ DED thay đổi rộng theo định nghĩa (triệu chứng vs dấu hiệu); nữ và tuổi cao là yếu tố nguy cơ nhất quán | Khác biệt định nghĩa giữa các nghiên cứu | experts.mcmaster.ca | ☐ |
| 6 | Sullivan và cs., 2017 (TFOS DEWS II Sex, Gender, Hormones) | Báo cáo đồng thuận | — | Tổng quan | Giới nữ là yếu tố nguy cơ quan trọng của DED; vai trò hormone sinh dục; giới ảnh hưởng hành vi tìm kiếm chăm sóc | Không phải nghiên cứu thực nghiệm | research.bidmc.org; nrl.northumbria.ac.uk | ☐ |
| 7 | Gomes và cs., 2017 (TFOS DEWS II Iatrogenic) | Báo cáo đồng thuận | — | Tổng quan | Phẫu thuật (LASIK, ghép giác mạc, đục thủy tinh thể, mi mắt) là nguyên nhân quan trọng của khô mắt do điều trị | Không phải nghiên cứu thực nghiệm | scholars.duke.edu | ☐ |
| 8 | Kweon và cs., 2014 | Hồ sơ nguồn dữ liệu | ~10.000 người/năm | Mô tả thiết kế KNHANES | Mẫu xác suất nhiều giai đoạn theo cụm, 192 PSU/năm, trọng số hậu phân tầng theo tuổi–giới; dữ liệu miễn phí cho công chúng | — | PMC3937975 | ☐ |
| 9 | Lumley, 2004 | Phương pháp | — | Gói R `survey`: tuyến tính hóa Taylor, svyglm | Cơ sở cho cách tính phương sai và KTC theo thiết kế trong `src/khomat/survey.py` | — | jstatsoft.org | ☐ |
| 10 | Van Calster và cs., 2019 | Phương pháp (STRATOS) | — | Đánh giá hiệu chuẩn | Báo cáo đường cong hiệu chuẩn, calibration-in-the-large và độ dốc; không khuyến nghị kiểm định Hosmer–Lemeshow | — | PMC6912996 | ☐ |
| 11 | Wilkinson và cs., 2016 | Phương pháp | — | Nguyên tắc FAIR | 4 nguyên tắc Findable, Accessible, Interoperable, Reusable cho dữ liệu khoa học | — | PMC4792175 | ☐ |

## 4. Tổng hợp và vị trí của nghiên cứu này

- Các nghiên cứu KNHANES trước (1–3) thống nhất: tỷ lệ triệu chứng cao gần gấp đôi tỷ lệ chẩn đoán; nữ, tuổi cao, phẫu thuật mắt là yếu tố nguy cơ.
  Kết quả 2012 của nhóm (11,4% chẩn đoán; 19,5% triệu chứng; aOR nữ 3,09/2,65; phẫu thuật mắt 1,93/1,85) **nhất quán** về hướng và độ lớn.
- Báo cáo TFOS DEWS II (4–7) cung cấp cơ chế sinh học cho mối liên quan với giới (hormone) và phẫu thuật (tổn thương thần kinh giác mạc).
- **Điểm mới** của nhóm: so sánh song song MH1 vs MH2 trên cùng tập biến và phân tích MH4 (chẩn đoán trong số người có triệu chứng) để tách yếu tố
  tiếp cận khám (học vấn) khỏi yếu tố bệnh; kèm đánh giá hiệu năng/hiệu chuẩn/công bằng của mô hình.

## 5. Tài liệu tham khảo đã kiểm chứng (APA rút gọn, có DOI)

1. Ahn, J. M., Lee, S. H., Rim, T. H. T., Park, R. J., Yang, H. S., Kim, T. I., Yoon, K. C., & Seo, K. Y. (2014). Prevalence of and risk factors associated with dry eye: The Korea National Health and Nutrition Examination Survey 2010–2011. *American Journal of Ophthalmology, 158*(6), 1205–1214.e7. https://doi.org/10.1016/j.ajo.2014.08.021
2. Um, S.-B., Kim, N. H., Lee, H. K., Song, J. S., & Kim, H. C. (2014). Spatial epidemiology of dry eye disease: Findings from South Korea. *International Journal of Health Geographics, 13*, 31. https://doi.org/10.1186/1476-072X-13-31
3. Lee, J.-H., Lee, W., Yoon, J.-H., Seok, H., Roh, J., & Won, J.-U. (2015). Relationship between symptoms of dry eye syndrome and occupational characteristics: The Korean National Health and Nutrition Examination Survey 2010–2012. *BMC Ophthalmology, 15*, 147. https://doi.org/10.1186/s12886-015-0147-3
4. Craig, J. P., Nichols, K. K., Akpek, E. K., Caffery, B., Dua, H. S., Joo, C.-K., Liu, Z., Nelson, J. D., Nichols, J. J., Tsubota, K., & Stapleton, F. (2017). TFOS DEWS II definition and classification report. *The Ocular Surface, 15*(3), 276–283. https://doi.org/10.1016/j.jtos.2017.05.008
5. Stapleton, F., Alves, M., Bunya, V. Y., Jalbert, I., Lekhanont, K., Malet, F., Na, K.-S., Schaumberg, D., Uchino, M., & Vehof, J. (2017). TFOS DEWS II epidemiology report. *The Ocular Surface, 15*(3), 334–365. https://doi.org/10.1016/j.jtos.2017.05.003
6. Sullivan, D. A., Rocha, E. M., Aragona, P., Clayton, J. A., Ding, J., Golebiowski, B., Hampel, U., McDermott, A. M., Schaumberg, D. A., Srinivasan, S., Versura, P., & Willcox, M. D. P. (2017). TFOS DEWS II sex, gender, and hormones report. *The Ocular Surface, 15*(3), 284–333. https://doi.org/10.1016/j.jtos.2017.04.001
7. Gomes, J. A. P., Azar, D. T., Baudouin, C., Efron, N., Hirayama, M., Horwath-Winter, J., Kim, T., Mehta, J. S., Messmer, E. M., Pepose, J. S., Sangwan, V. S., Weiner, A. L., Wilson, S. E., & Wolffsohn, J. S. (2017). TFOS DEWS II iatrogenic report. *The Ocular Surface, 15*(3), 511–538. https://doi.org/10.1016/j.jtos.2017.05.004
8. Kweon, S., Kim, Y., Jang, M.-J., Kim, Y., Kim, K., Choi, S., Chun, C., Khang, Y.-H., & Oh, K. (2014). Data resource profile: The Korea National Health and Nutrition Examination Survey (KNHANES). *International Journal of Epidemiology, 43*(1), 69–77. https://doi.org/10.1093/ije/dyt228
9. Lumley, T. (2004). Analysis of complex survey samples. *Journal of Statistical Software, 9*(8), 1–19. https://doi.org/10.18637/jss.v009.i08
10. Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L., & Steyerberg, E. W. (2019). Calibration: The Achilles heel of predictive analytics. *BMC Medicine, 17*, 230. https://doi.org/10.1186/s12916-019-1466-7
11. Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR guiding principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18

> Lưu ý tên đầy đủ của một số đồng tác giả (ví dụ Caffery B.**A.**, Joo C.-K.) được viết theo nguồn đã đọc; nhóm kiểm tra lại khi đọc toàn văn.
> Nếu báo cáo cũ của nhóm có trích dẫn khác (ví dụ trong mục 7.3.1 về androgen/estrogen và LASIK), cần bổ sung tài liệu tương ứng vào bảng này và xác minh như trên.
