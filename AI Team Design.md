# 👥 Thiết kế Đội ngũ AI — AI Team Design (Phase 3 — Day 27)

> **Dự án:** EV AI Agent — Trợ lý AI lập kế hoạch hành trình & tối ưu trạm sạc cho chủ xe điện  
> **Team:** BMV (Hoàng Thị Trà My — Lead & Nguyễn Thị Việt Vinh)  
> **Thời gian cập nhật:** 2026-08-29  
> **Cột mốc:** Gate 3 — Thiết kế Team AI phù hợp thực tế  

---

## 1. Lựa chọn Kiến trúc Đội ngũ AI (AI Team Architecture)

### 📌 Kiến trúc được chọn: **Embedded Architecture (Kiến trúc Nhúng)**

### 💡 Lý do lựa chọn:
* **Quy mô tinh gọn & Tốc độ thử nghiệm:** Ở giai đoạn Early-stage / Build Phase với 2 thành viên nòng cốt, mô hình **Embedded** cho phép năng lực AI (Prompt Engineering, RAG Pipeline, Evals) được tích hợp trực tiếp trong luồng phát triển sản phẩm mà không qua các khâu trung gian bàn giao (hand-off latency).
* **Vòng lặp phản hồi nhanh (Fast Feedback Loop):** PM và Growth Lead có thể trực tiếp tinh chỉnh prompt, kiểm thử kịch bản edge case cạn pin (<15%) và đánh giá telemetry của 30 tài xế test pilot theo chu kỳ hàng tuần, giúp sản phẩm thích ứng linh hoạt trước khi mở rộng quy mô.

```text
┌────────────────────────────────────────────────────────────────────────┐
│                   EMBEDDED AI PRODUCT SQUAD (TEAM BMV)                 │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│   ┌───────────────────────────┐      ┌─────────────────────────────┐   │
│   │    AI Product Lead        │      │   Growth & Community Lead   │   │
│   │   (Hoàng Thị Trà My)      │◄────►│   (Nguyễn Thị Việt Vinh)    │   │
│   │  • Vision & Unit Economics│      │  • 30 EV Drivers Beta Pool  │   │
│   │  • Metrics & Gate 30-60-90│      │  • Partner-Led Distribution │   │
│   └─────────────┬─────────────┘      └──────────────┬──────────────┘   │
│                 │                                   │                  │
│                 ▼                                   ▼                  │
│   ┌────────────────────────────────────────────────────────────────┐   │
│   │           Embedded Technical Core & Partner Ecosystem          │   │
│   │  • AI/Data Engineer (Full-stack AI Logic & OSM Routing API)    │   │
│   │  • HITL QA Moderation (Crowdsourced EV Drivers Feedback)       │   │
│   │  • External Charging Station Partners (Station Metadata)       │   │
│   └────────────────────────────────────────────────────────────────┘   │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Phân loại Vai trò Cốt lõi & Năng lực Cần mở rộng

### 🌟 A. Core Roles (Năng lực Cốt lõi — Cần ngay giai đoạn hiện tại)
1. **AI Product Lead / Founder (Hoàng Thị Trà My):**
   * *Trách nhiệm:* Định hình bài toán JTBD, thiết kế hệ thống chỉ số (Day 23), kiểm soát mô hình tài chính Unit Economics (Day 24), quản trị Operating Dashboard (Day 26) và ra quyết định qua các cổng gác Release Gates.
2. **Growth & Community Operations Lead (Nguyễn Thị Việt Vinh):**
   * *Trách nhiệm:* Quản trị cộng đồng 30 tài xế Beta Test, điều phối chiến dịch kích hoạt Activation D1, đàm phán hợp tác kênh phân phối Partner-Led với Admin Hội xe điện VinFast.
3. **Full-stack AI & Data Engineer (Partner/Kỹ thuật nòng cốt):**
   * *Trách nhiệm:* Xây dựng pipeline dữ liệu trạm sạc, tích hợp LLM APIs, tối ưu hóa Edge Cache để đảm bảo thời gian phản hồi của Agent dưới 1.5s.

### 🚀 B. Extended Roles (Năng lực Mở rộng — Cần khi Scale-up trên 1.000 Users)
1. **MLOps & Automated Eval Engineer:** Phụ trách hệ thống tự động chạy regression test trên 500+ kịch bản thời tiết/giao thông thực tế và cảnh báo trôi mô hình (model drift).
2. **Automotive Telemetry Specialist (Chuyên gia Giao thức Xe điện):** Tích hợp sâu vào cổng CAN Bus / OBD-II hoặc API đám mây của xe để đọc dung lượng pin (SoC) theo thời gian thực thay vì chờ người dùng nhập tay.
3. **Legal & Data Privacy Counsel:** Tư vấn tuân thủ quy định bảo vệ dữ liệu cá nhân (Nghị định 13/2023/NĐ-CP) liên quan đến lịch sử hành trình và định vị GPS của tài xế.

---

## 3. Kế hoạch Bổ sung Năng lực (Priority Resourcing: Hire / Outsource / Partner)

Team xác định **3 khoảng trống năng lực (Capability Gaps)** then chốt và đưa ra phương án bổ sung khả thi, tối ưu chi phí:

| STT | Capability Gap (Năng lực còn thiếu) | Phương án giải quyết (Hire / Outsource / Partner) | Lý giải nguyên nhân (Vì sao chọn phương án này?) | Thời điểm cần hoàn thành (Khi nào cần?) |
|:---:|---|:---:|---|---|
| **1** | **Hạ tầng Dữ liệu Trạm sạc Toàn quốc & Bản đồ Lộ trình** | **PARTNER** | Tự xây dựng đội ngũ đi khảo sát trạm sạc cả nước sẽ tốn chi phí cố định khổng lồ. Hợp tác với các đơn vị vận hành trạm sạc tư nhân và khai thác dữ liệu mở (OpenStreetMap / Mapbox API) giúp có sẵn dữ liệu chuẩn hóa ngay lập tức. | **Ngay lập tức** *(Trước ngày 05/09/2026 để kịp test 30 tài xế Beta)*. |
| **2** | **Đội ngũ Human-in-the-Loop (HITL) QA Xác thực Trạm hỏng** | **OUTSOURCE (Crowdsourcing / CTV)** | Mô hình tài chính Day 24 đã dự trù ngân sách **40.000 VNĐ/user/tháng cho AI Hidden Costs**. Việc thuê cộng tác viên sinh viên hoặc trả thưởng voucher sạc pin cho chính các tài xế tích cực xác thực thông tin trạm sạc sẽ tiết kiệm 70% chi phí so với tuyển nhân sự QA full-time. | **Tháng thứ 2** *(Trước mốc Gate 60 khi mở rộng lên 100+ chuyến đi/tuần)*. |
| **3** | **Phát triển Giao diện Client trên Android Auto & Apple CarPlay** | **OUTSOURCE (Fixed-price Contract)** | Đội ngũ nòng cốt cần dồn 100% nguồn lực vào thuật toán AI Agent và kênh phân phối GTM. Giao diện hiển thị trên màn hình xe ô tô chỉ cần tuân thủ guideline chuẩn của Apple/Google, do đó thuê ngoài trọn gói cho 1 agency/freelancer mobile chuyên nghiệp là giải pháp nhanh và hiệu quả nhất. | **Tháng thứ 3** *(Trước mốc Gate 90 để chuẩn bị cho đợt Commercial Launch)*. |

---

## 4. Tuyên ngôn Mục tiêu của Squad (Squad Goal)

> ### 🎯 Tuyên ngôn Mục tiêu (Squad Goal Statement):
> *"Team/Squad của chúng tôi sở hữu **hệ sinh thái EV AI Agent (Trợ lý thông minh điều hướng hành trình & tối ưu hóa trạm sạc xe điện)** và chịu trách nhiệm đưa **trải nghiệm lập kế hoạch di chuyển đường dài của chủ xe điện** từ hiện trạng **thủ công, rời rạc và đầy lo âu hết pin (range anxiety)** đến **trạng thái tự động hóa thông minh, đảm bảo tỷ lệ giải quyết tình huống an toàn (Containment Rate $\ge 80\%$) và giữ chân khách hàng (Retention D30 $\ge 40\%$) trong vòng 90 ngày tới**."*

---

## 5. Tự kiểm tra tiêu chí qua cổng (GATE 3 Checklist)

- [x] **Team Architecture rõ ràng:** Chọn kiến trúc **Embedded** và có lập luận 2 tầng (quy mô tinh gọn + tốc độ phản hồi nhanh).
- [x] **Xác định Core & Extended Roles:** Phân định rõ các vai trò cần có ngay (PM Lead, Growth Lead, AI/Data Engineer) và các vai trò mở rộng khi scale (MLOps, Automotive Specialist, Legal).
- [x] **Priority Resourcing cụ thể:** Xác định đủ 3 capability gap trọng yếu kèm phương án **Partner / Outsource** có lý giải chi phí & thời hạn rõ ràng (thay vì chỉ liệt kê chức danh tuyển dụng chung chung).
- [x] **Squad Goal chuẩn mẫu:** Đầy đủ 1 câu tuyên ngôn mục tiêu xác định rõ quyền sở hữu sản phẩm, hiện trạng xuất phát và đích đến 90 ngày có số liệu đo lường.
