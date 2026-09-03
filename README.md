# 🚀 Track 1 — Team BMV: EV AI Agent Product Repository

> **Dự án:** Trợ lý AI hỗ trợ chủ xe điện (EV) lập kế hoạch hành trình, tìm trạm sạc & tối ưu lộ trình real-time.  
> **Chương trình:** VinUniversity AI Talent Program 2026 — Track 1: AI Product Management  
> **Repository chính thức:** `Track1_Day27_TeamBMV_EVAgent`  
> **File bài làm chính thức Day 27:** `Day27_AI-Team-Lab_BMV.pdf` (Chính xác 04 trang chuẩn Rubric)

---

## 📌 1. Thống nhất Thông tin Nhóm & Phân công (Team Details & Roles)

* **Tên nhóm:** Team BMV (Track 1)
* **Số lượng thành viên:** 5 thành viên (tuân thủ quy định 3–5 thành viên)

### Danh sách thành viên:
1. **Hoàng Thị Trà My** (MHV: `2A202601290`) — **Trưởng nhóm / AI Product Lead**  
   *(Chịu trách nhiệm tạo repository, điều phối công việc nhóm, tổng hợp và đảm bảo các artefact đầu ra được cập nhật đầy đủ, đồng bộ; phụ trách Product, Metrics & Unit Economics).*
2. **Nguyễn Thị Việt Vinh** (MHV: `2A202601836`) — **Thành viên / Growth & Operations Lead**  
   *(Phụ trách quản trị cộng đồng 30 tài xế Beta Test, điều phối Activation D1 và hợp tác kênh phân phối Partner-Led).*
3. **Hoàng Văn Quang** (MHV: `2A202601334`) — **Thành viên**
4. **Tạ Hồng Quí** (MHV: `2A202601538`) — **Thành viên**
5. **Lê Ngọc Minh** (MHV: `2A202601228`) — **Thành viên**

---

## 🎯 2. Thông tin Dự án Sản phẩm AI (Product Overview)

* **Tên sản phẩm:** **EV AI Agent** *(AI Agent hỗ trợ chủ xe điện)*
* **Loại mô hình sản phẩm:** **B2C SaaS & Hybrid Usage-based**
* **Persona người dùng:** Tài xế xe điện cá nhân di chuyển đường dài, cần lập kế hoạch sạc pin chi tiết trước chuyến đi và nhận cảnh báo điều chỉnh real-time.
* **Core Job (JTBD):** *"Tôi mất quá nhiều thời gian tìm trạm sạc và tự tính toán lộ trình trước mỗi chuyến đi xa, nhưng vẫn luôn lo hết pin hay gặp sự cố dọc đường; tôi muốn có một hành trình an toàn, trọn vẹn mà không phải bận tâm lo nghĩ."*
* **Mô hình Doanh thu & Unit Economics (Tổng hợp Day 24–25):**
  - **Mô hình giá:** Hybrid Pricing (Gói Pro 199.000 VNĐ/tháng + Phí overage 2.000 VNĐ/query nâng cao).
  - **ARPU Base:** 159.000 VNĐ/khách/tháng.
  - **CAC Base:** 320.000 VNĐ.
  - **Gross Margin:** 66.16% (đã dự trù AI Hidden Costs 40.000 VNĐ/user/tháng cho Data Labeling, Model Retraining 20%/năm và HITL QA).
  - **LTV/CAC:** 5.48 (tính trên Gross Profit).
  - **CAC Payback Period:** 3.04 tháng (< 12 tháng).
  - **Runway (Kịch bản Pessimistic):** > 24 tháng.

---

## 🚩 3. Mục tiêu hiện tại trong 1–3 tháng tới (90-Day Milestones & Gates)

Trong 1–3 tháng tới, team hướng tới việc hoàn thành 3 Cổng gác (90-Day Quality Gates) dựa trên Operating Dashboard (Day 26):

| Cột mốc | Ngày | Metric gác cổng | Ngưỡng mục tiêu | Bằng chứng kiểm chứng | Kế hoạch hành động |
|---|---:|---|---|---|---|
| **Gate 1** | **30 ngày** | **Containment Rate & Activation Baseline** | Tỷ lệ chứa rủi ro ≥ 80% & Chốt Activation D1 baseline (≥ 60% tài xế xong 1 lộ trình sạc/24h) | Telemetry log 20 user & Eval report 100 kịch bản | **GO:** Mở rộng dùng thử<br>**FIX:** Tối ưu Onboarding & Prompt |
| **Gate 2** | **60 ngày** | **Retention D30 Cohort** | Đường cong Retention D30 phẳng ở mốc ≥ 40% | Cohort tracking report từ Firebase Analytics | **GO:** Kích hoạt Growth Campaign<br>**PIVOT:** Đóng băng Ads 3 tuần, sửa luồng chính |
| **Gate 3** | **90 ngày** | **Gross Margin & CAC Payback** | Gross Margin ≥ 60% & CAC Payback ≤ 6.0 tháng | Billing export & Báo cáo P&L Quý 1 | **GO:** Scale up thị trường<br>**KILL:** Ngừng sản phẩm nếu Retention D30 <25% & GM <45% |

---

## 📝 4. Format Làm Bài & Báo Cáo Day 27 (Day 27 Deliverables)

* **Báo cáo nộp bài chính thức:** **`Day27_AI-Team-Lab_BMV.pdf`** *(Tối đa 4 trang, chuẩn 100% Rubric đánh giá)*
  - **Trang 1 — Stakeholder Map & Strategy:**
    - Ma trận 2 trục Influence × Interest và 4 quadrants (Champion, Blocker, Supporter, Bystander).
    - Bảng định danh 7 stakeholder cụ thể và phân loại Stance (mức độ ủng hộ) kèm lý do thực tế.
    - Chiến lược & hành động có hạn định cho **2 stakeholder cần tận dụng** (Mentor VinUni, 30 Tài xế Beta) và **2 stakeholder ưu tiên thuyết phục** (Đơn vị trạm sạc tư nhân, Admin Hội xe điện).
  - **Trang 2 — Pitch & RACI:**
    - Bản Pitch "Conclusion First" gửi Đơn vị Vận hành Trạm sạc Tư nhân (Đề xuất cốt lõi + 3 lý do + Bằng chứng số liệu thực chứng + Small ask 20 phút qua Google Meet).
    - Xử lý phản biện (Objection Handling) lớn nhất về bảo mật dữ liệu và quá tải server với 3 giải pháp thực chứng.
    - Cá nhân hóa bản pitch theo 2 vai trò Product Lead và Growth Lead.
    - Ma trận RACI cho 6 công việc trọng yếu, đảm bảo **mỗi việc chỉ có duy nhất 1 người Accountable (A)**.
  - **Trang 3 — AI Team Design:**
    - Lựa chọn kiến trúc **Embedded Architecture (Kiến trúc Nhúng)** kèm 2 lý do cốt lõi (tinh gọn giảm hand-off latency + fast feedback loop) và sơ đồ trực quan.
    - Phân loại Core Roles (cần ngay) và Extended Roles (mở rộng khi scale >1.000 users).
    - Kế hoạch Priority Resourcing cho 3 Capability Gaps trọng yếu (Partner / Outsource / Hire) có thời hạn hoàn thành.
    - Squad Goal Statement (Tuyên ngôn mục tiêu squad 90 ngày).
  - **Trang 4 — Team Health & Growth Plan:**
    - Bảng tự đánh giá sức khỏe đội ngũ 4 khía cạnh (Output AI, Tiến độ, Tinh thần, Tốc độ ra sản phẩm) thang điểm 1–5.
    - Phân tích điểm nghẽn thấp nhất (Tốc độ ra sản phẩm: 3.25/5) đe dọa Cột mốc Gate 30.
    - Nâng cấp năng lực theo Khung AI Competency (L2 Practitioner → L3 Builder về AI Evals & Telemetry cho Product Lead).
    - Kế hoạch tăng trưởng 30 ngày gồm 3 hành động cụ thể có Owner, Deadline và Verifiable Output.

* **Tài liệu nguồn Markdown chi tiết:**
  - `Stakeholder Map & Strategy.md` (Gate 1)
  - `Pitch & RACI.md` (Gate 2)
  - `AI Team Design.md` (Gate 3)
  - `Team Health & Growth Plan.md` (Gate 4)

---

## 🗂️ 5. Cấu trúc Thư mục Repository (Directory Structure)

```text
Track1_Day27_TeamBMV_EVAgent/
├── README.md                              # ★ Trang tổng quan dự án, thông tin team & mục tiêu 90 ngày
├── Day27_AI-Team-Lab_BMV.pdf              # 📄 File PDF nộp bài chính thức (chính xác 4 trang chuẩn Rubric)
├── Stakeholder Map & Strategy.md          # Chi tiết Phase 1: Stakeholder Map & Chiến lược Quản trị
├── Pitch & RACI.md                        # Chi tiết Phase 2: Pitch Conclusion First & Ma trận RACI
├── AI Team Design.md                      # Chi tiết Phase 3: Thiết kế Đội ngũ AI & Priority Resourcing
├── Team Health & Growth Plan.md           # Chi tiết Phase 4: Sức khỏe Đội ngũ & Kế hoạch 30 ngày
└── generate_day27_pdf.py                  # Script Python tự động biên dịch HTML/CSS sang PDF qua Chrome Headless
```

---

## ✅ 6. Kiểm tra Tiêu chí Trước khi Nộp Bài (Submission Checklist)

- [x] **Repo đúng tên theo format:** `Track1_Day27_TeamBMV_EVAgent`
- [x] **Repo có `README.md`:** Đầy đủ tên team, danh sách thành viên với mã học viên, tên dự án, mục tiêu 90 ngày.
- [x] **Repo có đúng 01 file PDF bài làm:** `Day27_AI-Team-Lab_BMV.pdf`
- [x] **PDF không quá 4 trang:** Chính xác 04 trang (Trang 1: Stakeholder, Trang 2: Pitch & RACI, Trang 3: AI Team Design, Trang 4: Team Health & Growth).
- [x] **Repo mở quyền truy cập (Public):** Giảng viên và Mentor có thể xem trực tiếp.
- [x] **Trưởng nhóm nộp link GitHub repo:** `https://github.com/henryhoang1108/Track1_Day27_TeamBMV_EVAgent`

---
*Cập nhật lần cuối: Tháng 08/2026 — Team BMV (VinUniversity AI Talent Program)*
