# Ý tưởng C (NHÁP): Hồ sơ Tín dụng Sống cho Cửa hàng & Hộ kinh doanh nhỏ

> **Trạng thái:** bản nháp để đội thảo luận, chưa chốt. Thuộc **Đề bài 01 (BFSI)**.
> Thể lệ yêu cầu mỗi đội đề xuất **một ý tưởng**, nên nếu chọn C thì C thay thế phương án A và B.
> Hạn nộp Track 1: **26/12/2026**.

**Tóm tắt:** AI thu thập và đối chiếu bằng chứng cho thấy cửa hàng đang hoạt động thật, rồi lập hồ sơ có dẫn chứng để ngân hàng tự quyết định cho vay. AI **không** tự duyệt hay từ chối khoản vay.

---

## Điểm xuất phát: các mảnh ghép của VNPT

| Mảnh ghép | Vai trò trong ý tưởng | Dùng trong MVP? |
|---|---|---|
| Lõi AI (Vision / Voice / OCR) | Đọc chứng từ, phỏng vấn, đối chiếu | Có |
| Phần cứng biên (AI Camera, Wi-Fi Gateway) | Đếm lượt khách, ghi nhận giờ mở cửa | Camera: có, dùng metadata mẫu. Gateway: không |
| Đường truyền (Internet / 5G) | Kết nối cửa hàng; độ ổn định có thể là tín hiệu phụ | Không |
| Tệp khách hàng viễn thông | Kênh tiếp cận cửa hàng | Không |

Dữ liệu viễn thông không nằm trong 10 tài nguyên BTC cung cấp (xem `AGENTS.md`), nên chỉ đưa vào lộ trình và phải có sự đồng ý của khách hàng.

---

## Kim cương 1: Tìm đúng vấn đề

### Discover (mở rộng)

- Hộ kinh doanh gặp nhiều thách thức khi vay ngân hàng [1], thường do thiếu tài sản bảo đảm và giấy tờ.
- Ngân hàng đã có gói tín chấp cho nhóm này, ví dụ VietinBank quảng bá hạn mức đến 1 tỷ đồng [2]. Chỉ "vay không cần thế chấp" thì chưa đủ mới.
- Nghị định 94/2025/NĐ-CP cho phép thử nghiệm có kiểm soát giải pháp chấm điểm tín dụng [3]. Nghị định này đã được sửa đổi năm 2026, cần đọc bản mới nhất.
- Theo nghiên cứu cũ của đội (`docs/01`, mục 1.2), chuyên viên khách hàng mất 3–5 giờ để soạn một tờ trình. **Cần tìm nguồn cho con số này.**
- Bảo hiểm cho tiểu thương cũng đã có sản phẩm, ví dụ BIC BizSafe [4].

### Define (thu hẹp)

> **Làm sao để cửa hàng nhỏ chứng minh được sức khỏe kinh doanh, và ngân hàng tin được bằng chứng đó mà không phải cử người xuống nhiều lần?**

| Đối tượng | Nhu cầu |
|---|---|
| Chủ cửa hàng (người dùng) | Chứng minh năng lực kinh doanh khi sổ sách chưa đầy đủ |
| Chuyên viên khách hàng / thẩm định (người vận hành) | Có hồ sơ đã đối chiếu, biết điểm nào cần hỏi thêm |
| Ngân hàng, công ty tài chính (người trả tiền) | Giảm chi phí thẩm định, có dấu vết kiểm toán |

---

## Kim cương 2: Tìm đúng giải pháp

### Develop (mở rộng)

| Hướng | Điểm mạnh | Điểm yếu |
|---|---|---|
| **1. Hồ sơ tín dụng sống (đề xuất)** | Dùng được nhiều API VNPT, dễ demo | Phải xử lý kỹ quyền riêng tư |
| 2. Bảo hiểm cửa hàng, camera phát hiện rủi ro để giảm phí | Hợp với camera | Cần hãng bảo hiểm và dữ liệu tổn thất để định phí |
| 3. Vay kèm bảo hiểm | Hai nguồn doanh thu | Quá rộng cho 4 ngày; dễ vướng quy định cấm ép mua bảo hiểm khi vay |

Đề xuất hướng 1. Bảo hiểm có thể làm ở giai đoạn 2, như một dịch vụ tách biệt và tự nguyện.

### Deliver (chốt giải pháp)

1. **Đồng ý và định danh:** chủ cửa hàng chọn dữ liệu muốn chia sẻ, xác thực bằng VNPT eKYC.
2. **Đọc chứng từ:** SmartReader bóc tách hóa đơn, sổ bán hàng, sao kê.
3. **Tín hiệu tại cửa hàng:** metadata Camera AI cho biết số lượt khách và giờ hoạt động. Không nhận diện khuôn mặt khách.
4. **Đối chiếu:** so sánh số liệu giữa các nguồn, đánh dấu chỗ khớp, thiếu và mâu thuẫn.
5. **Phỏng vấn:** SmartVoice + SmartBot hỏi chủ cửa hàng về các điểm mâu thuẫn.
6. **Bàn giao:** chuyên viên nhận hồ sơ có dẫn chứng cho từng nhận định và tự ra quyết định.

**Kịch bản demo (số liệu giả lập):** chủ cửa hàng khai 300 khách/ngày, camera đếm 80 và hóa đơn khớp với khoảng 75. Hệ thống chỉ ra mâu thuẫn, hỏi lại, rồi ghi câu trả lời vào hồ sơ. Lời giải thích hợp lý, chẳng hạn phần lớn là đơn online, được ghi nhận kèm yêu cầu bổ sung chứng từ.

---

## Khác biệt dự kiến

| Nhóm hiện có | Trọng tâm (theo `docs/01`) | Phần C bổ sung |
|---|---|---|
| Trusting Social, Kalapa | Chấm điểm bằng dữ liệu thay thế | Bằng chứng xem lại được, thay vì chỉ một điểm số |
| FPT.AI eKYB | Giấy tờ pháp lý, định danh | Tín hiệu hoạt động thực tế tại cửa hàng |
| LOS nội bộ ngân hàng | Quy trình khoản vay | Tự động đối chiếu và phỏng vấn làm rõ |

**Chưa chứng minh được mức khác biệt ≥ 30%** theo tiêu chí 3.2. Cần rà soát lại tính năng hiện tại của từng đối thủ và repo open-source.

## Phạm vi MVP 4 ngày

- **Làm:** một cửa hàng mẫu, ba loại chứng từ, metadata camera mẫu, một lượt phỏng vấn, một màn hình hồ sơ cho chuyên viên.
- **Không làm:** tự duyệt khoản vay, dự báo vỡ nợ, kết nối CIC hoặc ngân hàng thật, dữ liệu viễn thông, bảo hiểm.

## Rủi ro và giả định cần kiểm chứng

- **Lượt khách có dự báo được khả năng trả nợ không?** Chưa tìm thấy bằng chứng, nên chỉ dùng để đối chiếu. Lịch sử thanh toán có cơ sở hơn, theo một nghiên cứu về doanh nghiệp nhỏ ở Ấn Độ [5].
- **Công bằng:** tiệm bán online hoặc bán sỉ có thể ít khách nhưng doanh thu cao. Không tự động trừ điểm; luôn cho chủ cửa hàng giải thích.
- **Dữ liệu cá nhân:** dẫn chiếu Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP [6], không dùng Nghị định 13/2023 đã bị thay thế. Cần rà soát thêm việc ghi hình khách tại cửa hàng.
- **Pháp lý tín dụng:** cần xác định hồ sơ đối chiếu có thuộc phạm vi "chấm điểm tín dụng" của Nghị định 94/2025 hay không.
- **Chưa có số liệu** về TAM–SAM–SOM, chi phí thẩm định và nhu cầu thực tế; chưa phỏng vấn cửa hàng hay ngân hàng nào.

## Việc đội cần quyết định

- [ ] Chọn C, hay giữ A hoặc B để nộp
- [ ] Nếu chọn C: chốt tên sản phẩm và loại cửa hàng làm mẫu
- [ ] Sau khi chốt: tạo Proposal DOCX và slide PPTX, tiếng Việt và tiếng Anh

## Nguồn

Các nguồn dưới đây lấy từ kết quả tìm kiếm, chưa đối chiếu với văn bản gốc. Cần mở đọc trước khi trích vào hồ sơ nộp.

1. [Tạp chí Ngân hàng: cấp tín dụng cho hộ kinh doanh](https://tapchinganhang.gov.vn/nang-cao-hieu-qua-hoat-dong-cap-tin-dung-cho-ho-kinh-doanh-tai-viet-nam-16667.html)
2. [Báo Đầu tư: giải pháp vay kinh doanh của VietinBank](https://baodautu.vn/vi-sao-nen-su-dung-giai-phap-vay-kinh-doanh-cua-ngan-hang-vietinbank-d518074.html)
3. [LuatVietnam: Nghị định 94/2025/NĐ-CP](https://luatvietnam.vn/tai-chinh/nghi-dinh-942025nd-cp-co-che-thu-nghiem-co-kiem-soat-trong-linh-vuc-ngan-hang-399142-d1.html)
4. [Giáo dục Việt Nam: BIC BizSafe](https://giaoduc.net.vn/bic-ra-mat-bo-doi-san-pham-moi-diem-tua-tai-chinh-cho-ho-kinh-doanh-va-nguoi-lao-dong-post262234.gd)
5. [NBER: dữ liệu thanh toán và tín dụng doanh nghiệp nhỏ tại Ấn Độ](https://conference.nber.org/conf_papers/f190349/f190349.pdf)
6. [EY: Nghị định 356/2025/NĐ-CP](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-so-356-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-bao-ve-du-lieu-ca-nhan)
