# 🚀 Track 1 — Team BMV: EV AI Agent Product Repository

> **Dự án:** Trợ lý AI hỗ trợ chủ xe điện (EV) lập kế hoạch hành trình, tìm trạm sạc & tối ưu lộ trình real-time.  
> **Chương trình:** VinUniversity AI Talent Program 2026 — Track 1: AI Product Management  
> **Repository chính thức:** `Track1_Day27_TeamBMV_EVAgent`

---

## 📌 1. Thống nhất Thông tin Nhóm & Phân công (Team Details & Roles)

* **Tên nhóm:** Team BMV (Track 1)
* **Số lượng thành viên:** 5 thành viên (tuân thủ quy định 3–5 thành viên)

### Danh sách thành viên:
1. **Hoàng Thị Trà My** (MHV: `2A202601290`) — **Trưởng nhóm / Người tổng hợp**  
   *(Chịu trách nhiệm tạo repository, điều phối công việc nhóm, tổng hợp và đảm bảo các artefact đầu ra được cập nhật đầy đủ, đồng bộ).*
2. **Hoàng Văn Quang** (MHV: `2A202601334`) — Thành viên
3. **Nguyễn Thị Việt Vinh** (MHV: `2A202601836`) — Thành viên
4. **Tạ Hồng Quí** (MHV: `2A202601538`) — Thành viên
5. **Lê Ngọc Minh** (MHV: `2A202601228`) — Thành viên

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

## 📝 4. Format Làm Bài & Quy Chuẩn Artefacts (Deliverables Format)

* **Format chính:** **Markdown Docs & Interactive Dashboard / PDF Reports**
  - **README.md:** Nơi tổng hợp thông tin team, chiến lược, chỉ số tổng quan và nhật ký cập nhật sản phẩm.
  - **Metrics Pack (Day 23):** Thư mục lưu trữ 7 thẻ chỉ số và chu kỳ sản phẩm (`00` đến `07`).
  - **Financial Model (Day 24):** File Excel 3-Tab (`TeamBMV_Day24_Financial_Model.xlsx`) stress-test dòng tiền & Unit Economics.
  - **GTM & Monetization (Day 25):** One-Pager Document & Mô hình định giá sản phẩm AI.
  - **Operating Dashboard (Day 26):** File Markdown `operating-dashboard.md` & PDF xuất báo cáo 2 trang `[Tên]_Day26_dashboard.pdf`.
* **Địa điểm lưu trữ:** Tất cả được lưu và quản lý tập trung tại Repository GitHub này:  
  `https://github.com/henryhoang1108/Track1_Day27_TeamBMV_EVAgent`

---

## 🗂️ 5. Cấu trúc Thư mục Repository (Directory Structure)

```text
Track1_Day27_TeamBMV_EVAgent/
├── README.md                              # ★ Trang tổng quan dự án, thông tin team & mục tiêu 90 ngày
├── day23-metrics-pack/                    # Metrics Pack (Activation, Engagement, Retention, Product Loop)
│   ├── 00-du-an-persona-core-job.md
│   ├── 01-core-action-card.md
│   ├── 02-action-nature-card.md
│   ├── 03-metric-system.md
│   ├── 04-retention-definition.md
│   ├── 05-product-loop.md
│   ├── 06-tracking-nhanh.md
│   └── 07-revision.md
├── day24-financial-model/                 # Financial Model & Unit Economics
│   ├── TeamBMV_Day24_Financial_Model.xlsx
│   └── investor-decision-note.md
├── day25-gtm-monetization/                # GTM Strategy & Pricing Model
│   ├── gtm-one-pager.md
│   └── monetization-model.xlsx
└── day26-operating-dashboard/             # Operating Dashboard & 90-day Quality Gates
    ├── operating-dashboard.md
    ├── one-page-dashboard.md
    └── TeamBMV_Day26_dashboard.pdf
```

---
*Cập nhật lần cuối: August 2026 — Team BMV (VinUniversity AI Talent Program)*
