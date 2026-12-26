# HỒ SƠ TÍN DỤNG SỐNG

**Biến hoạt động thật của cửa hàng nhỏ thành bằng chứng mà ngân hàng kiểm tra được**

> File này được tạo tự động từ `generators/build_option_c.py`. Không sửa trực tiếp.

## TÓM TẮT

- **Vấn đề:** cửa hàng nhỏ khó vay vốn vì thiếu tài sản bảo đảm và sổ sách rõ ràng. Ngân hàng muốn cho vay nhưng tốn công kiểm chứng việc kinh doanh có thật hay không.
- **Giải pháp:** AI đọc chứng từ, đối chiếu với hoạt động thực tế tại cửa hàng, hỏi lại chủ cửa hàng khi số liệu mâu thuẫn, rồi lập hồ sơ có dẫn chứng cho từng nhận định.
- **Khác biệt:** các nền tảng hiện có chủ yếu dựa vào dữ liệu số có sẵn. Chúng tôi phục vụ cửa hàng còn dùng sổ tay, hóa đơn giấy và nhiều kênh bán.
- **Nguyên tắc:** AI không chấm đậu hay rớt. Chuyên viên ngân hàng xem bằng chứng và tự quyết định.

## 1. TÍNH PHÙ HỢP (20 điểm)

### 1.1. Mức độ phù hợp với đề bài

Đề bài 01 yêu cầu giải pháp AI giúp tổ chức BFSI nâng cao hiệu quả vận hành, quản trị rủi ro, tăng năng suất hoặc tối ưu trải nghiệm khách hàng. Hồ sơ Tín dụng Sống xử lý một khâu cụ thể: **thẩm định khoản vay nhỏ cho hộ kinh doanh**.

- **Vận hành và năng suất:** chuyên viên nhận hồ sơ đã được đọc, đối chiếu và sắp xếp.
- **Quản trị rủi ro:** mâu thuẫn giữa lời khai, chứng từ và hoạt động thực tế được nêu ra trước khi quyết định.
- **Trải nghiệm khách hàng:** chủ cửa hàng chụp giấy tờ và trả lời bằng giọng nói, không cần lập báo cáo tài chính.

### 1.2. Đối tượng mục tiêu

| Đối tượng | Bối cảnh | Nhu cầu |
|---|---|---|
| **Người trả tiền:** ngân hàng, công ty tài chính | Muốn mở rộng cho vay hộ kinh doanh nhưng mỗi khoản vay nhỏ vẫn cần thẩm định | Giảm công thẩm định mà vẫn kiểm soát rủi ro và có dấu vết kiểm toán |
| **Người vận hành:** chuyên viên khách hàng, thẩm định | Nhận ảnh hóa đơn, sổ tay, sao kê rời rạc | Biết ngay điều gì khớp, điều gì thiếu, cần hỏi gì |
| **Người dùng cuối:** chủ cửa hàng có mặt bằng cố định | Bán tại quầy và online, ghi chép chưa đầy đủ, ngại thủ tục | Chứng minh việc kinh doanh bằng những gì đang có |

Nhóm thử nghiệm đầu tiên là quán ăn, quán cà phê và tạp hóa, vì lượt khách tại chỗ có ý nghĩa để đối chiếu.

### 1.3. Phân tích và xác thực vấn đề

- **Quy mô lớn:** đến hết năm 2025 cả nước có khoảng **6,1 triệu hộ kinh doanh**, sử dụng gần 10 triệu lao động [1].
- **Khó tiếp cận vốn:** nghiên cứu trên Tạp chí Ngân hàng nêu ba hạn chế chính là tư cách pháp lý, tài sản bảo đảm và tính minh bạch tài chính [2].
- **Phụ thuộc tài sản bảo đảm:** theo PCI 2025 của VCCI, khoảng **75% doanh nghiệp** được khảo sát không thể vay nếu thiếu tài sản bảo đảm, và **93,5% khoản vay** yêu cầu tài sản bảo đảm [3]. Đây là số liệu doanh nghiệp, dùng làm tham chiếu cho hộ kinh doanh.
- **Chứng từ dễ sai:** khảo sát hộ kinh doanh 2026 của VCCI cho thấy **54,8%** không biết sửa hóa đơn khi có sai sót và **71,2%** khó thu thập thông tin khách hàng để hạch toán [1].

> **Vấn đề cần giải quyết**
>
> Làm sao để cửa hàng nhỏ chứng minh được việc kinh doanh của mình, và ngân hàng tin được bằng chứng đó mà không phải xuống tận nơi nhiều lần?
>
> **Giới hạn hiện tại:** đội chưa phỏng vấn trực tiếp. Kế hoạch là phỏng vấn 5 chủ cửa hàng và 2 chuyên viên tín dụng trong ngày đầu Vòng 2 để điều chỉnh câu hỏi và mẫu hồ sơ.

## 2. GIÁ TRỊ ĐỀ XUẤT VÀ TIỀM NĂNG (15 điểm)

### 2.1. Giá trị đề xuất

**Một hồ sơ, mọi nhận định đều bấm được về bằng chứng gốc.** Giá trị này trả lời trực tiếp nhu cầu của từng bên:

- **Chủ cửa hàng:** được đánh giá bằng hoạt động thật, và được giải thích trước khi bị hiểu sai.
- **Chuyên viên:** bớt thời gian nhập liệu và dò số, tập trung vào những điểm cần phán đoán.
- **Tổ chức tín dụng:** quy trình thống nhất giữa các chi nhánh, có dấu vết kiểm toán.

### 2.2. Tiềm năng ứng dụng thực tiễn

Quy mô được tính từ dưới lên theo **số hồ sơ mỗi năm × phí mỗi hồ sơ**. Số hộ kinh doanh có nguồn [1]; tỷ lệ và mức phí là giả định của đội, cần kiểm chứng khi thử nghiệm.

| Mức | Cách tính | Quy mô/năm |
|---|---|---|
| **TAM** | 6,1 triệu hộ × 1 hồ sơ × 100.000 đồng | **610 tỷ đồng** |
| **SAM** | Giả định 20% có mặt bằng cố định và nhu cầu vốn: 1,22 triệu hồ sơ | **122 tỷ đồng** |
| **SOM** | Mục tiêu đến năm 2: 30.000 hồ sơ/năm qua 2–3 tổ chức tín dụng | **3 tỷ đồng** |

![Hình 1. TAM – SAM – SOM theo phí hồ sơ (tỷ đồng/năm)](../generators/assets/market_C_vi.png)

*Hình 1. TAM – SAM – SOM theo phí hồ sơ (tỷ đồng/năm)*

### 2.3. Tác động dự kiến

| Chỉ số | Giả định hiện tại | Mục tiêu | Cách đo |
|---|---|---|---|
| Thời gian lập hồ sơ | 4 giờ | ≤ 1 giờ | Bấm giờ chuyên viên trên cùng bộ hồ sơ |
| Nhận định có dẫn chứng gốc | Chưa có số liệu | 100% | Kiểm tra tự động |
| Chủ cửa hàng tự hoàn tất | Chưa có số liệu | ≥ 80% | Thử với 5 chủ cửa hàng |

Nếu đạt mục tiêu, 1.000 hồ sơ sẽ tiết kiệm khoảng **3.000 giờ làm việc** (1.000 × 3 giờ). Mốc 4 giờ là giả định và sẽ được đo lại cùng chuyên viên tín dụng.

## 3. TÍNH ĐỔI MỚI SÁNG TẠO (15 điểm)

### 3.1. Bối cảnh cạnh tranh

| Giải pháp | Điểm mạnh | Khoảng trống |
|---|---|---|
| **MISA Lending** [4][5] | Kết nối ngân hàng với khách dùng phần mềm MISA; công bố đã giải ngân 40.090 tỷ đồng | Có gói vay yêu cầu dùng phần mềm từ 3 tháng, nên khó với cửa hàng còn dùng sổ tay |
| **Trusting Social** [6], **Kalapa** | Chấm điểm bằng dữ liệu thay thế, quy mô lớn | Kết quả là điểm số về người vay; không nhằm mô tả hoạt động tại cửa hàng |
| **FPT.AI eKYB** | Kiểm tra giấy tờ pháp lý và định danh | Tập trung vào pháp lý, không phải tình hình kinh doanh |
| **LLendify** (open source) [7] | Dùng LLM phân tích sao kê ngân hàng | Chỉ dựa vào sao kê, theo mẫu ngân hàng Mỹ |
| **Thẩm định thủ công** | Linh hoạt, có phán đoán của con người | Tốn thời gian, khó thống nhất giữa các chuyên viên |

### 3.2. Khác biệt và lợi thế

So với phần mô tả công khai của các giải pháp trên, **3 trong 7 mô-đun cốt lõi (43%)** là điểm mới mà đội chưa tìm thấy, vượt mức 30% của tiêu chí. Bảng dựa trên rà soát tài liệu công khai, không phải dùng thử sản phẩm.

| Mô-đun cốt lõi | Tình trạng trên thị trường | Điểm mới |
|---|---|---|
| 1. Định danh và ghi nhận đồng ý | Phổ biến | – |
| 2. Đọc hóa đơn, sao kê, sổ bán hàng | Phổ biến | – |
| 3. Tín hiệu hoạt động từ metadata camera | Chưa tìm thấy trong hồ sơ vay | **Có** |
| 4. Đối chiếu lời khai – chứng từ – hoạt động | Có đối chiếu giấy tờ; chưa thấy đủ ba nguồn | **Có** |
| 5. Phỏng vấn bằng giọng nói theo từng mâu thuẫn | Chưa tìm thấy | **Có** |
| 6. Hồ sơ tóm tắt cho chuyên viên | Có giải pháp tương tự | – |
| 7. Chuyên viên quyết định, có nhật ký | Phổ biến | – |

### 3.3. Mô hình giá trị và tiếp cận thị trường

- **Doanh thu:** tổ chức tín dụng trả theo hồ sơ, dự kiến 100.000 đồng, kèm phí tích hợp ban đầu. Chủ cửa hàng không trả phí.
- **Không thu hoa hồng theo khoản vay được duyệt,** để hệ thống không có động cơ làm đẹp hồ sơ.
- **Chi phí:** mục tiêu không quá 40.000 đồng/hồ sơ; sẽ đo thực tế ở Vòng 2 vì BTC chưa công bố đơn giá API.
- **Bước 1:** thử nghiệm với 1 tổ chức tín dụng và khoảng 50 cửa hàng. **Bước 2:** đề xuất VNPT giới thiệu tới khách hàng đang dùng Internet, camera. **Bước 3:** mở rộng sang gia hạn khoản vay.
- **Bảo hiểm cửa hàng** là hướng mở rộng về sau, luôn tách biệt và tự nguyện, không gắn với điều kiện vay.

## 4. PHƯƠNG PHÁP AI (25 điểm)

### 4.1. Cơ sở ứng dụng AI

- **Đầu vào không theo mẫu:** hóa đơn chụp nghiêng, sổ viết tay và sao kê nhiều định dạng cần OCR và mô hình ngôn ngữ, biểu mẫu cố định không xử lý được.
- **Câu hỏi phụ thuộc tình huống:** mỗi mâu thuẫn cần một câu hỏi riêng, và chủ cửa hàng trả lời bằng lời nói tự nhiên.
- **Nơi không dùng AI:** phép cộng, quy đổi kỳ và so sánh ngưỡng chạy bằng mã lệnh thông thường, để kết quả lặp lại và kiểm toán được.

### 4.2. Phương pháp và công nghệ AI

Mọi dữ liệu được chuyển thành **thẻ bằng chứng** gồm: chỉ số, giá trị, kỳ thời gian, nguồn, độ tin cậy và liên kết về bản gốc. Các công nghệ phối hợp quanh thẻ này.

| Công nghệ | Vai trò | Giới hạn | Cách khắc phục |
|---|---|---|---|
| **VNPT eKYC** | Đọc CCCD, kiểm tra người thật, so khớp khuôn mặt chủ cửa hàng | Không xác nhận quyền sở hữu cửa hàng | Đối chiếu tên với đăng ký kinh doanh |
| **VNPT SmartReader** | OCR hóa đơn, sao kê, sổ bán hàng | Chữ viết tay, ảnh mờ; bóc tách tốt nhất với giấy tờ đã có mẫu | Hiển thị ảnh cạnh số đọc được; độ tin cậy thấp thì chủ cửa hàng xác nhận |
| **Camera AI** | Metadata về lượt người và giờ hoạt động | Người vào cửa chưa chắc mua; phụ thuộc dữ liệu BTC cung cấp | Chỉ dùng khoảng ước lượng để đối chiếu, không suy ra doanh thu |
| **VNPT SmartVision** | Phát hiện người trong video mẫu khi metadata thiếu | Che khuất, đếm trùng, nhân viên đi lại | Vạch đếm ở cửa, đo sai số bằng đếm tay |
| **VNPT SmartVoice** | Đọc câu hỏi, chuyển câu trả lời thành văn bản | Tiếng ồn, giọng vùng miền, con số | Đọc lại con số để xác nhận; luôn có lựa chọn gõ chữ |
| **VNPT SmartBot** | Đặt câu hỏi theo mâu thuẫn, tóm tắt hồ sơ | Có thể bịa thông tin | Chỉ được dùng thẻ bằng chứng; câu không có nguồn bị loại tự động |
| **VNPT SmartUX** | Điều chỉnh giao diện theo hành vi chủ cửa hàng | Là SDK, không có API | Nhúng vào web; luồng chính vẫn chạy khi SDK tắt |

**Cách phát hiện mâu thuẫn:** (1) đưa số liệu về cùng kỳ, ví dụ số giao dịch mỗi ngày; (2) mỗi nguồn cho một khoảng giá trị kèm độ tin cậy; (3) nếu các khoảng không giao nhau và lệch quá ngưỡng (ban đầu 20%), hệ thống tạo một điểm cần làm rõ; (4) SmartBot đặt câu hỏi trung lập; (5) câu trả lời thành thẻ bằng chứng mới, **không ghi đè** số liệu cũ.

![Hình 2. Kịch bản demo, số liệu giả lập: lời khai lệch với camera và hóa đơn](../generators/assets/demo_C_vi.png)

*Hình 2. Kịch bản demo, số liệu giả lập: lời khai lệch với camera và hóa đơn*

Hướng dùng dữ liệu dòng tiền có cơ sở: một nghiên cứu về doanh nghiệp siêu nhỏ, nhỏ và vừa ở Malaysia đạt AUROC 0,806 khi thêm đặc trưng từ sao kê, cải thiện 24,6% so với chỉ dùng thông tin đăng ký vay [8]. **Lượt khách thì chưa có bằng chứng tương tự**, nên chúng tôi chỉ dùng để đối chiếu, không dự báo trả nợ.

### 4.3. Đánh giá chất lượng

| Chỉ số | Mục tiêu MVP | Phương pháp kiểm thử |
|---|---|---|
| Đọc đúng trường chính (F1) | ≥ 0.90 | 30 chứng từ giả lập hoặc đã ẩn danh, gán nhãn tay |
| Phát hiện mâu thuẫn (recall) | ≥ 90% | 40 hồ sơ giả lập, một nửa cài sẵn mâu thuẫn |
| Cảnh báo đúng (precision) | ≥ 80% | Cùng bộ 40 hồ sơ |
| Nhận định có nguồn hợp lệ | 100% | Kiểm tra tự động từng câu |
| Sai số đếm lượt người | ≤ 15% | So với đếm tay trên video mẫu |
| Nhận đúng con số qua giọng nói | ≥ 95% | 50 câu có số, sau bước xác nhận |

Đây là mục tiêu, chưa phải kết quả. Đội sẽ báo cáo cả trường hợp không đạt ở Vòng 2.

## 5. THIẾT KẾ VÀ KIẾN TRÚC (15 điểm)

### 5.1. Chức năng và luồng nghiệp vụ

- **Bước 1 – Đồng ý và định danh:** chủ cửa hàng chọn từng loại dữ liệu muốn chia sẻ, rồi xác thực bằng eKYC.
- **Bước 2 – Nộp bằng chứng:** chụp hóa đơn, sổ, sao kê; kết nối dữ liệu camera nếu có.
- **Bước 3 – Đối chiếu:** hệ thống đánh dấu **khớp**, **thiếu** hoặc **cần làm rõ**.
- **Bước 4 – Làm rõ:** trợ lý hỏi bằng giọng nói. Ví dụ: “Anh/chị cho biết 300 khách mỗi ngày, camera ghi nhận khoảng 80. Có phải phần còn lại là đơn online không?”
- **Bước 5 – Quyết định:** chuyên viên mở hồ sơ, xem bằng chứng gốc, yêu cầu bổ sung hoặc quyết định. Mọi thao tác được ghi nhật ký.

Cửa hàng không có camera vẫn dùng được: hồ sơ ghi “không có dữ liệu” và **không bị trừ điểm**.

### 5.2. Kiến trúc giải pháp

![Hình 3. Kiến trúc tổng thể và luồng dữ liệu](../generators/assets/arch_C_vi.png)

*Hình 3. Kiến trúc tổng thể và luồng dữ liệu*

- **Giao diện:** web di động cho chủ cửa hàng, bảng điều khiển cho chuyên viên (React, SmartUX SDK).
- **Điều phối:** dịch vụ FastAPI gọi API VNPT AI qua lớp trung gian, có hàng đợi và gọi lại khi lỗi.
- **Dữ liệu:** PostgreSQL lưu thẻ bằng chứng và nhật ký; ảnh gốc lưu riêng, mã hóa, phân quyền theo vai trò.
- **Triển khai:** đóng gói container, dự kiến chạy trên VNPT Cloud; ngân hàng tích hợp qua REST API.

### 5.3. Phạm vi MVP Vòng 2

| Thời gian | Nguyễn Hà Phúc | Đào Văn Huỳnh | Đầu ra |
|---|---|---|---|
| **Ngày 1** (30/12) | Mẫu thẻ bằng chứng, SmartReader | Giao diện nộp hồ sơ, eKYC | Đọc được 3 loại chứng từ |
| **Ngày 2** (31/12) | Bộ đối chiếu, metadata camera | Bảng điều khiển chuyên viên | Phát hiện mâu thuẫn từ đầu đến cuối |
| **Ngày 3** (01/01) | SmartBot, SmartVoice | Màn hình phỏng vấn, liên kết bằng chứng | Phỏng vấn và hồ sơ hoàn chỉnh |
| **Ngày 4** (02/01) | Đo chỉ số trên bộ kiểm thử | Sửa lỗi, triển khai, quay video | MVP và tài liệu song ngữ |

**Không làm trong MVP:** tự duyệt khoản vay, dự báo vỡ nợ, kết nối CIC hay ngân hàng thật, dữ liệu viễn thông, bảo hiểm.

## 6. TÍNH KHẢ THI VÀ RỦI RO (10 điểm)

### 6.1. Tính khả thi về dữ liệu

| Dữ liệu | Nguồn cho MVP | Quyền sử dụng |
|---|---|---|
| Chứng từ kinh doanh | Đội tự tạo 40 bộ hồ sơ giả lập | Dữ liệu của đội, không có người thật |
| Hoạt động tại cửa hàng | Metadata Camera AI do BTC cấp; video tự quay nếu cần | Theo điều khoản BTC; người trong video đồng ý |
| Giọng nói, khuôn mặt | Thành viên đội đóng vai | Đồng ý bằng văn bản, xóa sau cuộc thi |

Khi triển khai thật, chủ cửa hàng cung cấp dữ liệu của chính mình sau khi đồng ý. **Dữ liệu viễn thông của VNPT không được giả định là có sẵn;** chỉ đưa vào sau khi có cơ sở pháp lý và sự đồng ý riêng.

### 6.2. Quản trị rủi ro và tuân thủ

| Rủi ro | Biện pháp |
|---|---|
| **Dữ liệu cá nhân và hình ảnh khách** | Chỉ nhận số đếm, không nhận diện khuôn mặt khách, không lưu video; có thông báo tại cửa hàng; chủ cửa hàng rút lại đồng ý được. Ẩn danh theo Nghị định 13/2023 như quy tắc cuộc thi, đồng thời áp dụng Luật 91/2025/QH15 và Nghị định 356/2025 đã thay thế nghị định này [9]. |
| **Gian lận:** hóa đơn giả, thuê người ra vào | Đối chiếu nhiều nguồn và nhiều ngày, phát hiện hóa đơn trùng hoặc bất thường. Hệ thống giảm rủi ro chứ không loại bỏ hoàn toàn. |
| **Thiên lệch** với tiệm online, bán sỉ, không có camera | Lượt khách không tạo điểm trừ; so sánh theo loại hình; chủ cửa hàng luôn được giải thích. |
| **AI sai hoặc bịa** | Mỗi nhận định phải có nguồn; tính toán bằng mã lệnh; chuyên viên quyết định cuối cùng. |
| **Pháp lý ngành ngân hàng và AI** | Rà soát với tổ chức tín dụng xem có thuộc cơ chế thử nghiệm của Nghị định 94/2025, sửa đổi bởi Nghị định 382/2026 [10]. Tự phân loại rủi ro theo Luật Trí tuệ nhân tạo [11] và thiết kế theo hướng thận trọng như hệ thống rủi ro cao. |
| **Bản quyền** | Dùng thư viện giấy phép mở (React, FastAPI: MIT; PostgreSQL: PostgreSQL License) và ghi rõ giấy phép. |

## NGUỒN THAM KHẢO

- [1] Doanh nhân trẻ Việt Nam (25/04/2026), dẫn khảo sát VCCI 2026: doanhnhantrevietnam.vn/nghich-ly-61-trieu-ho-kinh-doanh-hon-84-van-so-lon-vi-sao-d27748.html
- [2] Tạp chí Ngân hàng: tapchinganhang.gov.vn/nang-cao-hieu-qua-hoat-dong-cap-tin-dung-cho-ho-kinh-doanh-tai-viet-nam-16667.html
- [3] VnExpress, dẫn PCI 2025: vnexpress.net/vcci-doanh-nghiep-khat-von-vi-rao-can-tai-san-the-chap-5093231.html
- [4] Báo Chính phủ về MISA Lending: baochinhphu.vn/hang-tram-ngan-ho-kinh-doanh-duoc-giai-ngan-40090-ty-dong-voi-misa-lending-102260818160940306.htm
- [5] Điều kiện gói vay trên MISA Lending: lending.misa.vn/1777/ra-mat-goi-vay-sieu-toc-cho-ho-kinh-doanh-tren-misa-lending-han-muc-toi-1-ty-dong/
- [6] VnExpress về VIB và Trusting Social: vnexpress.net/ngan-hang-dung-big-data-va-ai-de-cham-diem-tin-dung-4133297.html
- [7] LLendify: junayed-hasan.github.io/projects/llendify
- [8] AI-BAAM, arXiv:2510.16066: arxiv.org/abs/2510.16066
- [9] EY Việt Nam về Nghị định 356/2025: ey.com/vi_vn/technical/tax/tax-and-law-updates (mục Nghị định 356/2025/NĐ-CP)
- [10] Báo Chính phủ về Nghị định 382/2026: baochinhphu.vn/sua-doi-mot-so-quy-dinh-ve-co-che-thu-nghiem-co-kiem-soat-trong-linh-vuc-ngan-hang-102261007110836703.htm
- [11] Rajah & Tann về Luật Trí tuệ nhân tạo: rajahtannasia.com/?p=184653
