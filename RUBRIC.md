# Chấm điểm · Ngày 22

Chấm cách bạn dùng bằng chứng, không chấm case nào "đáng sợ" hơn. Một Harm Map ghi đúng `Chưa đủ dữ liệu để đánh giá` ở ba trường, có giải thích, vẫn được đủ điểm phần đó; một Harm Map chấm đủ mọi trường bằng cảm tính thì không. Lab cá nhân, thang 100 điểm; ngưỡng đạt do TA công bố.

## Lab 22 (cá nhân, 100 điểm)

| Phần | Điểm | Đạt khi | Không có điểm khi |
|---|---|---|---|
| §1 Thông tin đầu bài | 5 | Đủ họ và tên, mã học viên, lớp (2); đúng **một** ngành trong danh sách của đề (3) | Chọn hai ngành hoặc ngành ngoài danh sách |
| §2 Industry Risk Snapshot | 15 | Tác hại chính nêu rõ nhóm bị ảnh hưởng và loại tổn hại (4); mức high stakes có lý do bám quyền lợi bị ảnh hưởng (4); dữ liệu nhạy cảm liệt kê đúng loại (3); human review nói rõ mức độ, ai review, review lúc nào (4) | Chỉ ghi nhãn "Cao", "Cần" mà không giải thích |
| §3–5 Brief Case | 25 | Ít nhất 2 case có thật, cùng ngành, khác sự kiện, đủ 7 mục (8); mỗi số liệu gắn với một nguồn đủ tên bài, đơn vị đăng, ngày đăng, đường dẫn, và nguồn chứa đúng điều được viết (10); mục 7 tách đã xác nhận, nhận định của tôi, chưa có bằng chứng (7) | Case khác ngành; hai bài báo cùng một sự kiện tính thành hai case; số liệu không nguồn; nguồn không chứa điều được viết |
| §3–5 Harm Map Worksheet | 35 | Đủ 11 trường cho mỗi case (5); failure mode có căn cứ, layer có căn cứ hoặc ghi rõ là giả thuyết (10); stakeholder tính cả người không dùng sản phẩm, harm nêu riêng từng bên và phân biệt đã xảy ra với nguy cơ, harm lens phù hợp (8); Severity, Scale, Probability, Frequency có số liệu hoặc ghi `Chưa đủ dữ liệu để đánh giá` (8); trường "Vì sao?" dẫn về nguồn hoặc nói rõ thiếu dữ liệu gì (4) | Chấm Scale, Probability bằng cảm tính; viết nguy cơ như hậu quả đã xảy ra; khẳng định lớp lỗi khi nguồn không công bố |
| §6 Bảng tổng hợp của bàn | 15 | Ghi số bàn, thành viên và ngành từng người (3); đủ 4 câu hỏi có kết luận (6); mỗi kết luận có case dẫn chứng (6) | Bỏ trống; kết luận không có case dẫn chứng |
| AI log | 5 | Khai rõ AI giúp gì, bạn đã mở nguồn và đối chiếu thế nào; hoặc ghi không dùng AI | Đưa số liệu hoặc link AI gợi ý vào bài mà không kiểm |

**Cách tính khi số case khác nhau.** Brief Case và Harm Map chấm trên **tất cả** case đã nộp: mỗi tiêu chí con lấy mức thấp nhất giữa các case, vì mỗi case đều phải đạt chuẩn. Chỉ nộp 1 case thì hai phần này tối đa một nửa điểm (12,5 và 17,5). Case 3 không có điểm cộng; làm case 3 để luyện thêm, nhưng case 3 yếu vẫn kéo điểm xuống như case 1–2.

**Trừ điểm nặng.** Case không có thật, hoặc số liệu, đường dẫn không tồn tại: phần Brief Case và Harm Map của case đó được 0 điểm, bất kể các trường khác.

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

`python3 scripts/kiem_nop_bai.py` kiểm tự động phần hình thức (đủ file, đủ mục, có đường dẫn nguồn, các case không trùng nguồn). Các câu trên bạn tự trả lời.
