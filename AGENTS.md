# AGENTS.md — AI Context & Editing Guardrails for Team AetherVN

Tệp này cung cấp toàn bộ ngữ cảnh nghiệp vụ, quy chuẩn chấm điểm và kiến trúc mã nguồn cho bất kỳ AI Coding Agent nào hỗ trợ đội **AetherVN** (**Nguyễn Hà Phúc** & **Đào Văn Huỳnh**) chỉnh sửa hồ sơ Vòng 1 hoặc phát triển MVP Vòng 2 cuộc thi **VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!**.

---

## 1. Ngữ cảnh Cuộc thi & Lộ trình Khẩn cấp (Track 1 – The Dreamer)

- **Lộ trình chính thức:**
  - `22/12/2026`: Mở cổng nộp bài Vòng 1 (*Heat It Up*)
  - `26/12/2026`: **Đóng cổng đăng ký & nộp bài Vòng 1** (Yêu cầu: Proposal `.docx` + `.pptx`/slide, **bắt buộc cả Tiếng Việt và Tiếng Anh**)
  - `29/12/2026`: Công bố Top 20 (yêu cầu tổng điểm ≥ 70/100)
  - `29/12/2026 → 02/01/2027` (**Chỉ có ~4 ngày!**): Vòng 2 (*Hack It Up*) — Xây dựng sản phẩm **MVP có thể thao tác & kiểm thử trực tiếp** tích hợp API thật của VNPT AI + Tài liệu thuyết minh MVP song ngữ Việt – Anh
  - `04/01/2027`: Công bố Top 05 vào Chung kết
  - `07/01/2027`: Đêm Chung kết (10 phút thuyết trình & live demo + 5 phút Q&A; tổng điểm = 80% Vòng 2 + 20% Chung kết)

---

## 2. Danh mục Chính xác 10 Tài nguyên VNPT AI Do BTC Cung cấp

Khi chỉnh sửa kiến trúc AI (Chương 4 & Chương 5), **chỉ được tham chiếu đúng khả năng thật của 10 tài nguyên sau** (cho phép kết hợp thêm mô hình/thư viện open-source bên ngoài khi giải thích rõ lý do ở mục 4.2):

1. **VNPT eKYC**: OCR giấy tờ tùy thân, `Liveness card`, `Liveness face`, `Mask face`, `Compare face` (selfie ↔ giấy tờ), `Compare general` (so khớp 2 ảnh mặt).
2. **vnFace**: Xây dựng & quản lý dữ liệu khuôn mặt, lấy lịch sử check-in/điểm danh, **gửi thông báo qua các kênh OTT**.
3. **VNPT SmartVoice**: `Speech to Text (STT)`, `Text to Speech (TTS)`, `Tóm tắt hội thoại (STT + GenAI)`.
4. **VNPT SmartBot**: Cấu hình bot + API hội thoại; **SmartBot nâng cao** (hỏi đáp dùng LLM trên tài liệu nạp vào / RAG).
5. **VNPT SmartReader**: OCR tài liệu scan/ảnh chụp, bóc tách thông tin theo mẫu, tóm tắt văn bản.
6. **VNPT vnSocial**: Tài khoản lấy thông tin **Trending** mạng xã hội + **Sentiment Analysis API** (phân tích cảm xúc bình luận, bài đăng).
7. **VNPT SmartVision**: Phát hiện người, phát hiện phương tiện, phát hiện khuôn mặt.
8. **VNPT SmartUX**: Tăng trải nghiệm UI/UX tự động thay đổi theo hành vi & đối tượng dùng — **cung cấp Tài khoản + SDK tích hợp Web/App (LƯU Ý: KHÔNG CÓ REST API)**.
9. **GenAI ROBOT**: Môi trường giả lập Robot + SDK kết nối/giám sát pin, di chuyển tự động, tuần tra, sạc, cảm biến an toàn.
10. **Camera AI**: Dữ liệu metadata trích xuất từ luồng video streaming.

*(Hạ tầng ưu tiên triển khai: **VNPT Cloud** — đạt chuẩn ISO 27001, PCI DSS, ATTT Cấp độ 3, Nhà tài trợ Kim Cương của cuộc thi).*

---

## 3. Thang điểm 100 Vòng 1 (18 Tiểu mục Bắt buộc Giữ Đủ)

Mọi bản `.docx` trong repo đều được đánh số đề mục khớp 1:1 với 17–18 mã tiêu chí sau (kiểm tra tự động bởi `generators/verify_outputs.py`):

- **Nhóm 1 – Tính phù hợp (20đ):** `1.1` Phù hợp đề bài (5đ) | `1.2` Đối tượng mục tiêu (5đ) | `1.3` Phân tích & xác thực vấn đề có số liệu/căn cứ (**10đ**).
- **Nhóm 2 – Giá trị & Tiềm năng (15đ):** `2.1` Giá trị đề xuất (5đ) | `2.2` Tiềm năng ứng dụng & **TAM–SAM–SOM** (5đ) | `2.3` Tác động dự kiến & KPI đo lường (5đ).
- **Nhóm 3 – Đổi mới sáng tạo (15đ):** `3.1` Phân tích bối cảnh cạnh tranh (5đ) | `3.2` Khác biệt & lợi thế cạnh tranh — **chứng minh không có sản phẩm tương tự hoặc khác biệt ≥ 30% tính năng cốt lõi so với thị trường VÀ thư viện open-source** (5đ) | `3.3` Mô hình tạo giá trị & Go-to-Market (5đ).
- **Nhóm 4 – Phương pháp AI (25đ – Trọng số lớn nhất):** `4.1` Cơ sở ứng dụng AI (5đ) | `4.2` Phương pháp, giới hạn & cách phối hợp hệ sinh thái VNPT AI (**15đ**) | `4.3` Chỉ số đánh giá chất lượng đầu ra AI (5đ).
- **Nhóm 5 – Thiết kế & Kiến trúc (15đ):** `5.1` Chức năng & luồng nghiệp vụ (5đ) | `5.2` Kiến trúc hệ thống (5đ) | `5.3` Phạm vi **MVP 4 ngày Vòng 2** (5đ).
- **Nhóm 6 – Khả thi & Quản trị rủi ro (10đ):** `6.1` Khả thi dữ liệu (5đ) | `6.2` Quản trị rủi ro, tuân thủ **Nghị định 13/2023/NĐ-CP** & bản quyền Open-Source (5đ).

---

## 4. Quy trình Sửa Nội dung & Các Quy tắc Bất biến (Hard Invariants)

### Luồng chỉnh sửa chuẩn (Docs-as-Code)
1. Sửa thông tin đội/thành viên tại `generators/team_config.py`.
2. Sửa nội dung Phương án A (`VivaVerify AI` – Đề bài 03 Giáo dục) tại `generators/build_option_a.py`.
3. Sửa nội dung Phương án B (`SkillForge AI` – Đề bài 01 BFSI) tại `generators/build_option_b.py`.
4. Sửa sơ đồ kiến trúc / biểu đồ TAM-SAM-SOM / đối thủ tại `generators/chart_builder.py`.
5. Sửa định dạng bảng biểu, màu sắc, font chữ Word/PowerPoint tại `generators/doc_slide_engine.py`.
6. **Luôn chạy 2 lệnh sau mỗi lần sửa:**
   ```bash
   python generators/build_all.py
   python generators/verify_outputs.py
   ```

### 5 Quy tắc Bất biến Khi Chỉnh sửa
1. **Đồng bộ Song ngữ 1:1 (`_vi` ↔ `_en`):** Sửa bất kỳ số liệu, tính năng hay kiến trúc nào ở hàm tiếng Việt (`get_docx_spec_*_vi`, `get_pptx_spec_*(..., "vi")`) thì **bắt buộc** phải cập nhật tương ứng ở hàm tiếng Anh (`get_docx_spec_*_en`, `get_pptx_spec_*(..., "en")`).
2. **Cú pháp In đậm Inline:** Engine `doc_slide_engine.py` chỉ parse cặp dấu `**chữ in đậm**`. Không để lẻ dấu `**` chưa đóng (script `verify_outputs.py` sẽ bắt lỗi nếu còn sót `**` thô trong file xuất ra).
3. **Không gây tràn chữ trên Slide `.pptx`:** Mỗi card trên slide 16:9 chỉ nên chứa **3–5 gạch đầu dòng súc tích** (tối đa ~45–55 từ/gạch đầu dòng).
4. **Ký tự an toàn trên Matplotlib (`chart_builder.py`):** Font `Segoe UI` trên Windows không có glyph cho các ký tự Unicode vòng tròn `① ② ③` hay mũi tên đặc biệt `──▶`. Chỉ dùng `[1] [2] [3]`, `-->` và `•` để biểu đồ PNG không bị ô vuông lỗi font. Sau khi sửa `chart_builder.py`, nên mở xem trực tiếp ảnh PNG trong `generators/assets/` để chắc chắn chữ không đè lên viền hộp.
5. **Bảo toàn Luận điểm Khác biệt > 40%:**
   - Ở **Phương án A (`VivaVerify AI`)**: Giữ vững 4 trụ cột vượt `Vivaproof` / `Prova` / `AI-Examination`: *(1) Bẻ lái giả định số liệu tức thì (Counterfactual Mutation)*, *(2) Chống thi hộ 3 lớp (eKYC + SmartVision + Độ trễ giọng nói)*, *(3) Cross-Viva Đồ án nhóm*, *(4) Phân loại Copy AI rỗng vs Ngộ nhận tư duy (Cognitive Misconception)*. Không dùng tên "Bản đồ lỗ hổng kiến thức" để tránh trùng **VioEdu**.
   - Ở **Phương án B (`SkillForge AI`)**: Giữ vững 4 trụ cột vượt `Hyperbound` / `Yoodli` / `EasyMED` / `FPT AI Enhance`: *(1) Vòng lặp tự động `vnSocial + Cuộc gọi lỗi -> Sim trong 5 phút`*, *(2) Chốt chặn pháp lý Kill-Switch (Thông tư 67 & Thông tư 18)*, *(3) Động cơ cảm xúc `anger_score` đa phương ngữ*, *(4) Sát hạch đa nhiệm vừa nói vừa tra soát chứng từ + cổng `vnFace`*.
