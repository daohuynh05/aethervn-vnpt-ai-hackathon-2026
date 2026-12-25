# VNPT AI Hackathon 2026 – "Sovereign Intelligence, NOW!"
## Báo cáo Nghiên cứu Sâu: 28 Đề tài Thực chiến từ Doanh nghiệp & Thị trường

> [!CAUTION]
> **Hạn chót Track 1 (The Dreamer): 26/12/2026.** Hồ sơ Vòng 1 gồm Proposal (`docx` + `slide`) **bắt buộc song ngữ Việt – Anh**. Nếu lọt Top 20 (công bố 29/12), đội chỉ có **4 ngày (29/12 → 02/01/2027)** để hoàn thiện MVP chạy được luồng cốt lõi. Do đó, mọi đề tài dưới đây đều được sàng lọc theo 3 chốt chặn: **(1) Nỗi đau thật gắn với tiền/pháp lý của doanh nghiệp**, **(2) Chưa ai làm hoặc cải thiện ≥ 30% tính năng cốt lõi so với giải pháp hiện hữu (Tiêu chí 3.2)**, và **(3) Dựng được MVP trong 4 ngày bằng hệ sinh thái 10 tài nguyên VNPT AI**.

---

## 0. Tóm tắt Chiến lược Ăn điểm theo Tiêu chí & Hội đồng Giám khảo

| Nhóm tiêu chí Vòng 1 | Điểm | Chiến lược thiết kế đề tài từ thực tế doanh nghiệp |
|---|---|---|
| **1. Tính phù hợp** | **20đ** | Bám vào **áp lực tuân thủ pháp lý mới 2024–2026** hoặc **thất thoát doanh thu/chi phí vận hành đo đếm được** (Mục 1.3 chiếm tới 10đ). |
| **2. Giá trị & Tiềm năng** | **15đ** | Chọn mô hình **B2B / B2B2C / B2G** có người trả tiền rõ ràng, gắn sẵn kênh phân phối của VNPT (VNPT HIS, vnEdu, iGate, VNPT Money) hoặc nhà tài trợ. |
| **3. Đổi mới sáng tạo** | **15đ** | Chỉ rõ tên đối thủ đang có trên thị trường, chỉ ra **điểm mù vận hành** của họ và chứng minh **khác biệt ≥ 30% tính năng cốt lõi**. |
| **4. Phương pháp AI** | **25đ** | Phối hợp **tổ hợp 3–4 API VNPT AI** (đa phương thức: Giọng nói + Văn bản/OCR + Khuôn mặt/Camera/Robot + Mạng xã hội/Adaptive UX) thay vì chỉ bọc 1 LLM đơn lẻ. |
| **5. Thiết kế & Kiến trúc** | **15đ** | Tách bạch kiến trúc tổng thể khi thương mại hóa và **phạm vi MVP 4 ngày** (1 luồng End-to-End mượt, có Human-in-the-loop). |
| **6. Khả thi & Rủi ro** | **10đ** | Có phương án dữ liệu sạch/giả lập sát thực tế, xử lý ẩn danh tuân thủ **Nghị định 13/2023/NĐ-CP** và kiểm soát ảo giác (Hallucination) bằng trích dẫn nguồn gốc. |

```mermaid
flowchart LR
    subgraph Input["Đầu vào đa kênh tại Doanh nghiệp"]
        A1["Giấy tờ / PDF / Hóa đơn / HSMT"]
        A2["Cuộc gọi / Ghi âm tư vấn"]
        A3["Video quầy / Luồng Camera / Kiosk"]
        A4["Tín hiệu MXH / Phản hồi khách hàng"]
    end
    subgraph VNPT["Tổ hợp 10 Tài nguyên VNPT AI"]
        B1["SmartReader + VNPT eKYC"]
        B2["SmartVoice (STT / TTS / Summary)"]
        B3["Camera AI + SmartVision + vnFace"]
        B4["vnSocial + SmartUX"]
        B5["SmartBot (LLM + RAG Pháp lý/SOP)"]
        B6["GenAI ROBOT SDK"]
    end
    subgraph Output["Đầu ra Nghiệp vụ (Có Con người Phê duyệt)"]
        C1["Đối soát chéo & Chấm điểm rủi ro"]
        C2["Dự thảo Tờ trình / Giải trình có trích dẫn trang gốc"]
        C3["Can thiệp tức thì (Robot / Cảnh báo OTT / Đổi UI)"]
    end
    A1 --> B1 --> B5
    A2 --> B2 --> B5
    A3 --> B3 --> B5
    A4 --> B4 --> B5
    B5 --> C1 & C2
    B5 --> B6 --> C3
```

> [!NOTE]
> **Góc nhìn Giám khảo & Nhà tài trợ:** Hội đồng giám khảo có lãnh đạo cấp cao từ **VNPT & VNPT AI**, **MoMo (Head of AI Lab)**, **G-AsiaPacific Vietnam (CTO & Senior SA – Đối tác cấp cao AWS)**, **NVIDIA**, **VinSmart Future**, **Uber** và **ĐH Kinh tế Quốc dân (NEU)**. Các đề tài giải quyết trực diện bài toán thực chiến của Fintech/Thanh toán, Cloud/Đấu thầu B2B, Viễn thông/Điểm giao dịch và Y tế/Giáo dục quy mô lớn sẽ tạo sự đồng cảm rất mạnh khi phản biện.

**Ký hiệu mức độ cạnh tranh trên thị trường:**
- 🟢 **Khoảng trống lớn:** Thị trường Việt Nam gần như chưa có sản phẩm thương mại đóng gói chuyên biệt.
- 🟡 **Đã có người làm phần cơ bản:** Có sản phẩm trên thị trường nhưng lộ rõ điểm khuyết lớn để cải thiện ≥ 30%.
- 🔴 **Vùng đỏ bão hòa:** Đã có nhiều bên làm tốt hoặc trùng ý tưởng quán quân mùa trước — **tuyệt đối tránh**.

---

## CHỦ ĐỀ 01: BFSI (Ngân hàng – Tài chính – Bảo hiểm – Fintech)

### 1.1 🟢🟡 BancaGuard: AI hậu kiểm 100% ghi âm/ghi hình tư vấn bảo hiểm qua ngân hàng (Thông tư 67) ⭐
- **Nỗi đau doanh nghiệp:** Theo **Thông tư 67/2023/TT-BTC**, tư vấn bảo hiểm liên kết đầu tư bắt buộc ghi âm/ghi hình và làm rõ: sản phẩm là bảo hiểm (không phải tiết kiệm), rủi ro đầu tư, các khoản phí khấu trừ, quyền cân nhắc 21 ngày; đồng thời Luật Các TCTD 2024 nghiêm cấm gắn bảo hiểm không bắt buộc với việc cấp tín dụng. Hiện phòng QA ngân hàng/bảo hiểm chỉ nghe ngẫu nhiên được 1–5% số cuộc tư vấn.
- **Thị trường đã có:** **FPT AI Enhance**, **Viettel AI** chấm QA tổng đài chăm sóc khách hàng chung; quốc tế có *Observe.AI, CallMiner*. Chưa có giải pháp đóng gói riêng cho kiểm toán video + âm thanh tư vấn Bancassurance tại quầy theo TT67.
- **Điểm cải thiện đột phá (≥ 30%):**
  1. **Đối chiếu chéo Lời nói ↔ Hợp đồng giấy:** Dùng `SmartVoice` chuyển lời tư vấn thành văn bản rồi đối chiếu với bảng minh họa quyền lợi/hợp đồng bóc tách qua `SmartReader` để bắt lỗi "nói một đằng, hợp đồng ghi một nẻo" (cam kết lãi suất ngầm).
  2. **Xác thực khách hàng thật trong video tư vấn:** Dùng `VNPT eKYC` (Compare Face + Liveness) xác nhận người ngồi nghe tư vấn đúng là chủ hợp đồng.
  3. **Đo mức độ hiểu thực chất của khách:** Phân tích xem khách hàng có thực sự xác nhận hiểu rủi ro hay chỉ bị dẫn dắt gật đầu/nói "vâng" máy móc, kèm cảnh báo nếu ngày ký nằm sát thời điểm giải ngân khoản vay.
- **Tài nguyên VNPT AI:** `SmartVoice` + `SmartReader` + `VNPT eKYC` + `SmartBot`.

### 1.2 🟡 SME CreditMemo Copilot: Tự động đối soát chứng từ & soạn tờ trình tín dụng Hộ kinh doanh
- **Nỗi đau doanh nghiệp:** Hàng triệu hộ kinh doanh chuyển từ thuế khoán sang kê khai và dùng hóa đơn điện tử năm 2025–2026 tạo ra nguồn dữ liệu lớn, nhưng Chuyên viên Quan hệ khách hàng (RM) vẫn mất 3–5 giờ gõ tay một tờ trình cấp tín dụng và cộng nhầm dòng tiền giữa sao kê, sổ ghi chép, hóa đơn và tài sản bảo đảm.
- **Thị trường đã có:** Chấm điểm tín dụng thay thế (*Trusting Social, Kalapa*), hệ thống khởi tạo khoản vay LOS nội bộ. Chưa có Copilot đọc bộ hồ sơ thô tiếng Việt để đối chiếu chéo và sinh nháp tờ trình chuẩn mẫu ngân hàng.
- **Điểm cải thiện đột phá (≥ 30%):** Bóc tách toàn bộ CCCD, ĐKKD hộ kinh doanh, Sổ đỏ, Sao kê (`SmartReader` + `eKYC`), tự động bắt lệch thông tin pháp lý/dòng tiền, kết hợp quét uy tín điểm bán/phản hồi khách hàng trên mạng xã hội (`vnSocial`) làm tín hiệu thẩm định mềm (Soft-signal) và xuất tờ trình nháp kèm bảng tính khả năng trả nợ (DSCR).
- **Tài nguyên VNPT AI:** `VNPT eKYC` + `SmartReader` + `SmartBot` + `vnSocial`.

### 1.3 🟡🟢 `[MỚI - THỰC TẾ FINTECH/NGÂN HÀNG]` MerchantShield KYB: Thẩm định thực địa ảo & Chống rửa tiền/rút khống qua Đơn vị chấp nhận thanh toán (QR/POS) ⭐
- **Nỗi đau doanh nghiệp:** Ngân hàng thanh toán (Acquiring Bank) và trung gian thanh toán/ví điện tử (như MoMo, VNPT Money, ZaloPay...) chịu áp lực tuân thủ cực lớn từ **Nghị định 52/2024/NĐ-CP** và các thông tư mới của NHNN về quản lý Đơn vị chấp nhận thanh toán (ĐVCNTT / Merchant). Tội phạm lập hàng loạt "hộ kinh doanh ma" để mở mã QR/SoftPOS phục vụ rửa tiền cờ bạc, luân chuyển tiền lừa đảo hoặc chạy quảng cáo *"đáo hạn, rút tiền mặt thẻ tín dụng phí 1,5%"* tràn lan trên mạng xã hội. Cử nhân viên đi thẩm định thực địa từng quán tạp hóa là quá đắt, còn duyệt online truyền thống thì lọt lưới.
- **Thị trường đã có:** **FPT.AI eKYB** (OCR giấy phép ĐKKD + eKYC người đại diện + quét danh sách đen AML/PEPs); quốc tế có *Sumsub KYB, Stripe Radar*.
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** FPT.AI eKYB mới kiểm tra *giấy tờ pháp lý*, chưa kiểm tra được *hoạt động kinh doanh vật lý có thật hay không* và *biến tướng sau khi mở mã*:
  1. **Thẩm định cửa hàng vật lý qua video quay thực tế (Visual Storefront KYB):** Chủ quán quay 1 video 20 giây liên tục từ biển hiệu ngoài đường vào quầy hàng bên trong kèm khuôn mặt chủ hộ (`VNPT eKYC` Liveness + `SmartReader` đọc biển hiệu/số nhà + `SmartVision`/VLM đối chiếu hàng hóa trưng bày có khớp mã ngành nghề MCC đăng ký không, phát hiện nhiều hồ sơ dùng chung một mặt bằng dàn dựng).
  2. **Radar hậu kiểm biến tướng trên MXH (`vnSocial`):** Tự động rà quét các bài đăng, bình luận, hội nhóm quảng cáo "rút tiền thẻ tín dụng / thuê cổng thanh toán" có trùng SĐT, tên thương hiệu hoặc địa chỉ Merchant để cảnh báo bộ phận Risk khóa mã kịp thời.
- **Tài nguyên VNPT AI:** `VNPT eKYC` + `SmartReader` + `SmartVision` + `vnSocial` + `SmartBot`.

### 1.4 🟡🟢 `[MỚI - THỰC TẾ TÀI CHÍNH TIÊU DÙNG]` CollectSafe & EarlyCure: Kiểm soát tuân thủ thu hồi nợ (Thông tư 18) kết hợp Cổng tự cơ cấu nợ sớm thích ứng hành vi
- **Nỗi đau doanh nghiệp:** Các công ty tài chính tiêu dùng và ngân hàng bán lẻ đứng giữa "hai làn đạn": nếu nhân viên nhắc nợ vượt quá 5 cuộc/ngày, gọi ngoài 07:00–21:00, nhắc nợ người thân hoặc dùng lời lẽ đe dọa (vi phạm **Thông tư 18/2019/TT-NHNN** & **NĐ 13/2023**) sẽ bị phạt nặng và tẩy chay; nhưng nếu chỉ dùng callbot nhắc nợ cứng nhắc thì tỷ lệ thu hồi rất thấp, trong khi trên MXH nở rộ các "hội nhóm dạy bùng nợ".
- **Thị trường đã có:** **FPT AI Enhance / Viettel AI** (chấm QA tổng đài sau cuộc gọi), Callbot nhắc nợ tự động một chiều.
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Các giải pháp hiện tại tách rời *kiểm soát tuân thủ* với *hỗ trợ khách hàng trả nợ*:
  1. **Bóc tách thiện chí & cam kết trả nợ (Promise-to-Pay Intelligence):** `SmartVoice` không chỉ bắt lỗi vi phạm TT18 của nhân viên 100% cuộc gọi mà còn phân loại khách hàng thành 2 nhóm: *Khó khăn dòng tiền thật sự (mất việc, ốm đau)* vs *Cố tình chây ỳ*.
  2. **Cổng tự phục hồi nợ sớm (Adaptive Self-Cure Portal với `SmartUX`):** Với khách thiện chí nhưng ngại nghe điện thoại thúc ép, hệ thống gửi link cổng tự thương lượng; **`SmartUX`** tự động đổi giao diện thân thiện, giảm áp lực tâm lý, hiển thị phương án chia nhỏ kỳ thanh toán/giãn lịch cá nhân hóa theo hành vi tương tác giúp tăng tỷ lệ tự trả mà không tốn nhân sự gọi đòi.
  3. **Cảnh báo làn sóng "rủ nhau bùng nợ" (`vnSocial`):** Đo lường xu hướng thảo luận tiêu cực/hội nhóm bùng nợ liên quan đến thương hiệu để khối Quản trị rủi ro siết điều kiện thẩm định vùng nóng.
- **Tài nguyên VNPT AI:** `SmartVoice` + `SmartUX` + `SmartBot` + `vnSocial`.

### 1.5 🟡🟢 `[MỚI - THỰC TẾ BẢO HIỂM PHI NHÂN THỌ]` AutoQuote Audit: AI kiểm toán báo giá sửa chữa Gara & chống trục lợi bảo hiểm xe cơ giới
- **Nỗi đau doanh nghiệp:** Bảo hiểm xe cơ giới đạt quy mô doanh thu hàng chục nghìn tỷ đồng nhưng biên lợi nhuận mỏng vì thất thoát ở khâu **duyệt báo giá Gara**: vết móp nhẹ có thể gò sơn nhưng gara báo thay mới hoàn toàn, kê chênh giá phụ tùng OEM/aftermarket hoặc cộng dồn giờ công. Giám định viên mất nhiều ngày dò bảng báo giá Excel/giấy thủ công khiến xe khách bị "giam" lâu tại xưởng.
- **Thị trường đã có:** **FPT.AI CarDamage** (chuyên nhận diện vết trầy xước trên ảnh chụp 2D), phần mềm quản lý xưởng **VC Garage, carCRM**, hệ sinh thái bảo hiểm **Tasco / Bảo Việt**.
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Nhận diện ảnh vết xước 2D chưa giải được bài toán cốt lõi là **kiểm toán tiền trên bảng báo giá đa định dạng của hàng nghìn gara độc lập**:
  1. **Đối chiếu Tam giác (Lời khai tài xế + Ảnh tổn thất + Báo giá Gara):** `SmartVoice` ghi nhận lời khai ghi âm hiện trường của chủ xe → `SmartReader` bóc tách phiếu báo giá chụp ảnh/PDF từ mọi gara nhỏ lẻ (tên phụ tùng, mã part, đơn giá, tiền công) → `SmartBot` RAG đối chiếu với CSDL giá phụ tùng chuẩn theo dòng xe/số VIN và định mức gò-sơn-thay mới của hãng.
  2. Tự động gắn cờ đỏ các hạng mục kê giá vượt trần hoặc bất hợp lý với cơ chế va chạm, rút thời gian duyệt bảo lãnh sửa chữa từ 3 ngày xuống 10 phút.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartVoice` + `SmartBot` + `VNPT eKYC`.

### 🔴 Các hướng BFSI nên tránh (Đã đông đối thủ)
- Chatbot / Callbot CSKH ngân hàng chung chung (Quán quân Track 1 mùa 2025 là **Pine AI** đã làm hướng AI Agent giọng nói cho CSKH).
- Kiểm tra chứng từ L/C xuất nhập khẩu UCP 600 thuần túy (Thị trường đã có nền tảng chuyên sâu **LCFlow AI – `lcflow.ai`** và hệ thống Trade Finance của Finastra/Surecomp).
- Chatbot nhận ảnh chụp màn hình kiểm tra tin nhắn lừa đảo cho cá nhân (Đã có OA **Chống Lừa Đảo** trên Zalo/Telegram và app **nTrust**).

---

## CHỦ ĐỀ 02: Y TẾ (Bệnh viện – Phòng khám – Dược lâm sàng)

### 2.1 🟡🟢 Trợ lý chống xuất toán BHYT dựa trên bằng chứng lâm sàng trong bệnh án ⭐
- **Nỗi đau bệnh viện:** Nhiều bệnh viện bị BHXH treo hoặc xuất toán hàng tỷ đồng vì dữ liệu XML (QĐ 130) kê thuốc/dịch vụ có điều kiện thanh toán (theo TT 20/2022/TT-BYT) nhưng trong hồ sơ bệnh án thiếu xét nghiệm/chỉ số lâm sàng chứng minh, hoặc bác sĩ mất hàng tuần viết công văn giải trình thủ công.
- **Thị trường đã có:** **xuattoan.vn, tt06byt.com (MediAudit AI), hosodientu.vn** và bộ kiểm quy tắc XML trong HIS. Các công cụ này chủ yếu kiểm tra **rule cứng trên file XML**.
- **Điểm cải thiện đột phá (≥ 30%):** Đọc sâu vào **bằng chứng phi cấu trúc trên phiếu xét nghiệm, kết quả chẩn đoán hình ảnh, tờ điều trị scan** bằng `SmartReader` để đối chiếu ngữ nghĩa với điều kiện thanh toán của từng hoạt chất (`SmartBot` RAG), cảnh báo ngay khi thiếu bằng chứng và **tự động soạn dự thảo công văn giải trình bảo vệ chi phí hợp lệ** có đính kèm trích dẫn thông tư + trang bệnh án.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot` + `SmartVoice`.

### 2.2 🟢 Callbot lâm sàng theo dõi biến chứng sớm sau xuất viện cho bệnh nhân mạn tính & hậu phẫu
- **Thị trường đã có:** Quốc tế có *Hippocratic AI, Memora Health*; tại VN mới phổ biến callbot nhắc lịch tái khám hành chính.
- **Điểm cải thiện đột phá (≥ 30%):** Hỏi thăm triệu chứng theo **cây quyết định lâm sàng** (suy tim, đái tháo đường, sau mổ) bằng giọng nói thân thiện với người lớn tuổi (`SmartVoice`), tự động bắt **dấu hiệu cờ đỏ (Red-flag symptoms)** để nối máy khẩn cho điều dưỡng trực và gửi tóm tắt tình trạng qua OTT (`vnFace`) cho người nhà chăm sóc.
- **Tài nguyên VNPT AI:** `SmartVoice` + `SmartBot` + `vnFace` (OTT).

### 2.3 🟢 `[MỚI - THỰC TẾ KINH DOANH BỆNH VIỆN]` CorpMed B2B: Nền tảng điều phối Khám sức khỏe định kỳ doanh nghiệp, phân loại sức khỏe & tầm soát bệnh nghề nghiệp ⭐
- **Nỗi đau thực tế của Bệnh viện & Doanh nghiệp:** Luật An toàn, vệ sinh lao động bắt buộc mọi doanh nghiệp khám sức khỏe định kỳ ≥ 1 lần/năm (6 tháng/lần với nghề độc hại). Đây là mảng doanh thu B2B khổng lồ của các chuỗi y tế (Medlatec, Thu Cúc, Hoàn Mỹ, Tâm Anh, BV đa khoa tỉnh), nhưng vận hành thực tế cực kỳ thủ công:
  1. Khám lưu động tại Khu công nghiệp cho 3.000 công nhân dễ ùn tắc, nhầm danh tính/ống mẫu.
  2. Bác sĩ kiệt sức ngồi đọc hàng nghìn bộ xét nghiệm/X-quang/thính lực để ghi kết luận phân loại sức khỏe Loại I–V (**Thông tư 32/2023/TT-BYT**) và lập hồ sơ bệnh nghề nghiệp cho phòng Nhân sự.
  3. **Bệnh viện đánh rơi ~75% cơ hội chuyển đổi khám chuyên khoa** vì công nhân nhận sổ khám giấy có chỉ số bất thường (gan nhiễm mỡ, nhân giáp, tăng huyết áp, giảm thính lực) nhưng không hiểu mức độ nguy hiểm nên cất vào ngăn kéo.
- **Thị trường đã có:** Phần mềm HIS/LIS nhập liệu xét nghiệm và app trả kết quả cá nhân. **Chưa có nền tảng AI khép kín B2B2E tối ưu đồng thời vận hành khám đoàn, báo cáo sức khỏe nghề nghiệp cho HR và chuyển đổi tái khám.**
- **Điểm cải thiện đột phá (≥ 30%):**
  1. **Check-in khám lưu động 2 giây (`vnFace` / `VNPT eKYC`):** Định danh công nhân tại dây chuyền lấy mẫu, chống khám hộ và nhầm mã bệnh phẩm.
  2. **Tổng hợp đa phiếu & Gợi ý phân loại Loại I–V (`SmartReader` + `SmartBot`):** Tự động gom kết quả từ các máy đo rời (thính lực, hô hấp ký, siêu âm, máu), đối chiếu chuẩn TT 32/2023 để gợi ý phân loại sức khỏe và khoanh vùng ca nghi ngờ bệnh nghề nghiệp cho bác sĩ ký duyệt nhanh gấp 5 lần.
  3. **Báo cáo Heatmap sức khỏe ẩn danh theo phân xưởng cho Doanh nghiệp:** Giúp HR/ATVSLĐ thấy ngay "Xưởng Sơn có tỷ lệ bất thường hô hấp cao gấp 3 lần" mà tuyệt đối không lộ bệnh án nhạy cảm của cá nhân (tuân thủ NĐ 13/2023).
  4. **Trợ lý giọng nói giải thích kết quả & đặt lịch tái khám (`SmartVoice` + OTT):** Gửi bản tóm tắt dễ hiểu kèm giọng đọc tư vấn cá nhân hóa cho từng công nhân có chỉ số bất thường, tăng mạnh tỷ lệ quay lại điều trị tại viện.
- **Tài nguyên VNPT AI:** `vnFace` + `VNPT eKYC` + `SmartReader` + `SmartBot` + `SmartVoice`.

### 2.4 🟡🟢 `[MỚI - THỰC TẾ DƯỢC LÂM SÀNG]` MedRec Gate: Trạm đối soát "túi thuốc đang uống" đầu vào chống trùng hoạt chất & tai biến tiền phẫu
- **Nỗi đau bệnh viện:** Tại khoa Khám bệnh hoặc trước nhập viện phẫu thuật, bệnh nhân cao tuổi thường mang theo cả túi nilon đựng 3–5 toa thuốc cũ của nhiều phòng khám/bệnh viện khác nhau cùng vỉ thuốc lẻ và thực phẩm chức năng. Với 3–5 phút/ca khám, bác sĩ không thể tra cứu hết tên thương mại của hàng chục biệt dược ngoại viện, dẫn đến nguy cơ **kê trùng hoạt chất gây quá liều** hoặc **bỏ sót thuốc chống đông/kháng kết tập tiểu cầu** khiến ca mổ phải hoãn vào phút chót.
- **Thị trường đã có:** Cảnh báo tương tác thuốc trong HIS (**MyHospital**, CDSS nội viện — chỉ kiểm được các thuốc kê *bên trong* bệnh viện đó); các app B2C quét 1 toa lẻ (*Pres.AI*).
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Thiết kế chuyên cho **bàn điều dưỡng tiếp đón / khám tiền mê**: chụp 1 lượt toàn bộ toa giấy cũ và mặt sau vỉ thuốc (`SmartReader`) + ghi âm 30 giây bệnh nhân kể cách uống thực tế ở nhà (`SmartVoice` STT — phát hiện trường hợp bệnh nhân tự ý uống gấp đôi hoặc bỏ thuốc) → `SmartBot` quy đổi mọi biệt dược về hoạt chất gốc theo *Dược thư Quốc gia & QĐ 5948/QĐ-BYT*, cảnh báo trùng hoạt chất chéo viện, tương tác nghiêm trọng và danh mục thuốc phải ngưng trước mổ đẩy thẳng lên màn hình bác sĩ.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartVoice` + `SmartBot`.

### 2.5 🟢 `[MỚI - THỰC TẾ QUẢN TRỊ BỆNH VIỆN]` Hospital Pulse 83: Trợ lý Quản lý chất lượng bệnh viện đa kênh & Cảnh báo sớm khủng hoảng truyền thông y tế
- **Nỗi đau bệnh viện:** Ban Giám đốc và Phòng Quản lý chất lượng (QLCL) bệnh viện luôn bị động trước các vụ khủng hoảng mạng xã hội (người nhà quay clip phàn nàn quy trình cấp cứu, thu viện phí, thái độ điều dưỡng đăng lên Facebook/TikTok), trong khi hòm thư góp ý giấy, đường dây nóng và đánh giá theo **Bộ 83 tiêu chí chất lượng bệnh viện của Bộ Y tế** bị xử lý chậm hàng tuần.
- **Thị trường đã có:** Biểu mẫu khảo sát hài lòng điện tử tĩnh; dịch vụ Social Listening tổng quát giá cao dành cho nhãn hàng tiêu dùng.
- **Điểm cải thiện đột phá (≥ 30%):** Hợp nhất 3 luồng phản hồi thời gian thực: **`vnSocial`** (quét bài đăng/bình luận tiêu cực nhắc tới bệnh viện trên MXH) + **`SmartVoice`** (bóc băng & đo cảm xúc bức xúc từ cuộc gọi đường dây nóng bệnh viện) + **`SmartReader`** (OCR phiếu khảo sát viết tay) → tự động ánh xạ từng sự việc vào đúng tiểu mục trong **83 tiêu chí chất lượng Bộ Y tế**, cảnh báo đỏ cho trực lãnh đạo xử lý ngay trong "giờ vàng" và tự gợi ý kế hoạch khắc phục (CAPA).
- **Tài nguyên VNPT AI:** `vnSocial` + `SmartVoice` + `SmartReader` + `SmartBot`.

### 🔴 Các hướng Y tế nên tránh
- AI Scribe nghe bác sĩ khám tự ghi bệnh án SOAP đơn thuần (Đã có **MedAgents AI Scribe, MyHospital**, dự án thử nghiệm tại BV Uông Bí, RMIT).
- Gợi ý mã ICD-10 đơn thuần (Đã tích hợp sẵn trong nhiều phần mềm HIS).
- Robot lễ tân dẫn đường sảnh bệnh viện đơn thuần (BV Nhân dân Gia Định, Tâm Anh, Thống Nhất đã triển khai).

---

## CHỦ ĐỀ 03: GIÁO DỤC & ĐÀO TẠO DOANH NGHIỆP (EdTech & L&D)

### 3.1 🟢 "Đọc cùng AI": Đánh giá độ lưu loát đọc tiếng Việt tiểu học (lớp 1–3 & học sinh dân tộc thiểu số) ⭐
- **Thị trường đã có:** Quốc tế có *Microsoft Reading Progress, Amira Learning, Google Read Along*; trong nước chủ yếu là app chấm phát âm tiếng Anh (*ELSA, Palfish*) hoặc app tập nói từ đơn cho trẻ nhỏ (*Lalasay, KidsUP*). Thiếu công cụ B2G/B2B2C cho giáo viên tiểu học đo chuẩn **số tiếng đọc đúng/phút (WCPM)** và thống kê lỗi âm/vần cả lớp theo SGK.
- **Điểm cải thiện đột phá:** Dùng kỹ thuật căn chỉnh theo văn bản SGK đã biết trước (Forced Alignment) kết hợp `SmartVoice` để giảm sai số giọng trẻ em, lên biểu đồ lỗi phương ngữ/âm vần của cả lớp cho giáo viên và gửi bài luyện đọc về OTT phụ huynh (tích hợp hệ sinh thái **vnEdu**).
- **Tài nguyên VNPT AI:** `SmartVoice` + `SmartBot` + `vnFace` (OTT).

### 3.2 🟢 SafeBus Edu: Hệ thống vòng kín chống bỏ quên học sinh trên xe đưa đón
- **Điểm cải thiện đột phá:** Kết hợp điểm danh khuôn mặt lúc lên/xuống xe (`vnFace` đối soát sĩ số chênh lệch tức thời + báo OTT phụ huynh) với lớp quét người còn sót trong khoang xe sau khi tắt máy (`SmartVision` / `Camera AI`) kèm quy trình cảnh báo đa cấp nếu tài xế không xác nhận kiểm tra cuối xe.
- **Tài nguyên VNPT AI:** `vnFace` + `SmartVision` + `Camera AI`.

### 3.3 🟡 Chấm tự luận viết tay bám theo Ma trận đặc tả đề & Độ tin cậy kép
- **Thị trường đã có:** **Azota** đã có tính năng "Chấm tự luận bằng AI" qua ảnh chụp theo prompt giáo viên nhập.
- **Điểm cải thiện:** Tự động sinh rubric từ **Bản đặc tả đề kiểm tra (CV 7991/BGDĐT)**, khoanh vùng tọa độ câu chữ trên bài giấy làm căn cứ cộng/trừ điểm và gắn cờ các bài chữ khó đọc/lập luận lạ để giáo viên phúc tra thay vì chấm mù 100%.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot`.

### 3.4 🟢 `[MỚI - NỖI ĐAU SỐ 1 ĐẠI HỌC 2026]` VivaVerify AI: Vấn đáp tự động 5 phút xác thực năng lực thật từ chính bài nộp (Chống nộp bài ChatGPT & học hộ) ⭐
- **Nỗi đau thực tế của Trường Đại học / Cao đẳng / Tổ chức cấp chứng chỉ:** Năm 2025–2026, 100% trường đại học đau đầu vì sinh viên dùng ChatGPT/Claude làm trọn gói tiểu luận, báo cáo đồ án, bài tập lớn. Các phần mềm phát hiện văn bản AI (AI Detector) hoàn toàn thất bại trên tiếng Việt vì tỷ lệ báo oan cao và sinh viên dễ lách bằng prompt biên tập lại. Cách duy nhất để biết sinh viên có hiểu bài thật hay không là **hỏi vấn đáp (Oral Viva)**, nhưng 1 giảng viên dạy 4 lớp (200 sinh viên) không thể bỏ ra 50 giờ ngồi hỏi từng người.
- **Thị trường đã có:** Kiểm tra đạo văn sao chép (*Turnitin, DoIT/Kiểm Tài Liệu*), giám sát thi trắc nghiệm qua webcam (*Azota, EduNext*). **Chưa có nền tảng AI Oral Viva tiếng Việt tự động sinh câu hỏi phản biện từ chính bài làm của từng sinh viên kèm định danh chống thi hộ.**
- **Điểm cải thiện đột phá (≥ 30%):** Không cấm sinh viên dùng AI tham khảo, mà **kiểm chứng năng lực làm chủ thực sự**:
  1. **Chống thi hộ tuyệt đối (`VNPT eKYC` / `vnFace`):** Xác thực khuôn mặt sinh viên với thẻ SV/CCCD và kiểm tra Liveness liên tục trong 5 phút vấn đáp.
  2. **Hỏi xoáy vào chính bài vừa nộp (`SmartReader` + `SmartBot`):** Ngay khi sinh viên nộp file PDF/ảnh bài làm, AI đọc hiểu các luận điểm, số liệu, đoạn code/thiết kế riêng trong bài đó để sinh 3–5 câu hỏi "Tại sao" và "Điều gì xảy ra nếu thay đổi giả định X?".
  3. **Hội thoại giọng nói thời gian thực (`SmartVoice` TTS & STT):** AI đặt câu hỏi bằng giọng nói tự nhiên, đo thời gian phản xạ và độ sâu giải thích của sinh viên, tự động hỏi vặn lại (follow-up) nếu câu trả lời chung chung, sau đó xuất **Báo cáo xác thực năng lực + Audio highlight** để giảng viên chấm điểm quá trình cực nhanh.
- **Tài nguyên VNPT AI:** `VNPT eKYC` + `SmartReader` + `SmartBot` + `SmartVoice`.

### 3.5 🟡🟢 `[MỚI - THỰC TẾ ĐÀO TẠO DOANH NGHIỆP & TRƯỜNG NGHỀ]` SkillForge Roleplay: Phòng sát hạch giả lập "Khách hàng / Bệnh nhân khó tính" theo SOP doanh nghiệp
- **Nỗi đau doanh nghiệp & trường nghề:** Các chuỗi bán lẻ, ngân hàng, bảo hiểm, viễn thông (tuyển mới hàng nghìn giao dịch viên/tư vấn viên mỗi quý) và các trường Y (thi hỏi bệnh OSCE), Sư phạm, Du lịch mất chi phí rất lớn để tổ chức đóng vai (roleplay) 1-1. Học qua video e-Learning truyền thống thì nhân viên thuộc lý thuyết nhưng ra quầy gặp khách nóng nảy hoặc bắt bẻ là lúng túng, nói sai quy trình.
- **Thị trường đã có:** Quốc tế có *Second Nature, PitchMonster, Quotain*; tại VN các doanh nghiệp lớn mới dừng ở LMS trắc nghiệm hoặc tự viết prompt ChatGPT lẻ tẻ chưa gắn giọng nói tiếng Việt và bộ chấm SOP chuẩn.
- **Điểm cải thiện đột phá (≥ 30%):** Doanh nghiệp chỉ cần tải tài liệu sản phẩm/quy trình xử lý khiếu nại lên (`SmartReader`) → hệ thống tự tạo các **"Persona AI giọng Việt đa vùng miền, đa cảm xúc"** (`SmartVoice` + `SmartBot`: khách đòi hủy dịch vụ, khách so sánh giá đối thủ, bệnh nhân lo lắng) → chấm điểm tự động theo ma trận SOP (tốc độ nói, sự đồng cảm, điều khoản bắt buộc phải nêu, từ cấm kỵ) và tự động điều chỉnh bài tập khó dần trên giao diện học tập cá nhân hóa (`SmartUX`).
- **Tài nguyên VNPT AI:** `SmartVoice` + `SmartBot` + `SmartReader` + `SmartUX`.

### 3.6 🟡 `[MỚI - THỰC TẾ QUẢN LÝ NHÀ TRƯỜNG]` MealGuard Edu: Đối soát Tam giác "Sĩ số khuôn mặt – Hóa đơn thực phẩm – Khay ăn thực tế" minh bạch bán trú
- **Nỗi đau nhà trường & phụ huynh:** Các vụ bê bối cắt xén khẩu phần ăn bán trú và thực phẩm kém chất lượng gây phẫn nộ xã hội, làm mất uy tín nhà trường và Sở GD&ĐT.
- **Thị trường đã có:** **HanoiCheck** (Hà Nội) đã số hóa hồ sơ nhà cung cấp, cập nhật hóa đơn và lắp camera bếp ăn; một số hãng Camera AI (*Neotech*) nhận diện đồng phục/khẩu trang nhân viên bếp.
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Các hệ thống hiện có lưu hóa đơn và camera **tách rời khỏi dữ liệu điểm danh học sinh có mặt thực tế trong ngày**, vẫn để lọt kẽ hở kê lệch số suất hoặc nhập thiếu định lượng. MealGuard khóa chặt vòng đối soát tự động: **Sĩ số học sinh check-in thực tế sáng hôm đó (`vnFace`)** × Định mức dinh dưỡng chuẩn ↔ **Khối lượng nguyên liệu bóc tách từ hóa đơn/giấy kiểm dịch đầu ngày (`SmartReader`)** + Giám sát đeo khẩu trang/vệ sinh khu chia suất (`VNPT eKYC` Mask face & `Camera AI`), tự động gửi bản tin đối soát minh bạch về OTT phụ huynh (`vnFace` OTT).
- **Tài nguyên VNPT AI:** `vnFace` + `SmartReader` + `VNPT eKYC` + `Camera AI` + `SmartBot`.

---

## CHỦ ĐỀ 04: HÀNH CHÍNH CÔNG & CHÍNH QUYỀN SỐ (Mô hình 2 cấp)

### 4.1 🟡🟢 Tiền kiểm hồ sơ TTHC tới mức từng giấy tờ & chuẩn hóa địa giới mới trước khi nộp ⭐
- **Thị trường đã có:** Trợ lý ảo trên VNeID, chatbot dịch vụ công các tỉnh (chủ yếu hỏi đáp danh mục giấy tờ cần nộp); các web đổi địa chỉ cũ → mới (*diachimoi.net, vietnamwards.com*) hoạt động rời rạc.
- **Điểm cải thiện đột phá (≥ 30%):** Đọc trực tiếp từng file ảnh/PDF người dân tải lên (`SmartReader` + `VNPT eKYC`) để kiểm tra đủ thành phần, còn hạn, khớp chéo họ tên/số định danh/thửa đất, tự động chuẩn hóa địa chỉ cũ sang đơn vị hành chính 2 cấp mới và hỗ trợ giao diện giọng nói dễ dùng cho người cao tuổi (`SmartVoice` + `SmartUX`).
- **Tài nguyên VNPT AI:** `SmartReader` + `VNPT eKYC` + `SmartBot` + `SmartVoice` + `SmartUX`.

### 4.2 🟡 Điều phối phản ánh kiến nghị 2 cấp (Xã – Tỉnh) kết hợp bắt điểm nóng từ mạng xã hội
- **Thị trường đã có:** Tổng đài 1022, iHanoi, Hue-S (chờ dân gửi phản ánh vào app mới phân luồng).
- **Điểm cải thiện đột phá (≥ 30%):** Chủ động phát hiện điểm nóng dân sinh trên MXH địa phương trước khi bùng thành khiếu kiện đông người (`vnSocial`), tự phân định chính xác thẩm quyền Xã/Phường hay Sở/Tỉnh theo quy định phân cấp mới và dự thảo văn bản trả lời có trích dẫn căn cứ pháp luật (`SmartBot`).
- **Tài nguyên VNPT AI:** `vnSocial` + `SmartBot` + `SmartReader` + `SmartVoice`.

### 4.3 🟡🟢 `[MỚI - CHIẾN DỊCH CẤP BÁCH 2025-2026]` ArchiveFlow 2025: AI chỉnh lý, phân loại bảo quản & tự động che dữ liệu cá nhân cho núi hồ sơ bàn giao sau sáp nhập tỉnh – bỏ cấp huyện ⭐
- **Nỗi đau thực tế tại tất cả các tỉnh thành:** Sau khi kết thúc hoạt động cấp huyện và sáp nhập đơn vị hành chính cùng hiệu lực của **Luật Lưu trữ 2024** và **Thông tư 05, 06/2025/TT-BNV**, hàng chục nghìn mét khối hồ sơ giấy (đất đai, quy hoạch, tài chính, nội vụ) từ các huyện/xã cũ được niêm phong bàn giao về tỉnh và xã mới. Nếu chỉ thuê scan thông thường sẽ tạo ra hàng triệu file PDF "rác số" không tìm kiếm được; còn cán bộ lưu trữ nhập phiếu tin thủ công thì mất nhiều năm, chưa kể rủi ro lộ CCCD/thông tin đời tư (vi phạm NĐ 13/2023) khi chia sẻ liên ngành.
- **Thị trường đã có:** Dịch vụ số hóa & OCR tài liệu của **FSI (D-IONE)**, phần mềm lưu trữ số của **MISA, FPT**.
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Giải quyết trọn gói **3 bài toán nghiệp vụ đặc thù hậu sáp nhập** mà OCR truyền thống bỏ trống:
  1. **Tự động lập mục lục & gợi ý Thời hạn bảo quản theo Luật Lưu trữ 2024:** `SmartReader` + `SmartBot` đọc văn bản cũ, trích xuất đủ trường metadata chuẩn Thông tư 05/2025/TT-BNV và phân loại hồ sơ *Bảo quản vĩnh viễn* vs *Bảo quản có thời hạn*.
  2. **Đồ thị nối mạch địa danh lịch sử (Historical Geo-Entity Linking):** Tự động liên kết hồ sơ cùng một thửa đất/dự án dù trên giấy tờ ghi tên Huyện/Xã cũ qua nhiều lần tách nhập về đúng mã đơn vị hành chính 2 cấp hiện tại.
  3. **Tự động làm mờ dữ liệu cá nhân/nhạy cảm (Auto PII Redaction):** Dùng `SmartReader` + NER tự tạo bản sao đã che số CCCD, SĐT, bí mật đời tư theo NĐ 13/2023 khi cấp quyền tra cứu cho người dân hoặc đơn vị ngoài.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot` + `VNPT eKYC`.

### 4.4 🟢 `[MỚI - ĐIỂM NGHẼN ĐẦU TƯ CÔNG]` ClearLand AI: Trợ lý thẩm tra tính nhất quán hồ sơ bồi thường, giải phóng mặt bằng (Luật Đất đai 2024)
- **Nỗi đau cơ quan nhà nước & Ban QLDA:** Giải phóng mặt bằng (GPMB) là nguyên nhân hàng đầu làm chậm giải ngân vốn đầu tư công. Mỗi dự án có hàng nghìn bộ hồ sơ hộ dân, mỗi bộ dày 20–40 trang gồm sổ đỏ cũ, giấy mua bán viết tay, biên bản kiểm đếm cây trồng/vật kiến trúc tại thực địa, giấy tờ thừa kế, xác nhận cư trú và bảng áp giá đền bù mới theo **Luật Đất đai 2024**. Cán bộ Trung tâm Phát triển quỹ đất dò tay rất dễ sót đồng thừa kế hoặc lệch diện tích giữa biên bản đo đạc và sổ gốc, dẫn đến khiếu kiện hoặc xuất toán khi Thanh tra/Kiểm toán vào cuộc.
- **Thị trường đã có:** Phần mềm bản đồ GIS địa chính, bảng Excel tính tiền đền bù rời rạc. **Chưa có trợ lý AI đọc và đối chiếu chéo toàn bộ chứng từ pháp lý – nhân khẩu – biên bản kiểm đếm trong một bộ hồ sơ GPMB.**
- **Điểm cải thiện đột phá (≥ 30%):**
  1. `SmartReader` + `VNPT eKYC` số hóa trọn bộ hồ sơ hộ dân, lập bảng đối chiếu tự động: *Chủ sử dụng đất – Đồng thừa kế – Diện tích theo giấy tờ vs thực đo – Thời điểm hình thành tài sản trên đất*.
  2. `SmartBot` RAG đối chiếu với **Điều 87, 91 Luật Đất đai 2024** và Quyết định bảng giá/chính sách hỗ trợ riêng của UBND tỉnh đó để gắn cờ mọi điểm mâu thuẫn hoặc thiếu chữ ký/chứng từ trước khi trình phê duyệt phương án bồi thường.
- **Tài nguyên VNPT AI:** `SmartReader` + `VNPT eKYC` + `SmartBot`.

### 4.5 🟡 `[MỚI - THỰC TẾ SỞ TƯ PHÁP]` LexMerge AI: Rà soát xung đột pháp lý & điều khoản "thẩm quyền cấp huyện cũ" trong kho VBQPPL địa phương sau sáp nhập
- **Nỗi đau cơ quan tư pháp:** Khi hợp nhất 2–3 tỉnh thành 1 tỉnh mới và bỏ cấp huyện, hàng nghìn Quyết định/Nghị quyết của các tỉnh cũ cùng tồn tại, nảy sinh tình trạng: hai địa bàn cũ trong cùng một tỉnh mới áp hai mức hỗ trợ/định mức khác nhau, hoặc hàng loạt văn bản vẫn giao thẩm quyền xử lý cho *"UBND cấp huyện / Phòng chuyên môn cấp huyện"*. Sở Tư pháp phải tổng rà soát khối lượng văn bản khổng lồ trong thời gian ngắn.
- **Thị trường đã có:** **Clex (CMC), BKAV BLegal, AI Luật** (mạnh về tra cứu hệ thống luật Trung ương và rà soát dự thảo chung).
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Chuyên biệt hóa cho **nghiệp vụ hậu hợp nhất tỉnh & mô hình 2 cấp**: nạp kho VBQPPL của các tỉnh trước sáp nhập (`SmartReader`) → `SmartBot` tự động gom cặp các quy định cùng chủ đề giữa Tỉnh cũ A và Tỉnh cũ B để chỉ ra độ lệch định mức, quét toàn bộ điều khoản chứa thẩm quyền cấp huyện cũ để gợi ý phương án phân cấp về Tỉnh hoặc Xã mới, và xuất biểu mẫu báo cáo rà soát chuẩn Bộ Tư pháp.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot`.

### 🔴 Các hướng Hành chính công nên tránh
- Kiểm tra lỗi thể thức, phông chữ, căn lề Nghị định 30/2020/NĐ-CP đơn thuần (Đã có *OfficeKit, AIBox, vanbanhanhchinh.online*).
- Chatbot chỉ hỏi đáp thủ tục hành chính mức danh mục chung (Trùng cẩm nang AI trên VNeID).

---

## CHỦ ĐỀ 05: PHYSICAL AI (Robot AI + Camera AI tại Điểm giao dịch, Bán lẻ & Dịch vụ)

> [!TIP]
> **Lợi thế chiến thuật lớn nhất ở Chủ đề 05:** Ban tổ chức cấp riêng **Môi trường giả lập GenAI ROBOT (SDK điều hướng, tuần tra, sạc, cảm biến an toàn)** và **Dữ liệu Metadata từ luồng Camera AI**. Đa số đội thi phần mềm thuần túy ngại đụng vào SDK Robot nên mức độ cạnh tranh thấp hơn hẳn, trong khi việc nối khép kín **`Sự kiện Camera AI` → `Quyết định Agent` → `Hành động vật lý của Robot + Giao diện SmartUX`** thể hiện trọn vẹn tinh thần Physical AI.

### 5.1 🟢 Lá chắn chống lừa đảo chủ động tại ATM & Quầy giao dịch (Camera phát hiện thao túng tâm lý → Robot tiếp cận can thiệp) ⭐
- **Thị trường đã có:** Một số ngân hàng Nhật Bản mới áp dụng Camera AI tại ATM phát hiện người cao tuổi vừa nghe điện thoại vừa chuyển tiền để hiện cảnh báo màn hình; tại Việt Nam chưa có giải pháp triển khai thực tế.
- **Điểm cải thiện đột phá (≥ 30%):** Khi nạn nhân đang bị kẻ giả danh công an thao túng tâm lý qua điện thoại, chữ cảnh báo tĩnh trên màn hình thường bị bỏ qua. Hệ thống dùng `Camera AI` phát hiện tổ hợp hành vi rủi ro (đứng lâu tại ATM/kiosk + liên tục áp điện thoại vào tai/nhìn màn hình chat căng thẳng) → điều **`GenAI ROBOT`** di chuyển tới tận nơi, phát lời thoại phá vỡ trạng thái thao túng tâm lý (`SmartVoice`) và báo bảo vệ/giao dịch viên hỗ trợ kịp thời.
- **Tài nguyên VNPT AI:** `Camera AI` + `GenAI ROBOT` + `SmartVoice` + `SmartBot`.

### 5.2 🟡 Điều phối khép kín Hàng chờ – Kiosk – Quầy giao dịch (Camera → Robot phân luồng)
- **Thị trường đã có:** Camera phân tích hàng chờ (*ATIN, M-Group, FPT Camera*) và Robot lễ tân sảnh (*Naiscorp tại Agribank, PAN Robotics*) đang vận hành **rời rạc thành 2 hệ thống không nói chuyện với nhau**.
- **Điểm cải thiện:** Agent trung tâm đọc SLA thời gian chờ từ `Camera AI` để tự động điều `GenAI ROBOT` ra khu vực ùn ứ hướng dẫn khách làm thủ tục nhanh trên màn hình robot và báo trưởng quầy mở thêm bàn giao dịch.
- **Tài nguyên VNPT AI:** `Camera AI` + `GenAI ROBOT` + `SmartVoice` + `SmartBot`.

### 5.3 🟡 Robot tuần tra kệ hàng siêu thị phát hiện hết hàng / sai nhãn giá
- **Thị trường đã có:** Quốc tế có *Simbe Tally*; Việt Nam chưa phổ biến nhưng lưu ý cần giả lập thêm luồng ảnh kệ hàng vì Robot SDK mặc định tập trung vào điều hướng & trạng thái cảm biến.

### 5.4 🟡🟢 `[MỚI - THỰC TẾ CHUỖI BÁN LẺ & VIỄN THÔNG]` ZeroWalkout AI: "Mystery Shopper 24/7" kết hợp Robot tiếp ứng tự động cứu đơn hàng trong 15 giây ⭐
- **Nỗi đau doanh nghiệp bán lẻ (Điện máy, Mỹ phẩm, Trang sức, Điểm giao dịch VNPT VinaPhone):** Doanh nghiệp tốn tiền chạy marketing kéo khách bước vào cửa hàng, nhưng mất 15–25% khách quay đầu bỏ đi (**Walk-out**) vì đứng phân vân lâu ở kệ trưng bày (Hesitation Zone) mà toàn bộ nhân viên đang bận tiếp khách khác hoặc xao nhãng. Dịch vụ thuê "Khách hàng bí mật" (Mystery Shopper) truyền thống tốn kém mà chỉ kiểm tra được 1–2 lần/tháng, còn Camera AI hiện nay chỉ gửi báo cáo cuối ngày khi khách **đã bỏ về mất rồi**.
- **Thị trường đã có:** **EyeFire.vn, AIBAT.vn, AIVision.vn, Viettel Solutions** (Camera AI đếm khách, đo thời gian chờ, thống kê tỷ lệ khách bỏ về và chấm SOP cơ bản).
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):** Khép kín vòng lặp từ **"Phát hiện nguy cơ bỏ về" → "Robot vật lý ra giữ chân & tư vấn ngay tại điểm nóng"**:
  1. **Phát hiện khách đang lưỡng lự chưa được phục vụ (`Camera AI` + `vnFace`):** Khi khách đứng tại một khu vực sản phẩm > 20 giây mà trong bán kính 3m không có nhân viên cửa hàng (phân biệt nhân viên qua `vnFace`/vùng trực), hệ thống kích hoạt nhiệm vụ tiếp ứng.
  2. **Robot ra tư vấn đúng ngữ cảnh kệ hàng (`GenAI ROBOT` + `SmartUX` + `SmartVoice`):** Robot tự hành di chuyển tới đúng kệ đó; nhờ biết tọa độ kệ (ví dụ: Kệ gói cước Fiber/5G hoặc Kệ điện thoại cao cấp), **`SmartUX`** trên màn hình robot tự động chuyển sang giao diện so sánh sản phẩm/khuyến mãi của đúng nhóm hàng đó, đồng thời `SmartVoice` + `SmartBot` chào hỏi, giải đáp thắc mắc và bấm gọi nhân viên sale ra chốt đơn ngay khi khách có tín hiệu mua.
  3. **Bảng điểm SOP khách quan 24/7:** Đo chính xác thời gian phản hồi trung bình (Time-to-Greet) của từng ca trực, cắt giảm 80% chi phí thuê Mystery Shopper.
- **Tài nguyên VNPT AI:** `Camera AI` + `GenAI ROBOT` + `SmartUX` + `SmartVoice` + `SmartBot` + `vnFace`.

### 5.5 🟢 `[MỚI - THỰC TẾ VẬN HÀNH TTTM & TÒA NHÀ]` SafeSpace Patrol: Hệ thống Camera + Robot tuần tra tuân thủ PCCC, lối thoát hiểm & ứng cứu sự cố mặt sàn
- **Nỗi đau doanh nghiệp vận hành (TTTM AEON/Vincom, Siêu thị lớn, Sân bay, Tòa nhà dịch vụ):** Quy định thanh tra PCCC năm 2025–2026 cực kỳ nghiêm ngặt: chỉ cần thùng hàng/xe đẩy chắn lối thoát hiểm, cửa ngăn cháy bị chèn mở hoặc tủ PCCC bị che khuất là cơ sở bị phạt nặng hoặc đình chỉ. Ngoài ra, sự cố nước đổ ra sàn gây trượt ngã cho khách hoặc người già/trẻ lạc trong không gian rộng lớn xảy ra hàng ngày nhưng bảo vệ đi tuần theo giờ cố định không thể bao quát hết góc khuất.
- **Thị trường đã có:** Camera CCTV cố định (nhiều góc khuất ở hành lang kỹ thuật/kho đệm), robot lau sàn tự động.
- **Điểm cải thiện đột phá (≥ 30%):**
  1. **Ban ngày – Phản ứng nhanh khoanh vùng nguy hiểm:** Khi `Camera AI` phát hiện sự cố tại sảnh (người ngã, ùn tắc bất thường, vật cản hành lang thoát hiểm), hệ thống điều `GenAI ROBOT` chạy tới điểm sự cố để đứng làm "cọc tiêu cảnh báo sống" phát giọng nói nhắc khách tránh khu vực trơn trượt/nguy hiểm (`SmartVoice` TTS, bật cảm biến an toàn gần người) trong lúc điều phối nhân viên tạp vụ/y tế tới xử lý.
  2. **Ban đêm / Giờ thấp điểm – Tuần tra kiểm toán PCCC tự động:** Robot chạy chế độ tuần tra lặp lại qua các checkpoint thoát hiểm & bình chữa cháy trên bản đồ (`Robot SDK`), tự về trạm sạc khi pin dưới ngưỡng và tổng hợp Nhật ký tuân thủ an toàn PCCC số hóa mỗi 6:00 sáng cho Ban quản lý tòa nhà.
- **Tài nguyên VNPT AI:** `GenAI ROBOT` + `Camera AI` + `SmartVision` + `SmartVoice` + `SmartBot`.

### 5.6 🟢 `[MỚI - DỊCH VỤ BAO TRÙM]` InclusiveDesk AI: Điểm giao dịch tự thích ứng cho Người cao tuổi & Người yếu thế (Ngân hàng / Viễn thông / Một cửa)
- **Nỗi đau thực tế:** Tại các phòng giao dịch ngân hàng, cửa hàng viễn thông và bộ phận một cửa, người cao tuổi (lĩnh lương hưu, chuẩn hóa thông tin thuê bao/sinh trắc học) rất lúng túng trước kiosk cảm ứng nhiều chữ nhỏ, dẫn đến nghẽn sảnh chờ và dễ bị kẻ xấu/"cò giấy tờ" ngoài cửa tiếp cận.
- **Thị trường đã có:** Máy bấm số QMS truyền thống; Kiosk tự phục vụ một giao diện cố định cho mọi lứa tuổi *(Lưu ý: riêng mảng khách sạn tự check-in eKYC + khai báo lưu trú đã có **EyeQ Tech, Incard, ezCloud** làm nên không chọn hướng khách sạn)*.
- **Điểm cải thiện đột phá (≥ 30%):** Khi `Camera AI` / `SmartVision` nhận diện khách cao tuổi hoặc người di chuyển khó khăn vừa bước vào cửa → `GenAI ROBOT` chủ động di chuyển tốc độ chậm an toàn ra tận cửa đón → **`SmartUX`** lập tức biến đổi màn hình phức tạp thành **Giao diện Cao niên** (phông chữ siêu lớn, chỉ 2 nút chọn bằng giọng nói), dùng `SmartVoice` tốc độ đọc chậm rãi hướng dẫn chạm CCCD xác thực `VNPT eKYC` lấy phiếu ưu tiên và dẫn khách tới tận ghế quầy ưu tiên.
- **Tài nguyên VNPT AI:** `Camera AI` + `SmartVision` + `GenAI ROBOT` + `SmartUX` + `SmartVoice` + `VNPT eKYC`.

---

## CHỦ ĐỀ 06: ĐẤU THẦU & DOANH NGHIỆP (Giải thưởng riêng từ G-AsiaPacific)

> [!IMPORTANT]
> **Phát hiện quan trọng từ nghiên cứu thị trường Đấu thầu Việt Nam:**
> Ngoài hệ sinh thái lớn **DauThau.info / Bidwinner** (mạnh về săn thông báo thầu, phân loại gói thầu bằng AI, hỏi đáp luật và thống kê lịch sử đối thủ mức gói thầu), thị trường Việt Nam đã xuất hiện công cụ **`aihsmt.store` (AI HSMT)** hỗ trợ đọc 1 file HSMT, trích checklist năng lực, cảnh báo điều khoản rủi ro và gợi ý văn bản làm rõ cơ bản.
>
> Vì vậy, muốn **thắng thuyết phục giải riêng của G-AsiaPacific** và đạt chuẩn **khác biệt ≥ 30%**, đội thi KHÔNG nên chỉ dừng ở "upload 1 file HSMT rồi tóm tắt checklist", mà phải đánh vào **3 khâu ngốn nguồn lực và quyết định thắng/bại thực sự của doanh nghiệp dự thầu B2B/B2G** dưới đây!

### 6.1 🟡🟢 BidPilot Pro: Hệ thống chấm điểm Bid/No-Bid & Kiểm tra chéo E-HSDT toàn diện trước giờ đóng thầu
- **Bản nâng cấp so với `aihsmt.store` & `DauThau.info`:** Không chỉ tóm tắt E-HSMT đầu vào mà thực hiện **Pre-submission Cross-Audit (Kiểm toán chéo bộ E-HSDT dự thảo trước nút Nộp thầu)**: kiểm tra khớp số liệu giữa Đơn dự thầu – Bảo lãnh dự thầu – Bảng giá – Hợp đồng tương tự – Biểu mẫu cam kết theo Luật Đấu thầu 2023, triệt tiêu 100% lỗi hành chính "bị loại oan".

### 6.2 🟢 `[MỚI - NỖI ĐAU SỐ 1 CỦA NHÀ THẦU CNTT / THIẾT BỊ]` SpecMatch & QuoteSync AI: Đối chiếu Datasheet từng dòng kèm tọa độ trang gốc, bắt "bẫy cấu hình" & Gom chuẩn hóa báo giá đa nhà phân phối ⭐
- **Nỗi đau thực tế của Nhà thầu Tích hợp hệ thống / Thiết bị (như chính G-AsiaPacific, Nhất Tiến Chung, nhà thầu Y tế, Cơ điện MEP):**
  Khi dự một gói thầu mua sắm hàng hóa/CNTT/Cloud gồm 50–300 hạng mục, 70% nhân lực kỹ sư Presales bị chôn chân ở **Chương V (Yêu cầu kỹ thuật)** và khâu **Gom báo giá**:
  1. Tổ chuyên gia chấm thầu yêu cầu nhà thầu phải nộp **Bảng đối chiếu đáp ứng kỹ thuật** ghi rõ từng thông số chào thầu nằm ở *trang mấy, mục nào trên tài liệu kỹ thuật (Datasheet/Catalogue) của hãng sản xuất*. Chỉ cần trích dẫn sai trang hoặc sót 1 thông số phụ là bị loại ở vòng kỹ thuật.
  2. Bên mời thầu đôi khi cài cắm 1–2 thông số dung sai dị biệt ("đo ni đóng giày" cho 1 model độc quyền). Nếu phát hiện muộn sau hạn yêu cầu làm rõ (3 ngày làm việc trước đóng thầu) thì cầm chắc thất bại.
  3. Phòng mua hàng nhận về 20–30 file báo giá PDF/Excel/ảnh từ các hãng và nhà phân phối với đơn vị tính, thời hạn bảo hành, điều kiện CO/CQ, thuế VAT và hiệu lực báo giá hoàn toàn khác nhau, ghép tay vào bảng giá dự thầu lúc sát giờ đóng thầu cực dễ sai số học.
- **Thị trường đã có:** `DauThau.info` (tìm thầu), `aihsmt.store` (đọc HSMT tổng quát). **Chưa có nền tảng AI chuyên sâu khớp nối kho Datasheet kỹ thuật của hãng với Chương V E-HSMT và tự động chuẩn hóa báo giá đa nhà cung cấp (Multi-vendor RFQ Normalization).**
- **Điểm cải thiện đột phá (≥ 30%):**
  1. **Tự sinh Bảng đáp ứng kỹ thuật gắn trích dẫn tọa độ Datasheet (`SmartReader` + `SmartBot`):** Đọc Chương V E-HSMT (kể cả bản scan bảng biểu phức tạp) và quét kho PDF Datasheet tiếng Anh/Việt của các hãng doanh nghiệp phân phối → tự điền cột *Thông số chào thầu* kèm **số trang & trích đoạn gốc trên Datasheet** để Tổ chuyên gia kiểm chứng 1-click.
  2. **Radar bắt "cấu hình độc quyền" & thảo Công văn làm rõ sắc bén:** So sánh thông số yêu cầu với mặt bằng chuẩn của ≥ 3 hãng phổ biến để chỉ đích danh thông số có dấu hiệu hạn chế cạnh tranh (vi phạm Điều 44 Luật Đấu thầu 2023) và xuất công văn đề nghị sửa đổi E-HSMT.
  3. **Chuẩn hóa Báo giá đa nhà cung cấp (QuoteSync):** Tự động đọc các file báo giá PDF/Excel từ nhà phân phối, quy đổi đồng nhất về cùng mặt bằng bảo hành/SLA/VAT/tiến độ giao hàng và mô phỏng biên lợi nhuận để chốt giá chào cạnh tranh nhất.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot`.

### 6.3 🟢 `[MỚI - QUẢN TRỊ RỦI RO BỊ CẤM THẦU]` ResourceLock & Consortium AI: Quản trị "Hồ sơ năng lực sống", chống bẫy trùng nhân sự/thiết bị đang thi công & Ghép đôi Liên danh bù khuyết ⭐
- **Nỗi đau thực tế của Doanh nghiệp Xây lắp, Tư vấn & Dịch vụ kỹ thuật:**
  1. Theo **Luật Đấu thầu 2023**, một trong những lỗi chết người nhất khiến nhà thầu không chỉ bị loại hồ sơ mà còn có nguy cơ bị quy kết **gian lận, tịch thu bảo lãnh và cấm thầu 3–5 năm** là kê khai **Nhân sự chủ chốt hoặc Thiết bị thi công bị trùng thời gian huy động** với một gói thầu khác đang thực hiện chưa nghiệm thu, hoặc dùng bằng cấp nhân sự đã nghỉ việc/chưa có sự đồng thuận.
  2. Nhiều doanh nghiệp vừa và nhỏ (SME) đáp ứng 80% gói thầu lớn nhưng thiếu đúng 1 chứng chỉ chuyên gia hoặc thiếu 1 hợp đồng tương tự quy mô lớn nên đành bỏ lỡ cơ hội, đúng như câu hỏi đề bài: *"Làm sao tiếp cận nhiều cơ hội hơn và thắng thầu mà không cần tăng tương ứng nguồn lực cố định?"*
- **Thị trường đã có:** Webform `muasamcong` (chỉ kiểm tra trùng CCCD trong phạm vi cùng 1 bộ hồ sơ đang nhập); phần mềm HRM nội bộ không gắn với quy tắc chấm thầu. **Chưa có giải pháp AI quản trị lịch huy động nhân sự/thiết bị đấu thầu theo thời gian thực kết hợp ghép đôi Liên danh.**
- **Điểm cải thiện đột phá (≥ 30%):**
  1. **Kho hồ sơ năng lực sống & Kiểm tra xung đột lịch huy động (`SmartReader` + Timeline Engine):** Tự động OCR bằng cấp, chứng chỉ hành nghề, hợp đồng lao động, hóa đơn máy móc và biên bản nghiệm thu hợp đồng tương tự; tự động chiếu lịch thi công gói thầu mới với các hợp đồng đang chạy để báo đỏ mọi nhân sự/thiết bị bị chồng lấn thời gian và tự đề xuất nhân sự thay thế tương đương trong công ty.
  2. **Xác thực đồng thuận nhân sự chủ chốt bằng `VNPT eKYC`:** Kỹ sư chủ chốt xác thực khuôn mặt & ký xác nhận sẵn sàng tham gia gói thầu ngay trên điện thoại trong 30 giây, xóa bỏ hoàn toàn rủi ro pháp lý "mượn tên/mượn bằng".
  3. **Ghép đôi Liên danh thông minh (Consortium Matchmaking):** Khi phát hiện doanh nghiệp thiếu phần năng lực X (ví dụ: thiếu chứng chỉ AWS Security hoặc thiếu hạn mức hợp đồng tương tự mảng phần cứng), AI tự động bóc tách "phần khuyết", tìm đối tác bổ trợ trong mạng lưới đối tác đã xác thực và tự tính tỷ lệ phân chia công việc Liên danh hợp lệ theo quy định E-HSMT.
- **Tài nguyên VNPT AI:** `SmartReader` + `VNPT eKYC` + `SmartBot`.

### 6.4 🟢 `[MỚI - TÌNH BÁO THẮNG THẦU]` WinForensics & EarlyRadar: Khai phá kho PDF "Báo cáo đánh giá E-HSDT" lịch sử để giải mã khẩu vị chấm thầu & Săn cơ hội sớm trước khi ra E-TBMT
- **Nỗi đau thực tế của Giám đốc Kinh doanh B2B/B2G:**
  1. Đợi đến khi gói thầu đăng Thông báo mời thầu (E-TBMT) mới nhảy vào làm hồ sơ thì thường đã quá muộn. Doanh nghiệp thắng thầu chuyên nghiệp phải nhận diện cơ hội trước 2–6 tháng từ giai đoạn **Kế hoạch lựa chọn nhà thầu (KHLCNT)**, nghị quyết phân bổ vốn hoặc thông báo mua sắm trên website riêng của khối tư nhân (ngân hàng, FDI, tập đoàn).
  2. Trên mạng đấu thầu có hàng trăm nghìn file PDF **`Báo cáo đánh giá E-HSDT`** (do Tổ chuyên gia đăng tải sau khi chấm xong). Đây là "mỏ vàng" tiết lộ chính xác *vì sao đối thủ A bị đánh trượt kỹ thuật, đối thủ B chào thiết bị hãng nào, Tổ chuyên gia của Chủ đầu tư C khắt khe ở tiêu chí nào*, nhưng vì nằm dưới dạng file PDF dài/scan nên không con người nào đọc xuể và các công cụ hiện tại chưa khai thác sâu nội dung bên trong!
- **Thị trường đã có:** **Bidwinner / DauThau.info** phân tích lịch sử đấu thầu ở tầng dữ liệu có cấu trúc (ai trúng, giá trúng bao nhiêu, tỷ lệ tiết kiệm).
- **Điểm khuyết & Cải thiện đột phá (≥ 30%):**
  1. **Mổ xẻ sâu nội dung PDF `Báo cáo đánh giá E-HSDT` (`SmartReader` + `SmartBot`):** Tự động đọc hàng chục báo cáo chấm thầu trong quá khứ của chính Bên mời thầu/Đơn vị tư vấn đó và của 3 đối thủ cạnh tranh trực tiếp để lập **"Bản đồ lý do trượt thầu thực tế & Chiến thuật chào giá của đối thủ"**.
  2. **Radar săn cơ hội sớm đa nguồn (`SmartReader` + `vnSocial`):** Khớp nối danh mục năng lực của doanh nghiệp với dữ liệu **KHLCNT** (trước khi có E-TBMT hàng tháng trời) cộng với tin tức khởi công/mở rộng hạ tầng và thông báo mời chào giá tư nhân, đẩy thông báo sớm cho đội ngũ Kinh doanh tiếp cận tư vấn giải pháp ngay từ đầu nguồn.
- **Tài nguyên VNPT AI:** `SmartReader` + `SmartBot` + `vnSocial`.

---

## 7. Ma trận Lựa chọn Nhanh Đề tài Chiến thắng theo Thế mạnh Đội thi

| Nhóm đề tài sáng giá nhất | Chủ đề | Mức độ "Sát sườn" Doanh nghiệp | Độ mới / Khác biệt ≥ 30% | Độ khó dựng MVP 4 ngày | Khuyên chọn nếu đội của bạn... |
|---|---|---|---|---|---|
| **1.3 MerchantShield KYB** *(Thẩm định cửa hàng QR/POS + MXH)* | 01 - BFSI | ⭐⭐⭐⭐⭐ | Rất cao (Vượt trên eKYB giấy tờ) | Vừa phải (Web + Video upload + API) | Muốn gây ấn tượng cực mạnh với giám khảo Fintech/Ví điện tử (MoMo, VNPT Money). |
| **1.1 BancaGuard TT67** *(Hậu kiểm video/audio bán bảo hiểm)* | 01 - BFSI | ⭐⭐⭐⭐⭐ | Cao (Đúng nỗi đau pháp lý TT67) | Vừa phải (Dễ quay video đóng vai demo) | Mạnh về thiết kế quy trình tuân thủ tài chính – bảo hiểm rõ ràng, dễ hiểu. |
| **2.3 CorpMed B2B** *(Khám sức khỏe doanh nghiệp & bệnh nghề nghiệp)* | 02 - Y tế | ⭐⭐⭐⭐⭐ | Rất cao (Ngách B2B doanh thu thật, ít đụng hàng) | Vừa phải (Dùng 5 API VNPT rất mượt) | Muốn làm Y tế nhưng tránh vũng lầy "AI chẩn đoán bệnh" rủi ro pháp lý cao. |
| **3.4 VivaVerify AI** *(Vấn đáp tự động 5 phút chống nộp bài ChatGPT)* | 03 - Giáo dục | ⭐⭐⭐⭐⭐ | Rất cao (Giải bài toán nóng nhất 2026) | Dễ – Vừa (Demo trực tiếp trên sân khấu cực cuốn!) | Muốn có màn **Live Demo trên sân khấu Chung kết** ấn tượng nhất (mời BGK thử vấn đáp trực tiếp!). |
| **4.3 ArchiveFlow 2025** *(Chỉnh lý & che mật hồ sơ hậu sáp nhập tỉnh/huyện)* | 04 - Hành chính | ⭐⭐⭐⭐⭐ | Cao (Đúng Thông tư 05, 06/2025/TT-BNV) | Dễ – Vừa (OCR + LLM + Redaction UI) | Hiểu bài toán Chính quyền số 2 cấp và muốn câu chuyện Thời sự Quốc gia mạnh mẽ. |
| **5.4 ZeroWalkout AI** *(Camera bắt khách lưỡng lự → Robot + SmartUX cứu đơn)* | 05 - Physical AI | ⭐⭐⭐⭐⭐ | Rất cao (Khép kín Camera → Robot → Doanh số) | Trung bình (Cần nối Robot Simulator SDK) | Có kỹ sư thích tích hợp SDK Robot giả lập để ăn điểm độc quyền tài nguyên VNPT AI. |
| **6.2 SpecMatch & QuoteSync** *(Đối chiếu Datasheet có số trang + Gom báo giá thầu)* | 06 - Đấu thầu (GAPV) | ⭐⭐⭐⭐⭐ | Rất cao (Vượt hẳn `aihsmt.store` ở tầng kỹ thuật/giá) | Vừa phải (RAG PDF tọa độ trang + Bảng giá) | Nhắm **cả giải chính lẫn Giải riêng G-AsiaPacific** (đúng nỗi đau hằng ngày của kỹ sư Presales GAPV & Nhất Tiến Chung). |
| **6.3 ResourceLock & Consortium** *(Chống trùng nhân sự thi công + Ghép liên danh)* | 06 - Đấu thầu (GAPV) | ⭐⭐⭐⭐⭐ | Rất cao (Đúng điểm chết Luật Đấu thầu 2023) | Dễ – Vừa (OCR + eKYC + Timeline Graph) | Muốn giải đúng câu hỏi "tăng cơ hội thắng thầu mà không phải tăng nhân sự cố định". |

> [!WARNING]
> **Checklist kiểm chứng bắt buộc trước khi xuất file Proposal nộp BTC:**
> 1. Mở trực tiếp website các đối thủ đã điểm tên trong phân khúc bạn chọn (ví dụ: `fpt.ai`, `aihsmt.store`, `dauthau.asia`, `eyefire.vn`, `azota.vn`, `medagents.vn`...) chụp màn hình trang tính năng của họ đưa vào Phụ lục / Slide **Competitive Landscape** để lấy trọn điểm Mục 3.1 & 3.2.
> 2. Kiểm tra lại chính xác số hiệu điều khoản văn bản pháp luật dẫn chiếu trên `thuvienphapluat.vn` (Thông tư 67/2023/TT-BTC, Nghị định 52/2024/NĐ-CP, Thông tư 32/2023/TT-BYT, Luật Lưu trữ 2024 & Thông tư 05, 06/2025/TT-BNV, Luật Đấu thầu 2023, Nghị định 13/2023/NĐ-CP).
> 3. Chuẩn bị song song cả bản **Tiếng Việt** và **Tiếng Anh** cho file `.docx` và `.pptx/.pdf` theo đúng yêu cầu bắt buộc của Vòng 1.
