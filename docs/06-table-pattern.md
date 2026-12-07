## Bài tập 2 · Theo bàn: tìm pattern chung (40 phút)

Hiểu. Mỗi người chỉ thấy một ngành. Ghép case của cả bàn lại mới thấy lỗi nào lặp lại giữa các ngành, ngành nào cần con người kiểm tra chặt hơn. Sản phẩm là **một** bảng tổng hợp ngắn của cả bàn; **mỗi người** đưa bảng này vào `ngay-22/6-bang-tong-hop-ban.md` của mình.

| Phút | Việc |
|---|---|
| 12 | Lần lượt mỗi người chia sẻ case 1: ngành, chuyện gì xảy ra, failure mode, layer, harm. Khoảng 2 phút một người. |
| 15 | Cả bàn thảo luận bốn câu hỏi dưới đây, chốt bảng tổng hợp |
| 10 | 2–3 bàn trình bày |
| 3 | Giảng viên chốt |

Khi một người chia sẻ, những người còn lại ghi nhanh vào một dòng nháp: `Tên — ngành — failure mode — layer — harm lens — severity`. Bảng nháp này giúp bàn so sánh nhanh ở 15 phút sau.

### Bốn câu hỏi cần chốt

| Câu hỏi | Kết luận của bàn | Case dẫn chứng |
|---|---|---|
| Ngành nào high stakes hơn? | | |
| Harm nào hay lặp lại? | | |
| Layer nào hay bắt đầu lỗi? | | |
| Ngành nào cần human-in-the-loop hoặc guardrail chặt hơn? | | |

Cột **Case dẫn chứng** ghi tên case và người mang case, ví dụ `Amazon lọc CV (An — HR)`.

Gợi ý khi thảo luận:

- **High stakes:** đối chiếu dòng 2 trong Snapshot của từng người. Lý do của ai thuyết phục hơn, vì sao?
- **Harm lặp lại:** đếm harm lens trong Harm Map của cả bàn. Lens nào xuất hiện ở nhiều ngành?
- **Layer:** đếm riêng layer **có căn cứ** và layer chỉ là **giả thuyết**. Nếu hầu hết là giả thuyết, kết luận của bàn cũng chỉ là giả thuyết; ghi đúng mức độ chắc chắn.
- **Human-in-the-loop:** dựa vào dòng 4 trong Snapshot và trường "Harm xảy ra là gì?". Ở đâu sai một lần là khó sửa lại?

Một kết luận không có case dẫn chứng là ý kiến, chưa phải pattern. Nếu bàn không thống nhất, ghi cả hai quan điểm và case của từng quan điểm.

### Câu hỏi khép buổi (slide trang 51)

> Với sản phẩm của nhóm bạn: quy luật do ai đặt, ai được dừng hệ thống, và bằng chứng nằm ở đâu?

Không cần nộp câu trả lời; mang câu hỏi này về sản phẩm của nhóm dự án.

Xong khi: `ngay-22/6-bang-tong-hop-ban.md` có số bàn, thành viên và ngành của từng người; cả 4 câu hỏi có kết luận và ít nhất một case dẫn chứng.
