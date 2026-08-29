# 🗺️ Stakeholder Map & Chiến lược Quản trị (Phase 1 — Day 27)

> **Dự án:** EV AI Agent — Trợ lý AI lập kế hoạch hành trình & tối ưu trạm sạc cho chủ xe điện  
> **Team:** BMV (Hoàng Thị Trà My — Lead & Nguyễn Thị Việt Vinh)  
> **Thời gian cập nhật:** 2026-08-29  
> **Cột mốc:** Gate 1 — Stakeholder Map có thể hành động  

---

## 1. Danh sách Stakeholder Cụ thể (Identification)

Dưới đây là 7 stakeholder cụ thể, gắn liền với chuỗi giá trị và quá trình phát triển sản phẩm EV AI Agent:

1. **Mentor/Giảng viên chuyên môn AI Product (VinUniversity):** Người đánh giá phương pháp luận, chấm điểm các mốc Gate 30–60–90 và kết nối mạng lưới chuyên gia ngành.
2. **Nhóm 30 Tài xế xe điện VinFast (VF8/VF9) chạy liên tỉnh:** Nhóm người dùng thử nghiệm ban đầu (Early Adopters/Beta Testers) cung cấp telemetry và phản hồi thực tế về lo âu hết pin (range anxiety).
3. **Đơn vị vận hành trạm sạc tư nhân / nhượng quyền (V-GREEN & đối tác trạm bên thứ ba):** Đơn vị nắm giữ dữ liệu API trạng thái trạm sạc (còn cổng sạc trống hay không, công suất sạc kW, giá điện theo giờ).
4. **Trưởng nhóm Kỹ thuật / Data Engineer (Nội bộ Team/Partner):** Phụ trách tích hợp API bản đồ, pipeline dữ liệu trạm sạc thời gian thực và kiểm soát độ trễ phản hồi của AI Agent dưới 1.5s.
5. **Nhà đầu tư thiên thần mảng GreenTech / Mobility (Angel Investor):** Cung cấp vốn vòng hạt giống (Seed) để tài trợ chi phí API LLM, hạ tầng máy chủ và chi phí HITL QA.
6. **Cộng đồng Hội nhóm Chủ xe điện Việt Nam (Admin Diễn đàn Otofun EV / VinFast Club):** Kênh phân phối chính (GTM Partner-Led) giúp mở rộng tệp người dùng thử nghiệm với chi phí CAC thấp.
7. **Đội ngũ Cứu hộ Giao thông & Sạc lưu động (Đối tác dịch vụ khẩn cấp):** Đơn vị tiếp nhận các trường hợp SOS khi xe cạn pin hoặc gặp sự cố bất khả kháng trên đường cao tốc.

---

## 2. Thống nhất Ma trận Stakeholder Map (Influence × Interest & Stance)

```text
                     MỨC ĐỘ QUAN TÂM (INTEREST)
                  THẤP (Low)                 CAO (High)
        ┌────────────────────────────┬────────────────────────────┐
        │ BLOCKER / CẦN THUYẾT PHỤC   │ CHAMPION / NGƯỜI ỦNG HỘ CHỦ│
   C    │ (Giữ hài lòng, xử lý mối lo│ CHỐT (Làm việc chặt chẽ,   │
   A    │ 3. Đơn vị trạm sạc tư nhân  │ tận dụng ảnh hưởng)        │
   O    │    [Stance: Chưa ủng hộ]    │ 1. Mentor VinUni AI Program│
        │                            │    [Stance: Ủng hộ]        │
   I    │                            │ 5. Nhà đầu tư GreenTech    │
   N    │                            │    [Stance: Ủng hộ]        │
   F    ├────────────────────────────┼────────────────────────────┤
   L    │ BYSTANDER / THEO DÕI       │ SUPPORTER / NGƯỜI ỦNG HỘ   │
   U    │ (Quan sát định kỳ)         │ (Giữ thông tin, lấy FB)    │
   E    │ 7. Đội cứu hộ khẩn cấp     │ 2. 30 Tài xế EV Test Beta  │
   N    │    [Stance: Trung lập]     │    [Stance: Ủng hộ]        │
   C    │                            │ 6. Admin Hội xe điện VN    │
   E    │                            │    [Stance: Trung lập]     │
   T    │                            │ 4. Tech/Data Lead          │
   H    │                            │    [Stance: Ủng hộ]        │
   Ấ    │                            │                            │
   P    │                            │                            │
        └────────────────────────────┴────────────────────────────┘
```

### Bảng phân loại chi tiết 7 Stakeholder:

| STT | Stakeholder cụ thể | Vị trí Ma trận | Mức độ ảnh hưởng (Influence) | Mức độ quan tâm (Interest) | Stance thực tế (Mức độ ủng hộ) | Lý do về Stance thực tế |
|---|---|---|:---:|:---:|:---:|---|
| **1** | **Mentor VinUni AI Program** | **Champion** | Cao | Cao | **Ủng hộ** | Đánh giá cao mô hình giải quyết bài toán sạc EV thực tế, muốn thúc đẩy sản phẩm thành case-study thành công. |
| **2** | **30 Tài xế xe điện Test Beta** | **Supporter** | Thấp | Cao | **Ủng hộ** | Hưởng lợi trực tiếp từ việc có trợ lý lên lịch sạc tối ưu, rất tích cực đóng góp phản hồi về UI/UX và độ chính xác gợi ý. |
| **3** | **Đơn vị vận hành trạm sạc tư nhân** | **Blocker** | Cao | Thấp | **Chưa ủng hộ** | Lo ngại việc chia sẻ API dữ liệu trạm sạc thời gian thực sẽ làm lộ bí mật kinh doanh lượng khách hoặc phát sinh chi phí hạ tầng của họ. |
| **4** | **Tech Lead / Data Engineer** | **Supporter** | Thấp | Cao | **Ủng hộ** | Muốn hoàn thiện kiến trúc Edge Agent + RAG pipeline tối ưu chi phí và độ trễ theo đúng rubric kỹ thuật. |
| **5** | **Nhà đầu tư thiên thần GreenTech** | **Champion** | Cao | Cao | **Ủng hộ** | Đã review Financial Model Day 24 (LTV/CAC = 5.48, Runway >24 tháng), ủng hộ việc chuẩn hóa Unit Economics để chuẩn bị gọi vốn. |
| **6** | **Admin Hội xe điện Việt Nam** | **Supporter** | Thấp | Cao | **Trung lập** | Sẵn sàng cho đăng bài giới thiệu nhưng yêu cầu team phải chứng minh tính năng thực sự hữu ích, tránh spam quảng cáo rác trong group. |
| **7** | **Đội cứu hộ giao thông sạc lưu động** | **Bystander** | Thấp | Thấp | **Trung lập** | Xem đây là một kênh tiếp nhận khách phát sinh thông thường, chưa có cam kết SLA hay tích hợp kỹ thuật sâu. |

---

## 3. Chiến lược & Kế hoạch Hành động cho 4 Stakeholder Ưu tiên

Team lựa chọn **2 Stakeholder ủng hộ mạnh** để tận dụng tối đa nguồn lực và **2 Stakeholder chưa ủng hộ / tiềm ẩn rủi ro** để tập trung tháo gỡ điểm nghẽn trong 1–2 tuần tới:

---

### 🌟 Nhóm 1: Tận dụng 2 Stakeholder Ủng hộ Mạnh (Champions / Supporters)

#### 1. Mentor VinUni AI Program (Champion — Influence Cao, Interest Cao)
* **Họ quan tâm điều gì?**
  * Tính thực chứng và logic của sản phẩm: Đảm bảo bộ chỉ số Day 23–26 (Metrics, Unit Economics, Operating Dashboard) được áp dụng nhất quán và mô hình AI xử lý được các tình huống biên (edge cases) khi xe gần cạn pin.
* **Họ có thể giúp hoặc cản trở dự án thế nào?**
  * *Giúp:* Hướng dẫn chuẩn hóa bài toán kỹ thuật, phê duyệt và chứng nhận các mốc Gate 30–60–90, kết nối với 1–2 đối tác trong hệ sinh thái VinFast / V-Green để thử nghiệm.
  * *Cản trở (nếu lơ là):* Đánh giá không đạt các Gate nếu thiếu bằng chứng đo lường thực tế.
* **Hành động cụ thể trong 1–2 tuần tới (Trước ngày 05/09/2026):**
  * Gửi bản demo kịch bản điều hướng sạc real-time kèm file tổng hợp Operating Dashboard trước 17h00 Thứ Năm (03/09/2026).
  * Đặt lịch họp 30 phút để xin ý kiến phản biện về phương án tối ưu chi phí AI Hidden Costs và nhờ mentor viết thư giới thiệu liên hệ với đơn vị quản lý trạm sạc.

#### 2. Nhóm 30 Tài xế xe điện Test Beta (Supporter — Influence Thấp, Interest Cao)
* **Họ quan tâm điều gì?**
  * Trải nghiệm thực tế khi lái xe: Agent gợi ý trạm sạc có đúng lúc không, có bị trễ/lag hoặc báo sai trạm đang bị chiếm chỗ không; giao diện cảnh báo giọng nói có dễ nghe và an toàn khi lái xe không.
* **Họ có thể giúp hoặc cản trở dự án thế nào?**
  * *Giúp:* Cung cấp dữ liệu log thực tế (telemetry) để hoàn thành mốc Gate 30 (Activation Rate $\ge 60\%$, Containment Rate $\ge 80\%$) và tạo hiệu ứng truyền miệng tự nhiên (organic word-of-mouth).
  * *Cản trở:* Rời bỏ ứng dụng (Churn sớm) nếu gặp lỗi điều hướng sai dẫn đến chết máy giữa đường.
* **Hành động cụ thể trong 1–2 tuần tới (Trước ngày 08/09/2026):**
  * Tạo kênh Zalo VIP kết nối trực tiếp với 30 tài xế, phát hành bản cập nhật TestFlight/APK v0.2 tích hợp nút *“Báo lỗi trạm sạc 1-chạm”*.
  * Tặng voucher 1 tháng sạc miễn phí trị giá 200.000 VNĐ cho 10 tài xế đầu tiên hoàn thành tối thiểu 3 hành trình dài và điền form feedback chuyên sâu.

---

### 🛡️ Nhóm 2: Thuyết phục 2 Stakeholder Chưa ủng hộ / Tiềm ẩn rủi ro (Blockers / Neutral)

#### 3. Đơn vị Vận hành Trạm sạc Tư nhân (Blocker — Influence Cao, Interest Thấp, Stance: Chưa ủng hộ)
* **Họ quan tâm điều gì?**
  * Bảo mật dữ liệu kinh doanh, không bị quá tải máy chủ do API call của bên thứ ba, và muốn biết việc hợp tác có mang lại thêm doanh thu bán điện cho trạm của họ hay không.
* **Họ có thể giúp hoặc cản trở dự án thế nào?**
  * *Giúp:* Cung cấp API trực tiếp về trạng thái cổng sạc theo thời gian thực (trống/bận, công suất sạc thực tế), giúp độ chính xác của Agent đạt >95%.
  * *Cản trở:* Chặn IP / từ chối cấp dữ liệu, buộc team phải dùng dữ liệu do cộng đồng tự báo (crowdsourcing) có độ trễ cao.
* **Hành động cụ thể trong 1–2 tuần tới (Trước ngày 10/09/2026):**
  * Soạn thảo tài liệu đề xuất giá trị hợp tác (Win-Win One-Pager): Cam kết phân luồng tài xế đến các trạm sạc vắng khách của đối tác trong khung giờ thấp điểm để tăng doanh thu cho họ.
  * Đề xuất thử nghiệm kết nối dữ liệu tĩnh (vị trí + công suất) trước qua tệp JSON cập nhật định kỳ hằng ngày thay vì yêu cầu mở direct real-time API ngay lập tức để giảm thiểu lo ngại kỹ thuật của họ.

#### 4. Admin Hội Chủ xe điện Việt Nam (Supporter — Influence Thấp, Interest Cao, Stance: Trung lập)
* **Họ quan tâm điều gì?**
  * Giá trị thực chất và tính an toàn thông tin cho thành viên trong group; tránh biến diễn đàn thành nơi tiếp thị rác hoặc quảng cáo sản phẩm kém chất lượng.
* **Họ có thể giúp hoặc cản trở dự án thế nào?**
  * *Giúp:* Cho phép ghim bài khảo sát, tạo sự kiện trải nghiệm sản phẩm và là kênh phân phối Partner-Led chính giúp giữ mức CAC $\le 320.000$ VNĐ.
  * *Cản trở:* Xóa bài đăng, chặn tài khoản nếu nghi ngờ team seeding quảng cáo không trung thực.
* **Hành động cụ thể trong 1–2 tuần tới (Trước ngày 06/09/2026):**
  * Trưởng nhóm Trà My trực tiếp nhắn tin cho 2 Admin chính của group VinFast EV Club, gửi kèm bản tóm tắt giá trị cộng đồng (không bán hàng) và xin phép tài trợ 20 phần quà mini-game giải đáp thắc mắc về kinh nghiệm sạc pin an toàn.
  * Mời Admin tham gia nhóm cố vấn danh dự (Advisory Board) trải nghiệm sớm phiên bản Alpha để nhận xét và thẩm định trước khi công bố ra cộng đồng.

---

## 4. Tự kiểm tra tiêu chí qua cổng (GATE 1 Checklist)

- [x] **Đủ số lượng:** Có ít nhất 6 stakeholder cụ thể (Thực tế: 7 stakeholder được định danh rõ vai trò).
- [x] **Ma trận 2 trục:** Đã phân loại đầy đủ theo trục *Influence (Cao/Thấp)* $\times$ *Interest (Cao/Thấp)* tương ứng 4 góc quadrant.
- [x] **Xác định Stance rõ ràng:** Đã gắn nhãn thực tế (*Ủng hộ*, *Trung lập*, *Chưa ủng hộ*) và giải thích ngắn gọn nguyên nhân.
- [x] **4 Kế hoạch hành động cụ thể:** Đã xác định rõ ràng 2 stakeholder ủng hộ + 2 stakeholder cần thuyết phục kèm theo câu hỏi quan tâm, rủi ro/cơ hội và đầu việc cụ thể có hạn định (deadline) trong 1–2 tuần tới.
