# 3 · Case study 1 — Epic Sepsis Model (ESM) bỏ sót 67% ca nhiễm trùng huyết

> Brief Case theo [Bước 3a](../docs/04-brief-case.md), rồi Harm Map Worksheet theo [Bước 3b](../docs/05-harm-map.md). Cùng ngành với các case khác, khác sự kiện. Xem [ví dụ Amazon](../docs/02-example.md).

## Brief Case

| Mục | Nội dung |
|---|---|
| 1. Tổ chức / sản phẩm AI | Epic Systems / Epic Sepsis Model (ESM) |
| 2. Thời gian, địa điểm / bối cảnh | Đánh giá trên dữ liệu bệnh nhân nhập viện giai đoạn 12/2018 – 10/2019 tại Michigan Medicine (Đại học Michigan, Mỹ); công bố trên *JAMA Internal Medicine* năm 2021. |
| 3. AI được dùng để làm gì | Dự đoán sớm nguy cơ nhiễm trùng huyết (sepsis) từ dữ liệu hồ sơ bệnh án điện tử (EHR) và phát cảnh báo cho nhân viên y tế. |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Nghiên cứu kiểm định độc lập cho thấy mô hình bỏ sót phần lớn ca sepsis thực tế (độ nhạy thấp) đồng thời tạo ra nhiều cảnh báo giả trên các ca không mắc bệnh. |
| 5. Số liệu có nguồn | - Độ nhạy (sensitivity) thực tế chỉ đạt 33%, độ đặc hiệu 83% [1].<br>- Bỏ sót 67% số ca sepsis (1.709 trong tổng số 2.552 ca nhập viện có sepsis), dù phát cảnh báo trên 18% tổng số ca nhập viện [1].<br>- AUC thực tế đạt 0,63, thấp hơn mức 0,76 – 0,83 do nhà cung cấp công bố [1]. |
| 6. Nguồn | [1] External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients · Wong et al., *JAMA Internal Medicine* (PubMed / NIH) · 2021 · https://pubmed.ncbi.nlm.nih.gov/34152373/ |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận:** Theo [1], ESM có độ nhạy 33%, bỏ sót 1.709/2.552 ca sepsis (67%), phát cảnh báo ở 18% ca nhập viện, AUC thực tế 0,63 so với 0,76–0,83 công bố. **Nhận định của tôi:** Việc triển khai rộng rãi mô hình "hộp đen" thiếu kiểm định độc lập tại bệnh viện địa phương dễ gây mệt mỏi cảnh báo (alert fatigue) và làm chậm phản ứng lâm sàng. **Chưa có bằng chứng:** Số ca tử vong hoặc biến chứng nặng trực tiếp do riêng việc ESM bỏ sót cảnh báo gây ra trong nghiên cứu này. |

## Harm Map Worksheet

| Trường | Phân tích của tôi |
|---|---|
| 1. High risk moment | Khi mô hình không phát cảnh báo cho bệnh nhân đang tiến triển sepsis (false negative) hoặc phát quá nhiều cảnh báo giả khiến bác sĩ bỏ qua cảnh báo thật. |
| 2. Stakeholder bị ảnh hưởng | Bệnh nhân nội trú (nguy cơ chậm phát hiện sepsis); bác sĩ và điều dưỡng (bị quá tải cảnh báo, giảm hiệu quả ra quyết định lâm sàng). |
| 3. Failure mode | **Escalation failure** (không kích hoạt cảnh báo kịp thời cho 67% ca sepsis [1]) và **Alert fatigue / Over-reliance risk** (phát cảnh báo trên 18% tổng số ca nhập viện [1]). |
| 4. Layer bắt đầu lỗi | **Model** (hiệu năng mô hình thấp khi áp dụng thực tế: AUC 0,63, sensitivity 33% [1]). *Giả thuyết:* có thể có sự khác biệt phân phối dữ liệu (distribution shift) giữa dữ liệu huấn luyện của nhà cung cấp và quần thể bệnh nhân tại Michigan Medicine. |
| 5. Harm xảy ra là gì? | Nguy cơ chậm trễ chẩn đoán và điều trị sepsis cho bệnh nhân (tổn hại sức khỏe thể chất), và tăng gánh nặng/mệt mỏi cảnh báo cho nhân viên y tế (nguy cơ được phân tích từ hiệu năng mô hình). |
| 6. Harm lens | Physical / Health harm (tổn hại sức khỏe, tính mạng) và Clinical workflow harm. |
| 7. Severity | Chưa đủ dữ liệu để đánh giá |
| 8. Scale | 1.709 ca nhập viện có sepsis bị bỏ sót (trong 2.552 ca sepsis) và cảnh báo phát ra trên 18% tổng số ca nhập viện tại Michigan Medicine [1]. |
| 9. Probability | 67% khả năng bỏ sót một ca sepsis thực tế (tương ứng độ nhạy 33% theo [1]). |
| 10. Frequency | Chưa đủ dữ liệu để đánh giá |
| 11. Vì sao? | Scale và Probability được chấm trực tiếp từ số liệu kiểm định độc lập trong [1] (1.709/2.552 ca bị bỏ sót, độ nhạy 33%). Severity và Frequency ghi "Chưa đủ dữ liệu để đánh giá" vì [1] chỉ đo lường hiệu năng dự đoán (AUC, sensitivity, specificity), không công bố hậu quả lâm sàng trực tiếp theo từng ca hay tần suất theo đơn vị thời gian. |
