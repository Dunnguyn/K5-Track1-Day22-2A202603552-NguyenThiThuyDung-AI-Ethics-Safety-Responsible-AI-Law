# 2 · Industry Risk Snapshot

> Điền theo [Bước 1–2](../docs/03-industry-snapshot.md). Ngành ghi ở mục 1 của [README](../README.md). Mỗi dòng có **đánh giá** và **lý do**.

| Nội dung | Đánh giá của tôi và lý do |
|---|---|
| 1. Những tác hại chính có thể xảy ra | **Đối tượng bị ảnh hưởng:** Bệnh nhân, người dùng tự tra cứu triệu chứng, và bác sĩ/nhân viên y tế phụ thuộc vào gợi ý của AI.<br>**Loại tổn hại:** Chẩn đoán sai hoặc bỏ sót bệnh lý nghiêm trọng (false negative) dẫn đến chậm trễ cấp cứu, điều trị sai hướng, tổn hại sức khỏe thể chất/tính mạng; tạo lo âu quá mức hoặc chủ quan (automation bias); và lộ lọt dữ liệu bệnh án nhạy cảm. |
| 2. Mức độ high stakes | **Cao.** Lý do: Quyết định y tế tác động trực tiếp đến sức khỏe, tính mạng con người và quyền riêng tư đặc biệt nhạy cảm; sai sót rất khó hoặc không thể đảo ngược (ví dụ: bỏ qua dấu hiệu đột quỵ, nhồi máu cơ tim hoặc gợi ý dùng thuốc sai). |
| 3. Dữ liệu nhạy cảm có thể được sử dụng | Hồ sơ bệnh án điện tử (EHR), tiền sử bệnh lý, triệu chứng lâm sàng, kết quả xét nghiệm/chẩn đoán hình ảnh, thông tin di truyền, đơn thuốc, dữ liệu sức khỏe tâm thần và thông tin định danh cá nhân (PII) gắn với tình trạng sức khỏe. |
| 4. Nhu cầu human review | **Rất cao (bắt buộc).** **Ai review:** Bác sĩ, dược sĩ hoặc nhân viên y tế có chuyên môn.<br>**Thời điểm review:** Trước khi đưa ra kết luận chẩn đoán, kê đơn hoặc quyết định điều trị chính thức (human-in-the-loop); đồng thời cần kiểm duyệt định kỳ đối với các kịch bản cảnh báo khẩn cấp (escalation) của symptom checker. |
