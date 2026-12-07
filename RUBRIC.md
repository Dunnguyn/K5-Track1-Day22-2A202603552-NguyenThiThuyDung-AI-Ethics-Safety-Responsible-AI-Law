# Tiêu chí chấm · Ngày 22

Chấm cách bạn dùng bằng chứng, không chấm case nào "đáng sợ" hơn. Một Harm Map ghi đúng `Chưa đủ dữ liệu để đánh giá` ở ba trường vẫn tốt hơn một Harm Map chấm đủ mọi trường bằng cảm tính.

**Ngưỡng điểm do TA công bố.** Bảng dưới là tiêu chí cho từng mục của file nộp (slide trang 49).

## Lab 22 (cá nhân)

| Mục | Đạt khi | Chưa đạt khi |
|---|---|---|
| 1 · Thông tin đầu bài | Đủ họ và tên, mã học viên, lớp; đúng **một** ngành trong danh sách | Thiếu thông tin; chọn hai ngành hoặc ngành ngoài danh sách |
| 2 · Industry Risk Snapshot | Đủ 4 dòng; mỗi dòng có đánh giá **và** lý do; human review nói rõ mức độ, ai review, review lúc nào | Chỉ ghi "Cao", "Cần" mà không giải thích |
| 3–5 · Brief Case | 2–3 case có thật, cùng ngành, khác sự kiện; đủ 7 mục; mỗi số liệu gắn với một nguồn (tên bài, đơn vị đăng, ngày đăng, đường dẫn); mục 7 tách đã xác nhận, nhận định của tôi, chưa có bằng chứng | Case khác ngành; hai bài báo cùng một sự kiện tính thành hai case; số liệu không nguồn; nguồn không chứa điều bạn viết |
| 3–5 · Harm Map Worksheet | Đủ 11 trường; failure mode có căn cứ; layer có căn cứ hoặc ghi rõ là giả thuyết; harm nêu riêng cho từng bên; Severity, Scale, Probability, Frequency có số liệu hoặc ghi `Chưa đủ dữ liệu để đánh giá`; trường "Vì sao?" dẫn về nguồn | Chấm Scale, Probability bằng cảm tính; viết nguy cơ như hậu quả đã xảy ra; khẳng định lớp lỗi khi nguồn không công bố |
| 6 · Bảng tổng hợp của bàn | Đủ 4 câu hỏi; mỗi kết luận có case dẫn chứng; ghi số bàn và thành viên | Bỏ trống; kết luận không có case; chép bảng mà không có tên người mang case |
| AI log | Khai rõ AI giúp gì, bạn đã mở nguồn và đối chiếu thế nào | Đưa số liệu hoặc link AI gợi ý vào bài mà không kiểm |

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Mọi case có cùng **một** ngành, và là các sự kiện khác nhau? |
| 2 | Tôi đã tự mở **từng** đường dẫn và thấy đúng con số mình ghi? |
| 3 | Có con số nào trong bài không gắn với nguồn? |
| 4 | Ở mục 7, tôi có ghi điều gì **chưa có bằng chứng** không? |
| 5 | Có trường nào trong Severity, Scale, Probability, Frequency tôi chấm mà nguồn không có số liệu? |
| 6 | Layer bắt đầu lỗi: nguồn nói vậy, hay tôi suy ra? Tôi đã ghi rõ là giả thuyết chưa? |
| 7 | Harm có tính cả người **không dùng** sản phẩm (ứng viên bị loại, người thân, nhân viên vận hành)? |
| 8 | Mỗi kết luận ở bảng của bàn có case dẫn chứng? |

`python3 scripts/kiem_nop_bai.py` kiểm tự động phần hình thức (đủ file, đủ mục, có đường dẫn nguồn). Các câu trên bạn tự trả lời.
