## Bước 3a · Tìm case thật và viết Brief Case (22 phút)

Tìm case 10 phút, điền Brief Case cho **case 1** 12 phút.

### Tìm case (10 phút)

1. Tìm theo từ khóa của ngành, ví dụ `AI hiring bias lawsuit`, `AI tutor incident`, `symptom checker accuracy study`, `autonomous vehicle crash investigation`, `AI deepfake election`, hoặc từ khóa tiếng Việt tương ứng.
2. Tra thêm cơ sở dữ liệu sự cố AI: [OECD AI Incidents Monitor](https://oecd.ai/en/incidents), [AI Incident Database](https://incidentdatabase.ai/).
3. Mở **nguồn gốc**: báo cáo chính thức, bản án, nghiên cứu, bài báo có dẫn chứng. Không dừng ở bài tổng hợp lại hay bài chỉ trích dẫn bài khác.
4. Giữ case nếu nguồn có đủ ba thứ:
   - tên tổ chức hoặc sản phẩm cụ thể và bối cảnh rõ;
   - một vấn đề liên quan tới rủi ro AI, đủ thông tin để phân tích tác hại;
   - **ít nhất một con số** liên quan tới rủi ro đó.

Hai bài báo kể cùng một sự kiện vẫn là **một** case. Case trong slide (Amazon lọc CV, Air Canada chatbot, camera AI phạt nguội, xác thực khuôn mặt…) là ví dụ để học cách phân tích; nếu dùng lại, bạn vẫn phải tự đọc nguồn gốc.

Prompt gợi ý nếu dùng AI để tìm hướng (dán vào chat riêng):

```text
Tôi đang phân tích rủi ro AI trong ngành [ngành đã chọn].
Gợi ý 5 sự cố hoặc nghiên cứu có thật về rủi ro của hệ thống AI trong ngành này.
Với mỗi gợi ý, cho: tên tổ chức/sản phẩm, năm, chuyện gì xảy ra, và tên nguồn gốc (báo cáo, bản án, nghiên cứu hoặc tờ báo) để tôi tự tìm.
Nếu không chắc một sự cố có thật, nói rõ là không chắc. Không bịa đường dẫn.
```

AI có thể bịa cả case, con số lẫn đường dẫn: đúng kiểu lỗi "bịa thông tin" bạn đang học. Chỉ dùng gợi ý của AI làm **từ khóa**; mọi case, con số và link phải được bạn tự mở và đối chiếu trước khi đưa vào bài. Ghi vào `AI_SUPPORT_LOG.md`.

### Điền Brief Case: 7 mục (12 phút)

Điền phần **Brief Case** trong `ngay-22/3-case-1.md`.

| Mục | Cần ghi |
|---|---|
| 1. Tổ chức / sản phẩm AI | Tên tổ chức và tên sản phẩm |
| 2. Thời gian, địa điểm / bối cảnh | Thời điểm, nơi xảy ra và hoàn cảnh sử dụng |
| 3. AI được dùng để làm gì | Chức năng của hệ thống AI trong case |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Điều gì đã xảy ra, hoặc nguy cơ nào được phân tích |
| 5. Số liệu có nguồn | Các con số cụ thể, **mỗi số liệu gắn với một nguồn** |
| 6. Nguồn | Tên bài, đơn vị đăng, ngày đăng, đường dẫn |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận** (nguồn nói gì) · **Nhận định của tôi** · **Chưa có bằng chứng** |

Cách ghi một số liệu ở mục 5:

```text
<con số> <đo điều gì>, <phạm vi / thời gian> — <Tên bài>, <đơn vị đăng>, <ngày đăng>
```

Nhiều nguồn thì đánh số `[1]`, `[2]` ở mục 6 và gắn số đó sau từng con số ở mục 5.

Soát lại trước khi sang Bước 3b:

- Con số có đúng là nguồn đó nói không, hay bạn nhớ từ chỗ khác?
- Con số đo **điều gì**? "52 triệu" là số người dùng, số bản ghi hay số tiền?
- Mục 4 là chuyện **đã xảy ra** hay **nguy cơ** mà nguồn phân tích? Ghi đúng loại.
- Mục 7 có ít nhất một điều **chưa có bằng chứng** chưa? Gần như case nào cũng có.

Tránh: chọn case không có con số nào rồi điền mục 5 bằng số không liên quan cho đủ; dùng nguồn không mở được.

Xong khi: `ngay-22/3-case-1.md` có tên case và đủ 7 mục Brief Case; mỗi con số ở mục 5 có nguồn.
