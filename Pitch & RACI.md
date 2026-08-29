# 🎤 Pitch "Kết luận trước" & Ma trận RACI (Phase 2 — Day 27)

> **Dự án:** EV AI Agent — Trợ lý AI lập kế hoạch hành trình & tối ưu trạm sạc cho chủ xe điện  
> **Team:** BMV (Hoàng Thị Trà My — Lead & Nguyễn Thị Việt Vinh)  
> **Thời gian cập nhật:** 2026-08-29  
> **Cột mốc:** Gate 2 — Pitch rõ ràng, RACI không mơ hồ  

---

## 1. Bản Pitch Nháp của Team (Conclusion First — Hướng tới Đối tác Trạm sạc)

* **Stakeholder mục tiêu:** **Đơn vị Vận hành Trạm sạc Tư nhân / Nhượng quyền** (V-GREEN Partner / Trạm sạc bên thứ ba — Stakeholder Nhóm Blocker cần thuyết phục).
* **Bối cảnh:** Thuyết phục đối tác cung cấp dữ liệu trạng thái cổng sạc (vị trí, công suất kW, tình trạng trống) để tích hợp vào EV AI Agent nhằm điều hướng tài xế đến sạc pin.

---

### 🎙️ Cấu trúc Pitch: Kết luận trước (Conclusion First)

#### 1. Kết luận / Đề xuất (Conclusion & Core Proposal):
> *"Chúng tôi đề xuất tích hợp dữ liệu danh mục trạm sạc của quý đối tác vào EV AI Agent để **chủ động điều phối và tăng 25–30% lượng tài xế xe điện đến sạc tại các trạm của quý vị trong khung giờ thấp điểm**, hoàn toàn miễn phí hoa hồng trong 3 tháng đầu thử nghiệm."*

#### 2. Lý do chính (Key Reasons / Why You Should Care):
1. **Giải quyết tình trạng trạm sạc vắng khách:** Nhiều trạm sạc tư nhân chịu cảnh công suất dư thừa vào ban ngày hoặc trên các cung đường tỉnh do tài xế chưa biết tới.
2. **Tăng doanh thu bán điện trực tiếp:** AI Agent sẽ chủ động gợi ý điểm dừng sạc phù hợp nhất với dung lượng pin còn lại của xe, biến trạm sạc của đối tác thành lựa chọn ưu tiên hàng đầu của tài xế.
3. **Không tốn chi phí Marketing / Bán hàng:** Đối tác tiếp cận trực tiếp tệp chủ xe điện chất lượng cao mà không phải chi trả chi phí quảng cáo (tiết kiệm chi phí tiếp thị).

#### 3. Bằng chứng & Số liệu thực chứng (Evidence & Numbers):
* **Cơ sở người dùng sẵn sàng:** Tệp 30 tài xế VinFast (VF8/VF9) chạy liên tỉnh đã đăng ký tham gia chương trình Beta Test kín, trung bình di chuyển $1.200\text{ km/tháng}$ và cần sạc 6–8 lần/tháng.
* **Mô hình tài chính & vận hành đã chuẩn hóa (Day 24–26):** Sản phẩm đạt chỉ số dự phóng $LTV/CAC = 5.48$, thời gian thu hồi vốn $CAC = 3.04\text{ tháng}$, và cơ chế lọc tự động (Containment Rate $\ge 80\%$) giúp đảm bảo chỉ điều hướng tài xế khi trạm có cổng sạc thực sự khả dụng.
* **Demo luồng điều hướng thực tế:** Bản nguyên mẫu tương tác chứng minh khả năng tính toán quãng đường và gợi ý trạm sạc trước khi mức pin tụt xuống dưới $15\%$.

#### 4. Đề nghị hành động nhỏ tiếp theo (Small Ask):
> *"Chúng tôi chỉ xin **một buổi gặp gỡ ngắn 20 phút qua Google Meet vào Thứ Ba tới (02/09/2026)** để trình chiếu bản demo tương tác và xin phép thử nghiệm kết nối dữ liệu tĩnh (vị trí + công suất) của **05 trạm sạc thí điểm** thông qua tệp danh sách Excel/JSON định kỳ, chưa yêu cầu can thiệp vào hệ thống máy chủ của quý đối tác."*

---

## 2. Chuẩn bị Kịch bản Phản biện (Objection Handling)

| Mối lo ngại / Phản biện lớn nhất của Stakeholder | Phân tích bản chất mối lo | Câu trả lời & Phương án giảm thiểu rủi ro (Evidence-based Response) |
|---|---|---|
| **"Việc chia sẻ dữ liệu hoặc kết nối API có thể làm lộ bí mật kinh doanh về lượng khách của chúng tôi, hoặc làm quá tải máy chủ nội bộ."** | Lo ngại về an toàn bảo mật dữ liệu, chi phí hạ tầng IT phát sinh và rủi ro cạnh tranh thương mại. | **1. Không yêu cầu mở cổng Live API ngay:** Trong giai đoạn pilot 30 ngày, đối tác chỉ cần cung cấp tệp snapshot thông tin tĩnh (tọa độ, số cổng sạc, bảng giá niêm yết) cập nhật 1 lần/ngày qua email/link bảo mật.<br>**2. Cam kết bảo mật NDA & mã hóa:** Ký thỏa thuận bảo mật dữ liệu (NDA), dữ liệu lượng khách truy cập của từng trạm được mã hóa một chiều (hashing) và chỉ dùng cho thuật toán điều hướng nội bộ của Agent.<br>**3. Cam kết SLA không gây tải:** Agent sử dụng cơ chế Edge Cache, không gửi request dồn dập về máy chủ đối tác. |

---

## 3. Bản Pitch Cá nhân hóa theo từng Thành viên (Individual Variations)

### 👤 Phiên bản 1: Hoàng Thị Trà My (Product & Strategy Lead)
* **Trọng tâm:** Giá trị sản phẩm, độ chính xác điều hướng và an toàn lộ trình.
> *"EV AI Agent giúp giải phóng tài xế khỏi nỗi lo cạn pin giữa đường bằng thuật toán tính toán lộ trình và trạm sạc chính xác. Để làm được điều đó, chúng tôi muốn hợp tác đưa mạng lưới trạm sạc của anh/chị lên bản đồ ưu tiên của Agent, giúp lấp đầy 30% công suất trống tại các trạm vùng ven. Chúng tôi đã có sẵn 30 tài xế test pilot và mô hình điều hướng đã được kiểm thử. Em xin phép gửi anh/chị xem trước bản demo 3 phút qua Zalo và hẹn trao đổi ngắn 15 phút vào chiều Thứ Ba tới để thống nhất cách cập nhật 5 trạm mẫu."*

### 👤 Phiên bản 2: Nguyễn Thị Việt Vinh (Growth & Operations Lead)
* **Trọng tâm:** Lưu lượng tài xế, tối ưu tỷ lệ lấp đầy trạm sạc và cơ hội truyền thông miễn phí.
> *"Chúng tôi đang xây dựng kênh phân phối trực tiếp tới hơn 5.000 chủ xe điện qua các cộng đồng VinFast Club. Bằng cách tích hợp danh sách trạm sạc của anh/chị vào bản đồ của EV AI Agent, trạm sạc sẽ được quảng bá hoàn toàn miễn phí và nhận lượng khách hàng ngày từ cộng đồng của chúng tôi. Chúng tôi cam kết không thu bất kỳ khoản phí nào trong giai đoạn thử nghiệm. Em xin phép được gửi danh sách 5 vị trí trạm anh/chị muốn đẩy mạnh doanh thu nhất để team đưa lên hệ thống ngay trong tuần này."*

---

## 4. Ma trận RACI của Dự án (Giai đoạn 1–2 tháng tới)

### 📌 Quy ước vai trò:
* **R (Responsible):** Người trực tiếp thực hiện công việc.
* **A (Accountable):** Người chịu trách nhiệm cuối cùng về kết quả (*Mỗi việc chỉ có DUY NHẤT 1 người A*).
* **C (Consulted):** Người cần được tham vấn / hỏi ý kiến chuyên môn trước khi quyết định.
* **I (Informed):** Người cần được cập nhật tiến độ / thông báo kết quả sau khi hoàn thành.

### 👥 Danh sách nhân sự tham gia RACI:
1. **Hoàng Thị Trà My (Lead/PM):** Product Manager & Lead Tổng hợp.
2. **Nguyễn Thị Việt Vinh (Growth/Ops):** Growth & Community Lead.
3. **Data/Tech Partner (Kỹ thuật):** Kỹ sư dữ liệu & Hạ tầng Agent.
4. **Mentor / Stakeholder ngoài:** Mentor VinUniversity & Đối tác trạm sạc.

---

### 📊 Bảng Ma trận RACI (6 Công việc Trọng yếu):

| STT | Công việc trọng yếu (Key Deliverables) | Hoàng Thị Trà My (Product Lead) | Nguyễn Thị Việt Vinh (Growth/Ops) | Data/Tech Partner (Kỹ thuật) | Mentor / Stakeholder ngoài | Tiêu chuẩn bàn giao & Đầu ra (Deliverable Output) |
|:---:|---|:---:|:---:|:---:|:---:|---|
| **1** | **Xác định Use Case & Kịch bản Điều hướng Trạm sạc** | **A** / R | C | C | I | Bộ tài liệu PRD & Kịch bản Edge Case hết pin (<15%). |
| **2** | **Xây dựng Pipeline Dữ liệu Trạm sạc & Tích hợp Prompt Agent** | C | I | **A** / R | C | Database danh mục trạm sạc + Agent phản hồi <1.5s. |
| **3** | **Tổ chức Thử nghiệm Beta (30 Tài xế) & Đo lường Telemetry** | C | **A** / R | R | I | Log 30 tài xế, đo Activation Rate D1 $\ge 60\%$. |
| **4** | **Kiểm soát Unit Economics & Tối ưu AI Hidden Costs** | **A** / R | C | C | I | File Excel tài chính cập nhật, giữ AI Hidden Cost $\le 40\text{k/user}$. |
| **5** | **Đàm phán & Thí điểm Kết nối Dữ liệu với Đối tác Trạm sạc** | R | **A** | I | C | Bản thỏa thuận hợp tác thử nghiệm 05 trạm sạc mẫu. |
| **6** | **Đánh giá & Quyết định Cổng gác Release Gate 30 / Gate 60** | **A** / R | C | C | C | Báo cáo kiểm định 100 kịch bản đạt Containment Rate $\ge 80\%$. |

---

## 5. Tự kiểm tra tiêu chí qua cổng (GATE 2 Checklist)

- [x] **Pitch Conclusion First:** Bắt đầu bằng đề xuất hành động rõ ràng, có 3 lý do thuyết phục, số liệu bằng chứng thực tế và 1 small ask cụ thể có thời hạn.
- [x] **Xử lý phản biện (Objection Handling):** Nêu trúng phản biện lớn nhất về bảo mật dữ liệu/tải máy chủ kèm phương án giảm thiểu rủi ro khả thi.
- [x] **Bản Pitch cá nhân:** Đầy đủ 2 phiên bản cá nhân từ 2 góc nhìn Product Lead và Growth Lead.
- [x] **Ma trận RACI chuẩn xác:** Liệt kê 6 công việc then chốt, mỗi hàng đảm bảo có **duy nhất 1 người Accountable (A)** và phân định rõ R, C, I.
