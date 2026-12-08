# 5 · Case study 3 — Thuật toán phân tầng rủi ro y tế (Optum ImpactPro) gây thiên lệch chủng tộc

> Brief Case theo [Bước 3a](../docs/04-brief-case.md), rồi Harm Map Worksheet theo [Bước 3b](../docs/05-harm-map.md). Cùng ngành với các case khác, khác sự kiện.

## Brief Case

| Mục | Nội dung |
|---|---|
| 1. Tổ chức / sản phẩm AI | Thuật toán dự đoán rủi ro sức khỏe thương mại (được nghiên cứu bởi Obermeyer et al., *Science* 2019; áp dụng rộng rãi tại các hệ thống y tế Mỹ) |
| 2. Thời gian, địa điểm / bối cảnh | Nghiên cứu công bố tháng 10/2019 trên tạp chí *Science*, phân tích dữ liệu bệnh nhân tại Mỹ sử dụng thuật toán quản lý sức khỏe cộng đồng. |
| 3. AI được dùng để làm gì | Chấm điểm rủi ro sức khỏe nhằm tự động xác định những bệnh nhân có nhu cầu y tế cao để đưa vào chương trình chăm sóc tăng cường (care management). |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Thuật toán không dùng biến chủng tộc nhưng lại dùng **chi phí y tế dự kiến** làm biến đại diện (proxy) cho mức độ bệnh tật. Do bất bình đẳng tiếp cận y tế khiến chi phí chi trả cho bệnh nhân da đen thấp hơn bệnh nhân da trắng có cùng mức bệnh, thuật toán đã đánh giá thấp mức độ bệnh của bệnh nhân da đen. |
| 5. Số liệu có nguồn | - Tại ngưỡng rủi ro cao nhất (top 3% được tự động đưa vào chương trình chăm sóc), chỉ có **17,7%** bệnh nhân được chọn là người da đen [1].<br>- Nếu khắc phục thiên lệch (dựa trên nhu cầu sức khỏe thực tế thay vì chi phí), tỷ lệ bệnh nhân da đen được hỗ trợ ở ngưỡng này tăng lên **46,5%** [1]. |
| 6. Nguồn | [1] Dissecting racial bias in an algorithm used to manage the health of populations · Ziad Obermeyer, Brian Powers, Christine Vogeli, Sendhil Mullainathan, *Science* (PubMed / NIH) · 25/10/2019 · https://pubmed.ncbi.nlm.nih.gov/31649194/ |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận:** Theo [1], thuật toán dùng chi phí y tế làm proxy cho nhu cầu sức khỏe, khiến tỷ lệ bệnh nhân da đen ở ngưỡng ưu tiên cao nhất chỉ đạt 17,7% thay vì 46,5%. **Nhận định của tôi:** Việc chọn sai biến mục tiêu (label/proxy bias) trong bài toán phân bổ nguồn lực y tế tạo ra bất công mang tính hệ thống ngay cả khi không đưa biến nhạy cảm (chủng tộc) vào mô hình. **Chưa có bằng chứng:** Số liệu cụ thể về tỷ lệ nhập viện hoặc tử vong tăng thêm do bị loại khỏi chương trình chăm sóc trong nghiên cứu này. |

## Harm Map Worksheet

| Trường | Phân tích của tôi |
|---|---|
| 1. High risk moment | Khi thuật toán chấm điểm và lọc danh sách bệnh nhân đủ điều kiện nhận chương trình chăm sóc y tế tăng cường. |
| 2. Stakeholder bị ảnh hưởng | Bệnh nhân da đen mắc bệnh mạn tính/nặng (bị đánh giá thấp mức độ bệnh và mất cơ hội được chăm sóc tăng cường); hệ thống bệnh viện/bảo hiểm (phân bổ nguồn lực thiếu công bằng). |
| 3. Failure mode | **Bias / Discrimination (Proxy bias)** — sử dụng chi phí y tế làm biến đại diện cho tình trạng bệnh lý [1]. |
| 4. Layer bắt đầu lỗi | **Problem formulation / Data (Target label)** — lỗi ngay từ bước định nghĩa biến mục tiêu (dùng chi phí thay vì chỉ số lâm sàng thực tế) [1]. |
| 5. Harm xảy ra là gì? | Tổn hại về công bằng tiếp cận y tế (Allocation harm) và nguy cơ suy giảm sức khỏe do không được đưa vào chương trình chăm sóc tăng cường dù có mức bệnh tương đương. |
| 6. Harm lens | Fairness / Discrimination harm (bất công bằng trong phân bổ dịch vụ y tế) và Health harm. |
| 7. Severity | Chưa đủ dữ liệu để đánh giá (nguồn [1] chứng minh sự chênh lệch tiếp cận chăm sóc nhưng không đo lường trực tiếp tỷ lệ tử vong hay biến chứng lâm sàng phát sinh). |
| 8. Scale | Tại ngưỡng rủi ro cao nhất, tỷ lệ bệnh nhân da đen được chọn giảm từ mức hợp lý **46,5%** xuống còn **17,7%** [1]. |
| 9. Probability | Chưa đủ dữ liệu để đánh giá |
| 10. Frequency | Chưa đủ dữ liệu để đánh giá |
| 11. Vì sao? | Scale được chấm dựa trên con số chênh lệch 17,7% so với 46,5% trong [1]. Severity, Probability và Frequency ghi "Chưa đủ dữ liệu để đánh giá" vì nghiên cứu [1] tập trung vào phân tích cơ chế thiên lệch và tỷ lệ phân bổ ở ngưỡng top, không công bố mức độ nặng lâm sàng trực tiếp hay tần suất theo thời gian. |
