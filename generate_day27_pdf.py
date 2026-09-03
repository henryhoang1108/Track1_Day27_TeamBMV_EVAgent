# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def build_html():
    return """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Track 1 — Team BMV: EV AI Agent (Day 27 Report)</title>
<style>
  @page {
    size: A4 portrait;
    margin: 0;
  }
  
  *, *:before, *:after {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    background-color: #ffffff;
    font-size: 8.2pt;
    line-height: 1.32;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }

  .page {
    width: 210mm;
    height: 297mm;
    background: #ffffff;
    margin: 0 auto;
    padding: 9mm 11mm 7mm 11mm;
    position: relative;
    page-break-after: always;
    page-break-inside: avoid;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }

  /* Header */
  .page-header {
    border-bottom: 2px solid #0284c7;
    padding-bottom: 4px;
    margin-bottom: 6px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
  }
  .header-left .project-tag {
    font-size: 6.8pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #0284c7;
    display: flex;
    align-items: center;
    gap: 5px;
  }
  .header-left h1 {
    font-size: 12pt;
    font-weight: 800;
    color: #0f172a;
    margin-top: 1px;
    letter-spacing: -0.2px;
  }
  .header-right {
    text-align: right;
  }
  .header-badge {
    display: inline-block;
    background: #0f172a;
    color: #38bdf8;
    font-size: 7.2pt;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 4px;
    letter-spacing: 0.3px;
  }
  .header-meta {
    font-size: 6.8pt;
    color: #64748b;
    margin-top: 1px;
  }

  /* Footer */
  .page-footer {
    border-top: 1px solid #e2e8f0;
    padding-top: 3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 6.6pt;
    color: #64748b;
  }
  .footer-badge {
    background: #f1f5f9;
    padding: 1px 6px;
    border-radius: 3px;
    font-weight: 600;
    color: #475569;
  }

  /* Content area */
  .content-body {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }

  /* Section cards */
  .card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 6px 8px;
  }
  .card-title {
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f172a;
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 4px;
    border-bottom: 1px dashed #cbd5e1;
    padding-bottom: 2px;
  }
  .card-title .icon {
    font-size: 9.5pt;
  }

  /* Tables */
  table.data-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 7.2pt;
  }
  table.data-table th, table.data-table td {
    padding: 3px 5px;
    border: 1px solid #cbd5e1;
    text-align: left;
    vertical-align: middle;
  }
  table.data-table th {
    background-color: #f1f5f9;
    color: #1e293b;
    font-weight: 700;
    font-size: 6.8pt;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }
  table.data-table tr:nth-child(even) td {
    background-color: #f8fafc;
  }

  /* Badges */
  .badge {
    display: inline-block;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 6.5pt;
    font-weight: 700;
    text-align: center;
    white-space: nowrap;
  }
  .badge-champion { background: #dcfce7; color: #15803d; border: 1px solid #86efac; }
  .badge-supporter { background: #e0f2fe; color: #0369a1; border: 1px solid #7dd3fc; }
  .badge-blocker { background: #fee2e2; color: #b91c1c; border: 1px solid #fca5a5; }
  .badge-bystander { background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }

  .badge-support { background: #dcfce7; color: #166534; font-weight: 700; }
  .badge-neutral { background: #fef9c3; color: #854d0e; font-weight: 700; }
  .badge-oppose { background: #fee2e2; color: #991b1b; font-weight: 700; }

  .badge-raci-a { background: #fee2e2; color: #991b1b; font-weight: 800; border: 1px solid #f87171; border-radius: 3px; padding: 1px 5px; }
  .badge-raci-r { background: #e0f2fe; color: #0369a1; font-weight: 700; border-radius: 3px; padding: 1px 4px; }
  .badge-raci-c { background: #fef3c7; color: #92400e; font-weight: 700; border-radius: 3px; padding: 1px 4px; }
  .badge-raci-i { background: #f1f5f9; color: #475569; font-weight: 600; border-radius: 3px; padding: 1px 4px; }

  /* Two column layout */
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 6px;
  }

  /* Callout box */
  .callout-quote {
    background: #f8fafc;
    border-left: 3px solid #0284c7;
    padding: 4px 8px;
    font-size: 7.2pt;
    color: #1e293b;
    border-radius: 0 4px 4px 0;
    font-style: italic;
    margin-bottom: 3px;
  }

  /* Map Matrix Visual */
  .matrix-container {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 5px;
    display: flex;
    flex-direction: column;
    gap: 3px;
  }
  .matrix-header {
    text-align: center;
    font-size: 6.8pt;
    font-weight: 700;
    color: #475569;
    letter-spacing: 0.5px;
  }
  .matrix-grid {
    display: grid;
    grid-template-columns: 22px 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    gap: 4px;
    height: 104px;
  }
  .matrix-y-label {
    grid-row: 1 / 3;
    writing-mode: vertical-rl;
    transform: rotate(180deg);
    text-align: center;
    font-size: 6.5pt;
    font-weight: 700;
    color: #475569;
    letter-spacing: 0.5px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .matrix-quadrant {
    border-radius: 4px;
    padding: 3px 5px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }
  .quad-champion { background: #f0fdf4; border: 1.2px solid #86efac; }
  .quad-blocker { background: #fef2f2; border: 1.2px solid #fca5a5; }
  .quad-supporter { background: #f0f9ff; border: 1.2px solid #7dd3fc; }
  .quad-bystander { background: #f8fafc; border: 1.2px solid #cbd5e1; }
  .quad-title {
    font-size: 6.6pt;
    font-weight: 800;
    display: flex;
    justify-content: space-between;
    margin-bottom: 2px;
  }
  .quad-items {
    font-size: 6.5pt;
    line-height: 1.22;
    color: #1e293b;
  }
  .quad-items li {
    margin-left: 10px;
    margin-bottom: 1px;
  }

  /* Stakeholder deep dives */
  .sh-box {
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 4px 6px;
    background: #ffffff;
    font-size: 6.9pt;
  }
  .sh-box-title {
    font-weight: 800;
    font-size: 7.3pt;
    color: #0f172a;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2px;
    padding-bottom: 2px;
    border-bottom: 1px solid #f1f5f9;
  }
  .sh-line {
    margin-bottom: 1.5px;
    line-height: 1.24;
  }
  .sh-line strong {
    color: #1e293b;
  }
  .sh-action {
    background: #f8fafc;
    border-left: 2px solid #059669;
    padding: 2px 4px;
    margin-top: 2px;
    border-radius: 0 3px 3px 0;
    font-size: 6.7pt;
  }
  .sh-action-blocker {
    border-left-color: #dc2626;
  }

  /* RACI and pitch styles */
  .pitch-block {
    background: #f8fafc;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
    padding: 4px 6px;
    font-size: 6.9pt;
  }
  .pitch-item {
    margin-bottom: 3px;
    line-height: 1.25;
  }
  .pitch-label {
    font-weight: 800;
    color: #0284c7;
    text-transform: uppercase;
    font-size: 6.5pt;
    display: block;
    margin-bottom: 1px;
  }

  /* Squad Diagram */
  .architecture-diagram {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 5px;
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  .arch-top {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 5px;
  }
  .arch-box {
    background: #ffffff;
    border: 1.2px solid #94a3b8;
    border-radius: 4px;
    padding: 4px 6px;
    text-align: center;
  }
  .arch-box.core {
    border-color: #0284c7;
    background: #f0f9ff;
  }
  .arch-box-title {
    font-size: 7.2pt;
    font-weight: 800;
    color: #0369a1;
  }
  .arch-box-sub {
    font-size: 6.3pt;
    color: #475569;
  }
  .arch-arrow {
    font-size: 8.5pt;
    font-weight: 800;
    color: #0284c7;
    text-align: center;
  }
  .arch-bottom {
    background: #ffffff;
    border: 1.2px dashed #059669;
    border-radius: 4px;
    padding: 4px 7px;
    font-size: 6.8pt;
    color: #065f46;
  }

  /* Competency Ladder */
  .competency-ladder {
    display: grid;
    grid-template-columns: 1fr auto 1fr auto 1fr;
    align-items: center;
    gap: 3px;
    padding: 4px 5px;
    background: #f8fafc;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
  }
  .ladder-step {
    border: 1px solid #cbd5e1;
    border-radius: 3px;
    padding: 3px 5px;
    text-align: center;
    background: #ffffff;
  }
  .ladder-step.active {
    border-color: #0284c7;
    background: #e0f2fe;
  }
  .ladder-step.target {
    border-color: #059669;
    background: #dcfce7;
  }
  .step-level {
    font-size: 6.5pt;
    font-weight: 800;
    text-transform: uppercase;
  }
  .step-desc {
    font-size: 6pt;
    color: #475569;
    margin-top: 1px;
  }
  .ladder-step.target .step-level { color: #15803d; }
  .ladder-step.active .step-level { color: #0369a1; }
  .ladder-arrow {
    font-size: 9pt;
    color: #94a3b8;
    font-weight: bold;
  }
</style>
</head>
<body>

<!-- ==================================================================== -->
<!-- TRANG 1: STAKEHOLDER MAP & STRATEGY -->
<!-- ==================================================================== -->
<div class="page">
  <div class="page-header">
    <div class="header-left">
      <div class="project-tag">⚡ VinUniversity AI Talent Program 2026 • Track 1: AI Product Management</div>
      <h1>Dự án EV AI Agent — Stakeholder Map & Chiến Lược Quản Trị</h1>
    </div>
    <div class="header-right">
      <span class="header-badge">GATE 1 • STAKEHOLDER MAP</span>
      <div class="header-meta">Trang 1 / 4 • Team BMV (Trà My & Việt Vinh)</div>
    </div>
  </div>

  <div class="content-body">
    <!-- Ma trận Stakeholder Map 2 trục trực quan -->
    <div class="card" style="padding: 5px 7px;">
      <div class="card-title">
        <span class="icon">🗺️</span> Ma Trận Stakeholder Map (Influence × Interest) & 4 Góc Quadrant
      </div>
      <div class="matrix-container">
        <div class="matrix-header">MỨC ĐỘ QUAN TÂM ĐẾN DỰ ÁN (INTEREST) ──►</div>
        <div class="matrix-grid">
          <div class="matrix-y-label">◄── ẢNH HƯỞNG (INFLUENCE)</div>
          
          <!-- Blockers -->
          <div class="matrix-quadrant quad-blocker">
            <div class="quad-title" style="color: #b91c1c;">
              <span>🚨 BLOCKER / CẦN THUYẾT PHỤC</span>
              <span class="badge badge-blocker">High Inf / Low Int</span>
            </div>
            <ul class="quad-items">
              <li><strong>Đơn vị Trạm sạc Tư nhân (V-Green/3rd-party):</strong> Lo lộ bí mật kinh doanh & quá tải server. <span class="badge badge-oppose">Chưa ủng hộ</span></li>
            </ul>
          </div>

          <!-- Champions -->
          <div class="matrix-quadrant quad-champion">
            <div class="quad-title" style="color: #15803d;">
              <span>🏆 CHAMPION / ỦNG HỘ CHỦ CHỐT</span>
              <span class="badge badge-champion">High Inf / High Int</span>
            </div>
            <ul class="quad-items">
              <li><strong>Mentor VinUni AI Program:</strong> Đánh giá phương pháp, bảo chứng chất lượng các Gate. <span class="badge badge-support">Ủng hộ</span></li>
              <li><strong>Nhà đầu tư thiên thần GreenTech:</strong> Thẩm định Financial Model (LTV/CAC=5.48). <span class="badge badge-support">Ủng hộ</span></li>
            </ul>
          </div>

          <!-- Bystanders -->
          <div class="matrix-quadrant quad-bystander">
            <div class="quad-title" style="color: #475569;">
              <span>👀 BYSTANDER / THEO DÕI</span>
              <span class="badge badge-bystander">Low Inf / Low Int</span>
            </div>
            <ul class="quad-items">
              <li><strong>Đội cứu hộ sạc lưu động & SOS:</strong> Kênh tiếp nhận cứu hộ khi cạn pin, chưa có SLA sâu. <span class="badge badge-neutral">Trung lập</span></li>
            </ul>
          </div>

          <!-- Supporters -->
          <div class="matrix-quadrant quad-supporter">
            <div class="quad-title" style="color: #0369a1;">
              <span>🤝 SUPPORTER / NGƯỜI HẬU THUẪN</span>
              <span class="badge badge-supporter">Low Inf / High Int</span>
            </div>
            <ul class="quad-items">
              <li><strong>30 Tài xế xe điện Test Beta:</strong> Người dùng tiên phong, cấp telemetry log thực tế. <span class="badge badge-support">Ủng hộ</span></li>
              <li><strong>Tech/Data Lead (Nội bộ/Partner):</strong> Xây RAG & API latency &lt;1.5s. <span class="badge badge-support">Ủng hộ</span></li>
              <li><strong>Admin Hội xe điện VN (Otofun/VinFast):</strong> Kênh GTM lan tỏa cộng đồng. <span class="badge badge-neutral">Trung lập</span></li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <!-- Bảng phân loại 7 Stakeholder và Stance thực tế -->
    <div class="card" style="padding: 4px 7px;">
      <div class="card-title">
        <span class="icon">📋</span> Bảng Định Danh 7 Stakeholder Cụ Thể, Vị Trí Quadrant & Stance Thực Tế
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 22px; text-align:center;">#</th>
            <th style="width: 170px;">Stakeholder Cụ Thể</th>
            <th style="width: 85px; text-align:center;">Quadrant</th>
            <th style="width: 55px; text-align:center;">Influence</th>
            <th style="width: 50px; text-align:center;">Interest</th>
            <th style="width: 75px; text-align:center;">Stance</th>
            <th>Lý Do Thực Tế Đằng Sau Mức Độ Ủng Hộ (Stance)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align:center; font-weight:700;">1</td>
            <td><strong>Mentor VinUni AI Program</strong></td>
            <td style="text-align:center;"><span class="badge badge-champion">Champion</span></td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;"><span class="badge badge-support">Ủng hộ</span></td>
            <td>Đánh giá cao tính thực chứng giải quyết bài toán sạc EV, muốn làm case-study chuẩn hóa.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">2</td>
            <td><strong>30 Tài xế xe điện Test Beta</strong></td>
            <td style="text-align:center;"><span class="badge badge-supporter">Supporter</span></td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;"><span class="badge badge-support">Ủng hộ</span></td>
            <td>Hưởng lợi trực tiếp từ lịch sạc tối ưu và an tâm di chuyển xa, tích cực thử nghiệm bản test.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">3</td>
            <td><strong>Đơn vị Trạm sạc Tư nhân</strong></td>
            <td style="text-align:center;"><span class="badge badge-blocker">Blocker</span></td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;"><span class="badge badge-oppose">Chưa ủng hộ</span></td>
            <td>Lo ngại lộ bí mật lưu lượng khách, phát sinh chi phí server khi mở kết nối API trực tiếp.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">4</td>
            <td><strong>Tech Lead / Data Engineer</strong></td>
            <td style="text-align:center;"><span class="badge badge-supporter">Supporter</span></td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;"><span class="badge badge-support">Ủng hộ</span></td>
            <td>Muốn làm chủ kiến trúc Edge Agent + RAG pipeline tối ưu chi phí AI Hidden Costs &lt;40k/user.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">5</td>
            <td><strong>Nhà đầu tư GreenTech</strong></td>
            <td style="text-align:center;"><span class="badge badge-champion">Champion</span></td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;"><span class="badge badge-support">Ủng hộ</span></td>
            <td>Ấn tượng với Unit Economics (LTV/CAC = 5.48, Payback 3.04 tháng), sẵn sàng rót vốn hạt giống.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">6</td>
            <td><strong>Admin Hội Xe Điện VN</strong></td>
            <td style="text-align:center;"><span class="badge badge-supporter">Supporter</span></td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;">Cao</td>
            <td style="text-align:center;"><span class="badge badge-neutral">Trung lập</span></td>
            <td>Sẵn sàng hỗ trợ cộng đồng nhưng thận trọng, yêu cầu chứng minh giá trị thực, tránh quảng cáo rác.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">7</td>
            <td><strong>Đội Cứu hộ Giao thông SOS</strong></td>
            <td style="text-align:center;"><span class="badge badge-bystander">Bystander</span></td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;">Thấp</td>
            <td style="text-align:center;"><span class="badge badge-neutral">Trung lập</span></td>
            <td>Xem là nguồn khách vãng lai thông thường, chưa có thỏa thuận cam kết SLA điều xe khẩn cấp.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Chiến lược & Hành động cụ thể cho 4 Stakeholder trọng yếu (2 Tận dụng + 2 Thuyết phục) -->
    <div class="grid-2">
      <!-- Cột 1: Tận dụng 2 Stakeholder ủng hộ -->
      <div class="card" style="padding: 5px 7px; border-left: 3px solid #16a34a;">
        <div class="card-title" style="color: #15803d; margin-bottom: 3px;">
          <span>🌟</span> 2 Stakeholder Cần Tận Dụng Sự Ủng Hộ
        </div>
        
        <div class="sh-box" style="margin-bottom: 4px;">
          <div class="sh-box-title">
            <span>1. Mentor VinUni AI Program</span>
            <span class="badge badge-champion">Champion</span>
          </div>
          <div class="sh-line"><strong>Mối quan tâm:</strong> Tính thực chứng bộ metric (Day 23–26), thuật toán xử lý an toàn edge cases xe cạn pin (&lt;15%).</div>
          <div class="sh-line"><strong>Tác động:</strong> <em>Giúp:</em> Bảo chứng phương pháp, kết nối mạng lưới đối tác. <em>Nguy cơ:</em> Đánh trượt nếu thiếu log kiểm chứng.</div>
          <div class="sh-action">
            <strong>🎯 Hành động cụ thể (Trước 03/09/2026):</strong> Gửi bản demo kịch bản điều hướng real-time + file Operating Dashboard trước 17h00; họp 30 phút xin phản biện về tối ưu AI Hidden Costs và thư giới thiệu đối tác trạm sạc.
          </div>
        </div>

        <div class="sh-box">
          <div class="sh-box-title">
            <span>2. Nhóm 30 Tài xế EV Test Beta</span>
            <span class="badge badge-supporter">Supporter</span>
          </div>
          <div class="sh-line"><strong>Mối quan tâm:</strong> Cảnh báo trạm sạc chính xác, không lag/delay, giao diện giọng nói rảnh tay an toàn khi đang lái xe.</div>
          <div class="sh-line"><strong>Tác động:</strong> <em>Giúp:</em> Cung cấp log đo Gate 30 (Activation D1 &ge; 60%, Containment &ge; 80%). <em>Nguy cơ:</em> Churn sớm nếu gặp lỗi trạm.</div>
          <div class="sh-action">
            <strong>🎯 Hành động cụ thể (Trước 08/09/2026):</strong> Lập nhóm Zalo VIP 30 tài xế, phát hành bản TestFlight/APK v0.2 có nút <em>"Báo lỗi trạm 1-chạm"</em>; tặng voucher sạc 200.000đ cho 10 tài xế có 3 chuyến đi dài sớm nhất.
          </div>
        </div>
      </div>

      <!-- Cột 2: Thuyết phục 2 Stakeholder chưa ủng hộ / rủi ro -->
      <div class="card" style="padding: 5px 7px; border-left: 3px solid #dc2626;">
        <div class="card-title" style="color: #b91c1c; margin-bottom: 3px;">
          <span>🛡️</span> 2 Stakeholder Cần Ưu Tiên Thuyết Phục
        </div>

        <div class="sh-box" style="margin-bottom: 4px;">
          <div class="sh-box-title">
            <span>3. Đơn vị Vận hành Trạm sạc Tư nhân</span>
            <span class="badge badge-blocker">Blocker</span>
          </div>
          <div class="sh-line"><strong>Mối quan tâm:</strong> Bảo mật lưu lượng khách, chi phí hạ tầng máy chủ khi cấp API, và hiệu quả tăng doanh thu bán điện.</div>
          <div class="sh-line"><strong>Tác động:</strong> <em>Giúp:</em> Cung cấp dữ liệu cổng sạc real-time (độ chính xác &gt;95%). <em>Cản trở:</em> Chặn API khiến team phải dùng crowdsource trễ.</div>
          <div class="sh-action sh-action-blocker">
            <strong>🎯 Hành động cụ thể (Trước 10/09/2026):</strong> Soạn Win-Win One-Pager cam kết phân luồng tài xế vào giờ thấp điểm tăng 25% doanh thu; ký NDA mã hóa dữ liệu 1 chiều; thí điểm qua file JSON/Excel tĩnh 05 trạm mẫu không tải server.
          </div>
        </div>

        <div class="sh-box">
          <div class="sh-box-title">
            <span>4. Admin Hội Xe Điện Việt Nam</span>
            <span class="badge badge-supporter">Trung lập</span>
          </div>
          <div class="sh-line"><strong>Mối quan tâm:</strong> Giữ uy tín diễn đàn, ngăn ngừa seeding quảng cáo rác, đảm bảo quyền lợi và sự an toàn của thành viên.</div>
          <div class="sh-line"><strong>Tác động:</strong> <em>Giúp:</em> Ghim bài khảo sát, tạo kênh GTM Partner-Led giữ CAC &le; 320k. <em>Cản trở:</em> Xóa bài/chặn nick nếu vi phạm luật nhóm.</div>
          <div class="sh-action sh-action-blocker">
            <strong>🎯 Hành động cụ thể (Trước 06/09/2026):</strong> Lead Trà My liên hệ trực tiếp 2 Admin chính trao đổi minh bạch; tài trợ 20 phần quà mini-game kiến thức sạc pin; mời Admin tham gia Hội đồng Cố vấn danh dự thẩm định bản Alpha.
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="page-footer">
    <span>VinUniversity AI Talent Program • Track 1: AI Product Management</span>
    <span class="footer-badge">Rubric Gate 1: ≥ 6 Stakeholders • Influence × Interest • Stance & 4 Concrete Action Plans</span>
    <span>Bản quyền © 2026 Team BMV</span>
  </div>
</div>

<!-- ==================================================================== -->
<!-- TRANG 2: PITCH & RACI MATRIX -->
<!-- ==================================================================== -->
<div class="page">
  <div class="page-header">
    <div class="header-left">
      <div class="project-tag">⚡ VinUniversity AI Talent Program 2026 • Track 1: AI Product Management</div>
      <h1>Pitch "Conclusion First" & Ma Trận Phân Định Trách Nhiệm RACI</h1>
    </div>
    <div class="header-right">
      <span class="header-badge">GATE 2 • PITCH & RACI</span>
      <div class="header-meta">Trang 2 / 4 • Team BMV (Trà My & Việt Vinh)</div>
    </div>
  </div>

  <div class="content-body" style="gap: 5px;">
    <!-- Cấu trúc Pitch Conclusion First -->
    <div class="card" style="padding: 5px 7px;">
      <div class="card-title">
        <span class="icon">🎤</span> Bản Pitch "Conclusion First" — Hướng Tới Đơn Vị Vận Hành Trạm Sạc Tư Nhân (Blocker)
      </div>
      
      <div class="pitch-block">
        <div class="pitch-item">
          <span class="pitch-label">1. KẾT LUẬN & ĐỀ XUẤT HÀNH ĐỘNG CỐT LÕI (CONCLUSION FIRST / CORE PROPOSAL):</span>
          <div class="callout-quote" style="margin-bottom: 2px;">
            "Chúng tôi đề xuất tích hợp danh mục trạm sạc của quý vị vào EV AI Agent nhằm <strong>chủ động điều phối tăng 25–30% lượng tài xế xe điện đến sạc tại các trạm thấp điểm</strong>, hoàn toàn <strong>miễn phí hoa hồng trong 3 tháng đầu thử nghiệm</strong>."
          </div>
        </div>

        <div class="grid-3" style="margin-top: 3px; margin-bottom: 3px; gap: 4px;">
          <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:3px; padding:3px 5px;">
            <strong style="color:#0369a1; font-size:6.7pt;">💡 Lý do 1: Lấp đầy trạm vắng</strong>
            <p style="font-size:6.4pt; color:#334155; margin-top:1px;">Giải quyết triệt để tình trạng dư thừa công suất trạm vùng ven vào khung giờ thấp điểm.</p>
          </div>
          <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:3px; padding:3px 5px;">
            <strong style="color:#0369a1; font-size:6.7pt;">💰 Lý do 2: Tăng doanh thu bán điện</strong>
            <p style="font-size:6.4pt; color:#334155; margin-top:1px;">Thuật toán Agent chủ động định tuyến tài xế đến trạm đối tác làm điểm dừng sạc ưu tiên.</p>
          </div>
          <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:3px; padding:3px 5px;">
            <strong style="color:#0369a1; font-size:6.7pt;">🚀 Lý do 3: Miễn phí Marketing</strong>
            <p style="font-size:6.4pt; color:#334155; margin-top:1px;">Tiếp cận trực tiếp cộng đồng chủ xe điện cao cấp mà không tốn chi phí quảng cáo, tiếp thị.</p>
          </div>
        </div>

        <div class="pitch-item" style="margin-top: 2px;">
          <span class="pitch-label">2. BẰNG CHỨNG & SỐ LIỆU THỰC CHỨNG (EVIDENCE & HARD DATA):</span>
          <div style="font-size: 6.8pt; color: #1e293b; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 3px; padding: 3px 5px; line-height: 1.25;">
            • <strong>Tệp tài xế sẵn sàng:</strong> 30 tài xế xe điện VinFast (VF8/VF9) chạy liên tỉnh đã cam kết tham gia pilot, trung bình chạy 1.200 km/tháng & sạc 6–8 lần/tháng.<br>
            • <strong>Mô hình tài chính & vận hành đã chứng minh:</strong> LTV/CAC đạt 5.48, Payback Period 3.04 tháng, tỷ lệ giải quyết an toàn Containment Rate &ge; 80%.<br>
            • <strong>Nguyên mẫu hoạt động thực tế:</strong> Thuật toán tự động định tuyến trạm sạc khả dụng trước khi pin xe giảm dưới 15%, tránh rủi ro chết máy.
          </div>
        </div>

        <div class="pitch-item" style="margin-top: 2px;">
          <span class="pitch-label">3. ĐỀ NGHỊ HÀNH ĐỘNG NHỎ TIẾP THEO (SMALL ASK CÓ THỜI HẠN):</span>
          <div class="callout-quote" style="border-left-color: #059669; background: #f0fdf4; margin-bottom: 0;">
            "Chúng tôi chỉ xin <strong>một buổi họp ngắn 20 phút qua Google Meet vào Thứ Ba tới (02/09/2026)</strong> để trình diễn bản demo và xin phép thử nghiệm cập nhật dữ liệu tĩnh (vị trí + công suất) của <strong>05 trạm sạc mẫu qua tệp Excel/JSON định kỳ</strong>, hoàn toàn chưa yêu cầu kết nối vào máy chủ của quý đối tác."
          </div>
        </div>
      </div>
    </div>

    <!-- Xử lý phản biện (Objection Handling) & Cá nhân hóa Pitch -->
    <div class="grid-2">
      <div class="card" style="padding: 4px 6px;">
        <div class="card-title" style="color: #b91c1c; margin-bottom: 2px;">
          <span>🛡️</span> Xử Lý Phản Biện Lớn Nhất (Objection Handling)
        </div>
        <div style="font-size: 6.8pt;">
          <div style="background: #fef2f2; border: 1px solid #fecaca; border-radius: 3px; padding: 3px 5px; margin-bottom: 3px;">
            <strong style="color: #991b1b;">⚠️ Phản biện đối tác:</strong> "Chia sẻ dữ liệu trạm sạc sẽ làm lộ bí mật kinh doanh lượng khách hoặc gây quá tải hệ thống máy chủ nội bộ."
          </div>
          <div style="background: #f8fafc; border-left: 2px solid #0284c7; padding: 3px 5px; border-radius: 0 3px 3px 0;">
            <strong style="color: #0369a1;">✅ 3 Giải pháp thực chứng giảm thiểu rủi ro:</strong>
            <ul style="margin-left: 12px; margin-top: 1px; line-height: 1.2;">
              <li><strong>1. Không mở Live API:</strong> Pilot chỉ cập nhật snapshot JSON tĩnh 1 lần/ngày.</li>
              <li><strong>2. Cam kết NDA & Mã hóa:</strong> Dữ liệu lưu lượng được hash 1 chiều bảo mật.</li>
              <li><strong>3. Edge Cache:</strong> Hệ thống cache đệm, không gửi request dồn dập server đối tác.</li>
            </ul>
          </div>
        </div>
      </div>

      <div class="card" style="padding: 4px 6px;">
        <div class="card-title" style="color: #0369a1; margin-bottom: 2px;">
          <span>👤</span> Cá Nhân Hóa Pitch Theo 2 Vai Trò Thành Viên
        </div>
        <div style="font-size: 6.7pt; display: flex; flex-direction: column; gap: 2px;">
          <div style="background: #f0f9ff; border: 1px solid #bae6fd; border-radius: 3px; padding: 2px 4px; line-height: 1.2;">
            <strong style="color: #0369a1;">Trà My (Product Lead) — Trọng tâm Sản phẩm & Kỹ thuật:</strong><br>
            <em>"EV AI Agent định tuyến chuẩn xác giải phóng nỗi lo hết pin. Hợp tác đưa 05 trạm lên bản đồ ưu tiên giúp lấp đầy 30% công suất trống. Em xin gửi demo 3 phút qua Zalo và hẹn trao đổi 15 phút Thứ Ba tới."</em>
          </div>
          <div style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 3px; padding: 2px 4px; line-height: 1.2;">
            <strong style="color: #15803d;">Việt Vinh (Growth Lead) — Trọng tâm Lưu lượng & Doanh thu:</strong><br>
            <em>"Với 5.000 chủ xe VinFast, đưa trạm sạc lên Agent giúp anh/chị đón lượng khách bán điện liên tục miễn phí truyền thông. Em xin nhận danh sách 5 trạm anh/chị muốn đẩy mạnh nhất tuần này."</em>
          </div>
        </div>
      </div>
    </div>

    <!-- Ma trận RACI chuẩn xác: Mỗi task DUY NHẤT 1 người A -->
    <div class="card" style="padding: 4px 6px;">
      <div class="card-title" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
        <span><span class="icon">📊</span> Ma Trận RACI Dự Án (Quy chuẩn: Duy Nhất 01 Người Chịu Trách Nhiệm Cuối Cùng 'A' Cho Mỗi Việc)</span>
        <span style="font-size: 6.4pt; font-weight: normal; color: #475569;">
          <span class="badge-raci-a">A: Accountable</span>
          <span class="badge-raci-r">R: Responsible</span>
          <span class="badge-raci-c">C: Consulted</span>
          <span class="badge-raci-i">I: Informed</span>
        </span>
      </div>
      
      <table class="data-table" style="font-size: 6.8pt;">
        <thead>
          <tr>
            <th style="width: 20px; text-align:center;">#</th>
            <th style="width: 215px;">Công Việc Trọng Yếu (Key Deliverables)</th>
            <th style="width: 80px; text-align:center;">Hoàng Thị Trà My<br>(Product Lead)</th>
            <th style="width: 80px; text-align:center;">Nguyễn Thị Việt Vinh<br>(Growth/Ops)</th>
            <th style="width: 75px; text-align:center;">Data/Tech Partner<br>(Kỹ thuật)</th>
            <th style="width: 75px; text-align:center;">Mentor / Đối tác ngoài<br>(VinUni/Trạm sạc)</th>
            <th>Tiêu Chuẩn Bàn Giao & Sản Phẩm Đầu Ra (Output)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align:center; font-weight:700;">1</td>
            <td><strong>Xác định Use Case & Kịch bản Điều hướng Trạm sạc</strong></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span> / <span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-i">I</span></td>
            <td>Tài liệu PRD hoàn chỉnh & bộ 10 kịch bản edge-case xe cạn pin (&lt;15%).</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">2</td>
            <td><strong>Xây dựng Pipeline Dữ liệu Trạm sạc & Tích hợp Prompt Agent</strong></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-i">I</span></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span> / <span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td>Database trạm sạc chuẩn hóa + Agent API phản hồi thời gian thực &lt;1.5s.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">3</td>
            <td><strong>Tổ chức Thử nghiệm Beta (30 Tài xế) & Đo lường Telemetry</strong></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span> / <span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-i">I</span></td>
            <td>Nhóm Zalo 30 tài xế, log telemetry Firebase đạt Activation D1 &ge; 60%.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">4</td>
            <td><strong>Kiểm soát Unit Economics & Tối ưu AI Hidden Costs</strong></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span> / <span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-i">I</span></td>
            <td>Bảng tài chính Excel 3-tab, giữ Gross Margin &ge; 60%, Hidden Cost &le; 40k/user.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">5</td>
            <td><strong>Đàm phán & Thí điểm Kết nối Dữ liệu với Đối tác Trạm sạc</strong></td>
            <td style="text-align:center;"><span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span></td>
            <td style="text-align:center;"><span class="badge-raci-i">I</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td>Bản thỏa thuận thí điểm cấp dữ liệu định kỳ cho 05 trạm sạc trọng điểm.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">6</td>
            <td><strong>Đánh giá & Quyết định Cổng Gác Release Gate 30 / Gate 60</strong></td>
            <td style="text-align:center;"><span class="badge-raci-a">A</span> / <span class="badge-raci-r">R</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td style="text-align:center;"><span class="badge-raci-c">C</span></td>
            <td>Báo cáo kiểm định 100 kịch bản đạt Containment Rate &ge; 80% để GO/FIX.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="page-footer">
    <span>VinUniversity AI Talent Program • Track 1: AI Product Management</span>
    <span class="footer-badge">Rubric Gate 2: Pitch Conclusion First • 3 Reasons • Hard Evidence • Small Ask • RACI Độc Quyền 1 'A'</span>
    <span>Bản quyền © 2026 Team BMV</span>
  </div>
</div>

<!-- ==================================================================== -->
<!-- TRANG 3: AI TEAM DESIGN -->
<!-- ==================================================================== -->
<div class="page">
  <div class="page-header">
    <div class="header-left">
      <div class="project-tag">⚡ VinUniversity AI Talent Program 2026 • Track 1: AI Product Management</div>
      <h1>Thiết Kế Đội Ngũ AI (AI Team Architecture) & Kế Hoạch Bổ Sung Năng Lực</h1>
    </div>
    <div class="header-right">
      <span class="header-badge">GATE 3 • AI TEAM DESIGN</span>
      <div class="header-meta">Trang 3 / 4 • Team BMV (Trà My & Việt Vinh)</div>
    </div>
  </div>

  <div class="content-body">
    <!-- Lựa chọn Kiến trúc Đội ngũ & Sơ đồ tổ chức -->
    <div class="card" style="padding: 5px 7px;">
      <div class="card-title">
        <span class="icon">🏗️</span> Lựa Chọn Kiến Trúc Đội Ngũ: <strong>Embedded Architecture (Kiến Trúc Nhúng)</strong>
      </div>
      
      <div class="grid-2" style="align-items: center; gap: 7px;">
        <div style="font-size: 7pt;">
          <strong style="color: #0369a1;">💡 2 Lý do lựa chọn cốt lõi:</strong>
          <ul style="margin-left: 12px; margin-top: 2px; line-height: 1.3; color: #1e293b;">
            <li><strong>Quy mô tinh gọn & Giảm độ trễ bàn giao (Zero Hand-off Latency):</strong> Giai đoạn Early-stage với 2 thành viên nòng cốt, mô hình Embedded đưa năng lực AI trực tiếp vào luồng sản phẩm, loại bỏ các khâu chờ đợi phê duyệt cồng kềnh.</li>
            <li><strong>Vòng lặp phản hồi siêu tốc (Fast Feedback Loop):</strong> PM và Growth Lead có thể trực tiếp kiểm thử prompt, đánh giá telemetry tài xế và chạy eval kịch bản xe cạn pin (&lt;15%) theo chu kỳ hàng ngày/tuần.</li>
          </ul>
        </div>

        <!-- Sơ đồ kiến trúc trực quan -->
        <div class="architecture-diagram">
          <div style="text-align:center; font-size:6.6pt; font-weight:800; color:#0f172a; text-transform:uppercase;">
            EMBEDDED AI SQUAD (TEAM BMV)
          </div>
          <div class="arch-top">
            <div class="arch-box core">
              <div class="arch-box-title">AI Product Lead</div>
              <div class="arch-box-sub">Hoàng Thị Trà My<br>• Vision, Metrics, Finance</div>
            </div>
            <div class="arch-arrow">◄──►</div>
            <div class="arch-box core">
              <div class="arch-box-title">Growth & Ops Lead</div>
              <div class="arch-box-sub">Nguyễn Thị Việt Vinh<br>• 30 EV Drivers, GTM</div>
            </div>
          </div>
          <div class="arch-bottom">
            <strong>Embedded Tech Core & Partner Ecosystem:</strong><br>
            • AI/Data Engineer (OSM Routing & Latency &lt;1.5s) | • HITL QA Driver Moderation | • Charging Partners Data API
          </div>
        </div>
      </div>
    </div>

    <!-- Phân loại Core Roles & Extended Roles -->
    <div class="grid-2">
      <div class="card" style="padding: 5px 7px; border-top: 2.5px solid #0284c7;">
        <div class="card-title" style="color: #0369a1; margin-bottom: 2px;">
          <span>🌟</span> Core Roles (Năng Lực Cốt Lõi Cần Ngay Hiện Tại)
        </div>
        <div style="font-size: 6.9pt; display: flex; flex-direction: column; gap: 2px;">
          <div>
            <strong>1. AI Product Lead / Founder (Hoàng Thị Trà My):</strong><br>
            <span style="color: #475569;">Định nghĩa bài toán JTBD, thiết kế hệ thống chỉ số (Day 23), kiểm soát Unit Economics & Hidden Costs (Day 24), quản trị Operating Dashboard (Day 26) và gác cổng Gate 30–60–90.</span>
          </div>
          <div>
            <strong>2. Growth & Community Ops Lead (Nguyễn Thị Việt Vinh):</strong><br>
            <span style="color: #475569;">Quản trị cộng đồng 30 tài xế Beta Test, điều phối kích hoạt Activation D1, đàm phán kênh phân phối Partner-Led với Admin hội nhóm xe điện VinFast để giữ CAC &le; 320k.</span>
          </div>
          <div>
            <strong>3. Full-stack AI & Data Engineer (Partner Kỹ thuật):</strong><br>
            <span style="color: #475569;">Xây dựng pipeline dữ liệu trạm sạc, tích hợp LLM APIs, tối ưu Edge Caching đảm bảo Agent phản hồi dưới 1.5 giây.</span>
          </div>
        </div>
      </div>

      <div class="card" style="padding: 5px 7px; border-top: 2.5px solid #64748b;">
        <div class="card-title" style="color: #334155; margin-bottom: 2px;">
          <span>🚀</span> Extended Roles (Năng Lực Mở Rộng Khi Scale &gt;1.000 Users)
        </div>
        <div style="font-size: 6.9pt; display: flex; flex-direction: column; gap: 2px;">
          <div>
            <strong>1. MLOps & Automated Eval Engineer:</strong><br>
            <span style="color: #475569;">Thiết lập pipeline tự động chạy hồi quy (regression tests) trên 500+ kịch bản thời tiết/giao thông thực tế và hệ thống cảnh báo sớm trôi mô hình (model drift).</span>
          </div>
          <div>
            <strong>2. Automotive Telemetry Specialist (Chuyên gia Xe điện):</strong><br>
            <span style="color: #475569;">Tích hợp giao thức CAN Bus/OBD-II hoặc Cloud API xe VinFast để đọc SoC (dung lượng pin) theo thời gian thực thay vì nhập tay.</span>
          </div>
          <div>
            <strong>3. Legal & Data Privacy Counsel:</strong><br>
            <span style="color: #475569;">Bảo đảm tuân thủ Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân liên quan đến định vị GPS và lịch sử lộ trình của chủ xe.</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Kế hoạch Bổ sung Năng lực (Priority Resourcing: Hire / Outsource / Partner) -->
    <div class="card" style="padding: 4px 7px;">
      <div class="card-title">
        <span class="icon">🎯</span> Kế Hoạch Bổ Sung Năng Lực (Priority Resourcing: 3 Gaps Then Chốt)
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 22px; text-align:center;">#</th>
            <th style="width: 170px;">Capability Gap (Năng lực còn thiếu)</th>
            <th style="width: 105px; text-align:center;">Phương Án Bổ Sung</th>
            <th>Lý Giải Nguyên Nhân (Vì sao chọn phương án này?)</th>
            <th style="width: 105px; text-align:center;">Thời Hạn Hoàn Thành</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align:center; font-weight:700;">1</td>
            <td><strong>Hạ tầng Dữ liệu Trạm sạc Toàn quốc & Bản đồ</strong></td>
            <td style="text-align:center;"><span class="badge" style="background:#e0f2fe; color:#0369a1; border:1px solid #7dd3fc;">PARTNER</span></td>
            <td>Tự khảo sát trạm sạc cả nước tốn chi phí cố định cực lớn. Hợp tác trạm tư nhân + tích hợp OSM/Mapbox API giúp có dữ liệu chuẩn hóa ngay lập tức với chi phí rẻ.</td>
            <td style="text-align:center;"><strong>Ngay lập tức</strong><br>(Trước 05/09/2026)</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">2</td>
            <td><strong>Đội ngũ HITL QA Xác thực Trạm hỏng</strong></td>
            <td style="text-align:center;"><span class="badge" style="background:#fef3c7; color:#92400e; border:1px solid #fcd34d;">OUTSOURCE</span><br><span style="font-size:5.8pt; color:#64748b;">(Crowdsource / CTV)</span></td>
            <td>Ngân sách Day 24 đã cấp <strong>40k/user/tháng cho AI Hidden Costs</strong>. Dùng cơ chế thưởng voucher sạc cho chính tài xế xác thực thông tin giúp tiết kiệm 70% so với thuê full-time.</td>
            <td style="text-align:center;"><strong>Tháng thứ 2</strong><br>(Trước Gate 60)</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">3</td>
            <td><strong>Client UI trên Android Auto & Apple CarPlay</strong></td>
            <td style="text-align:center;"><span class="badge" style="background:#f1f5f9; color:#334155; border:1px solid #cbd5e1;">OUTSOURCE</span><br><span style="font-size:5.8pt; color:#64748b;">(Fixed-price Contract)</span></td>
            <td>Đội ngũ nòng cốt cần dồn 100% tài nguyên vào AI Logic và GTM. Giao diện CarPlay tuân thủ mẫu chuẩn của Apple/Google nên thuê agency mobile trọn gói là tối ưu nhất.</td>
            <td style="text-align:center;"><strong>Tháng thứ 3</strong><br>(Trước Gate 90)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Tuyên ngôn Mục tiêu của Squad (Squad Goal) -->
    <div class="card" style="padding: 4px 7px; background: #f0fdf4; border: 1.2px solid #86efac;">
      <div class="card-title" style="color: #15803d; margin-bottom: 2px; border-bottom: none;">
        <span>🎯</span> Tuyên Ngôn Mục Tiêu Của Squad (90-Day Squad Goal Statement)
      </div>
      <div class="callout-quote" style="border-left-color: #16a34a; background: #ffffff; font-size: 7.2pt; line-height: 1.32; margin-bottom: 0;">
        "Team/Squad của chúng tôi sở hữu <strong>hệ sinh thái EV AI Agent (Trợ lý điều hướng & tối ưu trạm sạc xe điện)</strong> và chịu trách nhiệm đưa <strong>trải nghiệm lập kế hoạch di chuyển đường dài của chủ xe điện</strong> từ hiện trạng <strong>thủ công, rời rạc và đầy lo âu hết pin (range anxiety)</strong> đến <strong>trạng thái tự động hóa thông minh, đảm bảo tỷ lệ giải quyết tình huống an toàn (Containment Rate &ge; 80%) và giữ chân người dùng (Retention D30 &ge; 40%) trong vòng 90 ngày tới</strong>."
      </div>
    </div>
  </div>

  <div class="page-footer">
    <span>VinUniversity AI Talent Program • Track 1: AI Product Management</span>
    <span class="footer-badge">Rubric Gate 3: Embedded Architecture • Core & Extended Roles • 3 Capability Gaps • Squad Goal</span>
    <span>Bản quyền © 2026 Team BMV</span>
  </div>
</div>

<!-- ==================================================================== -->
<!-- TRANG 4: TEAM HEALTH & GROWTH PLAN -->
<!-- ==================================================================== -->
<div class="page">
  <div class="page-header">
    <div class="header-left">
      <div class="project-tag">⚡ VinUniversity AI Talent Program 2026 • Track 1: AI Product Management</div>
      <h1>Đo Lường Sức Khỏe Đội Ngũ & Kế Hoạch Nâng Cấp Năng Lực 30 Ngày</h1>
    </div>
    <div class="header-right">
      <span class="header-badge">GATE 4 • HEALTH & GROWTH</span>
      <div class="header-meta">Trang 4 / 4 • Team BMV (Trà My & Việt Vinh)</div>
    </div>
  </div>

  <div class="content-body">
    <!-- Bảng tự đánh giá sức khỏe đội ngũ 4 khía cạnh -->
    <div class="card" style="padding: 4px 7px;">
      <div class="card-title">
        <span class="icon">🩺</span> Bảng Đánh Giá Sức Khỏe Đội Ngũ (Team Health Check — Thang Điểm 1 Đến 5)
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 22px; text-align:center;">#</th>
            <th style="width: 170px;">Khía Cạnh Đánh Giá (Dimension)</th>
            <th style="width: 90px; text-align:center;">Hoàng Thị Trà My<br>(Product Lead)</th>
            <th style="width: 90px; text-align:center;">Nguyễn Thị Việt Vinh<br>(Growth/Ops)</th>
            <th style="width: 70px; text-align:center;">Điểm TB</th>
            <th style="width: 65px; text-align:center;">Trạng Thái</th>
            <th>Nhận Xét & Đánh Giá Tình Trạng Thực Tế</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align:center; font-weight:700;">1</td>
            <td><strong>Chất lượng AI (Output AI)</strong></td>
            <td style="text-align:center; font-weight:600;">3.5 / 5</td>
            <td style="text-align:center; font-weight:600;">4.0 / 5</td>
            <td style="text-align:center; font-weight:800; color:#0369a1;">3.75 / 5</td>
            <td style="text-align:center;"><span class="badge" style="background:#fef9c3; color:#854d0e;">🟡 Vàng</span></td>
            <td>Cần hoàn thiện thêm bộ eval kịch bản xe cạn pin (&lt;15%) và làm giàu dữ liệu trạm sạc.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">2</td>
            <td><strong>Tiến độ (Execution & Commitment)</strong></td>
            <td style="text-align:center; font-weight:600;">4.5 / 5</td>
            <td style="text-align:center; font-weight:600;">4.5 / 5</td>
            <td style="text-align:center; font-weight:800; color:#15803d;">4.50 / 5</td>
            <td style="text-align:center;"><span class="badge" style="background:#dcfce7; color:#15803d;">🟢 Xanh</span></td>
            <td>Xuất sắc, hoàn thành đúng hạn các mốc giao nộp Day 23–26 với chất lượng cao.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">3</td>
            <td><strong>Tinh thần Team (Psychological Safety)</strong></td>
            <td style="text-align:center; font-weight:600;">5.0 / 5</td>
            <td style="text-align:center; font-weight:600;">4.5 / 5</td>
            <td style="text-align:center; font-weight:800; color:#15803d;">4.75 / 5</td>
            <td style="text-align:center;"><span class="badge" style="background:#dcfce7; color:#15803d;">🟢 Xanh</span></td>
            <td>Rất cao, cởi mở góp ý phản biện thẳng thắn, đồng thuận tuyệt đối về mục tiêu sản phẩm.</td>
          </tr>
          <tr style="background:#fef2f2;">
            <td style="text-align:center; font-weight:700;">4</td>
            <td><strong>Tốc độ ra sản phẩm (Iteration Speed)</strong></td>
            <td style="text-align:center; font-weight:600;">3.0 / 5</td>
            <td style="text-align:center; font-weight:600;">3.5 / 5</td>
            <td style="text-align:center; font-weight:800; color:#b91c1c;">3.25 / 5</td>
            <td style="text-align:center;"><span class="badge" style="background:#fee2e2; color:#b91c1c;">🔴 Đỏ</span></td>
            <td><strong>Thấp nhất:</strong> Quy trình đóng gói và test thủ công mất nhiều thời gian, làm chậm cập nhật cho tài xế.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Phân tích điểm nghẽn & Nâng cấp Competency -->
    <div class="grid-2">
      <!-- Cột 1: Phân tích vấn đề ưu tiên -->
      <div class="card" style="padding: 4px 6px;">
        <div class="card-title" style="color: #b91c1c; margin-bottom: 2px;">
          <span>🔍</span> Phân Tích & Xác Định Vấn Đề Cốt Lõi Ưu Tiên
        </div>
        <div style="font-size: 6.9pt; line-height: 1.3; color: #1e293b;">
          • <strong>Khía cạnh điểm thấp nhất:</strong> <strong>Tốc độ ra sản phẩm (3.25 / 5)</strong>.<br>
          • <strong>Phân tích sự chênh lệch (Gap Analysis):</strong> Khía cạnh <em>Chất lượng AI</em> có độ lệch (Trà My 3.5 điểm vs. Việt Vinh 4.0 điểm) do Trà My nhìn sâu vào độ trễ và tỷ lệ lỗi khi test kịch bản cạn pin, còn Việt Vinh đánh giá qua giao diện hội thoại đã đủ mượt.<br>
          <div style="background: #fef2f2; border: 1px solid #fecaca; border-radius: 3px; padding: 3px 5px; margin-top: 2px;">
            <strong style="color: #991b1b;">🚨 Điểm nghẽn cốt lõi đe dọa Cột mốc Gate 30:</strong><br>
            <em>"Team chưa có bộ kiểm thử tự động (Automated Eval Suite) để đo Containment Rate trước mỗi lần sửa prompt, dẫn đến việc mất 2–3 ngày kiểm thử thủ công và làm chậm tốc độ phát hành bản vá cho 30 tài xế."</em>
          </div>
        </div>
      </div>

      <!-- Cột 2: Nâng cấp Competency -->
      <div class="card" style="padding: 4px 6px;">
        <div class="card-title" style="color: #0369a1; margin-bottom: 2px;">
          <span>📈</span> Nâng Cấp Năng Lực Theo Khung AI Competency
        </div>
        
        <!-- Khung nấc thang Competency -->
        <div class="competency-ladder">
          <div class="ladder-step">
            <div class="step-level" style="color:#64748b;">L1: AI Literate</div>
            <div class="step-desc">Khái niệm & Prompt</div>
          </div>
          <div class="ladder-arrow">►</div>
          <div class="ladder-step active">
            <div class="step-level">L2: Practitioner</div>
            <div class="step-desc">RAG & Metrics (Hiện tại)</div>
          </div>
          <div class="ladder-arrow">►</div>
          <div class="ladder-step target">
            <div class="step-level">L3: AI Builder</div>
            <div class="step-desc">Evals & Telemetry (Mục tiêu)</div>
          </div>
        </div>

        <div style="font-size: 6.8pt; margin-top: 3px; line-height: 1.25;">
          • <strong>Nhân sự nâng cấp:</strong> <strong>Hoàng Thị Trà My (AI Product Lead)</strong><br>
          • <strong>Năng lực trọng tâm cần nâng:</strong> <strong>AI Evals & Telemetry Optimization (L2 &rarr; L3)</strong><br>
          • <strong>Hành động thực hành 30 ngày:</strong> Xây dựng bộ test benchmark <strong>50 Golden Test Cases</strong> (kịch bản khó: xe &lt;10% pin, trạm hỏng) và viết script tự động chạy đo Containment Rate trước mỗi lần release.
        </div>
      </div>
    </div>

    <!-- Kế hoạch Tăng trưởng 30 Ngày (30-Day Growth Plan: 3 Hành động có Owner & Deadline) -->
    <div class="card" style="padding: 4px 7px;">
      <div class="card-title">
        <span class="icon">🚀</span> Kế Hoạch Tăng Trưởng 30 Ngày (30-Day Growth Plan: Rõ Ràng — Đo Lường Được — Có Người Chịu Trách Nhiệm)
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th style="width: 22px; text-align:center;">#</th>
            <th style="width: 155px;">Vấn Đề Cần Giải Quyết</th>
            <th>Hành Động Cụ Thể Trong 30 Ngày Tới</th>
            <th style="width: 90px; text-align:center;">Người Phụ Trách<br>(Owner)</th>
            <th style="width: 75px; text-align:center;">Hạn Chót<br>(Deadline)</th>
            <th style="width: 175px;">Dấu Hiệu Hoàn Thành Có Thể Kiểm Chứng<br>(Verifiable Output)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="text-align:center; font-weight:700;">1</td>
            <td><strong>Thiếu bộ đo tự động, chậm tốc độ ra bản mới</strong></td>
            <td><strong>Xây dựng bộ 50 Golden Test Cases & Script Eval:</strong> Tổng hợp kịch bản xe cạn pin, tích hợp script test tự động đo Containment Rate &ge; 80% trước mỗi lần cập nhật.</td>
            <td style="text-align:center;"><strong>Hoàng Thị Trà My</strong><br><span style="font-size:6.2pt; color:#0369a1;">(Product Lead)</span></td>
            <td style="text-align:center; font-weight:700; color:#0f172a;">10/09/2026</td>
            <td>Tệp <code>eval_50_golden_cases.json</code> và báo cáo chạy CI test tự động trả về <code>PASS (Score &ge; 80%)</code>.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">2</td>
            <td><strong>Tốc độ Onboarding 30 tài xế test pilot chậm</strong></td>
            <td><strong>Thiết lập Kênh Zalo VIP & Cấu hình Telemetry Log:</strong> Hoàn thiện bản APK/TestFlight v0.2, tài liệu hướng dẫn 1 trang và mở nhóm hỗ trợ 24/7 cho tài xế.</td>
            <td style="text-align:center;"><strong>Nguyễn Thị Việt Vinh</strong><br><span style="font-size:6.2pt; color:#0369a1;">(Growth Lead)</span></td>
            <td style="text-align:center; font-weight:700; color:#0f172a;">05/09/2026</td>
            <td>30 tài xế cài đặt thành công và dashboard Firebase ghi nhận đủ 30 log event <code>app_activated</code>.</td>
          </tr>
          <tr>
            <td style="text-align:center; font-weight:700;">3</td>
            <td><strong>Cần theo dõi sát cảnh báo Operating Dashboard Day 26</strong></td>
            <td><strong>Tổ chức phiên họp Metric & Health Review định kỳ:</strong> Dành đúng 20 phút mỗi chiều Thứ Sáu rà soát các Đèn Xanh/Vàng/Đỏ trên Dashboard và xử lý các luật cảnh báo R-01 đến R-05.</td>
            <td style="text-align:center;"><strong>Hoàng Thị Trà My</strong><br><span style="font-size:6.2pt; color:#0369a1;">(Product Lead)</span></td>
            <td style="text-align:center; font-weight:700; color:#0f172a;">Thứ Sáu hàng tuần<br><span style="font-size:6.2pt; color:#64748b;">(Từ 04/09/2026)</span></td>
            <td>Biên bản tóm tắt 3 Action Items sau mỗi buổi họp được lưu vào tệp nhật ký <code>weekly-sync-log.md</code>.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="page-footer">
    <span>VinUniversity AI Talent Program • Track 1: AI Product Management</span>
    <span class="footer-badge">Rubric Gate 4: 4 Health Dimensions • Iteration Speed Bottleneck • L2→L3 Competency • 30-Day Plan with Owner & Deadline</span>
    <span>Bản quyền © 2026 Team BMV</span>
  </div>
</div>

</body>
</html>
"""

def generate_pdf():
    html_content = build_html()
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(current_dir, "Track1_Day27_TeamBMV_EVAgent.html")
    pdf_path = os.path.join(current_dir, "Day27_AI-Team-Lab_BMV.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML saved to: {html_path}")

    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    
    browser_exe = None
    for p in chrome_paths:
        if os.path.exists(p):
            browser_exe = p
            break
            
    if not browser_exe:
        print("ERROR: No Chrome or Edge browser found!")
        sys.exit(1)
        
    print(f"Using browser: {browser_exe}")
    
    cmd = [
        browser_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        "--no-pdf-header-footer",
        html_path
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Browser return code: {res.returncode}")
        
    if os.path.exists(pdf_path):
        import pypdf
        reader = pypdf.PdfReader(pdf_path)
        num_pages = len(reader.pages)
        print(f"SUCCESS: PDF generated at: {pdf_path}")
        print(f"Total Page Count: {num_pages}")
        
        if os.path.exists(html_path):
            os.remove(html_path)
            print("Temporary HTML cleaned up.")
            
        return num_pages
    else:
        print("ERROR: PDF file was not created!")
        return 0

if __name__ == "__main__":
    pages = generate_pdf()
    if pages == 4:
        print("EXACTLY 4 PAGES! Requirement satisfied 100%.")
    else:
        print(f"WARNING: Page count is {pages} instead of 4!")
