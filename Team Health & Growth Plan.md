# 🩺 Sức khỏe Đội ngũ & Kế hoạch Tăng trưởng — Team Health & Growth Plan (Phase 4 — Day 27)

> **Dự án:** EV AI Agent — Trợ lý AI lập kế hoạch hành trình & tối ưu trạm sạc cho chủ xe điện  
> **Team:** BMV (Hoàng Thị Trà My — Lead & Nguyễn Thị Việt Vinh)  
> **Thời gian cập nhật:** 2026-08-29  
> **Cột mốc:** Gate 4 — Kế hoạch tăng trưởng có thể thực thi  

---

## 1. Bảng Tự Đánh Giá Sức Khỏe Đội Ngũ (Team Health Check)

Từng thành viên tự đánh giá khách quan tình trạng vận hành của team trên thang điểm từ **1 đến 5** (1: Rất yếu / Báo động đỏ — 5: Xuất sắc / Ổn định vững chắc):

| Khía cạnh đánh giá (Dimension) | Hoàng Thị Trà My (Product Lead) | Nguyễn Thị Việt Vinh (Growth/Ops Lead) | Điểm Trung bình | Đánh giá trạng thái |
|---|:---:|:---:|:---:|:---:|
| **1. Chất lượng AI (Output AI)**<br>*(Độ chính xác, tính ổn định và khả năng xử lý edge case cạn pin)* | 3.5 / 5 | 4.0 / 5 | **3.75 / 5** | 🟡 Cần hoàn thiện thêm bộ eval kịch bản xe cạn pin (<15%). |
| **2. Tiến độ (Execution & Commitment)**<br>*(Hoàn thành đúng hạn các deliverable Day 23–26)* | 4.5 / 5 | 4.5 / 5 | **4.50 / 5** | 🟢 Xuất sắc, luôn bám sát tiến độ sprint và hoàn thành trước hạn. |
| **3. Tinh thần Team (Psychological Safety & Alignment)**<br>*(Mức độ cởi mở, dám nói thẳng vấn đề và đồng thuận cao)* | 5.0 / 5 | 4.5 / 5 | **4.75 / 5** | 🟢 Rất tốt, phối hợp ăn ý và tôn trọng quyết định chuyên môn. |
| **4. Tốc độ ra sản phẩm (Iteration Speed)**<br>*(Thời gian đưa thay đổi/tính năng mới đến tay người dùng thử)* | 3.0 / 5 | 3.5 / 5 | **3.25 / 5** | 🔴 **Thấp nhất** — Cần rút ngắn thời gian đóng gói bản test cho tài xế. |

---

## 2. Phân Tích & Tổng Hợp Vấn Đề Trọng Yếu (Health Synthesis)

* **Khía cạnh có điểm thấp nhất:** **Tốc độ ra sản phẩm (3.25 / 5)**.
* **Điểm số có sự chênh lệch đáng chú ý:** Khía cạnh **Chất lượng AI** (Trà My chấm 3.5 điểm vs. Việt Vinh chấm 4.0 điểm).
  * *Lý giải nguyên nhân:* Trà My nhìn sâu vào khía cạnh kỹ thuật kiểm định mô hình (Model Evals) và thấy Agent đôi khi còn bị phụ thuộc vào chất lượng dữ liệu trạm sạc bên ngoài; trong khi Việt Vinh nhìn từ góc độ trải nghiệm người dùng cuối thấy giao diện hội thoại đã tương đối mượt mà.
* **Vấn đề cốt lõi cần giải quyết ngay để bảo vệ Cột mốc Gate 30 (Milestone sắp tới):**
  > **Điểm nghẽn:** *Team chưa có quy trình kiểm thử tự động (Automated Eval Suite) để đo lường nhanh tỷ lệ Containment Rate trước mỗi lần tinh chỉnh prompt, dẫn đến việc mất nhiều thời gian kiểm thử thủ công và làm chậm tốc độ phát hành bản cập nhật cho 30 tài xế Beta Test.*

---

## 3. Nâng Cấp Năng Lực Theo Khung Competency (AI Competency Upgrade)

Team sử dụng **AI Competency Framework** (L1 — AI Literate, L2 — AI Practitioner, L3 — AI Builder) để xác định lộ trình phát triển kỹ năng trọng tâm:

```text
       L1: AI Literate  ─────────►  L2: AI Practitioner  ─────────►  L3: AI Builder
(Hiểu khái niệm & Prompt cơ bản)   (Xây dựng RAG & Tích hợp API)    (Thiết kế Evals & Drift Monitor)
                                              ▲                                    ▲
                                              │                                    │
                                     [Trạng thái Hiện tại]                [Mục tiêu 30 ngày tới]
```

* **Vai trò được chọn nâng cấp:** **AI Product Lead / Founder (Hoàng Thị Trà My)**
* **Cấp độ hiện tại:** **L2 — AI Practitioner** *(Đã làm chủ quy trình phân tích JTBD, xây dựng RAG Pipeline, tính toán Unit Economics và thiết lập Operating Dashboard).*
* **Năng lực trọng tâm cần nâng cấp tiếp theo:** **AI Evals & Telemetry-driven Optimization (Tiến lên cấp độ L3 — AI Builder)**.
* **Hành động thực hành cụ thể trong 30 ngày:**
  > *Thiết lập bộ test benchmark gồm **50 kịch bản giả lập (Golden Test Cases)** bao gồm các ca khó (xe dưới 10% pin, trạm sạc đích bị mất điện, tắc đường giờ cao điểm) và cấu hình script tự động tính điểm Containment Rate & Độ trễ (Latency) trước mỗi đợt triển khai phiên bản mới.*

---

## 4. Kế Hoạch Tăng Trưởng 30 Ngày (30-Day Growth Plan)

Team cam kết thực thi **3 hành động cụ thể, có thể đo lường và kiểm chứng rõ ràng** trong 30 ngày tới:

| STT | Vấn đề cần giải quyết | Hành động cụ thể trong 30 ngày | Người phụ trách (Owner) | Hạn hoàn thành (Deadline) | Dấu hiệu hoàn thành có thể kiểm chứng (Verifiable Output) |
|:---:|---|---|:---:|:---:|---|
| **1** | Chưa có bộ đo chất lượng tự động, lo ngại Agent gợi ý sai trạm sạc | **Xây dựng bộ 50 Golden Test Cases & Script chạy Eval tự động:** Tạo tệp dữ liệu test kịch bản cạn pin và tích hợp vào quy trình CI/CD để đảm bảo Containment Rate $\ge 80\%$. | **Hoàng Thị Trà My** | **10/09/2026** | Có tệp `eval_50_golden_cases.json` và báo cáo kết quả chạy test tự động trả về `PASS (Score >= 80%)`. |
| **2** | Tốc độ onboarding 30 tài xế test pilot còn chậm | **Thiết lập Kênh Zalo VIP & Cấu hình Telemetry Log 1-chạm:** Hoàn thiện luồng cài đặt ứng dụng thử nghiệm, tạo tài liệu hướng dẫn 1 trang và mở kênh hỗ trợ trực tiếp cho tài xế. | **Nguyễn Thị Việt Vinh** | **05/09/2026** | 30 tài xế cài đặt thành công bản APK/TestFlight và hệ thống Firebase ghi nhận đủ 30 log event `app_activated`. |
| **3** | Cần theo dõi sát các chỉ số vận hành và cảnh báo sớm Day 26 | **Tổ chức phiên họp Team Health & Metric Review định kỳ:** Dành đúng 20 phút mỗi chiều Thứ Sáu hàng tuần để rà soát các Đèn Xanh/Vàng/Đỏ trên Operating Dashboard và xử lý ngay các luật R-01 đến R-05. | **Hoàng Thị Trà My** | **Thứ Sáu hàng tuần** *(Bắt đầu từ 04/09/2026)* | Biên bản tóm tắt 3 gạch đầu dòng (Action Items) được lưu vào tệp `weekly-sync-log.md` sau mỗi buổi họp. |

---

## 5. Tự kiểm tra tiêu chí qua cổng (GATE 4 Checklist)

- [x] **Đánh giá đủ 4 khía cạnh:** Có điểm số cụ thể (1–5) cho cả 2 thành viên trên 4 trục: *Chất lượng AI, Tiến độ, Tinh thần team, Tốc độ ra sản phẩm*.
- [x] **Xác định điểm nghẽn trọng yếu:** Chỉ rõ khía cạnh thấp nhất (Tốc độ ra sản phẩm: 3.25/5) và nguyên nhân cốt lõi đe dọa Cột mốc Gate 30.
- [x] **Lộ trình nâng cấp Competency rõ ràng:** Chọn 1 vai trò (Product Lead), xác định mức hiện tại (L2) $\rightarrow$ năng lực cần nâng (AI Evals/L3) kèm hành động xây 50 golden cases trong 30 ngày.
- [x] **Growth Plan khả thi (Tối đa 3 hành động):** 3 đầu việc phân bổ rõ Owner (*Trà My, Việt Vinh*), có Deadline cụ thể và Dấu hiệu hoàn thành có thể kiểm tra thực tế (thay vì các mong muốn chung chung).
