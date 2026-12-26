# Hồ sơ Tín dụng Sống: ghi chép Double Diamond

> File này ghi lại quá trình đi đến ý tưởng (Đề bài 01, BFSI).
> **Nội dung đầy đủ để nộp:** [Noi_Dung_Proposal_VI.md](../Phuong_An_C_Ho_So_Tin_Dung_Song/Noi_Dung_Proposal_VI.md). Khi hai file khác nhau, dùng bản proposal.
> Việc cần làm trước hạn 26/12/2026: [04_Tong_Hop_Cuoc_Thi_Va_Viec_Can_Nop.md](04_Tong_Hop_Cuoc_Thi_Va_Viec_Can_Nop.md).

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

- Hộ kinh doanh gặp nhiều thách thức khi vay ngân hàng, thường do thiếu tài sản bảo đảm và giấy tờ.
- Ngân hàng đã có gói tín chấp cho nhóm này, ví dụ VietinBank quảng bá hạn mức đến 1 tỷ đồng. Chỉ "vay không cần thế chấp" thì chưa đủ mới.
- Nghị định 94/2025/NĐ-CP cho phép thử nghiệm có kiểm soát giải pháp chấm điểm tín dụng. Nghị định này đã được sửa đổi năm 2026, cần đọc bản mới nhất.
- Theo nghiên cứu cũ của đội (`docs/01`, mục 1.2), chuyên viên khách hàng mất 3–5 giờ để soạn một tờ trình. **Cần tìm nguồn cho con số này.**
- Bảo hiểm cho tiểu thương cũng đã có sản phẩm, ví dụ BIC BizSafe.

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

## Điều đã học thêm khi viết proposal

- **MISA Lending là đối thủ gần nhất**, công bố đã giải ngân 40.090 tỷ đồng. Ít nhất một gói vay yêu cầu dùng phần mềm MISA từ 3 tháng, nên ý tưởng tập trung vào cửa hàng còn dùng sổ tay và chứng từ giấy.
- **Lượt khách chưa có bằng chứng là dự báo được khả năng trả nợ.** Chỉ dùng để đối chiếu, không trừ điểm.
- **Quy tắc cuộc thi vẫn dẫn Nghị định 13/2023**, dù nghị định này đã được thay bằng Nghị định 356/2025. Hồ sơ nêu cả hai.

So sánh đối thủ, quy mô thị trường, chỉ số AI, kiến trúc, rủi ro và nguồn trích dẫn nằm trong proposal.
