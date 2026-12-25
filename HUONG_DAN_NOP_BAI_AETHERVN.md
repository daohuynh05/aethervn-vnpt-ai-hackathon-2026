# Hướng dẫn Kiểm tra & Nộp Hồ sơ Vòng 1 (Hạn chót: 26/12/2026)
**Đội thi:** `AetherVN`  
**Thành viên:** `Nguyễn Hà Phúc` (Trưởng nhóm) & `Đào Văn Huỳnh`

---

## 1. Danh sách 8 File Thành phẩm Đã Sẵn sàng

### Bộ 1 – Phương án A: `VivaVerify AI` (Đề bài 03: Giáo dục)
Thư mục: `d:\daily app D\vnpt\Phuong_An_A_VivaVerify_AI\`
1. `Proposal_VivaVerify_AI_VI.docx` — Bản thuyết minh chi tiết Tiếng Việt (6 chương, 18 tiểu mục chuẩn thang 100đ)
2. `Proposal_VivaVerify_AI_EN.docx` — Bản thuyết minh chi tiết Tiếng Anh tương ứng 1:1
3. `Slide_VivaVerify_AI_VI.pptx` — Bộ Pitch Deck 14 slides Tiếng Việt (tỷ lệ 16:9, nhúng biểu đồ 300 DPI)
4. `Slide_VivaVerify_AI_EN.pptx` — Bộ Pitch Deck 14 slides Tiếng Anh (tỷ lệ 16:9, nhúng biểu đồ 300 DPI)

### Bộ 2 – Phương án B: `SkillForge AI` (Đề bài 01: BFSI)
Thư mục: `d:\daily app D\vnpt\Phuong_An_B_SkillForge_AI\`
1. `Proposal_SkillForge_AI_VI.docx` — Bản thuyết minh chi tiết Tiếng Việt (6 chương, 18 tiểu mục chuẩn thang 100đ)
2. `Proposal_SkillForge_AI_EN.docx` — Bản thuyết minh chi tiết Tiếng Anh tương ứng 1:1
3. `Slide_SkillForge_AI_VI.pptx` — Bộ Pitch Deck 14 slides Tiếng Việt (tỷ lệ 16:9, nhúng biểu đồ 300 DPI)
4. `Slide_SkillForge_AI_EN.pptx` — Bộ Pitch Deck 14 slides Tiếng Anh (tỷ lệ 16:9, nhúng biểu đồ 300 DPI)

---

## 2. Cách Chỉnh sửa Nhanh Thông tin Đội (Nếu Cần Đổi Vai trò / Tên Đội Thứ 2)

Mọi thông tin tên đội và thành viên nằm tập trung tại duy nhất file:
`d:\daily app D\vnpt\generators\team_config.py`

Nếu bạn muốn đổi tên đội cho bộ hồ sơ thứ hai hoặc cập nhật chức danh, chỉ cần sửa file đó rồi mở PowerShell chạy 1 lệnh (mất ~8 giây để cập nhật toàn bộ 8 file):
```powershell
python "d:\daily app D\vnpt\generators\build_all.py"
```

---

## 3. Lưu ý Chiến thuật Trước Khi Bấm Nộp trên `vnptai.io/sovereign-intelligence-now`

1. **Ngôn ngữ bắt buộc (Tiếng Việt VÀ Tiếng Anh):** Khi tải tài liệu lên cổng Portal của BTC, nhớ đính kèm **cả bản Tiếng Việt (`_VI`) và bản Tiếng Anh (`_EN`)** của Proposal `.docx` và Slide `.pptx` (hoặc xuất thêm `.pdf` từ PowerPoint nếu Portal yêu cầu PDF/ZIP).
2. **Quy định số bài nộp / đội thi:** Kiểm tra kỹ điều khoản trên Portal sau khi đăng nhập:
   - Nếu nộp **1 hồ sơ duy nhất cho đội `AetherVN`**:
     - Chọn **Phương án A (`VivaVerify AI`)** nếu ưu tiên màn Live Demo sân khấu dễ bùng nổ nhất và độ chắc chắn hoàn thành MVP 4 ngày đạt 95%.
     - Chọn **Phương án B (`SkillForge AI`)** nếu ưu tiên câu chuyện B2B Doanh thu lớn, đánh trúng hệ sinh thái Tổng đài/BFSI của VNPT & MoMo và khai thác được API độc đáo `vnSocial`.
   - Nếu BTC cho phép nộp nhiều đề tài hoặc đăng ký 2 nhóm riêng biệt: hai bộ hồ sơ đã được tách sang **Đề bài 03 (Giáo dục)** và **Đề bài 01 (BFSI)** để không tự cạnh tranh trực tiếp với nhau.
3. **Mở xem lướt 1 lượt trong MS Word & PowerPoint:** Kiểm tra hiển thị trên máy của bạn và lưu PDF dự phòng trước khi đóng gói nộp.
