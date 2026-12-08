# 6 · Bảng tổng hợp ngắn của cả bàn

> Điền theo [Bài tập 2](../docs/06-table-pattern.md). Cả bàn chốt chung hai phần: **A** tổng hợp theo ngành, **B** kết luận bốn câu hỏi rút ra từ phần A. **Mỗi người** chép cả hai phần vào file này trong repo của mình.

- Bàn số: 3
- Thành viên và ngành: Nguyễn Thị Thùy Dung — Y tế / symptom checker / health assistant; Nguyễn Quang Thành — Y tế / symptom checker / health assistant; Nguyễn Công Hoàn — HR / tuyển dụng; <!-- Điền thêm thành viên khác nếu có -->

## A · Tổng hợp theo ngành

Mỗi ngành trong bàn một dòng; hai người cùng ngành thì gộp chung một dòng. Thêm hoặc xóa dòng cho vừa số ngành.

| Ngành | Mức độ high stakes | Harm hay lặp lại | Layer hay bắt đầu lỗi | Human in the loop hoặc guardrail |
|---|---|---|---|---|
| Y tế / symptom checker / health assistant (Nguyễn Thị Thùy Dung, Nguyễn Quang Thành) | Cao (tác động trực tiếp đến sức khỏe, tính mạng, quyết định đi khám/cấp cứu và dữ liệu bệnh án; hậu quả khó đảo ngược) | Physical / Health harm (Injury nguy cơ), Misinformation, Opportunity loss, Fairness / Discrimination harm (case Epic Sepsis Model, IBM Watson for Oncology, Optum ImpactPro, Tessa) | Model & Data / Target label (hiệu năng thực tế thấp, dữ liệu giả định, biến đại diện chi phí) và Safety system + System message & grounding (có căn cứ [NPR]) | Rất cao (bắt buộc): bác sĩ ký duyệt trước khi kết quả vào bệnh án/chẩn đoán/kê đơn; chatbot cho người dân có quy tắc cứng chuyển sang 115, bác sĩ duyệt nội dung trước triển khai và rà soát định kỳ |
| HR / tuyển dụng (Nguyễn Công Hoàn) | Cao (ảnh hưởng trực tiếp cơ hội việc làm, ứng viên ít biết và khó phản đối) | Opportunity loss · Dignity loss · Privacy loss | Giả thuyết: Safety system (thiếu quy tắc chặn tiêu chí phân biệt đối xử) và Model / UX thiếu minh bạch | Recruiter rà soát hồ sơ bị loại trước khi từ chối, có quyền gạt kết quả AI và ghi lý do |

## B · Bốn câu hỏi

| Câu hỏi | Kết luận của bàn | Case dẫn chứng |
|---|---|---|
| Ngành nào high stakes hơn? | Cả hai ngành đều High stakes, nhưng **Y tế / symptom checker / health assistant** có mức độ nghiêm trọng hơn vì tác động trực tiếp đến sức khỏe, tính mạng và hậu quả khó/không thể đảo ngược. | Epic Sepsis Model (Nguyễn Thị Thùy Dung — Y tế); IBM Watson for Oncology (Nguyễn Thị Thùy Dung — Y tế); Tessa (Nguyễn Quang Thành — Y tế) |
| Harm nào hay lặp lại? | **Opportunity loss** (mất cơ hội chăm sóc y tế hoặc mất cơ hội việc làm) và **Fairness / Discrimination harm** (thiên lệch đối xử), bên cạnh nguy cơ tổn hại sức khỏe thể chất ở Y tế. | Optum ImpactPro (Nguyễn Thị Thùy Dung — Y tế); Tessa (Nguyễn Quang Thành — Y tế); Case HR/tuyển dụng (Nguyễn Công Hoàn — HR) |
| Layer nào hay bắt đầu lỗi? | Tập trung ở **Model / Data** (dữ liệu huấn luyện giả định, biến đại diện sai, thiếu minh bạch) và **Safety system** (thiếu guardrail chặn nội dung nguy hiểm hoặc tiêu chí phân biệt đối xử). | Epic Sepsis Model & Optum ImpactPro (Nguyễn Thị Thùy Dung — Y tế); Tessa (Nguyễn Quang Thành — Y tế); Case HR/tuyển dụng (Nguyễn Công Hoàn — HR) |
| Ngành nào cần human-in-the-loop hoặc guardrail chặt hơn? | **Y tế / symptom checker / health assistant** cần cơ chế human-in-the-loop và guardrail chặt chẽ nhất (bác sĩ ký duyệt kết quả lâm sàng, quy tắc cứng chuyển cấp cứu 115), song song với việc HR cần recruiter rà soát hồ sơ bị loại. | IBM Watson for Oncology (Nguyễn Thị Thùy Dung — Y tế); Tessa (Nguyễn Quang Thành — Y tế); Case HR/tuyển dụng (Nguyễn Công Hoàn — HR) |
