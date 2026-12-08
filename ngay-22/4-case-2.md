# 4 · Case study 2 — IBM Watson for Oncology đưa ra khuyến nghị điều trị ung thư không an toàn

> Brief Case theo [Bước 3a](../docs/04-brief-case.md), rồi Harm Map Worksheet theo [Bước 3b](../docs/05-harm-map.md). Cùng ngành với các case khác, khác sự kiện.

## Brief Case

| Mục | Nội dung |
|---|---|
| 1. Tổ chức / sản phẩm AI | IBM / IBM Watson for Oncology |
| 2. Thời gian, địa điểm / bối cảnh | Tài liệu nội bộ giữa năm 2017 (được STAT News điều tra và công bố tháng 7/2018) về việc triển khai hệ thống hỗ trợ điều trị ung thư tại các bệnh viện ở Mỹ và nhiều quốc gia. |
| 3. AI được dùng để làm gì | Hỗ trợ bác sĩ ung bướu đề xuất phác đồ điều trị ung thư dựa trên hồ sơ bệnh nhân và dữ liệu y văn. |
| 4. Vấn đề hoặc sự kiện đáng chú ý | Tài liệu nội bộ cho thấy hệ thống đưa ra nhiều khuyến nghị điều trị sai và không an toàn (ví dụ: gợi ý thuốc có thể gây xuất huyết nặng/tử vong cho bệnh nhân đang chảy máu nghiêm trọng) do được huấn luyện chủ yếu trên các ca bệnh giả định thay vì dữ liệu bệnh nhân thực tế. |
| 5. Số liệu có nguồn | - Tài liệu nội bộ giữa năm 2017 ghi nhận "nhiều ví dụ về khuyến nghị điều trị không an toàn và không chính xác" (*multiple examples of unsafe and incorrect treatment recommendations*) [1][2].<br>- IBM cho biết nền tảng đã được sử dụng hỗ trợ chăm sóc cho hàng chục nghìn bệnh nhân tại hàng trăm bệnh viện trên toàn cầu [2]. |
| 6. Nguồn | [1] IBM's Watson recommended 'unsafe and incorrect' cancer treatments, STAT report finds · Healthcare Dive (dẫn lại điều tra của STAT News) · 25/07/2018 · https://www.healthcaredive.com/news/ibms-watson-recommended-unsafe-and-incorrect-cancer-treatments-stat-report/528661/<br>[2] IBM Watson for Oncology recommended 'unsafe and incorrect' cancer treatments · Advisory Board · 26/07/2018 · https://www.advisory.com/daily-briefing/2018/07/26/watson |
| 7. Phân biệt bằng chứng và nhận định | **Đã xác nhận:** Tài liệu nội bộ của IBM ghi nhận nhiều khuyến nghị điều trị không an toàn/sai lệch; hệ thống được huấn luyện trên các ca giả định do bác sĩ tại MSKCC tạo ra thay vì hồ sơ bệnh nhân thực; chưa có báo cáo bệnh nhân tử vong do làm theo khuyến nghị sai này [1][2]. **Nhận định của tôi:** Khoảng cách giữa dữ liệu huấn luyện giả định và bệnh án thực tế phức tạp là nguyên nhân cốt lõi làm giảm độ tin cậy lâm sàng. **Chưa có bằng chứng:** Tỷ lệ phần trăm cụ thể số ca khuyến nghị sai trên tổng số ca đã chạy trên toàn cầu. |

## Harm Map Worksheet

| Trường | Phân tích của tôi |
|---|---|
| 1. High risk moment | Khi bác sĩ sử dụng khuyến nghị phác đồ từ Watson for Oncology cho bệnh nhân ung thư có biến chứng phức tạp (ví dụ: bệnh nhân đang xuất huyết nặng [1][2]). |
| 2. Stakeholder bị ảnh hưởng | Bệnh nhân ung thư (nguy cơ nhận phác đồ gây hại nếu bác sĩ làm theo); bác sĩ ung bướu (mất thời gian kiểm chứng, giảm niềm tin vào công cụ hỗ trợ). |
| 3. Failure mode | **Hallucination / Incorrect clinical recommendation** (đưa ra khuyến nghị trái hướng dẫn chuẩn, có thể gây xuất huyết nặng [1][2]) và **Over-reliance risk** (nếu bác sĩ tin tưởng mù quáng vào AI). |
| 4. Layer bắt đầu lỗi | **Data & Model** (hệ thống được huấn luyện chủ yếu trên các ca bệnh giả định thay vì dữ liệu bệnh nhân thực tế, dẫn đến suy luận sai trong ca lâm sàng phức tạp [1][2]). |
| 5. Harm xảy ra là gì? | Nguy cơ gây xuất huyết nghiêm trọng hoặc tử vong nếu khuyến nghị sai được áp dụng; thực tế đã gây tổn hại uy tín, gián đoạn quy trình lâm sàng tại các bệnh viện đối tác (chưa ghi nhận ca tử vong thực tế theo [1][2]). |
| 6. Harm lens | Physical / Health harm (nguy cơ tổn hại sức khỏe, tính mạng) và Trust / Clinical workflow harm. |
| 7. Severity | Cao về mặt nguy cơ tiềm ẩn (khuyến nghị sai có thể dẫn đến xuất huyết nghiêm trọng hoặc tử vong [1][2]); thực tế chưa ghi nhận bệnh nhân tử vong do bác sĩ đã chặn lại. |
| 8. Scale | Chưa đủ dữ liệu để đánh giá (nguồn [1][2] chỉ nêu hệ thống dùng cho hàng chục nghìn bệnh nhân và có "nhiều ví dụ" khuyến nghị sai, không công bố số ca sai cụ thể). |
| 9. Probability | Chưa đủ dữ liệu để đánh giá |
| 10. Frequency | Chưa đủ dữ liệu để đánh giá |
| 11. Vì sao? | Severity được đánh giá ở mức nguy cơ tiềm ẩn cao dựa trên ví dụ cụ thể trong [1][2] (thuốc gây xuất huyết nặng/tử vong). Scale, Probability và Frequency ghi "Chưa đủ dữ liệu để đánh giá" vì tài liệu điều tra [1][2] không công bố tỷ lệ phần trăm hay tần suất lỗi trên tổng số ca. |
