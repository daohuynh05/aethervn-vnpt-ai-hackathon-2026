# VNPT AI Hackathon 2026 – Team AetherVN (`VivaVerify AI` & `SkillForge AI`)

> **HẠN CHÓT NỘP VÒNG 1 (Track 1 – The Dreamer / Heat It Up):** **26/12/2026** tại https://vnptai.io/sovereign-intelligence-now  
> **Đội thi:** `AetherVN` — **Nguyễn Hà Phúc** & **Đào Văn Huỳnh**  
> **Ngôn ngữ hồ sơ bắt buộc của BTC:** **Song ngữ Tiếng Việt VÀ Tiếng Anh** (định dạng `.docx` + `.pptx`/slide).

Repository này chứa **trọn bộ mã nguồn sinh tài liệu tự động (Docs-as-Code)**, **bộ biểu đồ kiến trúc 300 DPI**, **báo cáo nghiên cứu đối thủ thị trường/open-source** và **8 file thành phẩm (`.docx` + `.pptx`)** cho cả 2 phương án dự thi của đội `AetherVN`:

1. **Phương án A – `VivaVerify AI` (Đăng ký Đề bài 03 – Giáo dục):** Hệ thống Xác thực Năng lực Thật & Chẩn đoán Ngộ nhận Tư duy qua Vấn đáp Socratic Tiếng Việt 5 phút trên hạ tầng Sovereign AI.
2. **Phương án B – `SkillForge AI` (Đăng ký Đề bài 01 – BFSI):** Nền tảng Huấn luyện Đóng vai Thực chiến & Chốt chặn Rủi ro Tuân thủ Tuyến đầu BFSI theo Thời gian thực từ Tín hiệu Mạng xã hội (`vnSocial`) và Cuộc gọi Thực tế.

3. **Phương án C – `Hồ sơ Tín dụng Sống` (Đề bài 01 – BFSI):** AI đối chiếu chứng từ, hoạt động thực tế và lời khai của cửa hàng nhỏ để lập hồ sơ vay có dẫn chứng. Xem [Phuong_An_C_Ho_So_Tin_Dung_Song](./Phuong_An_C_Ho_So_Tin_Dung_Song/); tạo lại bằng `python generators/build_option_c.py`.

---

## 1. Dành cho Đồng đội & AI Coding Agent Khi Vừa `git clone` Về

Nếu bạn mở repo này bằng **Antigravity, Cursor, Claude Code, Windsurf hoặc GitHub Copilot**, hãy yêu cầu AI đọc **`AGENTS.md`** đầu tiên. File [AGENTS.md](./AGENTS.md) đã đóng gói sẵn toàn bộ thể lệ cuộc thi, thang điểm 18 tiểu mục (100đ), danh mục chuẩn 10 tài nguyên VNPT AI và các quy tắc bất biến khi sửa bài.

### Câu lệnh mẫu (Prompt) để giao việc ngay cho AI sau khi clone:
```text
Hãy đọc file AGENTS.md và README.md để nắm toàn bộ bối cảnh cuộc thi VNPT AI Hackathon 2026, thang điểm 100 và kiến trúc sinh file DOCX/PPTX của repo này.
Sau đó giúp tôi [MÔ TẢ YÊU CẦU SỬA: ví dụ chỉnh sửa số liệu / thêm nội dung vào Phương án A / đổi vai trò thành viên], cập nhật đồng bộ cả bản Tiếng Việt và Tiếng Anh, chạy lại build_all.py và verify_outputs.py để đảm bảo 100% pass QA.
```

---

## 2. Cấu trúc Thư mục Toàn Dự án

```text
vnpt/
├── README.md                                   # Tổng quan dự án, hướng dẫn chạy & lưu ý nộp bài
├── AGENTS.md                                   # Chỉ dẫn chuyên sâu dành riêng cho AI Agent khi chỉnh sửa
├── HUONG_DAN_NOP_BAI_AETHERVN.md               # Hướng dẫn các bước kiểm tra & điền form nộp lên Portal
├── requirements.txt                            # Thư viện Python cần thiết để build DOCX, PPTX & PNG
│
├── Phuong_An_A_VivaVerify_AI/                  # [THÀNH PHẨM PHƯƠNG ÁN A - ĐỀ BÀI 03 GIÁO DỤC]
│   ├── Proposal_VivaVerify_AI_VI.docx          # Thuyết minh chi tiết Tiếng Việt (đủ 6 chương / 18 mục)
│   ├── Proposal_VivaVerify_AI_EN.docx          # Thuyết minh chi tiết Tiếng Anh (khớp 1:1 bản Việt)
│   ├── Slide_VivaVerify_AI_VI.pptx             # Pitch Deck 14 slides 16:9 Tiếng Việt
│   ├── Slide_VivaVerify_AI_EN.pptx             # Pitch Deck 14 slides 16:9 Tiếng Anh
│   └── Checklist_Kiem_Chung_A.md               # Bảng tự chấm 100đ + link đối thủ/số liệu để tra cứu
│
├── Phuong_An_B_SkillForge_AI/                  # [THÀNH PHẨM PHƯƠNG ÁN B - ĐỀ BÀI 01 BFSI]
│   ├── Proposal_SkillForge_AI_VI.docx          # Thuyết minh chi tiết Tiếng Việt (đủ 6 chương / 18 mục)
│   ├── Proposal_SkillForge_AI_EN.docx          # Thuyết minh chi tiết Tiếng Anh (khớp 1:1 bản Việt)
│   ├── Slide_SkillForge_AI_VI.pptx             # Pitch Deck 14 slides 16:9 Tiếng Việt
│   ├── Slide_SkillForge_AI_EN.pptx             # Pitch Deck 14 slides 16:9 Tiếng Anh
│   └── Checklist_Kiem_Chung_B.md               # Bảng tự chấm 100đ + link Thông tư 67, Thông tư 18 & đối thủ
│
├── generators/                                 # [BỘ MÁY SINH TÀI LIỆU & BIỂU ĐỒ TỰ ĐỘNG]
│   ├── team_config.py                          # Cấu hình tập trung Tên đội & Thành viên (sửa 1 chỗ ăn cả 8 file)
│   ├── chart_builder.py                        # Vẽ 12 biểu đồ PNG 300 DPI (Kiến trúc, TAM-SAM-SOM, Đối thủ)
│   ├── doc_slide_engine.py                     # Engine dàn trang Word (.docx) và PowerPoint 16:9 (.pptx)
│   ├── build_option_a.py                       # Toàn bộ nội dung học thuật/kinh doanh Phương án A (VI + EN)
│   ├── build_option_b.py                       # Toàn bộ nội dung nghiệp vụ/tuân thủ Phương án B (VI + EN)
│   ├── build_all.py                            # Script tổng: chạy 1 lệnh xuất lại toàn bộ 12 ảnh + 8 file
│   ├── verify_outputs.py                       # Script QA tự động kiểm tra đủ 18 mục rubric & không lỗi format
│   └── assets/                                 # 12 file PNG biểu đồ 300 DPI đã render sẵn
│
└── docs/                                       # [KHO TRI THỨC NGHIÊN CỨU THỊ TRƯỜNG BAN ĐẦU]
    ├── 01_Bao_Cao_28_De_Tai_Thi_Truong.md      # Nghiên cứu 28 đề tài thực tế qua 6 chủ đề & lọc vùng đỏ bão hòa
    └── 02_Phan_Tich_Sau_3_De_Tai_Chon_Loc.md   # Mổ xẻ sâu đối thủ SaaS Mỹ, VN & GitHub Open-source cho A & B
```

---

## 3. Cài đặt & Xuất lại Toàn bộ 8 File trong 10 Giây

Yêu cầu máy có **Python 3.10+**:

```bash
# 1. Cài đặt thư viện
pip install -r requirements.txt

# 2. Render lại 12 biểu đồ PNG (300 DPI) và xuất toàn bộ 8 file DOCX + PPTX
python generators/build_all.py

# 3. Chạy kiểm định chất lượng tự động (Rubric 18 tiểu mục + Slide count + Markdown leak check)
python generators/verify_outputs.py
```

> **Lưu ý quan trọng:** Không nên sửa tay trực tiếp trong file `.docx` hay `.pptx` nếu bạn còn định chạy lại `build_all.py` (vì script sẽ ghi đè file mới). Hãy sửa nội dung trong `generators/build_option_a.py`, `generators/build_option_b.py` hoặc `generators/team_config.py` để giữ đồng bộ 100%, chỉ tinh chỉnh tay trên Word/PowerPoint ở bước xuất PDF cuối cùng trước khi nộp.

---

## 4. Các Lưu ý Sống còn Trước Khi Nộp Hồ sơ Lên Cổng Cuộc thi

### 4.1. Quy tắc Đội thi & Chiến lược Chọn bài Nộp
- Thể lệ quy định mỗi đơn đăng ký đội thi đề xuất **01 ý tưởng giải pháp** và **không được thay đổi thành viên / hạng mục sau khi BTC xác nhận đăng ký**.
- **Nếu đội `AetherVN` chỉ nộp 01 bộ hồ sơ duy nhất:**
  - **Chọn Phương án A (`VivaVerify AI` – Đề bài 03 Giáo dục)** nếu muốn ưu tiên **độ chắc chắn hoàn thành MVP 4 ngày cao nhất (95%)**, màn Live Demo trực tiếp trên sân khấu cực kỳ kịch tính (mời BGK upload nóng 1 file PDF bất kỳ và vấn đáp trực tiếp qua mic/webcam), đồng thời khớp hoàn hảo với kinh nghiệm dự án EdTech/AI Co-Grader sẵn có của đội (như `CoGrade.vn`) và giám khảo khối Đại học (PGS.TS Nguyễn Trung Thành – NEU).
  - **Chọn Phương án B (`SkillForge AI` – Đề bài 01 BFSI)** nếu muốn ưu tiên **bài toán B2B Enterprise giá trị hợp đồng lớn**, khai thác API đặc sản `vnSocial` ít đội dùng, và đánh trúng nỗi đau tổng đài/tuyến đầu của chính Tập đoàn VNPT & MoMo.
- **Nếu muốn nộp cả 2 phương án:** Cần kiểm tra kỹ quy định trên Portal xem một cá nhân (theo số CCCD) có được tham gia 2 đội độc lập hay không. Tuyệt đối tuân thủ quy chế của BTC để tránh bị loại đáng tiếc.

### 4.2. Các "Bãi mìn" Đã Được Hóa giải (Không được sửa ngược lại!)
1. **Tiêu chí 3.2 bắt buộc chứng minh khác biệt ≥ 30% so với CẢ sản phẩm thương mại LẪN thư viện Open-Source:**
   - Trong cả A và B, chúng ta đã điểm mặt thẳng tên các đối thủ quốc tế (`Vivaproof`, `Prova`, `Hyperbound`, `Second Nature`, `Yoodli`), đối thủ nội địa (`VioEdu`, `Azota`, `DoIT`, `FPT AI Enhance`, `Prep.vn`) và các repo GitHub (`Agentic-Systems-Lab/AI-Examination`, `adamsuk/viva`, `FreedomIntelligence/EasyMED`), đồng thời chứng minh **4/7 mô-đun cốt lõi (= 57,1%) là sáng tạo mới**. Khi chỉnh sửa, **không được xóa bảng so sánh đối thủ này**.
2. **Tránh từ khóa bão hòa của VioEdu ở Phương án A:**
   - Tuyệt đối không đổi tên Phương án A thành *"Bản đồ lỗ hổng kiến thức (Learning Gap Mapper)"* vì trùng trực diện với tính năng trắc nghiệm của **VioEdu (FPT) / Clevai / OnLuyen**. Phải giữ đúng thuật ngữ chuyên sâu là **"Xác thực Năng lực qua Vấn đáp Socratic & Chẩn đoán Ngộ nhận Tư duy (Cognitive Misconception)"**.
3. **Độ khớp danh mục 10 tài nguyên VNPT AI:**
   - `VNPT SmartUX` trong danh mục BTC cung cấp **Tài khoản + SDK tích hợp Web/App (không có REST API)**. Trong tài liệu đã mô tả chính xác là tích hợp **SmartUX Web SDK** ở tầng Frontend — không được sửa nhầm thành "gọi REST API SmartUX".
   - Giữ vững kiến trúc triển khai trên **VNPT Cloud** (Nhà tài trợ Kim Cương của cuộc thi) và tuân thủ **Nghị định 13/2023/NĐ-CP** về bảo vệ dữ liệu cá nhân.

### 4.3. Mẹo Điền Form Đăng ký trên Website Cuộc thi
- Ở ô **"Kinh nghiệm tham gia Hackathon / Dự án liên quan (tối đa 1000 ký tự)"**: Hãy ghi nổi bật các dự án EdTech / AI thực tế mà thành viên đã xây dựng (ví dụ: nền tảng quản lý lớp học & chấm bài AI `CoGrade.vn`, ứng dụng tài chính cá nhân tích hợp AI `sotay-thuchi-ai`, các công cụ học ngôn ngữ AI...) để tăng điểm uy tín thực thi (Feasibility) trong mắt Hội đồng Giám khảo!
- Trước khi tải file lên Portal, hãy mở cả 8 file trên MS Word & PowerPoint kiểm tra nhanh một lượt và có thể *Save As PDF* kèm theo nếu cổng nộp yêu cầu định dạng PDF dự phòng.
