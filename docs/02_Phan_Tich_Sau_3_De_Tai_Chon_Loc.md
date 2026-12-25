# Nghiên cứu Đào sâu 3 Đề tài Trọng tâm: Giáo dục Đại học, Đào tạo Doanh nghiệp & Chẩn đoán Tư duy

> [!IMPORTANT]
> Tiêu chí **3.2 (Tính khác biệt & lợi thế cạnh tranh)** của cuộc thi quy định rõ: *"Ý tưởng cần có tính mới so với giải pháp đang có trên thị trường **hoặc thư viện open-source**. Tiêu chí đạt khi chứng minh không có sản phẩm tương tự hoặc **khác biệt ≥ 30% tính năng cốt lõi**."*
> Vì vậy, tài liệu này mổ xẻ cả **SaaS quốc tế, đối thủ nội địa Việt Nam lẫn các repo mã nguồn mở trên GitHub** cho từng đề tài, từ đó chỉ ra đúng "tử huyệt" của chúng để bạn thiết kế phần vượt trội ≥ 40% tính năng cốt lõi.

---

## ĐỀ TÀI 1: VivaVerify AI – Hệ thống Xác thực Năng lực Thật qua Vấn đáp Socratic Tiếng Việt (AI Viva-Voce)

### 1.1. Rà quét Thị trường & Open-Source (Đã ai làm chưa?)

| Phân nhóm | Giải pháp / Repo đã tồn tại | Họ đã làm được gì? | Tử huyệt / Điểm mù chưa giải quyết được |
|---|---|---|---|
| **SaaS Quốc tế (2025–2026)** | **Vivaproof** (`vivaproof.com` – phát triển từ NYU Stern), **Prova** (`prova.education`) | Sinh viên nộp bài viết → AI gọi thoại ngắn hỏi xoáy vào bài nộp → chấm theo rubric kèm trích dẫn câu nói của SV cho giảng viên duyệt. | 1. **Không chống được thi hộ / người ngồi cạnh nhắc bài / màn hình phụ chạy ChatGPT Voice.**<br>2. Chủ yếu xử lý văn bản luận (essay) tiếng Anh, yếu với **đồ án đa phương thức** (bảng số liệu, sơ đồ kiến trúc, code) và **bài tập nhóm**.<br>3. Dữ liệu đẩy lên cloud nước ngoài, khó qua rào cản bảo mật dữ liệu học thuật/doanh nghiệp thực tập tại VN. |
| **Open-Source (GitHub)** | `Agentic-Systems-Lab/AI-Examination`, `adamsuk/viva`, `chy-chiu/VivaBench` | FastAPI + React + Whisper + GPT-4: upload PDF/DOCX, sinh câu hỏi nói và chấm điểm tự động. | Kiến trúc hỏi-đáp tuyến tính đơn giản; dễ bị "hack" nếu sinh viên đọc văn bản do AI khác sinh ra trên điện thoại phụ; không có định danh sinh trắc học liên tục và không đo độ trễ nhận thức. |
| **Thị trường Việt Nam** | **DoIT / Kiểm Tài Liệu** (ĐHQGHN), **Turnitin** (đạo văn); **FPT EduNext** (gợi ý câu hỏi thảo luận text); **Azota / aitaode** (tạo đề trắc nghiệm từ file) | So trùng lặp câu chữ hoặc giám sát webcam cho bài thi trắc nghiệm cố định. | **Khoảng trống 100% ở mảng Vấn đáp Socratic giọng nói tiếng Việt gắn trực tiếp vào từng bài nộp riêng biệt.** Các phần mềm quét văn bản AI (AI Detector) hiện báo oan rất nặng trên tiếng Việt. |

### 1.2. Thiết kế Khác biệt ≥ 45% Tính năng Cốt lõi (Vượt hẳn Vivaproof & GitHub Open-Source)

1. **Cơ chế "Bẻ lái Giả định Tức thì" (Counterfactual Socratic Mutation) chống đọc chép màn hình phụ:**
   - Thay vì hỏi câu tĩnh kiểu *"Em hãy tóm tắt mục 3"* (sinh viên dễ dùng điện thoại phụ bật AI dịch ra chữ để đọc theo), hệ thống trích xuất **Đồ thị Luận điểm – Số liệu – Giả định (Claim-Evidence Graph)** từ chính bài nộp (`SmartReader`).
   - Khi sinh viên vừa trả lời xong ý 1, AI lập tức thay đổi một biến số ngay trong bài của sinh viên: *"Ở Bảng 4 trang 12 em giả định chi phí thu hút khách hàng là 50.000đ. Nếu con số này tăng gấp ba nhưng ngân sách giữ nguyên, kết luận ở Chương 5 của em sụp đổ ở điểm nào trước tiên?"* — bắt buộc tư duy tức thời trong 3–5 giây, công cụ nhắc bài bên ngoài không kịp nạp ngữ cảnh để cứu.
2. **Lá chắn Chống Thi hộ & Nhắc bài Đa tầng (Zero-Proxy Biometric & Acoustic Shield):**
   - `VNPT eKYC` / `vnFace` đối chiếu khuôn mặt thật với thẻ SV/CCCD + kiểm tra Liveness liên tục.
   - `SmartVision` quét khung hình webcam phát hiện sự xuất hiện của người thứ hai hoặc hành vi cúi nhìn điện thoại phụ bất thường.
   - **Phân tích Nhịp độ Nhận thức Giọng nói (`SmartVoice` Latency & Prosody):** Đo khoảng trễ bất thường (im lặng 6–8 giây chờ AI phụ sinh chữ rồi đột ngột đọc trơn tuột không vấp với tốc độ đều như đọc văn bản) để gắn cờ cảnh báo cho giảng viên.
3. **Chế độ "Cross-Viva Đồ án Nhóm" (Bắt bệnh Free-rider / "Gánh team"):**
   - Giải quyết nỗi đau kinh điển của đại học Việt Nam (nhóm 5 người nhưng 1 người làm): Hệ thống yêu cầu từng thành viên khai báo phần mình phụ trách, sau đó hỏi **câu hỏi điểm nối (Interface Questions)** — hỏi thành viên B về lý do dữ liệu đầu ra của A lại khớp với mô-đun của B. Ai không thực sự làm cùng nhóm sẽ lộ ngay trong 2 phút.
4. **Hai chế độ tâm lý thích ứng (`SmartUX`):**
   - *Chế độ Phòng tập Bảo vệ (Mock Viva):* Giao diện xanh dịu, AI gợi ý Socratic giúp sinh viên tự phát hiện lỗ hổng trong đồ án trước ngày nộp chính thức.
   - *Chế độ Xác thực Chính thức (Verified Viva):* 5 phút cô đọng, xuất **Chứng thư Xác thực Năng lực (Competency Proof Card)** kèm 3 đoạn cắt âm thanh (audio snippets) đắt giá nhất để giảng viên chỉ mất **30 giây/sinh viên** để chốt điểm thay vì 15 phút hỏi trực tiếp.

### 1.3. Kiến trúc Ghép nối Hệ sinh thái VNPT AI (Ăn trọn 25đ Phương pháp AI)

```mermaid
sequenceDiagram
    autonumber
    actor SV as "Sinh viên"
    participant UX as "Web App + SmartUX"
    participant KYC as "VNPT eKYC + SmartVision"
    participant OCR as "SmartReader"
    participant Bot as "SmartBot (Socratic RAG Agent)"
    participant Voice as "SmartVoice (TTS + STT + Summary)"
    actor GV as "Giảng viên"

    SV->>UX: Tải lên Báo cáo PDF / Đồ án + Chọn vai trò trong nhóm
    UX->>OCR: Bóc tách văn bản, bảng số liệu, sơ đồ theo tọa độ trang
    OCR->>Bot: Xây dựng Claim-Evidence Graph riêng của bài nộp
    SV->>KYC: Quét khuôn mặt + Liveness mở phiên vấn đáp 5 phút
    KYC-->>UX: Xác thực đúng người + Giám sát chống người thứ 2
    loop 3-4 Vòng hỏi xoáy Socratic
        Bot->>Voice: Sinh câu hỏi gắn tọa độ trang + Bẻ lái giả định (TTS)
        Voice->>SV: Phát giọng hỏi tiếng Việt tự nhiên
        SV->>Voice: Trả lời trực tiếp qua Micro (STT + Đo độ trễ phản xạ)
        Voice->>Bot: Transcript + Độ trễ + Tín hiệu ngập ngừng
    end
    Bot->>Voice: Tóm tắt phiên bảo vệ & Trích xuất bằng chứng (Summary)
    Voice->>GV: Xuất Phiếu điểm Rubric + Cờ rủi ro gian lận + Audio Highlight 30s
```

### 1.4. Phạm vi MVP 4 ngày & Mô hình Kinh doanh
- **MVP 4 ngày (29/12 → 02/01):** Tập trung 1 luồng End-to-End cực mượt: Upload 1 file PDF tiểu luận/báo cáo → `VNPT eKYC` xác thực khuôn mặt qua webcam → 3 lượt hỏi đáp giọng nói trực tiếp (`SmartVoice` + `SmartBot`) có hiển thị trích đoạn trang gốc của PDF đang bị hỏi xoáy → Dashboard Giảng viên hiển thị điểm hiểu bài, chỉ số trung thực và nút nghe lại đoạn trả lời then chốt.
- **Khách hàng trả tiền & Kênh phân phối:**
  - *B2B Đại học / Cao đẳng / Trường nghề* (~240 trường ĐH, hàng trăm trường CĐ tại VN) & tích hợp trực tiếp làm module nâng cao trên **vnEdu / LMS của VNPT**.
  - *Mở rộng sang B2B Tuyển dụng (HR Tech):* Vấn đáp xác thực Portfolio/Take-home test của ứng viên IT, Marketing, Tài chính trước khi vào vòng phỏng vấn người thật.

---

## ĐỀ TÀI 2: SkillForge Roleplay – Phòng Sát hạch Giả lập "Khách hàng / Bệnh nhân Khó tính" theo SOP Doanh nghiệp

### 2.1. Rà quét Thị trường & Open-Source (Đã ai làm chưa?)

| Phân nhóm | Giải pháp / Repo đã tồn tại | Họ đã làm được gì? | Tử huyệt / Điểm mù chưa giải quyết được |
|---|---|---|---|
| **SaaS Quốc tế** | **Hyperbound**, **Second Nature**, **Yoodli**, **PitchMonster**, **Quotain** | AI đóng vai khách hàng B2B (voice/avatar) để nhân viên sale luyện xử lý từ chối và chấm điểm giao tiếp. | 1. Kịch bản tĩnh do phòng L&D tự soạn nên **lạc hậu so với sự cố/khiếu nại mới phát sinh ngoài thị trường**.<br>2. Tiếng Việt và bối cảnh văn hóa/pháp lý địa phương (ngân hàng, bảo hiểm, nhà thuốc VN) rất yếu, độ trễ avatar cao.<br>3. Giá Enterprise rất đắt (tính theo seat USD), khó phổ cập cho hàng vạn nhân viên tuyến đầu lương cơ bản. |
| **Open-Source (GitHub)** | `FreedomIntelligence/EasyMED`, `igembitsky/virtual-standardized-patient`, `NafisSam/osce-tutor`, `huiziy/AIPatient` | Giả lập bệnh nhân chuẩn hóa (Standardized Patient) cho sinh viên Y luyện hỏi bệnh OSCE và chấm checklist. | Chủ yếu giao tiếp text hoặc tiếng Anh, trạng thái cảm xúc của bot dễ bị "mềm lòng" (nhân viên nói qua loa bot vẫn hợp tác), thiếu lớp kiểm soát câu chữ pháp lý bắt buộc (Hard-Guardrail). |
| **Thị trường Việt Nam** | **Prep.vn** (Phòng luyện nói ảo IELTS); **FPT AI Enhance / Viettel AI / Vbee** (Callbot & chấm QA cuộc gọi thật) | Prep.vn chấm phát âm/từ vựng ngoại ngữ; FPT/Viettel chấm lỗi *sau khi nhân viên đã gọi cho khách thật*. | **Khoảng trống lớn:** Các hệ thống QA hiện tại chỉ phát hiện lỗi **sau khi thảm họa đã xảy ra với khách hàng thật**. Chưa có nền tảng tiếng Việt biến lỗi thực tế hôm nay thành phòng sát hạch giả lập trước ca làm ngày mai. |

### 2.2. Thiết kế Khác biệt ≥ 40% Tính năng Cốt lõi (Để không bị coi là bản dịch của Yoodli/EasyMED)

> [!WARNING]
> Nếu chỉ dừng ở *"Upload PDF quy trình → Chat voice với bot đóng vai khách → Chấm điểm cuối buổi"*, giám khảo sẽ đánh giá đề tài chỉ là bản Việt hóa của Hyperbound/EasyMED. Bạn **bắt buộc** phải đưa 3 cơ chế khép kín dưới đây vào lõi sản phẩm:

1. **Vòng lặp "Từ Khủng hoảng Thật ngoài đời → Phòng Tập Giả lập trong 5 phút" (`vnSocial` + `SmartVoice` → Instant Sim):**
   - Hệ thống tự động hút 2 nguồn sự cố nóng hổi nhất của doanh nghiệp: **(a) Các cuộc gọi thật bị khách mắng hoặc thất bại hôm qua** (`SmartVoice` STT + Summary ẩn danh thông tin cá nhân) và **(b) Các chủ đề phàn nàn, tin đồn, bóc phốt mới bùng lên trên mạng xã hội sáng nay** (`vnSocial` Trending + Sentiment).
   - `SmartBot` tự động biên dịch sự cố đó thành **"Bot Khách hàng Khó tính của Ca trực hôm nay"**. Trước khi vào ca, giao dịch viên phải vượt qua bài tập 3 phút xử lý đúng tình huống nóng đó mới được mở quầy/nhận line tổng đài!
2. **Động cơ Cảm xúc Động & "Chốt chặn Pháp lý Tử thần" (Dynamic Escalation State-Machine & Regulatory Kill-Switch):**
   - Khác với LLM thông thường luôn lịch sự, Bot của SkillForge có thanh **Nhiệt kế Cảm xúc (Anger/Trust Meter)** thay đổi theo từng câu nói: nếu nhân viên ngắt lời, nói giọng trịch thượng hoặc né tránh trọng tâm, Bot sẽ nổi nóng đòi gặp quản lý hoặc dọa đăng lên mạng xã hội; chỉ khi nhân viên đồng cảm đúng quy trình và dẫn chiếu đúng điều khoản SOP (`SmartReader` RAG) thì nhiệt kế mới hạ xuống.
   - Tách riêng **Điểm Kỹ năng mềm** và **Điểm Tử huyệt Pháp lý (Kill-Switch)**: Trong tư vấn bảo hiểm (TT67), thu hồi nợ (TT18) hay bán thuốc kê đơn (GPP), chỉ cần nhân viên lỡ lời hứa hẹn sai luật 1 câu là hệ thống dừng trạm, báo trượt ngay lập tức dù thái độ ngọt ngào đến đâu.
3. **Thao tác Đa nhiệm "Vừa trấn an khách bằng lời, vừa tra soát chứng từ lỗi trên màn hình":**
   - Mô phỏng đúng áp lực thật tại quầy/phòng khám: trên màn hình hiển thị hóa đơn viện phí, sao kê thẻ hoặc phiếu xét nghiệm có cài sẵn 1 điểm bất thường (`SmartReader` dữ liệu mẫu), buộc học viên vừa nghe khách phàn nàn qua `SmartVoice`, vừa tìm ra đúng nguyên nhân trên chứng từ trong 180 giây, còn `SmartUX` tự động tăng/giảm độ khó bài tập theo lịch sử yếu điểm của từng nhân viên.

### 2.3. Kiến trúc & Phạm vi MVP 4 ngày
- **Tổ hợp 6 API VNPT AI:** `vnSocial` (bắt tình huống khủng hoảng mới) + `SmartReader` (nạp SOP & chứng từ tình huống) + `SmartVoice` (TTS giọng khách hàng cảm xúc + STT nhân viên + Summary coaching) + `SmartBot` (State-machine đóng vai + chấm điểm kép) + `SmartUX` (cá nhân hóa lộ trình luyện tập) + `vnFace` (định danh nhân viên thi cấp chứng chỉ mở quầy).
- **MVP 4 ngày:** Nạp sẵn 2 bộ SOP thực chiến cực dễ hiểu với BGK: *(1) Xử lý khách hàng bức xúc vì nghi bị trừ phí ẩn ví điện tử/viễn thông (sinh tự động từ 1 post phàn nàn mẫu trên `vnSocial`)* và *(2) Sinh viên Y/Dược sĩ tư vấn bệnh nhân cao tuổi đòi mua kháng sinh không đơn*. Giao diện có thanh Anger Meter nhảy theo thời gian thực + Bảng chấm lỗi câu chữ pháp lý từng dòng transcript.
- **Thị trường & Thương mại hóa:** Bán B2B SaaS cực dễ nhân rộng cho chính **Tập đoàn VNPT** (hàng vạn giao dịch viên VinaPhone & tổng đài viên), ngân hàng, công ty bảo hiểm, chuỗi nhà thuốc (Long Châu, Pharmacity), chuỗi bán lẻ (MWG) và các trường Đại học Y Dược.

---

## ĐỀ TÀI 3: AI Misconception Detector – Hệ thống Chẩn đoán "Ngộ nhận Tư duy" từ Giấy nháp & Lời tự giảng

### 3.1. Cảnh báo Sống còn từ Nghiên cứu Thị trường: Phải tách hẳn khỏi "Bản đồ Lỗ hổng Kiến thức"!

> [!CAUTION]
> **Tuyệt đối KHÔNG đặt trọng tâm hay đặt tên chính là "Bản đồ lỗ hổng kiến thức (Learning Gap Mapper)"!**
> Tại Việt Nam, **VioEdu (FPT)**, **Clevai** và **OnLuyen.vn** đã thương mại hóa rất mạnh tính năng *"AI phát hiện lỗ hổng kiến thức & vẽ bản đồ tri thức cá nhân"* từ kết quả làm bài trắc nghiệm nhiều năm nay (cùng hàng loạt thư viện open-source Knowledge Tracing như `pyKT`). Nếu đi theo hướng chấm đúng/sai để vẽ cây chuyên đề yếu, đội bạn sẽ bị đánh giá là **trùng lặp trực tiếp với VioEdu**.

Ngược lại, nếu đi sâu hẳn vào **"Chẩn đoán Ngộ nhận Tư duy (Cognitive Misconception Detection từ Giấy nháp & Lời tự giảng)"**, bạn bước sang một tầng công nghệ mới mà **cả VioEdu, Clevai lẫn Azota đều chưa giải quyết được**:

| Tiêu chí phân biệt | Learning Gap Mapper *(VioEdu, Clevai, OnLuyen đã làm)* | AI Misconception Detector *(Hướng đột phá của bạn)* |
|---|---|---|
| **Câu hỏi trả lời** | Học sinh đang **sai ở chuyên đề/bài học nào**? *(What is missing?)* | **Mô hình tư duy sai ngầm nào** trong đầu khiến học sinh biến đổi ra kết quả sai đó? *(Why did their logic derail?)* |
| **Dữ liệu đầu vào** | Đáp án chọn A/B/C/D và thời gian làm câu trắc nghiệm. | **Ảnh chụp tờ giấy nháp gạch xóa** (`SmartReader`) + **30 giây học sinh tự nói giải thích cách mình nghĩ** (`SmartVoice`). |
| **Khả năng phân biệt lỗi** | Hai em cùng khoanh sai đáp án B thường bị gom chung là "hổng kiến thức bài đó". | Phân tách chính xác: **Em 1 bị trượt tay tính nhầm dấu (Slip)** vs **Em 2 hiểu sai bản chất định luật/điều kiện biên (Deep Misconception)**. |
| **Cách can thiệp** | Giao thêm 10–20 bài tập cùng chuyên đề + chiếu video bài giảng lại từ đầu (dễ gây chán nản). | **Trị liệu bằng Phản ví dụ Socratic 60 giây (Counter-example Therapy):** Đưa ra đúng 1 ví dụ làm công thức ngộ nhận của em tự mâu thuẫn để em tự vỡ lẽ ("Aha moment")! |

### 3.2. Rà quét Quốc tế & Open-Source ở ngách Misconception
- **Quốc tế & Open-Source:** Bộ dữ liệu mở **Eedi Misconception Graph / Learning Commons** (chẩn đoán ngộ nhận Toán phổ thông qua phương án nhiễu trắc nghiệm), các kiến trúc nghiên cứu 2025 trên HuggingFace/arXiv như **MiRAGE** và **MISTAKE** (dùng pipeline *Generate – Retrieve – Rerank* để nối bước làm sai với danh mục ngộ nhận chuẩn).
- **Khoảng trống tại Việt Nam & Điểm cải thiện ≥ 40%:**
  1. **Kết hợp Đa phương thức "Giấy nháp + Lời nói Think-Aloud" tiếng Việt:** Nhiều học sinh Việt Nam giải ra đáp án đúng nhờ **học vẹt công thức giải nhanh** (nên các app trắc nghiệm tưởng em đã giỏi!), nhưng khi yêu cầu nói miệng 20 giây giải thích *"Vì sao dòng 2 suy ra dòng 3?"* (`SmartVoice`), hệ thống phát hiện ngay **Ngộ nhận ẩn sau đáp án đúng (False Mastery)**!
  2. **Từ điển Ngộ nhận Chương trình GDPT 2018 (Vietnamese STEM/Code Misconception Ontology):** Xây dựng đồ thị các ngộ nhận đặc trưng của học sinh Việt Nam (ví dụ: quên điều kiện xác định khi bình phương hai vế, áp dụng nhầm trực giác đời sống vào định luật Newton, lạm dụng bảo toàn electron sai điều kiện, hiểu nhầm biến tham chiếu trong lập trình Python/C++).
  3. **Bản đồ Ngộ nhận Tập thể cho Giáo viên trước giờ lên lớp:** Thay vì báo cáo "40% lớp sai câu 5", hệ thống báo cho giáo viên trên **vnEdu**: *"Có 14 em trong lớp đang cùng mắc 1 ngộ nhận rằng gia tốc bằng 0 tại đỉnh quỹ đạo ném đứng — Thầy/Cô chỉ cần dùng thí nghiệm phản ví dụ 3 phút đầu giờ này để gỡ cho cả 14 em cùng lúc."*

### 3.3. Thách thức Kỹ thuật Thực tế khi làm MVP 4 ngày (Cần lưu ý!)
- **Rủi ro lớn nhất:** `SmartReader` chuẩn của VNPT rất mạnh với văn bản hành chính/in ấn, nhưng với **công thức Toán/Hóa phân số, tích phân, hình vẽ viết tay nguệch ngoạc trên giấy nháp** sẽ dễ nhận diện sai ký hiệu!
- **Cách hóa giải thông minh nếu chọn đề tài này:**
  1. Chọn môn mục tiêu cho MVP là **Tin học / Tư duy Thuật toán (Code & Pseudocode theo chương trình GDPT 2018 bắt buộc từ lớp 3–12 và Đại học)** hoặc **Toán/Vật lý kết hợp Vision-Language Model mở rộng** (Thể lệ mục 4.2 cho phép kết hợp thêm mô hình open-source/bên ngoài bổ trợ cho hệ sinh thái VNPT AI để đọc công thức LaTeX viết tay).
  2. Đẩy mạnh kênh **"Voice Think-Aloud (`SmartVoice`)"**: Học sinh chụp bài + bấm mic nói cách suy nghĩ → dù ảnh nháp hơi mờ, lời giải thích bằng giọng nói vẫn giúp `SmartBot` bắt chính xác ngộ nhận!

---

## BẢNG ĐỐI ĐẦU TRỰC DIỆN: NÊN CHỌN ĐỀ TÀI NÀO ĐỂ ĐÁNH THẮNG?

| Tiêu chí so sánh | 1. VivaVerify AI *(Vấn đáp Socratic bài nộp)* | 2. SkillForge Roleplay *(Sát hạch SOP khách khó tính)* | 3. AI Misconception Detector *(Chẩn đoán ngộ nhận tư duy)* |
|---|---|---|---|
| **Độ đau & Tính thời sự 2026** | **10/10** (Khủng hoảng ChatGPT làm bài hộ tại 100% trường ĐH) | **9.5/10** (Áp lực đào tạo tuyến đầu & tuân thủ pháp lý B2B) | **8.5/10** (Giá trị sư phạm sâu, nhưng dễ bị nhầm với VioEdu nếu pitch không khéo) |
| **Độ khớp Hội đồng Giám khảo** | **Cực cao** (Có PGS.TS lãnh đạo khoa AI/Data của ĐH NEU + các sếp tuyển dụng kỹ sư AI) | **Cực cao** (Có CEO/CXO/CBO VNPT AI & Head of AI MoMo – những đơn vị có tổng đài/điểm giao dịch khổng lồ) | **Khá – Cao** (Hợp hướng tích hợp hệ sinh thái vnEdu của VNPT) |
| **Số lượng API VNPT khai thác tự nhiên** | **5–6 API** (`eKYC`, `SmartVision`, `SmartReader`, `SmartVoice`, `SmartBot`, `SmartUX`) | **5–6 API** (`vnSocial`, `SmartReader`, `SmartVoice`, `SmartBot`, `SmartUX`, `vnFace`) | **4 API** (`SmartReader`, `SmartVoice`, `SmartBot`, `SmartUX` + cần VLM ngoài cho công thức Toán viết tay) |
| **Độ chắc chắn dựng MVP trong 4 ngày** | **9.5/10** (Đọc PDF đồ án + Webcam eKYC + Voice hỏi đáp cực kỳ ổn định) | **9/10** (Luồng hội thoại đóng vai + thanh cảm xúc + `vnSocial` trigger rất rõ ràng) | **7.5/10** (Khó ở khâu OCR chữ viết tay công thức Toán/Lý lộn xộn) |
| **Độ rõ ràng của Mô hình Doanh thu (25đ Vòng 2)** | **9/10** (B2B Đại học / Tổ chức thi chứng chỉ / HR Tech tuyển dụng) | **10/10** (B2B Doanh nghiệp Ngân hàng, Bảo hiểm, Bán lẻ, Viễn thông – tiền tươi thóc thật) | **8/10** (B2B2C Trường học / Phụ huynh – cạnh tranh ngân sách với VioEdu/Clevai/Azota) |
| **Hiệu ứng Live Demo sân khấu 10 phút** | **Bùng nổ nhất** (Upload nóng 1 báo cáo, quét mặt thật, AI hỏi vặn trực tiếp trên sân khấu) | **Rất cuốn hút** (Biến 1 bài bóc phốt MXH thành khách hàng giận dữ gọi điện ngay tức thì) | **Ấn tượng chiều sâu** (Màn đối thoại Socratic dùng phản ví dụ giúp học sinh tự nhận ra lỗi sai) |

---

## 💡 GỢI Ý CHIẾN LƯỢC "GỘP SỨC MẠNH" (HYBRID WINNING FORMULA)

Bạn hoàn toàn không phải bỏ phí tư duy hay của Đề tài 3! Hãy nhìn cách **kết hợp Đề tài 1 + Tinh hoa Đề tài 3** thành một kiến trúc vô đối cho Chủ đề 03 (Giáo dục), hoặc chọn **Đề tài 2** nếu đội thích đánh thị trường Doanh nghiệp B2B:

### Phương án A (Khuyên dùng số 1 cho Chủ đề 03 – Giáo dục): **VivaVerify AI tích hợp Mô-đun Chẩn đoán Ngộ nhận (Socratic Viva & Misconception Analytics)**
- **Luồng giá trị kép khiến BGK không thể bắt bẻ** *(tránh định kiến "AI chỉ dùng để bắt lỗi/cảnh sát hóa giáo dục", chuyển thành "AI vừa bảo vệ liêm chính học thuật, vừa chữa ngộ nhận tư duy")*:
  1. **Với từng cá nhân sinh viên/học sinh:** Sau khi nộp tiểu luận, đồ án hoặc bài giải, hệ thống chạy **5 phút Vấn đáp Socratic bằng giọng nói + xác thực `VNPT eKYC`/`SmartVision`** để xác thực năng lực thật (VivaVerify).
  2. **Không chỉ chấm điểm Đạt/Trượt mà Chẩn đoán Ngộ nhận:** Qua cách sinh viên trả lời vấp hoặc giải thích sai ở câu hỏi "Bẻ lái giả định", `SmartBot` phân loại luôn sinh viên đang thuộc nhóm nào: *(a) Hiểu bản chất sâu*, *(b) Sao chép AI không hiểu gì (Surface AI Copy)*, hay *(c) Tự làm thật nhưng mắc **Ngộ nhận Khái niệm X** (Cognitive Misconception)* → tự bật phản ví dụ Socratic ngắn để sửa tư duy ngay cuối buổi vấn đáp!
  3. **Với Giảng viên:** Nhận được đồng thời **Bảng xác thực Liêm chính Học thuật** VÀ **Bản đồ Ngộ nhận Kiến thức của cả lớp** rút ra từ dữ liệu vấn đáp thật để điều chỉnh bài giảng tuần kế tiếp!

### Phương án B (Khuyên dùng số 1 nếu đội muốn màu sắc B2B Doanh nghiệp mạnh): **SkillForge Roleplay (với Vòng lặp `vnSocial` + `Real-Call` → Phòng Sát hạch SOP Tức thì)**
- Đăng ký ở Chủ đề 01 (BFSI – nâng cao năng suất lao động/quản trị rủi ro tuân thủ) **hoặc** Chủ đề 03 (Giáo dục & Đào tạo thực hành nghề nghiệp), đánh thẳng vào bài toán huấn luyện hàng vạn nhân viên tuyến đầu của Ngân hàng, Bảo hiểm, MoMo và chính VNPT VinaPhone.
