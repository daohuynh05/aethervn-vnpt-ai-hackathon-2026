# -*- coding: utf-8 -*-
"""
Generates complete Vietnamese and English Proposal (.docx) and Pitch Deck (.pptx)
for Option A: VivaVerify AI (Topic 03 - Education).
"""
import os
from team_config import TEAM_CONFIG
from doc_slide_engine import render_proposal_docx, render_pitch_pptx


def get_docx_spec_a_vi(assets_dir):
    members_line = ", ".join(f"{m['name']} ({m['role_vi'].split('|')[0].strip()})" for m in TEAM_CONFIG["members"])
    return {
        "lang": "vi",
        "primary_hex": "#0B3D91",
        "accent_hex": "#0284C7",
        "short_title": "VivaVerify AI – Vấn đáp Socratic Xác thực Năng lực",
        "topic_badge": "Đề bài 03: AI Phục vụ Đổi mới Giáo dục & Quản lý Nhà trường",
        "title": "VIVAVERIFY AI",
        "subtitle": "Hệ thống Xác thực Năng lực Thật & Chẩn đoán Ngộ nhận Tư duy qua Vấn đáp Socratic Tiếng Việt trên Hạ tầng Sovereign AI",
        "cover_meta": [
            ("Tên đội dự thi", f"**{TEAM_CONFIG['team_name']}**"),
            ("Thành viên đội thi", f"**Nguyễn Hà Phúc** (Trưởng nhóm – AI Architect & Backend)\n**Đào Văn Huỳnh** (Full-stack, SmartUX & Biometric Security)"),
            ("Hạng mục & Đề bài", "Track 1 – The Dreamer | **Đề bài 03: Đổi mới Giáo dục, Cá nhân hóa Học tập & Hỗ trợ Giáo viên**"),
            ("Tổ hợp VNPT AI sử dụng", "**6 Nền tảng:** VNPT SmartVoice • VNPT SmartReader • VNPT SmartBot • VNPT eKYC • VNPT SmartVision • VNPT SmartUX (trên **VNPT Cloud**)"),
            ("Ngày nộp hồ sơ", TEAM_CONFIG["submission_date"]),
        ],
        "exec_summary": [
            "**Bài toán cấp bách:** Hơn 86% sinh viên sử dụng GenAI làm bài tập/đồ án khiến phương thức chấm bài viết truyền thống mất hiệu lực, trong khi các công cụ quét văn bản AI (AI Detector) báo oan nặng trên tiếng Việt và giảng viên không thể bỏ ra 45–60 giờ mỗi kỳ để vấn đáp trực tiếp 200 sinh viên.",
            "**Giải pháp VivaVerify AI:** Tự động hóa phiên **Vấn đáp Socratic bằng giọng nói tiếng Việt trong 5 phút** ngay sau khi sinh viên nộp bài. Hệ thống đọc sâu báo cáo/bảng số liệu vừa nộp, đặt câu hỏi **Bẻ lái giả định tức thì (Counterfactual Mutation)** để vô hiệu hóa màn hình nhắc bài phụ, đồng thời xác thực sinh trắc học liên tục chống thi hộ.",
            "**Giá trị kép nhân văn:** Không biến AI thành 'cảnh sát bắt lỗi' đơn thuần — VivaVerify AI phân tách chính xác **Sao chép AI rỗng (Surface AI-Copy)** với **Ngộ nhận Khái niệm (Cognitive Misconception)**, tự động đưa phản ví dụ giúp sinh viên vỡ lẽ và xuất Bản đồ Ngộ nhận Tập thể giúp giảng viên điều chỉnh bài giảng.",
            "**Khác biệt ≥ 45% tính năng cốt lõi:** Vượt qua cả SaaS quốc tế mới nổi (Vivaproof, Prova) lẫn mã nguồn mở (AI-Examination) nhờ 4 cơ chế độc quyền: Bẻ lái giả định số liệu, Chống thi hộ đa tầng (eKYC + Vision + Độ trễ giọng nói), Cross-Viva bắt bệnh 'gánh team' đồ án nhóm và Chủ quyền dữ liệu 100% trên VNPT Cloud.",
        ],
        "blocks": [
            {"type": "h1", "text": "CHƯƠNG 1. TÍNH PHÙ HỢP & XÁC THỰC BÀI TOÁN THỰC TẾ [20 ĐIỂM]"},
            {"type": "h2", "text": "1.1. Mức độ phù hợp trực diện với Đề bài 03 của Ban Tổ chức (5 điểm)"},
            {"type": "p", "text": "Đề bài 03 đặt ra yêu cầu phát triển giải pháp AI phục vụ **đổi mới giáo dục, cá nhân hóa học tập, hỗ trợ giáo viên và nâng cao hiệu quả quản lý của nhà trường**. **VivaVerify AI** giải quyết trọn vẹn và đồng bộ cả ba trụ cột này thông qua việc tái định nghĩa khâu kiểm tra – đánh giá năng lực trong kỷ nguyên AI tạo sinh:"},
            {"type": "bullets", "items": [
                "**Hỗ trợ giảng viên giải phóng gánh nặng khảo thí:** Chuyển đổi quy trình hỏi vấn đáp thủ công tốn 15–20 phút/sinh viên thành quy trình duyệt **Chứng thư Xác thực Năng lực (Competency Proof Card)** kèm đoạn cắt âm thanh 30 giây, giảm **92% thời gian chấm bài** cho các lớp đông 100–250 sinh viên.",
                "**Cá nhân hóa học tập qua Chẩn đoán Ngộ nhận Tư duy:** Thông qua chế độ luyện bảo vệ thử (*Mock Viva*) và phân tích vết trượt lập luận khi sinh viên giải thích bằng lời, hệ thống chỉ ra đúng nút thắt hiểu sai bản chất và gợi mở bằng phản ví dụ Socratic thay vì giải hộ.",
                "**Nâng cao hiệu quả quản trị chất lượng & liêm chính học thuật của nhà trường:** Giúp các trường Đại học, Cao đẳng và Trường nghề ban hành chính sách *'Cho phép sử dụng AI có trách nhiệm'* một cách thực chất — đánh giá dựa trên mức độ làm chủ tri thức của người học trên hạ tầng dữ liệu chủ quyền Việt Nam.",
            ]},

            {"type": "h2", "text": "1.2. Xác định đối tượng mục tiêu & Phân tích chân dung người dùng (5 điểm)"},
            {"type": "p", "text": "Giải pháp được thiết kế cho mô hình B2B2C trong giáo dục đại học – nghề nghiệp và mở rộng sang đánh giá năng lực tuyển dụng doanh nghiệp, với 3 nhóm tác nhân có nhu cầu gắn kết chặt chẽ:"},
            {"type": "table", "widths": [1.5, 2.7, 2.7],
             "headers": ["Nhóm đối tượng", "Đặc điểm & Bối cảnh thực tế", "Nhu cầu cốt lõi cần giải quyết"],
             "rows": [
                 ["**1. Khách hàng chi trả (Economic Buyer)**\nBan Giám hiệu, Phòng Đào tạo & Khảo thí (~242 ĐH, ~300 CĐ/Nghề, HR Doanh nghiệp)",
                  "Đang chịu áp lực kiểm định chất lượng đầu ra ( chuẩn AUN-QA, ABET, Bộ GD&ĐT) giữa làn sóng sinh viên lạm dụng ChatGPT/Claude làm đồ án; lo ngại rò rỉ dữ liệu học thuật lên Cloud ngoại.",
                  "Cần công cụ khảo thí quy mô lớn, khách quan, lưu vết kiểm định rõ ràng, tích hợp mượt với LMS/vnEdu hiện hữu và tuân thủ tuyệt đối Nghị định 13/2023/NĐ-CP."],
                 ["**2. Người vận hành (Core Operator)**\nGiảng viên các học phần Đồ án, Tiểu luận, Kinh tế, CNTT, Kỹ thuật",
                  "Mỗi giảng viên phụ trách 3–4 lớp/học kỳ (150–250 sinh viên). Đọc báo cáo PDF thấy bài nào cũng trơn tru do AI viết nhưng không đủ quỹ thời gian để phỏng vấn từng em.",
                  "Cần biết nhanh trong 45 giây: SV nào hiểu thật, SV nào copy AI rỗng, ai 'ăn theo' trong đồ án nhóm, và cả lớp đang ngộ nhận kiến thức nào để giảng lại."],
                 ["**3. Người dùng cuối (End-User)**\nSinh viên Đại học, Cao đẳng & Học viên",
                  "Thường xuyên bị căng thẳng khi bảo vệ trước hội đồng, bức xúc khi làm thật nhưng bị phần mềm AI Detector báo oan, hoặc phải 'gánh team' cho thành viên lười biếng.",
                  "Cần môi trường luyện tập phản biện an toàn (Mock Viva) trước khi nộp bài và cơ chế chứng minh minh bạch phần đóng góp, năng lực tư duy thực của bản thân."],
             ]},

            {"type": "h2", "text": "1.3. Phân tích & Xác thực vấn đề từ số liệu thực tiễn (10 điểm)"},
            {"type": "p", "text": "Sự bùng nổ của các mô hình ngôn ngữ lớn đã tạo ra **'Cuộc khủng hoảng xác thực năng lực'** lớn nhất trong lịch sử giáo dục hiện đại. Bài toán được xác thực qua 4 tầng nguyên nhân và số liệu cụ thể:"},
            {"type": "bullets", "items": [
                "**Tỷ lệ sử dụng GenAI áp đảo làm vô hiệu hóa bài tập về nhà truyền thống:** Theo khảo sát toàn cầu của *Digital Education Council (2024–2025)* trên hơn 3.800 sinh viên đại học tại 16 quốc gia và các báo cáo giáo dục đại học trong nước, **86% sinh viên đã sử dụng AI trong việc học**, trong đó hơn 54% dùng hàng tuần để viết tiểu luận, tóm tắt tài liệu và sinh mã nguồn. Một bài báo cáo hoàn hảo trên giấy không còn phản ánh năng lực người nộp.",
                "**Sự phá sản của các công cụ quét văn bản AI (AI-Text Detectors) trên tiếng Việt:** Các nghiên cứu thực nghiệm từ *Stanford University* và thông báo chính thức của nhiều đại học lớn (*Vanderbilt, Northwestern*) chỉ ra rằng các bộ phát hiện văn bản AI (như Turnitin AI, GPTZero) có tỷ lệ **dương tính giả (False Positive)** cao đối với người viết không phải bản ngữ tiếng Anh và dễ dàng bị vô hiệu hóa chỉ bằng 1 câu lệnh biên tập lại (*paraphrasing*). Với tiếng Việt, sai số càng nghiêm trọng, gây xung đột tâm lý và thiếu căn cứ pháp lý để kỷ luật học vụ.",
                "**Điểm nghẽn 'Toán học Lịch trình' (Calendar Math Bottleneck) của thi vấn đáp truyền thống:** Theo số liệu thống kê Giáo dục Đại học của Bộ GD&ĐT, Việt Nam có hơn **2,2 triệu sinh viên đại học** với quy mô lớp học phần phổ biến từ 60–120 sinh viên. Nếu giảng viên dành 15 phút vấn đáp cho mỗi sinh viên trên 3 lớp học phần (240 sinh viên), giảng viên mất **60 giờ hỏi liên tục không nghỉ** — điều bất khả thi trong tuần thi cuối kỳ.",
                "**Nỗi đau 'Gánh team' (Free-riding) và Ngộ nhận ẩn sau đáp án đúng:** Trong các đồ án nhóm 4–5 người, giảng viên chỉ chấm chung 1 quyển báo cáo nên không thể bóc tách ai thực sự thiết kế hệ thống. Đồng thời, nhiều sinh viên áp dụng công thức/code mẫu ra kết quả đúng nhưng mang **ngộ nhận khái niệm (Cognitive Misconception)** trầm trọng mà bài chấm điểm tĩnh không thể phát hiện.",
            ]},
            {"type": "callout", "bg": "#EFF6FF", "border": "#0284C7",
             "title": "KẾT LUẬN XÁC THỰC BÀI TOÁN",
             "lines": [
                 "Vấn đáp trực tiếp (Viva-Voce) là 'tiêu chuẩn vàng' hàng trăm năm của giáo dục để kiểm chứng năng lực thật, nhưng trước đây không thể mở rộng quy mô (unscalable). Sự kết hợp giữa Giọng nói AI tiếng Việt, OCR hiểu tài liệu sâu và Định danh sinh trắc học của VNPT AI chính là chìa khóa mở khóa bài toán này ở quy mô hàng triệu người học."
             ]},

            {"type": "h1", "text": "CHƯƠNG 2. GIÁ TRỊ ĐỀ XUẤT, QUY MÔ THỊ TRƯỜNG & TÁC ĐỘNG DỰ KIẾN [15 ĐIỂM]"},
            {"type": "h2", "text": "2.1. Giá trị đề xuất cốt lõi (Core Value Proposition) (5 điểm)"},
            {"type": "p", "text": "**VivaVerify AI** chuyển dịch tư duy quản lý giáo dục từ *'Cấm đoán công cụ AI trong tuyệt vọng'* sang **'Xác thực năng lực làm chủ thực chất chỉ trong 5 phút'**, mang lại giá trị trực tiếp cho cả 3 phía:"},
            {"type": "bullets", "items": [
                "**Đối với Giảng viên:** Rút ngắn thời gian kiểm chứng 1 đồ án/tiểu luận từ 15 phút hỏi trực tiếp xuống **45 giây duyệt biên bản thông minh** (gồm điểm gợi ý theo từng tiêu chí Rubric, trích dẫn câu nói nguyên văn, cảnh báo gian lận và 3 đoạn audio highlight đắt giá nhất).",
                "**Đối với Sinh viên:** Xóa bỏ nỗi sợ bị nghi oan dùng AI; được luyện tập tư duy phản biện qua *Mock Viva* trước hạn nộp và được sửa tận gốc các ngộ nhận kiến thức thông qua phản ví dụ Socratic ngắn gọn.",
                "**Đối với Nhà trường & Doanh nghiệp tuyển dụng:** Sở hữu bằng chứng kiểm định năng lực sống động (âm thanh + sinh trắc học + đồ thị lập luận) lưu trữ an toàn 100% trên hạ tầng đám mây chủ quyền Việt Nam.",
            ]},

            {"type": "h2", "text": "2.2. Tiềm năng ứng dụng & Ước tính quy mô thị trường TAM – SAM – SOM (5 điểm)"},
            {"type": "p", "text": "Quy mô thị trường tại Việt Nam được ước tính theo phương pháp **Bottom-up (từ dưới lên)** dựa trên số lượng cơ sở giáo dục, quy mô người học thực tế và mức chi trả phần mềm khảo thí/LMS bình quân:"},
            {"type": "image", "path": os.path.join(assets_dir, "market_A_vi.png"), "width": 6.4,
             "caption": "Hình 2.1. Ước tính quy mô thị trường TAM – SAM – SOM và lộ trình doanh thu ARR 3 năm của VivaVerify AI tại Việt Nam."},
            {"type": "bullets", "items": [
                "**TAM – Tổng thị trường khả dụng (~680 Tỷ VNĐ/năm ~ 27,2 triệu USD):** Bao gồm ~2,2 triệu sinh viên tại 242 trường Đại học, ~1 triệu học viên tại các trường Cao đẳng/Dạy nghề, học sinh khối THPT tư thục/chất lượng cao (với đơn giá SaaS bình quân 150.000 VNĐ/người học/năm cho 2 học kỳ) cộng với thị trường sàng lọc hồ sơ năng lực kỹ thuật B2B HR Tech (~180 tỷ VNĐ/năm).",
                "**SAM – Thị trường phục vụ khả dụng (~210 Tỷ VNĐ/năm ~ 8,4 triệu USD):** Tập trung vào ~120 trường Đại học/Học viện khối Kinh tế, Công nghệ thông tin, Kỹ thuật (nơi hơn 65% môn học đánh giá qua tiểu luận, đồ án, bài tập lớn) và mạng lưới các trường đang kết nối hệ sinh thái giáo dục số **VNPT vnEdu**.",
                "**SOM – Thị trường mục tiêu Năm 1–2 (~24 Tỷ VNĐ/năm ~ 0,96 triệu USD):** Triển khai thương mại cho **18–25 trường/khoa tiên phong** trong Năm 1–2 (ưu tiên khối trường đối tác chiến lược của VNPT như Học viện Công nghệ Bưu chính Viễn thông PTIT, ĐH Kinh tế Quốc dân NEU, ĐH Bách Khoa, ĐHQG) với doanh thu trung bình 350–500 triệu VNĐ/trường/năm + gói doanh nghiệp kiểm tra ứng viên.",
            ]},

            {"type": "h2", "text": "2.3. Tác động dự kiến về kinh tế, năng suất và xã hội (5 điểm)"},
            {"type": "table", "widths": [1.8, 1.7, 1.7, 1.7],
             "headers": ["Chỉ số đo lường (KPI)", "Phương thức truyền thống", "Khi áp dụng VivaVerify AI", "Tác động ròng (Giả định hợp lý)"],
             "rows": [
                 ["**Thời gian giảng viên kiểm chứng 1 lớp 100 SV**", "25 giờ hỏi trực tiếp (15 phút/SV)", "**~1,5 giờ** duyệt Proof Card & nghe Audio Highlight", "**Tiết kiệm 94% giờ công** khảo thí trực tiếp"],
                 ["**Tỷ lệ phát hiện nộp bài AI rỗng / 'ăn theo nhóm'**", "< 15% (chỉ bắt được lỗi copy-paste lộ liễu)", "**> 90%** nhờ hỏi xoáy bẻ lái giả định & Cross-Viva", "**Giảm > 80%** hành vi nộp bài không hiểu bản chất"],
                 ["**Chi phí tổ chức hội đồng chấm sơ khảo đồ án**", "2–3 giảng viên ngồi hội đồng nhiều ngày", "1 giảng viên duyệt hậu kiểm trên Dashboard AI", "**Tiết kiệm 60–70%** chi phí vận hành khảo thí"],
                 ["**Tác động xã hội & Giáo dục**", "Cấm đoán cực đoan hoặc buông xuôi trước ChatGPT", "Học sinh dùng AI có trách nhiệm, hiểu sâu gốc rễ", "Nâng chuẩn chất lượng nhân lực số Make in Vietnam"],
             ]},

            {"type": "h1", "text": "CHƯƠNG 3. TÍNH ĐỔI MỚI SÁNG TẠO, CẠNH TRANH & THƯƠNG MẠI HÓA [15 ĐIỂM]"},
            {"type": "h2", "text": "3.1. Phân tích bối cảnh cạnh tranh (Quốc tế, Nội địa & Open-Source) (5 điểm)"},
            {"type": "p", "text": "Nhóm đã thực hiện khảo sát sâu cả các nền tảng EdTech thương mại quốc tế mới ra mắt giai đoạn 2025–2026, các giải pháp nội địa Việt Nam lẫn các kho mã nguồn mở trên GitHub để xác định chính xác khoảng trống công nghệ:"},
            {"type": "table", "widths": [1.65, 1.85, 1.6, 1.8],
             "headers": ["Nhóm đối thủ", "Đại diện tiêu biểu", "Ưu điểm hiện có", "Hạn chế / Khoảng trống chí tử"],
             "rows": [
                 ["**SaaS Vấn đáp Quốc tế (Mỹ/Châu Âu)**", "**Vivaproof** (`vivaproof.com` - NYU Stern), **Prova** (`prova.education`)", "Hỏi đáp giọng nói tiếng Anh sau khi nộp bài luận; chấm theo rubric có trích dẫn transcript.", "**Không chống được thi hộ hoặc bật ChatGPT màn hình phụ nhắc bài**; yếu với đồ án nhiều bảng số liệu/code tiếng Việt; dữ liệu lưu ở server nước ngoài."],
                 ["**Mã nguồn mở (GitHub Open-Source)**", "`Agentic-Systems-Lab/AI-Examination`, `adamsuk/viva`, `VivaBench`", "Cung cấp khung FastAPI + Whisper + GPT-4 hỏi đáp cơ bản từ file PDF.", "Luồng hỏi tuyến tính dễ đoán; không có định danh sinh trắc học, không bắt được 'gánh team' đồ án nhóm, không chẩn đoán ngộ nhận tư duy."],
                 ["**Công cụ Đạo văn & AI Detector**", "**Turnitin AI**, **GPTZero**, **DoIT / Kiểm Tài Liệu** (ĐHQGHN)", "Quét trùng lặp văn bản với kho dữ liệu cũ rất nhanh.", "**Thất bại trước văn bản do LLM sinh mới hoặc viết lại**; báo oan nặng trên tiếng Việt; không kiểm tra được tư duy thật."],
                 ["**EdTech Học thích ứng Nội địa**", "**VioEdu (FPT)**, **Clevai**, **OnLuyen**, **Azota**", "Mạnh về chấm trắc nghiệm/tự luận tĩnh và vẽ bản đồ lỗ hổng chuyên đề phổ thông.", "Chỉ biết học sinh làm đúng/sai trên giấy; **chưa có vấn đáp giọng nói Socratic thời gian thực** bám vào báo cáo đồ án đại học."],
             ]},

            {"type": "h2", "text": "3.2. Tính khác biệt & Chứng minh vượt ngưỡng ≥ 30% tính năng cốt lõi (5 điểm)"},
            {"type": "p", "text": "So với nền tảng gần nhất trên thế giới là *Vivaproof* và repo open-source *AI-Examination*, **VivaVerify AI sở hữu 4/7 mô-đun công nghệ cốt lõi hoàn toàn mới (chiếm 57,1% tính năng cốt lõi, vượt xa ngưỡng 30% của Ban Tổ chức)**:"},
            {"type": "image", "path": os.path.join(assets_dir, "comp_A_vi.png"), "width": 6.3,
             "caption": "Hình 3.1. Đối sánh định lượng 6 nhóm năng lực cốt lõi giữa VivaVerify AI với SaaS quốc tế, Open-source và công cụ hiện hữu."},
            {"type": "bullets", "items": [
                "**Đột phá 1 – Thuật toán 'Bẻ lái Giả định Tức thì' (Counterfactual Socratic Mutation):** Thay vì hỏi tóm tắt tĩnh (dễ bị sinh viên dùng điện thoại phụ chạy AI dịch câu trả lời để đọc theo), VivaVerify AI trích xuất con số/giả thuyết cụ thể ở Trang X trong chính bài nộp rồi **đảo ngược điều kiện biên ngay giữa cuộc thoại** (*'Nếu chi phí mẫu ở Bảng 3 tăng gấp đôi nhưng độ trễ yêu cầu giữ nguyên dưới 200ms, kiến trúc chương 4 của em phải bỏ thành phần nào?'*). Công cụ nhắc bài bên ngoài không có ngữ cảnh toàn cục để phản ứng kịp trong 3–5 giây.",
                "**Đột phá 2 – Lá chắn Chống Thi hộ & Nhắc bài Đa phương thức (Biometric + Vision + Acoustic Latency):** Kết hợp đồng thời `VNPT eKYC` (xác thực khuôn mặt + Liveness liên tục), `SmartVision` (phát hiện người thứ 2 ngồi cạnh nhắc bài) và **Phân tích nhịp độ nhận thức âm học** qua `SmartVoice` (bắt hiện tượng im lặng câu giờ 6–8 giây chờ AI sinh chữ rồi đọc đều tăm tắp không ngữ điệu tự nhiên).",
                "**Đột phá 3 – Cơ chế 'Cross-Viva Đồ án Nhóm' triệt tiêu nạn Free-rider:** Hệ thống tự sinh **câu hỏi giao diện chéo (Interface Probe)** — hỏi thành viên B về cấu trúc dữ liệu mà thành viên A truyền sang cho B. Thành viên chỉ đứng tên mà không trực tiếp làm sẽ bộc lộ độ lệch hiểu biết ngay lập tức.",
                "**Đột phá 4 – Phân tách 'Sao chép AI Rỗng' vs 'Ngộ nhận Tư duy' & Trị liệu Phản ví dụ:** Không dừng ở chấm điểm, hệ thống phân loại lỗi trả lời thành *Surface Copy* hay *Deep Misconception* (dựa trên kiến trúc Generate–Retrieve–Rerank) để đưa ra phản ví dụ Socratic giúp sinh viên tự ngộ ra lỗi sai, đồng thời tổng hợp **Bản đồ Ngộ nhận Tập thể** cho giảng viên.",
            ]},

            {"type": "h2", "text": "3.3. Mô hình kinh doanh & Chiến lược tiếp cận thị trường (Go-to-Market) (5 điểm)"},
            {"type": "bullets", "items": [
                "**Mô hình doanh thu linh hoạt (Hybrid Institutional SaaS):** (1) *Gói Khoa/Trường Đại học (Annual License):* 35.000 – 50.000 VNĐ/sinh viên/học kỳ (bao gồm không giới hạn lượt luyện Mock Viva cơ bản + 4 lượt Verified Viva chính thức/kỳ); (2) *Gói Doanh nghiệp Tuyển dụng (B2B HR Assessment):* 25.000 VNĐ/ứng viên xác thực bài test kỹ thuật; (3) *Biên lợi nhuận gộp dự kiến đạt ~72%* nhờ tối ưu chi phí token và hạ tầng nội địa VNPT Cloud.",
                "**Lợi thế kênh phân phối độc quyền cùng Hệ sinh thái VNPT (Co-Selling GTM):** Tích hợp VivaVerify AI thành **Add-on Module chính thức trên hệ sinh thái giáo dục VNPT vnEdu & VNPT LMS** (đang phục vụ hàng chục nghìn trường học và cơ sở đào tạo trên cả nước). Tiếp cận theo chiến lược *Bottom-up Faculty Adoption*: tặng miễn phí gói trải nghiệm 1 lớp học phần (100 SV) cho các giảng viên trẻ khối CNTT/Kinh tế (PTIT, NEU, Bách Khoa) → chứng minh tiết kiệm 90% giờ chấm → ký hợp đồng cấp Khoa/Trường.",
            ]},

            {"type": "h1", "text": "CHƯƠNG 4. PHƯƠNG PHÁP AI & KHAI THÁC HỆ SINH THÁI VNPT AI [25 ĐIỂM]"},
            {"type": "h2", "text": "4.1. Cơ sở khoa học của việc ứng dụng AI (Vì sao phương pháp truyền thống thất bại?) (5 điểm)"},
            {"type": "p", "text": "Bài toán vấn đáp đồ án/tiểu luận hoàn toàn **không thể giải quyết bằng lập trình quy tắc cứng (Rule-based) hay ngân hàng câu hỏi trắc nghiệm truyền thống** vì 3 lý do cốt lõi: (1) *Tính độc bản của đầu vào:* Mỗi quyển báo cáo có chủ đề, bảng biểu số liệu và lập luận riêng biệt, đòi hỏi năng lực đọc hiểu ngữ nghĩa sâu; (2) *Tính mở của ngôn ngữ nói tiếng Việt:* Sinh viên diễn đạt ý đúng bằng vô số cách nói tự nhiên, từ lóng chuyên ngành, phương ngữ Bắc – Trung – Nam hoặc tự sửa lời khi đang nói; (3) *Yêu cầu thích ứng thời gian thực:* Câu hỏi thứ $k+1$ phải phụ thuộc trực tiếp vào lỗ hổng vừa bộc lộ ở câu trả lời thứ $k$ theo đúng phương pháp truy vấn Socratic."},

            {"type": "h2", "text": "4.2. Phối hợp chuyên sâu 6 nền tảng VNPT AI & Công nghệ mở rộng (15 điểm)"},
            {"type": "p", "text": "VivaVerify AI được thiết kế theo kiến trúc **Sovereign Multi-Agent Orchestration**, khai thác tối đa sức mạnh cộng hưởng của **6 sản phẩm lõi trong danh mục tài nguyên VNPT AI**, kết hợp có chọn lọc với công cụ phân tích cây cú pháp mã nguồn mở khi xử lý đồ án lập trình:"},
            {"type": "table", "widths": [1.35, 1.95, 1.8, 1.8],
             "headers": ["Nền tảng VNPT AI", "Vai trò & Cơ chế khai thác trong VivaVerify", "Giới hạn tự nhiên của công nghệ", "Giải pháp kỹ thuật khắc phục & Phối hợp"],
             "rows": [
                 ["**1. VNPT SmartReader**\n(OCR & Bóc tách)", "OCR báo cáo PDF/ảnh chụp, bóc tách cấu trúc chương mục, bảng số liệu thực nghiệm và trích xuất tóm tắt từng phân đoạn kèm tọa độ trang (`page_num`).", "Với đồ án chứa code hoặc sơ đồ kiến trúc phức tạp, OCR thuần văn bản có thể mất quan hệ cấu trúc.", "Kết hợp bộ parser `Tree-sitter AST` (mã nguồn mở MIT) cho tệp mã nguồn để nối hàm code với thuyết minh PDF thành **Claim-Evidence Graph**."],
                 ["**2. VNPT eKYC**\n(OCR ID, Liveness, Compare Face)", "Định danh sinh viên đầu phiên (so khớp selfie webcam với thẻ SV/CCCD) và kiểm tra `Liveness face` định kỳ chống dùng ảnh tĩnh/video deepfake thi hộ.", "Kiểm tra quá dày có thể gây gián đoạn trải nghiệm nói của sinh viên.", "Chạy kiểm tra Liveness ngầm bất đồng bộ (non-blocking) mỗi 45 giây trên luồng khung hình webcam mà không ngắt luồng thu âm."],
                 ["**3. VNPT SmartVision**\n(Phát hiện người/mặt)", "Giám sát khung hình thời gian thực để phát hiện xuất hiện **người thứ 2 ngồi cạnh nhắc bài** (`person_count > 1`) hoặc rời khỏi vị trí thi.", "Góc khuất camera hoặc người nhà đi ngang qua phía xa ở phòng trọ.", "Kết hợp ngưỡng kích thước bounding-box & thời gian xuất hiện liên tục > 3 giây trùng lúc đang thu âm để tránh báo động giả."],
                 ["**4. VNPT SmartVoice**\n(STT, TTS, Summary)", "TTS đọc câu hỏi Socratic tự nhiên; STT chuyển lời giải thích của SV thành văn bản thời gian thực; `Summary` tổng hợp biên bản bảo vệ cuối phiên.", "Thuật ngữ chuyên ngành tiếng Anh pha tiếng Việt (code-switching như *overfitting, cashflow*) dễ bị STT phiên âm lệch.", "Bơm danh sách từ khóa chuyên ngành trích từ chính bài PDF (Contextual Vocabulary Post-Correction) vào bước hậu xử lý transcript."],
                 ["**5. VNPT SmartBot**\n(LLM + RAG trên tài liệu)", "Vận hành 3 tác tử: *(a) Counterfactual Question Mutator*, *(b) Misconception Classifier* (Generate-Retrieve-Rerank), *(c) Rubric Evidence Scorer*.", "Rủi ro ảo giác (LLM hỏi về chi tiết không có trong bài của sinh viên) hoặc độ trễ sinh câu hỏi dài.", "Ép cơ chế **Citation-Grounded Prompting** (mọi câu hỏi phải gắn `chunk_id` có thật trong bài nộp) + Pre-generate nhánh câu hỏi dự phòng để giữ độ trễ < 1.8s."],
                 ["**6. VNPT SmartUX**\n(Adaptive UI/UX SDK)", "Tự động biến đổi giao diện theo đối tượng & trạng thái: giao diện *Mock Viva* ấm áp có gợi ý từng bước; giao diện *Verified Viva* tối giản tập trung cao độ.", "Không có REST API trực tiếp mà hoạt động qua SDK trên Web/App.", "Tích hợp trực tiếp SmartUX Web SDK vào React Frontend để thu thập hành vi rê chuột/do dự và tối ưu luồng thao tác giảm lo âu thi cử."],
             ]},

            {"type": "h2", "text": "4.3. Phương pháp đánh giá chất lượng & Bộ chỉ số đo lường AI (5 điểm)"},
            {"type": "p", "text": "Chất lượng đầu ra AI của VivaVerify được kiểm định nghiêm ngặt qua 5 chỉ số gắn trực tiếp với yêu cầu nghiệp vụ khảo thí đại học:"},
            {"type": "bullets", "items": [
                "**Độ đồng thuận chấm điểm với Giảng viên (Human-AI Grading Agreement):** Đo bằng hệ số **Quadratic Weighted Kappa (QWK)** trên tập bài kiểm thử có 2 giảng viên chấm độc lập. *Mục tiêu nghiệm thu: QWK ≥ 0.80*.",
                "**Độ trung thực dẫn chiếu tài liệu (Citation Faithfulness / Anti-Hallucination Rate):** Tỷ lệ câu hỏi AI sinh ra trỏ đúng tới đoạn văn/bảng số liệu có thật trong bài nộp của sinh viên. *Mục tiêu: ≥ 98.5%* (tự động hủy và sinh lại nếu verifier phát hiện thiếu trích dẫn).",
                "**Độ chính xác nhận dạng tiếng nói chuyên ngành (Domain-adapted WER) & Độ trễ hội thoại (Turn-taking Latency):** *Mục tiêu: WER ≤ 7.5%* sau bước hiệu chỉnh thuật ngữ theo ngữ cảnh bài nộp; thời gian phản hồi từ lúc sinh viên dứt lời đến khi AI cất tiếng hỏi câu tiếp theo **P95 < 1.8 giây**.",
                "**Độ chính xác phân loại 'Copy AI rỗng' vs 'Ngộ nhận Tư duy' (Macro-F1 Score):** Thử nghiệm trên bộ kịch bản 3 nhóm hành vi chuẩn hóa. *Mục tiêu: Macro-F1 ≥ 0.85*.",
                "**Độ tin cậy chống thi hộ sinh trắc học:** True Acceptance Rate **TAR ≥ 99.0%** tại mức False Acceptance Rate **FAR ≤ 0.1%** trên API `VNPT eKYC`.",
            ]},

            {"type": "h1", "text": "CHƯƠNG 5. THIẾT KẾ NGHIỆP VỤ, KIẾN TRÚC HỆ THỐNG & PHẠM VI MVP [15 ĐIỂM]"},
            {"type": "h2", "text": "5.1. Thiết kế chức năng cốt lõi & Luồng nghiệp vụ xuyên suốt (5 điểm)"},
            {"type": "bullets", "items": [
                "**Bước 1 – Thiết lập Học phần (Giảng viên – 2 phút):** Giảng viên tạo đợt nộp bài trên Web/LMS, tải lên Rubric chấm điểm (hoặc chọn mẫu chuẩn) và bật ngưỡng thời lượng vấn đáp (mặc định 5 phút, 4 câu hỏi thích ứng).",
                "**Bước 2 – Nộp bài & Bóc tách Tri thức (Sinh viên – Tự động):** Sinh viên tải file PDF báo cáo (kèm link repo code nếu có) và khai báo phần việc cá nhân nếu là bài nhóm. `SmartReader` lập tức dựng đồ thị luận điểm trong ~15 giây.",
                "**Bước 3 – Phiên Vấn đáp Socratic 5 phút (Sinh viên ↔ AI):** `VNPT eKYC` xác thực khuôn mặt → AI chào hỏi và đặt câu hỏi mở đầu kiểm tra khái niệm nền → Dựa trên câu trả lời qua `SmartVoice`, AI thực hiện **Bẻ lái giả định số liệu** ở câu 2 & 3, và hỏi **Cross-Viva giao diện nhóm** ở câu 4. Nếu phát hiện ngộ nhận ở chế độ luyện tập, AI đưa phản ví dụ để sinh viên tự sửa.",
                "**Bước 4 – Duyệt Chứng thư Năng lực & Bản đồ Lớp (Giảng viên – Human-in-the-Loop):** Giảng viên mở Dashboard xem bảng xếp hạng mức độ làm chủ bài làm, nghe 30 giây audio highlight các câu trả lời mấu chốt, xem **Heatmap Ngộ nhận của cả lớp** và bấm phê duyệt điểm cuối cùng.",
            ]},

            {"type": "h2", "text": "5.2. Kiến trúc tổng thể hệ thống trên hạ tầng VNPT Cloud (5 điểm)"},
            {"type": "image", "path": os.path.join(assets_dir, "arch_A_vi.png"), "width": 6.45,
             "caption": "Hình 5.1. Kiến trúc tích hợp 6 nền tảng VNPT AI của VivaVerify AI triển khai trên hạ tầng đám mây chủ quyền VNPT Cloud."},
            {"type": "p", "text": "Toàn bộ hệ thống được đóng gói dạng Container Microservices triển khai trên **VNPT Cloud** (đạt chuẩn ATTT Cấp độ 3 & ISO/IEC 27001): Frontend React/Next.js nhúng **SmartUX SDK** và WebRTC Audio/Video Stream; Backend **FastAPI (Python)** bất đồng bộ điều phối trạng thái phiên vấn đáp qua Redis, lưu trữ vector trích đoạn bài nộp trên **Qdrant** và dữ liệu nghiệp vụ trên **PostgreSQL**, kết nối chuẩn **LTI 1.3** để nhúng thẳng vào Moodle, Canvas và **vnEdu**."},

            {"type": "h2", "text": "5.3. Xác định phạm vi MVP Vòng 2 (4 ngày: 29/12/2026 – 02/01/2027) (5 điểm)"},
            {"type": "p", "text": "Với đội hình tinh gọn 2 kỹ sư thực chiến (**Nguyễn Hà Phúc** & **Đào Văn Huỳnh**), phạm vi MVP trong 96 giờ Vòng 2 (*Hack It Up*) được cắt gọn sắc bén để đảm bảo **vận hành xuyên suốt (End-to-End) 100% không lỗi khi Ban Giám khảo trực tiếp cầm mic kiểm thử**:"},
            {"type": "table", "widths": [1.3, 2.8, 2.8],
             "headers": ["Giai đoạn 4 ngày", "Nguyễn Hà Phúc (AI Architect & Backend)", "Đào Văn Huỳnh (Full-stack, SmartUX & eKYC)"],
             "rows": [
                 ["**Ngày 1 (29/12)**\nKhởi tạo & Ingestion", "Tích hợp API `SmartReader` bóc tách PDF báo cáo → xây dựng module trích xuất *Claim-Evidence JSON* gắn số trang.", "Dựng giao diện Web App (Next.js), luồng Upload PDF + tích hợp webcam gọi API `VNPT eKYC` (Compare Face + Liveness)."],
                 ["**Ngày 2 (30/12)**\nLõi Socratic Voice", "Xây dựng Multi-Agent trên `SmartBot` (sinh câu hỏi gốc + Bẻ lái giả định số liệu + phân loại Ngộ nhận) nối `SmartVoice` STT/TTS.", "Xây dựng phòng thi Voice WebRTC thời gian thực, đo độ trễ phản xạ âm thanh, tích hợp `SmartVision` cảnh báo nhiều người trong khung hình."],
                 ["**Ngày 3 (31/12)**\nDashboard & SmartUX", "Hoàn thiện pipeline chấm Rubric dẫn chứng + gọi `SmartVoice Summary` xuất biên bản & gom cụm Bản đồ Ngộ nhận lớp học.", "Tích hợp `SmartUX SDK` (2 chế độ Mock vs Verified Viva), hoàn thiện Dashboard Giảng viên có trình phát Audio Highlight 30s."],
                 ["**Ngày 4 (01–02/01)**\nKiểm thử & Đóng gói", "Chạy kiểm thử trên 20 bộ đồ án mẫu (CNTT & Kinh tế), đo WER, Latency, chống ảo giác và tinh chỉnh prompt tiếng Việt.", "Triển khai lên Cloud, tối ưu UX chống lỗi mất mạng giữa chừng, quay video demo thực tế và hoàn thiện tài liệu thuyết minh Vòng 2."],
             ]},

            {"type": "h1", "text": "CHƯƠNG 6. TÍNH KHẢ THI DỮ LIỆU, QUẢN TRỊ RỦI RO & TUÂN THỦ [10 ĐIỂM]"},
            {"type": "h2", "text": "6.1. Tính khả thi về dữ liệu & Phương án kiểm thử hợp pháp (5 điểm)"},
            {"type": "bullets", "items": [
                "**Không phụ thuộc dữ liệu mật của nhà trường trong giai đoạn MVP:** VivaVerify AI hoạt động theo cơ chế **Zero-shot / Case-specific Grounded RAG** trên chính tài liệu người dùng tải lên tại thời điểm thi kết hợp với Rubric của giảng viên, không đòi hỏi thu thập hàng triệu bài văn lịch sử để train lại LLM từ đầu.",
                "**Bộ dữ liệu kiểm thử chuẩn hóa cho Vòng 2:** Đội thi tự xây dựng và thu thập hợp pháp **30 bộ báo cáo tiểu luận/đồ án mẫu tiếng Việt** (thuộc 3 nhóm ngành: Khoa học dữ liệu/CNTT, Kinh tế – Tài chính, Quản trị Marketing từ nguồn khóa luận công khai và bài làm có sự đồng thuận bằng văn bản của sinh viên tình nguyện), đi kèm **60 phiên thu âm đóng vai 3 kịch bản** (*Hiểu sâu tự làm – Đọc chép ChatGPT – Tự làm nhưng ngộ nhận khái niệm*) để đo lường khách quan độ chính xác của hệ thống.",
            ]},

            {"type": "h2", "text": "6.2. Quản trị rủi ro kỹ thuật, Đạo đức AI & Tuân thủ Nghị định 13/2023/NĐ-CP (5 điểm)"},
            {"type": "table", "widths": [1.8, 2.2, 2.9],
             "headers": ["Nhóm rủi ro trọng yếu", "Nguy cơ ảnh hưởng thực tế", "Biện pháp phòng ngừa & Giảm thiểu trong thiết kế"],
             "rows": [
                 ["**1. Bảo vệ dữ liệu cá nhân & Sinh trắc học (Nghị định 13/2023/NĐ-CP)**", "Dữ liệu khuôn mặt, giọng nói và bài làm học thuật của sinh viên thuộc nhóm dữ liệu cá nhân nhạy cảm.", "• Bắt buộc màn hình **Explicit Consent** nêu rõ mục đích trước khi mở mic/cam.\n• Mã hóa AES-256 khi lưu trữ và TLS 1.3 khi truyền tải trên **VNPT Cloud** nội địa.\n• Tự động xóa ảnh/video Liveness thô sau thời hạn công bố điểm phúc khảo (14–30 ngày), chỉ giữ biên bản điểm đã mã hóa định danh."],
                 ["**2. Ảo giác AI (Hallucination) & Chấm điểm thiếu công bằng**", "LLM hỏi chi tiết không có trong bài hoặc đánh giá thấp sinh viên rụt rè, nói lắp, giọng địa phương nặng.", "• **Citation Guardrail:** Câu hỏi không có `page_ref` hợp lệ bị chặn tự động.\n• Cho phép sinh viên bấm **'Xin diễn đạt lại' (1 lần/câu)** và không trừ điểm lỗi phát âm/ngập ngừng tự nhiên.\n• **100% Human-in-the-Loop:** AI chỉ gợi ý điểm kèm audio bằng chứng; Giảng viên giữ quyền chốt điểm cuối và có luồng phúc khảo trực tiếp."],
                 ["**3. Sự cố kết nối mạng / Micro của sinh viên**", "Rớt mạng giữa phiên vấn đáp 5 phút gây mất bài hoặc hoảng loạn.", "• Cơ chế **Stateful Checkpoint theo từng câu hỏi**: lưu tức thì từng lượt trả lời; khi kết nối lại, hệ thống khôi phục từ câu kế tiếp với biến thể câu hỏi tương đương để đảm bảo công bằng."],
                 ["**4. Sở hữu trí tuệ & Mã nguồn mở**", "Vi phạm license thư viện bên thứ ba.", "• Chỉ sử dụng bộ API chính thức của VNPT AI và các thư viện phụ trợ giấy phép mở thương mại sạch (**MIT / Apache 2.0** như FastAPI, React, Qdrant, Tree-sitter), công khai đầy đủ danh mục SBOM/License."],
             ]},
        ],
    }


def get_docx_spec_a_en(assets_dir):
    return {
        "lang": "en",
        "primary_hex": "#0B3D91",
        "accent_hex": "#0284C7",
        "short_title": "VivaVerify AI – Sovereign Socratic Viva-Voce Platform",
        "topic_badge": "Topic 03: AI for Educational Innovation & Institutional Management",
        "title": "VIVAVERIFY AI",
        "subtitle": "Sovereign Vietnamese Socratic Viva-Voce & Cognitive Misconception Diagnostics Platform",
        "cover_meta": [
            ("Team Name", f"**{TEAM_CONFIG['team_name']}**"),
            ("Team Members", "**Nguyen Ha Phuc** (Team Lead – AI Architect & Backend Integration)\n**Dao Van Huynh** (Full-stack Engineer, SmartUX & Biometric Security)"),
            ("Track & Official Topic", "Track 1 – The Dreamer | **Topic 03: Educational Innovation, Personalized Learning & Teacher Support**"),
            ("VNPT AI Stack Leveraged", "**6 Core Platforms:** VNPT SmartVoice • VNPT SmartReader • VNPT SmartBot • VNPT eKYC • VNPT SmartVision • VNPT SmartUX (hosted on **VNPT Cloud**)"),
            ("Submission Date", TEAM_CONFIG["submission_date"]),
        ],
        "exec_summary": [
            "**The Crisis:** Over 86% of university students now use GenAI for coursework, rendering static written grading obsolete. Meanwhile, AI-text detectors suffer from severe false positives in Vietnamese, and lecturers face a 'calendar math bottleneck'—needing 50+ hours to orally interview 200 students.",
            "**The Sovereign Solution:** **VivaVerify AI** conducts an automated, **5-minute Socratic voice defense in Vietnamese** immediately upon assignment submission. It builds a page-grounded Claim-Evidence Graph of the student's report and asks **Counterfactual Mutation questions** that defeat real-time second-screen AI coaching while continuously verifying student identity.",
            "**Dual Pedagogical Value:** Going beyond policing, VivaVerify AI separates **Surface AI-Copying** from genuine **Cognitive Misconceptions**, delivering 60-second Socratic counter-examples that help students self-correct while generating a Cohort Misconception Heatmap for lecturers.",
            "**≥ 45% Core Feature Differentiation:** Outperforms both emerging US SaaS (Vivaproof, Prova) and GitHub open-source repos (`AI-Examination`) via 4 proprietary pillars: Counterfactual Data Mutation, Multi-layer Biometric + Acoustic Latency Anti-Proxy Shield, Group-Project Cross-Viva (free-rider detection), and 100% domestic academic data sovereignty on VNPT Cloud.",
        ],
        "blocks": [
            {"type": "h1", "text": "CHAPTER 1. RELEVANCE & REAL-WORLD PROBLEM VALIDATION [20 POINTS]"},
            {"type": "h2", "text": "1.1. Direct Alignment with Competition Topic 03 (5 points)"},
            {"type": "p", "text": "Topic 03 calls for AI solutions driving **educational innovation, personalized learning, teacher empowerment, and institutional governance**. **VivaVerify AI** addresses all three dimensions simultaneously by transforming assessment from static artifact grading into scalable oral competency verification:"},
            {"type": "bullets", "items": [
                "**Empowering Educators:** Compresses 15–20 minutes of manual 1-on-1 oral questioning per student into a **45-second faculty review** of an evidence-linked Competency Proof Card with 30-second audio highlights—cutting grading workload by **92%**.",
                "**Personalized Formative Learning:** Through low-stakes *Mock Viva* rehearsals and spoken reasoning analysis, the platform pinpoints underlying **Cognitive Misconceptions** and guides learners to self-discovery via Socratic counter-examples.",
                "**Institutional Governance & Academic Integrity:** Enables Vietnamese universities and vocational colleges to adopt progressive *'Responsible AI-Use'* policies backed by verifiable biometric and oral mastery records hosted on sovereign infrastructure.",
            ]},

            {"type": "h2", "text": "1.2. Target Audience & Multi-Stakeholder Persona Analysis (5 points)"},
            {"type": "table", "widths": [1.55, 2.65, 2.7],
             "headers": ["Stakeholder Segment", "Characteristics & Operational Context", "Core Unmet Needs"],
             "rows": [
                 ["**1. Economic Buyers**\nUniversity Leadership, Academic Affairs & QA Offices (~242 Universities, ~300 Colleges, HR Tech)",
                  "Under intense accreditation pressure (AUN-QA, ABET, MOET standards) as LLM-generated submissions surge; bound by strict data residency and Decree 13 privacy rules.",
                  "Scalable, auditable competency verification seamlessly plugged into existing LMS / vnEdu systems without sending academic IP offshore."],
                 ["**2. Daily Operators**\nUniversity Lecturers & Capstone Supervisors (IT, Economics, Engineering)",
                  "Manage 3–4 cohorts per semester (150–250 students). Written reports all look polished due to ChatGPT, yet 1-on-1 oral exams are logistically impossible.",
                  "Instant visibility into who truly mastered the work, who free-rode in group projects, and which conceptual misconceptions afflict the class."],
                 ["**3. End-Users**\nUniversity/College Students & Job Candidates",
                  "Anxious about high-stakes oral defenses, frustrated by false accusations from unreliable AI text detectors, and burdened by non-contributing teammates.",
                  "Safe pre-submission practice (Mock Viva) to fix blind spots and fair, objective recognition of authentic individual mastery."],
             ]},

            {"type": "h2", "text": "1.3. Problem Analysis & Empirical Market Validation (10 points)"},
            {"type": "bullets", "items": [
                "**Ubiquitous GenAI Adoption Invalidates Unproctored Written Grading:** According to the *Digital Education Council Global Student Survey (2024–2025)* across 3,839 students, **86% actively use AI in their studies** (54% weekly or daily). Grading the final PDF alone measures prompt engineering rather than human comprehension.",
                "**Failure of Text-Based AI Detectors in Vietnamese:** Empirical studies (*Stanford HAI*) and policy reversals by leading universities (*Vanderbilt, Northwestern*) confirm that statistical text detectors yield unacceptable false-positive rates on non-English/academic prose and collapse against simple paraphrasing prompts, creating legal and ethical dead-ends for Vietnamese faculties.",
                "**The 'Calendar Math Bottleneck' in Vietnamese Higher Education:** Vietnam serves over **2.2 million university students** (MOET Higher Education Statistics) where 60–120 student cohorts are standard. Conducting a 15-minute oral check across 240 students requires **60 continuous hours** of faculty time per exam cycle.",
                "**Group Project Free-Riding & Hidden Misconceptions:** Over 70% of applied courses rely on 4–5 member team projects where single-artifact grading masks free-riders. Furthermore, students often reach correct numerical outputs via memorized templates while harboring deep conceptual misconceptions.",
            ]},
            {"type": "callout", "bg": "#EFF6FF", "border": "#0284C7",
             "title": "PROBLEM VALIDATION TAKEAWAY",
             "lines": [
                 "The oral viva-voce has always been academia's gold standard for verifying authentic understanding, held back only by human faculty time. Combining VNPT AI's Vietnamese speech, document intelligence, and biometric APIs unlocks oral verification at national scale."
             ]},

            {"type": "h1", "text": "CHAPTER 2. VALUE PROPOSITION, MARKET SIZING & EXPECTED IMPACT [15 POINTS]"},
            {"type": "h2", "text": "2.1. Core Value Proposition (5 points)"},
            {"type": "p", "text": "**VivaVerify AI** shifts institutions from *'futile AI prohibition'* to **'5-minute authentic mastery verification'**: lecturers reclaim 92% of oral assessment time via citation-backed Proof Cards; honest students gain protection against false AI accusations and free-riding teammates; and universities gain sovereign, accreditation-ready learning evidence."},

            {"type": "h2", "text": "2.2. Practical Application Scope & Bottom-Up TAM – SAM – SOM (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "market_A_en.png"), "width": 6.4,
             "caption": "Figure 2.1. Bottom-up Vietnam TAM – SAM – SOM estimation and 3-year ARR projection for VivaVerify AI."},
            {"type": "bullets", "items": [
                "**TAM (~680 Billion VND/yr ~ $27.2M):** ~2.2M university students across 242 universities + ~1.0M vocational/college students & private high-schoolers (~150,000 VND/student/year across 2 semesters) plus Vietnam's B2B technical recruitment pre-screening market (~180B VND/yr).",
                "**SAM (~210 Billion VND/yr ~ $8.4M):** ~120 Vietnamese universities and academies specializing in IT, Economics, Business, and Engineering with heavy project/essay coursework, alongside institutions connected to the **VNPT vnEdu** digital ecosystem.",
                "**SOM Year 1–2 (~24 Billion VND/yr ~ $0.96M):** Capturing **18–25 flagship faculties and universities** (starting with strategic VNPT ecosystem partners such as PTIT, NEU, HUST, VNU) at ~350–500M VND/institution/year plus initial enterprise HR Tech pilots.",
            ]},

            {"type": "h2", "text": "2.3. Quantified Economic, Productivity & Social Impact (5 points)"},
            {"type": "table", "widths": [1.8, 1.7, 1.7, 1.7],
             "headers": ["Impact Metric (KPI)", "Traditional Baseline", "With VivaVerify AI", "Net Quantified Impact"],
             "rows": [
                 ["**Faculty Review Time (100-student cohort)**", "25 hours live interviewing (15 min/student)", "**~1.5 hours** reviewing Proof Cards & 30s audio clips", "**94% reduction** in synchronous grading hours"],
                 ["**Blind AI-Copy & Free-Rider Detection**", "< 15% (catches only verbatim plagiarism)", "**> 90%** via counterfactual & cross-viva probes", "**> 80% drop** in uncomprehended submissions"],
                 ["**Preliminary Viva Panel Cost**", "2–3 lecturers across multiple days", "Automated async screening + 1 faculty sign-off", "**60–70% operational cost savings** per semester"],
                 ["**Educational Quality**", "Binary right/wrong summative scores", "Pinpoints exact class misconceptions pre-finals", "Higher graduate competency & responsible AI literacy"],
             ]},

            {"type": "h1", "text": "CHAPTER 3. INNOVATION, COMPETITIVE DIFFERENTIATION & GTM [15 POINTS]"},
            {"type": "h2", "text": "3.1. Competitive Landscape Analysis (Global SaaS, Local & Open-Source) (5 points)"},
            {"type": "table", "widths": [1.65, 1.85, 1.6, 1.8],
             "headers": ["Category", "Representative Solutions", "Current Strengths", "Critical Blind Spots / Gaps"],
             "rows": [
                 ["**Global Oral Viva SaaS (2025–2026)**", "**Vivaproof** (`vivaproof.com`), **Prova** (`prova.education`)", "English post-submission voice Q&A mapped to rubrics.", "**Vulnerable to proxy test-takers & second-screen ChatGPT Voice coaching**; weak on Vietnamese tables/code & group projects; offshore cloud storage."],
                 ["**Open-Source GitHub Repos**", "`Agentic-Systems-Lab/AI-Examination`, `adamsuk/viva`, `VivaBench`", "Basic FastAPI + Whisper + GPT-4 oral Q&A over uploaded PDFs.", "Predictable linear prompts; zero continuous biometric anti-proxy, zero group cross-viva, zero misconception taxonomy."],
                 ["**Plagiarism & Text AI Detectors**", "**Turnitin AI**, **GPTZero**, **DoIT** (VNU)", "Fast string-matching against historical corpora.", "**Broken against paraphrased LLM outputs**; high false positives on Vietnamese writing; zero comprehension testing."],
                 ["**Local Adaptive EdTech**", "**VioEdu (FPT)**, **Clevai**, **OnLuyen**, **Azota**", "Strong K-12 MCQ knowledge-gap mapping & static essay OCR.", "Evaluates static answers only; **no real-time Socratic voice defense** anchored to university capstones/reports."],
             ]},

            {"type": "h2", "text": "3.2. Proof of ≥ 30% Core Feature Differentiation (Achieving 57% Novelty) (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "comp_A_en.png"), "width": 6.3,
             "caption": "Figure 3.1. Core capability benchmark comparing VivaVerify AI against US SaaS, GitHub open-source, and legacy tools."},
            {"type": "p", "text": "Compared against both *Vivaproof* and open-source *AI-Examination*, **4 out of 7 core architectural modules (57.1% of core functionality)** in VivaVerify AI are net-new innovations tailored to real-world higher-education vulnerabilities:"},
            {"type": "bullets", "items": [
                "**1. Real-Time Counterfactual Socratic Mutation:** Dynamically alters a specific numerical assumption or constraint inside the student's own Table/Diagram mid-conversation (*'In Table 3 on page 8, if latency doubles while memory stays capped, which module in your Chapter 4 design breaks first?'*), defeating second-screen real-time AI helpers.",
                "**2. Multi-Layer Biometric & Acoustic Latency Anti-Proxy Shield:** Fuses `VNPT eKYC` (Student ID face match + continuous liveness), `SmartVision` (detecting a second person coaching off-camera), and `SmartVoice` cognitive response-latency & prosody profiling (flagging unnatural 7-second pauses followed by monotone screen-reading).",
                "**3. Group-Project Cross-Viva (Interface Probing):** Eliminates free-riding by questioning Member B on boundary assumptions and data handoffs connecting Member A's module to Member B's work.",
                "**4. Misconception vs. Surface-Copy Triage + Sovereign Deployment:** Separates honest conceptual misunderstandings (remediated immediately via a Socratic counter-example) from hollow AI copying, running 100% on **VNPT Cloud**.",
            ]},

            {"type": "h2", "text": "3.3. Value Creation Model & Go-to-Market Strategy (5 points)"},
            {"type": "bullets", "items": [
                "**Revenue Model:** B2B Institutional SaaS Tier (~35,000–50,000 VND/student/semester or 350–500M VND/university annual license) + B2B HR Tech candidate verification API (~25,000 VND/candidate), targeting **~72% gross margin** on VNPT Cloud.",
                "**VNPT Ecosystem Co-Selling GTM:** Distributed as a native **Sovereign Assessment Add-on for VNPT vnEdu & VNPT LMS** via LTI 1.3. Land-and-expand motion: free 1-cohort pilot (100 students) for Computer Science & Economics lecturers (PTIT, NEU, HUST) → department-wide rollout → university QA contract.",
            ]},

            {"type": "h1", "text": "CHAPTER 4. AI METHODOLOGY & VNPT AI ECOSYSTEM ORCHESTRATION [25 POINTS]"},
            {"type": "h2", "text": "4.1. Rationale for AI Application (5 points)"},
            {"type": "p", "text": "Rule-based scripts and static question banks cannot verify unique student projects because every submission contains distinct hypotheses, tables, and architectures; spoken Vietnamese explanations involve regional accents, bilingual technical terms, and self-corrections; and true Socratic probing requires conditioning Question $k+1$ dynamically on the exact logical flaw exposed in Answer $k$."},

            {"type": "h2", "text": "4.2. Deep Orchestration of 6 VNPT AI Platforms & Complementary Tools (15 points)"},
            {"type": "table", "widths": [1.35, 1.95, 1.8, 1.8],
             "headers": ["VNPT AI Resource", "Specific Role in VivaVerify AI", "Inherent Technical Limitation", "Mitigation & Cross-API Synergy"],
             "rows": [
                 ["**1. VNPT SmartReader**", "OCRs PDF/scanned submissions, extracting sections, experimental tables, and summaries tagged with exact `page_num` coordinates.", "Pure text OCR loses code AST relationships in software engineering capstones.", "Paired with open-source `Tree-sitter AST` (MIT) for code attachments, merging prose + tables + code into a unified **Claim-Evidence Graph**."],
                 ["**2. VNPT eKYC**", "Verifies student identity against ID card (`Compare face`) and runs periodic `Liveness face` checks against photo/replay spoofing.", "Synchronous checks could interrupt conversational flow.", "Executed asynchronously on sampled webcam frames every 45 seconds off the critical audio thread."],
                 ["**3. VNPT SmartVision**", "Detects unauthorized second persons (`person_count > 1`) coaching the student within the room frame.", "Passersby in shared dorms could cause false flags.", "Applies bounding-box area threshold + >3s persistence filter correlated with active speech segments."],
                 ["**4. VNPT SmartVoice**", "Delivers natural Vietnamese Socratic TTS, real-time STT transcription, and post-viva `Conversation Summary`.", "Vietnamese-English code-switching (e.g., *backpropagation, EBITDA*) may incur phonetic drift.", "Injects document-specific glossary extracted by `SmartReader` into contextual transcript post-correction."],
                 ["**5. VNPT SmartBot**", "Powers 3 specialized LLM RAG agents: *Counterfactual Mutator*, *Misconception Classifier*, and *Rubric Evidence Judge*.", "Potential hallucination of non-existent claims or multi-second generation delay.", "Enforces **Citation-Grounded JSON schemas** (every question must cite a verified `chunk_id`) + speculative pre-generation of follow-up branches."],
                 ["**6. VNPT SmartUX**", "SDK dynamically switches UI between supportive *Mock Viva* mode and distraction-free *Verified Viva* mode based on user telemetry.", "Operates as client-side SDK rather than backend REST endpoint.", "Embedded directly in the Next.js client to adapt visual cues, timer pacing, and cognitive load."],
             ]},

            {"type": "h2", "text": "4.3. AI Quality Evaluation Framework & Target Benchmarks (5 points)"},
            {"type": "bullets", "items": [
                "**Human-AI Rubric Agreement:** **Quadratic Weighted Kappa (QWK) ≥ 0.80** benchmarked against dual-blind human faculty grading.",
                "**Citation Faithfulness (Anti-Hallucination):** **≥ 98.5%** of generated questions verifiably grounded in an extracted `SmartReader` chunk.",
                "**Speech & Conversational Responsiveness:** Domain-corrected Vietnamese **WER ≤ 7.5%**; end-to-end voice turn-taking **P95 Latency < 1.8 seconds**.",
                "**Diagnostic Classification Accuracy:** **Macro-F1 ≥ 0.85** across 3 controlled behavioral classes (*Authentic Mastery*, *Surface AI-Copy*, *Conceptual Misconception*).",
                "**Biometric Verification Accuracy:** **TAR ≥ 99.0% at FAR ≤ 0.1%** via `VNPT eKYC`.",
            ]},

            {"type": "h1", "text": "CHAPTER 5. SOLUTION DESIGN, SYSTEM ARCHITECTURE & 4-DAY MVP [15 POINTS]"},
            {"type": "h2", "text": "5.1. Core Functional Design & End-to-End Business Flow (5 points)"},
            {"type": "bullets", "items": [
                "**1. Rubric Setup (Lecturer – 2 mins):** Upload course rubric & configure 5-minute adaptive viva window.",
                "**2. Submission & Graph Indexing (Student – 15s):** Upload PDF report; `SmartReader` builds the page-linked Claim-Evidence Graph.",
                "**3. 5-Minute Socratic Voice Defense:** `VNPT eKYC` + `SmartVision` activate → 4 adaptive spoken turns via `SmartVoice` & `SmartBot` (Baseline Concept → Counterfactual Data Mutation → Edge-Case Probe → Group Cross-Viva / Misconception Counter-example).",
                "**4. Faculty Sign-Off (Human-in-the-Loop – 45s):** Lecturer inspects the Competency Proof Card, plays 30s audio highlights, views the Cohort Misconception Heatmap, and approves final grades.",
            ]},

            {"type": "h2", "text": "5.2. System Architecture on Sovereign VNPT Cloud (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "arch_A_en.png"), "width": 6.45,
             "caption": "Figure 5.1. VivaVerify AI microservice architecture orchestrating 6 VNPT AI platforms on VNPT Cloud."},
            {"type": "p", "text": "Deployed as containerized microservices on **VNPT Cloud** (ISO 27001 / Level-3 Information Security): Next.js WebRTC client with **SmartUX SDK**; asynchronous Python **FastAPI** orchestrator with Redis session state; **Qdrant** vector store + **PostgreSQL** evidence database; and standard **LTI 1.3** connectors for seamless Moodle, Canvas, and **vnEdu** integration."},

            {"type": "h2", "text": "5.3. Round 2 MVP Scope (4-Day Sprint: Dec 29, 2026 – Jan 2, 2027) (5 points)"},
            {"type": "table", "widths": [1.35, 2.75, 2.8],
             "headers": ["4-Day Sprint", "Nguyen Ha Phuc (AI Architect & Backend)", "Dao Van Huynh (Full-stack, SmartUX & eKYC)"],
             "rows": [
                 ["**Day 1 (Dec 29)**\nIngestion & eKYC", "Integrate `SmartReader` PDF/table parsing → build page-anchored *Claim-Evidence Graph* builder.", "Scaffold Next.js UI, PDF uploader, and live webcam `VNPT eKYC` Face Compare + Liveness gate."],
                 ["**Day 2 (Dec 30)**\nSocratic Voice Core", "Implement `SmartBot` multi-agent prompts (Counterfactual Mutator + Misconception Classifier) wired to `SmartVoice` STT/TTS.", "Build real-time WebRTC audio room, cognitive latency timer, and `SmartVision` multi-person frame alert."],
                 ["**Day 3 (Dec 31)**\nDashboard & UX", "Build evidence-linked Rubric Grader, `SmartVoice Summary` pipeline, and Cohort Misconception aggregator.", "Embed `SmartUX SDK` (Mock vs Verified modes) and Lecturer Review Dashboard with 30s Audio Highlight player."],
                 ["**Day 4 (Jan 1–2)**\nTesting & Deploy", "Benchmark WER, QWK, and citation faithfulness across 20 sample Vietnamese capstones; harden fallbacks.", "Deploy Docker stack to Cloud, stress-test reconnection recovery, and finalize bilingual MVP demo package."],
             ]},

            {"type": "h1", "text": "CHAPTER 6. DATA FEASIBILITY, RISK GOVERNANCE & COMPLIANCE [10 POINTS]"},
            {"type": "h2", "text": "6.1. Data Feasibility & Legal Evaluation Strategy (5 points)"},
            {"type": "p", "text": "Because VivaVerify AI uses **per-submission Citation-Grounded RAG**, it requires zero proprietary university datasets to operate immediately. For Round 2 benchmarking, Team AetherVN uses **30 public/consented Vietnamese capstone & essay reports** (IT, Economics, Marketing) paired with **60 controlled roleplay voice sessions** across authentic, AI-copied, and misconception personas."},

            {"type": "h2", "text": "6.2. Risk Management & Decree 13/2023/ND-CP Compliance (5 points)"},
            {"type": "table", "widths": [1.8, 2.1, 3.0],
             "headers": ["Risk Category", "Operational Impact", "Concrete Mitigation & Safeguard"],
             "rows": [
                 ["**1. Biometric & Personal Data Privacy (Decree 13/2023/ND-CP)**", "Facial biometrics, voice recordings, and student manuscripts are regulated personal data.", "Mandatory explicit consent gate; AES-256/TLS 1.3 encryption hosted 100% in Vietnam on **VNPT Cloud**; automated purge of raw video frames 14–30 days post grade appeal window."],
                 ["**2. AI Hallucination & Grading Fairness**", "Off-topic questions or penalizing shy/regional-accented students.", "Strict `chunk_id` citation verifier blocks ungrounded prompts; 1-click *'Rephrase Question'* allowance; zero penalty on accent/disfluency; **100% Human-in-the-Loop** faculty final authority."],
                 ["**3. Network Dropouts Mid-Viva**", "Interrupted 5-minute session causes student panic.", "Turn-level Redis state checkpointing resumes seamlessly with an equivalent mutated question upon reconnect."],
                 ["**4. IP & Open-Source Licensing**", "Third-party license contamination.", "Exclusively uses official VNPT AI APIs and permissive **MIT / Apache 2.0** libraries (FastAPI, Next.js, Qdrant, Tree-sitter)."],
             ]},
        ],
    }


def get_pptx_spec_a(assets_dir, lang="vi"):
    if lang == "vi":
        return {
            "lang": "vi",
            "primary_hex": "#0B3D91",
            "accent_hex": "#0284C7",
            "short_title": "VivaVerify AI (Đề bài 03 - Giáo dục)",
            "slides": [
                {
                    "layout": "cover",
                    "comp_tag": "VNPT AI HACKATHON 2026 • TRACK 1: THE DREAMER",
                    "title": "VIVAVERIFY AI",
                    "subtitle": "Hệ thống Xác thực Năng lực Thật & Chẩn đoán Ngộ nhận Tư duy qua Vấn đáp Socratic Tiếng Việt",
                    "topic_line": "Đề bài 03: Phát triển giải pháp AI phục vụ đổi mới giáo dục, cá nhân hóa học tập, hỗ trợ giáo viên & quản lý nhà trường",
                    "date_line": "Ngày nộp: **26/12/2026** | Hồ sơ Vòng 1: Heat It Up",
                    "stack_title": "TỔ HỢP 6 NỀN TẢNG VNPT AI & HẠ TẦNG",
                    "stack_items": [
                        "**VNPT SmartReader:** Dựng đồ thị luận điểm – bảng số liệu từ PDF",
                        "**VNPT SmartVoice:** Hỏi đáp Socratic TTS/STT & đo độ trễ phản xạ",
                        "**VNPT SmartBot:** Bẻ lái giả định số liệu & Chẩn đoán ngộ nhận",
                        "**VNPT eKYC + SmartVision:** Chống thi hộ & phát hiện người nhắc bài",
                        "**VNPT SmartUX + VNPT Cloud:** UI thích ứng & Chủ quyền dữ liệu học thuật",
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Tóm tắt Điều hành: Lời giải cho Khủng hoảng Khảo thí Kỷ nguyên AI",
                    "subtitle": "Không cấm sinh viên dùng AI — Xác thực sinh viên có thực sự làm chủ bài mình nộp chỉ trong 5 phút",
                    "badge": "Tổng quan | 100đ",
                    "kpis": [
                        {"num": "86%", "label": "Sinh viên ĐH dùng GenAI làm bài tập; chấm PDF tĩnh không còn hiệu lực", "color": "#E11D48"},
                        {"num": "-92%", "label": "Thời gian giảng viên kiểm chứng (từ 15 phút hỏi còn 45s duyệt Proof Card)", "color": "#0B3D91"},
                        {"num": "57%", "label": "Tính năng cốt lõi mới vượt Vivaproof (Mỹ) & GitHub Open-Source (≥30%)", "color": "#059669"},
                        {"num": "6 APIs", "label": "Khai thác sâu hệ sinh thái VNPT AI trên đám mây chủ quyền VNPT Cloud", "color": "#0284C7"},
                    ],
                    "cards": [
                        {"header": "1. Xác thực Năng lực Chống Gian lận Kép", "bg": "#0B3D91", "bullets": [
                            "Đọc sâu báo cáo/đồ án PDF vừa nộp (`SmartReader`), hỏi xoáy **Bẻ lái giả định số liệu** khiến ChatGPT màn hình phụ không kịp cứu.",
                            "Định danh `VNPT eKYC` + `SmartVision` + độ trễ âm học `SmartVoice` chặn đứng thi hộ & nhắc bài.",
                            "**Cross-Viva Đồ án Nhóm:** Bắt chính xác hiện tượng 'ăn theo / gánh team'."
                        ]},
                        {"header": "2. Giá trị Sư phạm Nhân văn: Chữa Ngộ nhận", "bg": "#0284C7", "bullets": [
                            "Tách bạch **Sao chép AI rỗng** với **Tự làm nhưng mắc Ngộ nhận khái niệm (Misconception)**.",
                            "Đưa **Phản ví dụ Socratic 60 giây** giúp người học tự vỡ lẽ ngay cuối buổi luyện tập (*Mock Viva*).",
                            "Tổng hợp **Bản đồ Ngộ nhận Tập thể** giúp giảng viên điều chỉnh trọng tâm giảng dạy tuần kế tiếp."
                        ]},
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Xác thực Bài toán: 4 Điểm Nghẽn Khiến Khảo thí Đại học Tê liệt",
                    "subtitle": "Phân tích nguyên nhân gốc rễ và bằng chứng thực nghiệm tại Việt Nam & thế giới",
                    "badge": "Tiêu chí 1.1 & 1.3 | 15đ",
                    "kpis": [
                        {"num": "2,2 Triệu", "label": "Sinh viên ĐH Việt Nam (Bộ GD&ĐT) với sĩ số lớp học phần 60–120 SV", "color": "#0B3D91"},
                        {"num": "60 Giờ", "label": "Thời gian 1 giảng viên phải hỏi liên tục nếu vấn đáp 15 phút × 240 SV/kỳ", "color": "#D97706"},
                        {"num": "Báo oan", "label": "AI-Text Detector (Turnitin AI) sai số lớn trên tiếng Việt, dễ lách bằng paraphrase", "color": "#E11D48"},
                        {"num": ">70%", "label": "Học phần ứng dụng chấm theo nhóm 4–5 SV không thể bóc tách ai làm thật", "color": "#4338CA"},
                    ],
                    "cards": [
                        {"header": "Vì sao các biện pháp hiện tại thất bại?", "bg": "#1E293B", "bullets": [
                            "**Cấm AI hoặc dùng AI Detector:** Thiếu căn cứ pháp lý học vụ, gây oan ức cho sinh viên viết nghiêm túc và chạy đua vũ trang vô nghĩa với công cụ viết lại.",
                            "**Quay về thi giấy 100%:** Đánh mất năng lực làm đồ án thực tế, lập trình dự án lớn và nghiên cứu chuyên sâu của bậc Đại học.",
                            "**Vấn đáp người thật truyền thống:** Vướng bức tường 'Toán học lịch trình' — chỉ áp dụng được cho khóa luận tốt nghiệp cuối khóa."
                        ]},
                        {"header": "Cơ hội Chuyển đổi cùng Đề bài 03", "bg": "#0B3D91", "bullets": [
                            "Bộ GD&ĐT và các trường ĐH Việt Nam đang chuyển sang định hướng **'Quản trị Liêm chính Học thuật & Sử dụng AI có trách nhiệm'**.",
                            "Nhà trường cần một nền tảng **Vấn đáp Socratic Tự động** giữ vai trò vòng sơ khảo quy mô lớn, để giảng viên chỉ cần hậu kiểm bằng chứng."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Chân dung Đối tượng Mục tiêu & Hệ sinh thái Người dùng",
                    "subtitle": "Thiết kế đồng bộ lợi ích cho Khách hàng chi trả (Buyer) – Người vận hành (Lecturer) – Người học (Student)",
                    "badge": "Tiêu chí 1.2 | 5đ",
                    "cards": [
                        {"header": "Khách hàng Chi trả (Buyer)\nBan Giám hiệu & Phòng Khảo thí", "bg": "#0B3D91", "bullets": [
                            "**Quy mô:** ~242 Đại học, ~300 Cao đẳng/Trường nghề & Bộ phận Tuyển dụng IT/Kinh tế.",
                            "**Áp lực:** Kiểm định chất lượng đầu ra AUN-QA/ABET; bảo mật dữ liệu đồ án thực tập doanh nghiệp.",
                            "**Lý do xuống tiền:** Chuẩn hóa liêm chính học thuật toàn trường, tích hợp thẳng LMS/vnEdu, dữ liệu nằm trên VNPT Cloud."
                        ]},
                        {"header": "Người Vận hành (Operator)\nGiảng viên Đại học & Trường nghề", "bg": "#0284C7", "bullets": [
                            "**Bối cảnh:** Dạy 3–4 lớp/kỳ (150–250 SV); quá tải đọc hàng trăm báo cáo na ná nhau.",
                            "**Trải nghiệm mới:** Chỉ tốn **45 giây/SV** xem bảng điểm Rubric dẫn chứng + nghe 3 đoạn cắt âm thanh 30s.",
                            "**Lợi ích sư phạm:** Nắm ngay Top 3 ngộ nhận kiến thức cả lớp mắc phải trước giờ chữa bài."
                        ]},
                        {"header": "Người dùng Cuối (End-User)\nSinh viên & Ứng viên", "bg": "#059669", "bullets": [
                            "**Nỗi sợ:** Áp lực tâm lý khi bảo vệ trực tiếp; ấm ức khi tự làm nhưng bị nghi dùng AI hoặc phải gánh team.",
                            "**Trải nghiệm mới:** Luyện tập không giới hạn với **Mock Viva** (giao diện `SmartUX` thân thiện) để tự sửa lỗ hổng lập luận trước khi thi xác thực 5 phút công bằng."
                        ]},
                    ],
                    "bottom_note": "Mở rộng tự nhiên sang B2B HR Tech: Xác thực nhanh năng lực thật của ứng viên qua Portfolio / Take-home Assignment trước vòng phỏng vấn kỹ thuật.",
                },
                {
                    "layout": "split_image",
                    "title": "Giá trị Đề xuất, Quy mô TAM – SAM – SOM & Tác động Định lượng",
                    "subtitle": "Ước tính thị trường từ dưới lên (Bottom-up) có căn cứ và gắn liền kênh phân phối VNPT vnEdu",
                    "badge": "Tiêu chí 2.1–2.3 | 15đ",
                    "card_header": "Tính toán Quy mô & Hiệu quả Kinh tế",
                    "bullets": [
                        "**TAM (680 Tỷ VNĐ/năm):** ~3,2 triệu SV ĐH-CĐ-Nghề & THPT tư thục (150k/SV/năm) + 180 tỷ mảng B2B HR Screening.",
                        "**SAM (210 Tỷ VNĐ/năm):** ~120 trường ĐH khối CNTT – Kinh tế – Kỹ thuật & mạng lưới trường dùng **vnEdu / VNPT LMS**.",
                        "**SOM Năm 1–2 (24 Tỷ VNĐ/năm):** 18–25 trường/khoa tiên phong (PTIT, NEU, HUST, ĐHQG...) gói 350–500 triệu/trường/năm.",
                        "**ROI cho Nhà trường:** Tiết kiệm 94% giờ công vấn đáp sơ khảo và 60–70% chi phí hội đồng chấm bài tập lớn.",
                        "**Biên lợi nhuận gộp ~72%** nhờ tối ưu token & hạ tầng nội địa VNPT Cloud."
                    ],
                    "image_path": os.path.join(assets_dir, "market_A_vi.png"),
                },
                {
                    "layout": "table",
                    "title": "Phân tích Bối cảnh Cạnh tranh: Quốc tế, Nội địa & Open-Source",
                    "subtitle": "Khảo sát thực tế chỉ ra khoảng trống lớn về chống gian lận đa tầng & vấn đáp đồ án tiếng Việt",
                    "badge": "Tiêu chí 3.1 | 5đ",
                    "widths": [2.2, 2.5, 3.4, 4.58],
                    "headers": ["Phân khúc", "Giải pháp đã có", "Khả năng hiện tại", "Điểm mù / Tử huyệt chưa giải quyết"],
                    "rows": [
                        ["**SaaS Vấn đáp Quốc tế (2025–2026)**", "**Vivaproof** (NYU Stern), **Prova** (`prova.education`)", "Hỏi đáp voice tiếng Anh sau khi nộp bài viết; chấm rubric kèm transcript.", "**Bất lực trước thi hộ & màn hình phụ bật ChatGPT Voice nhắc bài**; yếu với bảng số liệu/code tiếng Việt; lưu dữ liệu ở Mỹ."],
                        ["**Thư viện Open-Source (GitHub)**", "`AI-Examination`, `adamsuk/viva`, `VivaBench`", "Code mẫu FastAPI + Whisper + GPT-4 sinh câu hỏi nói cơ bản từ PDF.", "Hỏi tuyến tính dễ đoán; không có eKYC/Vision, không có Cross-Viva bắt 'gánh team', không phân loại ngộ nhận."],
                        ["**Quét Đạo văn & AI Detector**", "**Turnitin AI**, **GPTZero**, **DoIT** (ĐHQGHN)", "So khớp sao chép văn bản cũ tốc độ cao.", "**Vô hiệu khi sinh viên dùng prompt viết lại**; báo oan nặng trên tiếng Việt; không kiểm tra được hiểu biết thật."],
                        ["**EdTech Nội địa Việt Nam**", "**VioEdu (FPT)**, **Clevai**, **OnLuyen**, **Azota**", "Chấm trắc nghiệm/tự luận ảnh tĩnh, vẽ bản đồ lỗ hổng chuyên đề K-12.", "Chỉ chấm kết quả tĩnh; **khoảng trống 100% ở Vấn đáp Socratic giọng nói thời gian thực** cho bậc ĐH & Đào tạo nghề."],
                    ],
                    "bottom_note": "Lưu ý chiến lược: VivaVerify AI không làm 'bản đồ lỗ hổng trắc nghiệm' trùng VioEdu, mà giải bài toán Vấn đáp Socratic + Ngộ nhận lập luận.",
                },
                {
                    "layout": "split_image",
                    "title": "Chứng minh Đổi mới Sáng tạo: Khác biệt 57% Tính năng Cốt lõi (≥ 30%)",
                    "subtitle": "4/7 mô-đun công nghệ lõi hoàn toàn mới so với cả Vivaproof (Mỹ) lẫn GitHub Open-Source",
                    "badge": "Tiêu chí 3.2 | 5đ",
                    "card_header": "4 Đột phá Công nghệ Độc quyền",
                    "bullets": [
                        "**1. Bẻ lái Giả định Tức thì (Counterfactual Mutation):** Lấy con số thật ở Bảng X trang Y trong bài nộp rồi đảo ngược điều kiện ngay giữa câu hỏi → AI màn hình phụ không kịp nạp ngữ cảnh cứu.",
                        "**2. Lá chắn Chống Thi hộ 3 Lớp:** `VNPT eKYC` (Liveness) + `SmartVision` (bắt người thứ 2 nhắc bài) + `SmartVoice` (bắt nhịp nghỉ bất thường khi đọc chữ mớm sẵn).",
                        "**3. Cross-Viva Đồ án Nhóm:** Hỏi chéo điểm nối dữ liệu giữa thành viên A và B để bóc tách tỷ lệ đóng góp thật.",
                        "**4. Tách 'Copy AI rỗng' vs 'Ngộ nhận Tư duy':** Chữa ngộ nhận bằng phản ví dụ 60s & xuất Heatmap cho giảng viên."
                    ],
                    "image_path": os.path.join(assets_dir, "comp_A_vi.png"),
                },
                {
                    "layout": "cards",
                    "title": "Mô hình Kinh doanh & Chiến lược Go-to-Market cùng Hệ sinh thái VNPT",
                    "subtitle": "Tận dụng kênh phân phối giáo dục số lớn nhất Việt Nam để mở rộng thần tốc với chi phí CAC tối thiểu",
                    "badge": "Tiêu chí 3.3 | 5đ",
                    "cards": [
                        {"header": "Mô hình Doanh thu B2B Đa tầng", "bg": "#0B3D91", "bullets": [
                            "**Gói Đại học / Cao đẳng (Core ARR):** 35.000 – 50.000 VNĐ/SV/học kỳ (hoặc gói Campus 350–500 triệu/năm) gồm không giới hạn Mock Viva + 4 bài thi Verified Viva.",
                            "**Gói Doanh nghiệp HR Tech:** 25.000 VNĐ/lượt xác thực ứng viên qua bài test kỹ thuật/Portfolio.",
                            "**Unit Economics:** Chi phí API + Cloud chỉ ~9.500 VNĐ/SV/kỳ → Biên gộp đạt **~72%**."
                        ]},
                        {"header": "Chiến lược Land & Expand", "bg": "#0284C7", "bullets": [
                            "**Giai đoạn 1 (Tháng 1–3):** Cấp miễn phí gói 100 SV cho 30 giảng viên tiên phong ngành CNTT & Kinh tế (PTIT, NEU, HUST) ngay kỳ thi cuối kỳ.",
                            "**Giai đoạn 2 (Tháng 4–9):** Minh chứng tiết kiệm >90% giờ chấm → Ký hợp đồng cấp Khoa & Phòng Khảo thí.",
                            "**Giai đoạn 3 (Tháng 10+):** Đóng gói thành **Add-on chuẩn LTI 1.3 trên hệ sinh thái VNPT vnEdu**."
                        ]},
                        {"header": "Hào lũy Bảo vệ Dài hạn (Moat)", "bg": "#059669", "bullets": [
                            "**Sovereign Compliance Moat:** Trường công lập Việt Nam ưu tiên tuyệt đối hạ tầng **VNPT Cloud** nội địa thay vì đẩy đồ án lên SaaS nước ngoài.",
                            "**Từ điển Ngộ nhận Học thuật Việt Nam:** Dữ liệu ẩn danh tích lũy giúp mô hình chẩn đoán lỗi tư duy ngày càng chính xác theo từng ngành học."
                        ]},
                    ],
                },
                {
                    "layout": "table",
                    "title": "Phương pháp AI: Phối hợp Chuyên sâu 6 Nền tảng VNPT AI",
                    "subtitle": "Giải quyết triệt để bài toán đa phương thức (Tài liệu + Giọng nói + Sinh trắc + UX) mà Rule-based bất lực",
                    "badge": "Tiêu chí 4.1 & 4.2 | 20đ",
                    "widths": [2.05, 3.65, 3.3, 3.68],
                    "headers": ["Tài nguyên VNPT AI", "Vai trò trong Kiến trúc VivaVerify", "Giới hạn Kỹ thuật Nhận diện", "Giải pháp Khắc phục & Mở rộng"],
                    "rows": [
                        ["**1. SmartReader**", "OCR báo cáo PDF, bảng biểu thực nghiệm → dựng **Claim-Evidence Graph** có tọa độ trang.", "Mất cấu trúc cây cú pháp với tệp mã nguồn đính kèm.", "Kết hợp `Tree-sitter AST` (MIT) nối hàm code với thuyết minh PDF."],
                        ["**2. VNPT eKYC**", "Đối chiếu khuôn mặt với thẻ SV/CCCD (`Compare face`) + kiểm tra `Liveness face`.", "Gọi đồng bộ dễ làm khựng luồng hội thoại.", "Chạy kiểm tra ngầm bất đồng bộ mỗi 45 giây trên worker riêng."],
                        ["**3. SmartVision**", "Phát hiện người thứ 2 xuất hiện nhắc bài trong khung hình (`person_count > 1`).", "Người nhà đi ngang phía xa ở ký túc xá/phòng trọ.", "Lọc theo diện tích bounding-box & thời gian xuất hiện >3s trùng lúc nói."],
                        ["**4. SmartVoice**", "TTS hỏi Socratic tự nhiên; STT tiếng Việt 3 miền; `Summary` tóm tắt biên bản bảo vệ.", "Từ chuyên ngành Anh-Việt pha trộn dễ phiên âm lệch.", "Bơm từ điển thuật ngữ trích từ chính file PDF vào bước hậu xử lý STT."],
                        ["**5. SmartBot (LLM)**", "3 Agent: *Counterfactual Mutator*, *Misconception Classifier*, *Rubric Evidence Scorer*.", "Nguy cơ ảo giác hỏi ngoài bài hoặc trễ >3 giây.", "Ép schema JSON bắt buộc có `chunk_id` thật + sinh trước nhánh câu hỏi dự phòng."],
                        ["**6. SmartUX SDK**", "Tự động đổi giao diện *Mock Viva* (giảm lo âu) vs *Verified Viva* (tối giản tập trung).", "SDK phía client, cần gắn chặt sự kiện nghiệp vụ.", "Nhúng vào React client đo hành vi ngập ngừng để điều tiết nhịp độ gợi ý."],
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Khung Đo lường Chất lượng AI & Kiểm soát Giới hạn Mô hình",
                    "subtitle": "Bộ chỉ số nghiệm thu định lượng gắn sát nghiệp vụ khảo thí đại học",
                    "badge": "Tiêu chí 4.3 | 5đ",
                    "kpis": [
                        {"num": "≥ 0.80", "label": "Quadratic Weighted Kappa (QWK) đồng thuận điểm với Giảng viên thật", "color": "#0B3D91"},
                        {"num": "≥ 98.5%", "label": "Citation Faithfulness — Câu hỏi bám đúng đoạn/bảng có thật trong bài nộp", "color": "#059669"},
                        {"num": "< 1.8s", "label": "Độ trễ phản hồi lượt thoại P95 (WER tiếng Việt chuyên ngành ≤ 7.5%)", "color": "#0284C7"},
                        {"num": "≥ 0.85", "label": "Macro-F1 phân loại 3 nhóm: Hiểu thật / Copy AI rỗng / Ngộ nhận tư duy", "color": "#4338CA"},
                    ],
                    "cards": [
                        {"header": "Cơ chế Chống Ảo giác Kép (Zero-Hallucination Guard)", "bg": "#0B3D91", "bullets": [
                            "Mọi câu hỏi do *Mutator Agent* sinh ra phải đính kèm con trỏ `{page_num, quote_span}` từ kết quả `SmartReader`.",
                            "Một bộ kiểm tra nhẹ đối chiếu lại trước khi chuyển sang `SmartVoice TTS`; nếu lệch nguồn gốc sẽ lập tức hủy và rút câu dự phòng."
                        ]},
                        {"header": "Công bằng Sư phạm & Human-in-the-Loop", "bg": "#059669", "bullets": [
                            "**Không chấm điểm giọng điệu hay tật nói lắp:** Rubric chỉ chấm cấu trúc lập luận và sự nhất quán nhân quả; cho phép nút *'Xin hỏi lại cách khác'* 1 lần/câu.",
                            "**Giảng viên nắm quyền tối hậu:** AI chỉ xuất điểm đề xuất kèm 30s audio bằng chứng để giảng viên duyệt 1-click."
                        ]},
                    ],
                },
                {
                    "layout": "split_image",
                    "title": "Kiến trúc Hệ thống trên VNPT Cloud & Luồng Vận hành Xuyên suốt",
                    "subtitle": "Kiến trúc Microservices sẵn sàng mở rộng hàng chục nghìn phiên thi đồng thời qua chuẩn LTI 1.3",
                    "badge": "Tiêu chí 5.1 & 5.2 | 10đ",
                    "card_header": "Luồng Nghiệp vụ 4 Bước Khép kín",
                    "bullets": [
                        "**B1 (Setup 2p):** Giảng viên chọn Rubric & cấu hình phiên vấn đáp 5 phút.",
                        "**B2 (Ingest 15s):** SV nộp PDF; `SmartReader` lập Claim-Evidence Graph lưu vào Qdrant/PostgreSQL.",
                        "**B3 (5-Min Viva):** `eKYC` + `SmartVision` mở phòng WebRTC → 4 lượt hỏi xoáy Socratic qua `SmartVoice` & `SmartBot`.",
                        "**B4 (Review 45s):** Giảng viên duyệt Proof Card, nghe Audio Highlight & xem Heatmap Ngộ nhận lớp trên **VNPT Cloud**."
                    ],
                    "image_path": os.path.join(assets_dir, "arch_A_vi.png"),
                },
                {
                    "layout": "table",
                    "title": "Kế hoạch MVP 4 Ngày Vòng 2 (29/12/2026 – 02/01/2027) & Kịch bản Demo",
                    "subtitle": "Phân công thực chiến cho đội hình 2 kỹ sư tinh gọn — Cam kết chạy mượt 100% End-to-End",
                    "badge": "Tiêu chí 5.3 | 5đ",
                    "widths": [1.8, 3.8, 3.8, 3.28],
                    "headers": ["Mốc Sprint", "Nguyễn Hà Phúc (AI & Backend)", "Đào Văn Huỳnh (Full-stack, UX & eKYC)", "Đầu ra Kiểm thử được ngay"],
                    "rows": [
                        ["**Ngày 1 (29/12)**", "Pipeline `SmartReader` đọc PDF/bảng số liệu → xuất Claim-Evidence JSON có số trang.", "UI Next.js upload bài + webcam tích hợp `VNPT eKYC` (Face Compare + Liveness).", "Upload PDF bất kỳ & mở khóa phòng thi bằng khuôn mặt thật."],
                        ["**Ngày 2 (30/12)**", "Multi-Agent `SmartBot` (Bẻ lái số liệu + Phân loại ngộ nhận) nối `SmartVoice` STT/TTS.", "Phòng thoại WebRTC realtime, đo độ trễ phản xạ + `SmartVision` bắt 2 người.", "Hội thoại giọng nói tiếng Việt 4 lượt bám đúng trang PDF."],
                        ["**Ngày 3 (31/12)**", "Chấm Rubric dẫn chứng + `SmartVoice Summary` + gom Bản đồ Ngộ nhận lớp.", "Nhúng `SmartUX SDK` (Mock vs Verified) + Dashboard Giảng viên & Audio Player 30s.", "Luồng hoàn chỉnh từ SV thi xong → GV nghe highlight duyệt điểm."],
                        ["**Ngày 4 (01–02/01)**", "Benchmark WER, QWK, chống ảo giác trên 20 đồ án mẫu; tối ưu tiết kiệm token.", "Deploy Cloud, test khôi phục khi rớt mạng, đóng gói bản nộp & video demo.", "Bản MVP ổn định để BGK upload file thử trực tiếp trên sân khấu."],
                    ],
                    "bottom_note": "Phạm vi ngoài MVP (Lộ trình sau cuộc thi): Plugin LTI 1.3 đóng gói sẵn trên chợ ứng dụng vnEdu, App Mobile & Chấm đồ án mạch phần cứng.",
                },
                {
                    "layout": "cards",
                    "title": "Tính Khả thi Dữ liệu, Quản trị Rủi ro & Tuân thủ Pháp lý",
                    "subtitle": "Thiết kế Privacy-by-Design tuân thủ nghiêm ngặt Nghị định 13/2023/NĐ-CP ngay từ kiến trúc lõi",
                    "badge": "Tiêu chí 6.1 & 6.2 | 10đ",
                    "cards": [
                        {"header": "Khả thi Dữ liệu 100% Sạch & Hợp pháp", "bg": "#0B3D91", "bullets": [
                            "**Không cần kho dữ liệu mật để huấn luyện:** Hệ thống dùng *Case-Specific Grounded RAG* trực tiếp trên từng bài nộp và Rubric môn học.",
                            "**Bộ kiểm thử Vòng 2:** 30 đồ án/tiểu luận mẫu (CNTT, Kinh tế, Marketing) công khai/có đồng thuận + 60 phiên thu âm đóng vai chuẩn hóa để đo F1 & QWK."
                        ]},
                        {"header": "Tuân thủ Nghị định 13/2023/NĐ-CP", "bg": "#0284C7", "bullets": [
                            "**Explicit Consent:** Thông báo minh bạch mục đích thu nhận giọng nói/hình ảnh trước phiên thi.",
                            "**Data Minimization & Retention:** Mã hóa AES-256 trên **VNPT Cloud** trong nước; tự động hủy khung hình sinh trắc thô sau thời hạn phúc khảo 14–30 ngày."
                        ]},
                        {"header": "An toàn Vận hành & Bản quyền (IP)", "bg": "#059669", "bullets": [
                            "**Chống đứt gãy phiên thi:** Lưu checkpoint Redis theo từng câu trả lời, tự khôi phục khi rớt mạng.",
                            "**Sạch bản quyền 100%:** Chỉ dùng API chính thức của VNPT AI và thư viện Open-Source giấy phép thương mại sạch (**MIT / Apache 2.0**)."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Đội ngũ AetherVN & Lộ trình Thương mại hóa Sau Cuộc thi",
                    "subtitle": "Từ MVP Hackathon trong 4 ngày đến Tiêu chuẩn Xác thực Năng lực Chủ quyền cho Giáo dục Việt Nam",
                    "badge": "Đội ngũ & Tầm nhìn",
                    "cards": [
                        {"header": "Đội ngũ Thực chiến: Team AetherVN", "bg": "#0B3D91", "bullets": [
                            "**Nguyễn Hà Phúc (Trưởng nhóm – AI Architect & Backend):** Thiết kế Multi-Agent RAG chống ảo giác, thuật toán Bẻ lái giả định Socratic, tích hợp `SmartBot`, `SmartVoice`, `SmartReader` và đánh giá mô hình.",
                            "**Đào Văn Huỳnh (Full-stack, SmartUX & Security):** Kiến trúc giao diện WebRTC giọng nói độ trễ thấp, tích hợp `VNPT eKYC`, `SmartVision`, `SmartUX SDK` và triển khai hạ tầng Cloud."
                        ]},
                        {"header": "Lộ trình 6 Tháng Hậu Hackathon cùng VNPT AI", "bg": "#0284C7", "bullets": [
                            "**Quý 1/2027:** Thí điểm thực tế (Pilot) trên 1.500 sinh viên tại 3 khoa CNTT & Kinh tế ở Hà Nội/TP.HCM bằng gói tài trợ Voucher VNPT AI & VNPT Cloud.",
                            "**Quý 2/2027:** Hoàn thiện chuẩn kết nối **vnEdu / LMS LTI 1.3**, mở rộng sang sát hạch chứng chỉ nghề và sàng lọc tuyển dụng kỹ sư cho doanh nghiệp."
                        ]},
                    ],
                    "bottom_note": "VivaVerify AI — Kiến tạo niềm tin học thuật và năng lực tư duy thật cho thế hệ nhân lực số Việt Nam bằng công nghệ AI có chủ quyền!",
                },
            ],
        }
    else:
        return {
            "lang": "en",
            "primary_hex": "#0B3D91",
            "accent_hex": "#0284C7",
            "short_title": "VivaVerify AI (Topic 03 - Education)",
            "slides": [
                {
                    "layout": "cover",
                    "comp_tag": "VNPT AI HACKATHON 2026 • TRACK 1: THE DREAMER",
                    "title": "VIVAVERIFY AI",
                    "subtitle": "Sovereign Vietnamese Socratic Viva-Voce & Cognitive Misconception Diagnostics Platform",
                    "topic_line": "Topic 03: AI Solutions for Educational Innovation, Personalized Learning, Teacher Empowerment & School Governance",
                    "date_line": "Submission Date: **Dec 26, 2026** | Round 1: Heat It Up",
                    "stack_title": "POWERED BY 6 VNPT AI PLATFORMS & CLOUD",
                    "stack_items": [
                        "**VNPT SmartReader:** Page-anchored Claim-Evidence Graph from PDFs",
                        "**VNPT SmartVoice:** Low-latency Socratic TTS/STT & latency profiling",
                        "**VNPT SmartBot:** Counterfactual mutation & Misconception diagnosis",
                        "**VNPT eKYC + SmartVision:** Continuous biometric anti-proxy shield",
                        "**VNPT SmartUX + VNPT Cloud:** Adaptive UI & Sovereign data residency",
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Executive Summary: Solving Higher-Ed's AI Assessment Crisis",
                    "subtitle": "Don't ban AI in vain — Verify authentic student mastery in 5 minutes through sovereign voice dialogue",
                    "badge": "Overview | 100 pts",
                    "kpis": [
                        {"num": "86%", "label": "University students use GenAI on coursework; static PDF grading is broken", "color": "#E11D48"},
                        {"num": "-92%", "label": "Faculty oral review time (15-min live viva compressed to 45s Proof Card)", "color": "#0B3D91"},
                        {"num": "57%", "label": "Net-new core modules vs. US SaaS (Vivaproof) & GitHub OS (≥30% rule)", "color": "#059669"},
                        {"num": "6 APIs", "label": "Deep multimodal VNPT AI orchestration hosted 100% on VNPT Cloud", "color": "#0284C7"},
                    ],
                    "cards": [
                        {"header": "1. Cheat-Proof Socratic Mastery Verification", "bg": "#0B3D91", "bullets": [
                            "Parses submitted reports & tables (`SmartReader`) to ask **Counterfactual Data Mutation** prompts that defeat 2nd-screen AI helpers.",
                            "Fuses `VNPT eKYC` + `SmartVision` + `SmartVoice` cognitive latency to block proxy test-takers.",
                            "**Group Cross-Viva:** Exposes free-riders in multi-student capstones."
                        ]},
                        {"header": "2. Formative Pedagogy: Fixing Misconceptions", "bg": "#0284C7", "bullets": [
                            "Distinguishes **Surface AI-Copying** from honest **Cognitive Misconceptions**.",
                            "Delivers **60-second Socratic counter-examples** during *Mock Viva* rehearsals so students self-correct.",
                            "Builds a **Cohort Misconception Heatmap** enabling lecturers to reteach exact weak concepts."
                        ]},
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Problem Validation: 4 Bottlenecks Paralyzing Academic Assessment",
                    "subtitle": "Root-cause breakdown backed by empirical higher-education data in Vietnam and globally",
                    "badge": "Rubric 1.1 & 1.3 | 15 pts",
                    "kpis": [
                        {"num": "2.2M+", "label": "University students in Vietnam (MOET) with 60–120 student cohorts", "color": "#0B3D91"},
                        {"num": "60 Hrs", "label": "Non-stop interviewing required per lecturer for 240 students × 15 mins", "color": "#D97706"},
                        {"num": "Unreliable", "label": "Text AI detectors suffer severe false positives in Vietnamese & fail vs paraphrasing", "color": "#E11D48"},
                        {"num": ">70%", "label": "Applied courses use 4–5 student team projects masking individual contribution", "color": "#4338CA"},
                    ],
                    "cards": [
                        {"header": "Why Current Institutional Responses Fail", "bg": "#1E293B", "bullets": [
                            "**AI Detectors (Turnitin AI / GPTZero):** High false-positive risk creates legal disputes and penalizes honest students.",
                            "**Reverting 100% to Paper Exams:** Destroys project-based learning, coding capstones, and research skills vital for industry.",
                            "**Manual Oral Defense:** Unscalable due to calendar math—reserved only for final graduation theses."
                        ]},
                        {"header": "The Sovereign Opportunity (Topic 03)", "bg": "#0B3D91", "bullets": [
                            "Vietnamese universities urgently need infrastructure for **'Responsible AI Governance'**—allowing AI assistance while verifying human ownership.",
                            "Automating first-line Socratic oral defenses unlocks authentic assessment across every course."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Target Customers, End-Users & Stakeholder Alignment",
                    "subtitle": "Value alignment across Institutional Buyers, Overloaded Faculty, and Students",
                    "badge": "Rubric 1.2 | 5 pts",
                    "cards": [
                        {"header": "Economic Buyers\nUniversity QA & Provosts", "bg": "#0B3D91", "bullets": [
                            "**Scope:** ~242 Universities, ~300 Vocational Colleges & Corporate HR Tech teams.",
                            "**Drivers:** AUN-QA/ABET accreditation proof & domestic data protection for industry-sponsored capstones.",
                            "**Why Buy:** Plug-and-play LTI 1.3 add-on for LMS/vnEdu hosted securely on VNPT Cloud."
                        ]},
                        {"header": "Daily Operators\nUniversity & College Faculty", "bg": "#0284C7", "bullets": [
                            "**Context:** Teaching 150–250 students/semester across essay & capstone courses.",
                            "**Workflow Gain:** **45 seconds/student** to inspect rubric quotes & listen to 30s key audio snippets.",
                            "**Teaching Insight:** Pre-lecture Cohort Misconception Heatmap highlights top conceptual errors."
                        ]},
                        {"header": "End-Users\nStudents & Job Applicants", "bg": "#059669", "bullets": [
                            "**Pain:** Oral exam anxiety, unfair AI-detector suspicion, and carrying non-working teammates.",
                            "**Benefit:** Unlimited low-anxiety **Mock Viva** via `SmartUX` adaptive UI plus fair verification of individual mastery."
                        ]},
                    ],
                    "bottom_note": "Natural B2B expansion: Technical recruitment pre-screening—verifying candidate ownership of GitHub portfolios & take-home assignments.",
                },
                {
                    "layout": "split_image",
                    "title": "Value Proposition, Bottom-Up TAM – SAM – SOM & ROI Impact",
                    "subtitle": "Grounded market sizing anchored in MOET student statistics and VNPT vnEdu distribution",
                    "badge": "Rubric 2.1–2.3 | 15 pts",
                    "card_header": "Market Sizing & Unit Economics",
                    "bullets": [
                        "**TAM ($27.2M / 680B VND/yr):** ~3.2M higher-ed, vocational & private K-12 learners + 180B VND B2B HR screening.",
                        "**SAM ($8.4M / 210B VND/yr):** ~120 IT/Economics/Engineering universities & **VNPT vnEdu** institutional network.",
                        "**SOM Yr 1–2 ($0.96M / 24B VND/yr):** 18–25 flagship institutions (PTIT, NEU, HUST, VNU) at 350–500M VND/yr.",
                        "**Customer ROI:** 94% reduction in live viva hours; 60–70% panel cost savings.",
                        "**~72% Gross Margin** powered by VNPT AI APIs & domestic VNPT Cloud."
                    ],
                    "image_path": os.path.join(assets_dir, "market_A_en.png"),
                },
                {
                    "layout": "table",
                    "title": "Competitive Landscape: Global SaaS, Local EdTech & Open-Source",
                    "subtitle": "Deep market audit reveals critical vulnerabilities in existing oral exam and EdTech tools",
                    "badge": "Rubric 3.1 | 5 pts",
                    "widths": [2.2, 2.5, 3.4, 4.58],
                    "headers": ["Segment", "Existing Solutions", "Current Capabilities", "Critical Blind Spots / Unsolved Gaps"],
                    "rows": [
                        ["**US Oral Viva SaaS (2025–2026)**", "**Vivaproof** (NYU Stern), **Prova** (`prova.education`)", "English post-submission voice Q&A with rubric transcript quotes.", "**No protection against proxy test-takers or 2nd-screen ChatGPT Voice coaching**; weak on VN tables/group capstones; US cloud hosting."],
                        ["**GitHub Open-Source**", "`AI-Examination`, `adamsuk/viva`, `VivaBench`", "FastAPI + Whisper + GPT-4 starter repos for basic PDF voice Q&A.", "Linear predictable prompts; zero eKYC/Vision anti-proxy, zero group cross-viva, zero misconception taxonomy."],
                        ["**Plagiarism & AI Detectors**", "**Turnitin AI**, **GPTZero**, **DoIT** (VNU)", "Fast string matching against legacy text repositories.", "**Defeated by simple paraphrasing**; high false positives in Vietnamese; measures text style, not human comprehension."],
                        ["**Local Vietnamese EdTech**", "**VioEdu (FPT)**, **Clevai**, **OnLuyen**, **Azota**", "K-12 MCQ knowledge-gap mapping & static handwritten OCR grading.", "Static grading only; **100% whitespace in real-time Socratic voice defense** for university & vocational projects."],
                    ],
                    "bottom_note": "Clear positioning: VivaVerify AI avoids VioEdu's K-12 MCQ gap-mapping turf, owning Multimodal Socratic Viva + Misconception Diagnostics.",
                },
                {
                    "layout": "split_image",
                    "title": "Proof of Innovation: 57% Core Feature Differentiation (≥ 30% Rule)",
                    "subtitle": "4 of 7 core technical modules are net-new beyond Vivaproof and GitHub open-source baselines",
                    "badge": "Rubric 3.2 | 5 pts",
                    "card_header": "4 Proprietary Architectural Pillars",
                    "bullets": [
                        "**1. Counterfactual Socratic Mutation:** Alters a live metric from Table X on Page Y mid-turn—2nd-screen AI tools lack full report context to respond within 4 seconds.",
                        "**2. 3-Layer Anti-Proxy Shield:** Combines `VNPT eKYC` liveness + `SmartVision` 2nd-person detection + `SmartVoice` cognitive pause/prosody profiling.",
                        "**3. Group Cross-Viva Probe:** Interrogates interface handoffs between teammates to quantify true contribution.",
                        "**4. Misconception vs. Copy Triage:** Remediates conceptual bugs via 60s Socratic counter-examples."
                    ],
                    "image_path": os.path.join(assets_dir, "comp_A_en.png"),
                },
                {
                    "layout": "cards",
                    "title": "Business Model & Go-to-Market via VNPT Ecosystem",
                    "subtitle": "Co-selling through Vietnam's dominant digital education infrastructure for rapid institutional scale",
                    "badge": "Rubric 3.3 | 5 pts",
                    "cards": [
                        {"header": "Hybrid B2B SaaS Monetization", "bg": "#0B3D91", "bullets": [
                            "**Institutional Campus/Faculty Tier:** 35,000–50,000 VND/student/semester (unlimited Mock Vivas + 4 Verified Vivas).",
                            "**Enterprise HR Tech API:** 25,000 VND/candidate technical portfolio verification.",
                            "**Unit Economics:** ~9,500 VND compute/API cost per student → **~72% Gross Margin**."
                        ]},
                        {"header": "Bottom-Up Land & Expand Motion", "bg": "#0284C7", "bullets": [
                            "**Phase 1 (Months 1–3):** Free 100-student cohort pilots for 30 IT & Economics lecturers (PTIT, NEU, HUST).",
                            "**Phase 2 (Months 4–9):** Convert proven 90% grading time savings into Department & QA Office licenses.",
                            "**Phase 3 (Month 10+):** Bundle as an official **LTI 1.3 Sovereign Add-on inside VNPT vnEdu**."
                        ]},
                        {"header": "Defensible Competitive Moats", "bg": "#059669", "bullets": [
                            "**Sovereign Data Residency:** Public universities require onshore **VNPT Cloud** compliance under Decree 13.",
                            "**Vietnamese Academic Misconception Graph:** Compounding domain dataset across Vietnamese STEM & Business curricula."
                        ]},
                    ],
                },
                {
                    "layout": "table",
                    "title": "AI Methodology: Deep Synergy Across 6 VNPT AI Platforms",
                    "subtitle": "Solving open-ended multimodal verification where static rules and single-LLM wrappers fail",
                    "badge": "Rubric 4.1 & 4.2 | 20 pts",
                    "widths": [2.05, 3.65, 3.3, 3.68],
                    "headers": ["VNPT AI Platform", "Core Role in VivaVerify AI", "Identified Technical Constraint", "Engineering Mitigation & Synergy"],
                    "rows": [
                        ["**1. SmartReader**", "OCRs PDFs & tables into a page-anchored **Claim-Evidence Graph**.", "Plain OCR misses AST code structure in CS capstones.", "Combined with `Tree-sitter AST` (MIT) linking code functions to PDF claims."],
                        ["**2. VNPT eKYC**", "Student ID `Compare face` + periodic `Liveness face` anti-spoofing.", "Synchronous calls could stall audio turn-taking.", "Runs asynchronously every 45s on background webcam worker."],
                        ["**3. SmartVision**", "Flags unauthorized 2nd person (`person_count > 1`) coaching off-screen.", "Dorm roommates passing in background.", "Bounding-box size filter + >3s persistence correlated with active speech."],
                        ["**4. SmartVoice**", "Natural Vietnamese TTS, multi-accent STT & post-viva `Summary`.", "Bilingual technical terms (*overfitting, NPV*) phonetic drift.", "Contextual glossary extracted by `SmartReader` corrects domain terms."],
                        ["**5. SmartBot (LLM)**", "3 RAG Agents: *Counterfactual Mutator*, *Misconception Classifier*, *Rubric Judge*.", "Hallucinated questions or >3s generation latency.", "Mandatory `chunk_id` JSON verification + speculative follow-up pre-generation."],
                        ["**6. SmartUX SDK**", "Adapts UI between supportive *Mock Viva* & focused *Verified Viva*.", "Client-side SDK integration requirement.", "Embedded in Next.js UI tracking hesitation telemetry to pace hints."],
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "AI Quality Evaluation Metrics & Fairness Guardrails",
                    "subtitle": "Rigorous quantitative benchmarks ensuring academic reliability and zero hallucination",
                    "badge": "Rubric 4.3 | 5 pts",
                    "kpis": [
                        {"num": "≥ 0.80", "label": "Quadratic Weighted Kappa (QWK) agreement with blind faculty graders", "color": "#0B3D91"},
                        {"num": "≥ 98.5%", "label": "Citation Faithfulness — Questions verified against real submission chunks", "color": "#059669"},
                        {"num": "< 1.8s", "label": "P95 Voice Turn-Taking Latency (Domain-corrected Vietnamese WER ≤ 7.5%)", "color": "#0284C7"},
                        {"num": "≥ 0.85", "label": "Macro-F1 separating Mastery vs. Surface AI-Copy vs. Misconception", "color": "#4338CA"},
                    ],
                    "cards": [
                        {"header": "Deterministic Citation Guardrail", "bg": "#0B3D91", "bullets": [
                            "Every generated Socratic question must carry a verified `{page_num, quote_span}` pointer from `SmartReader`.",
                            "Lightweight verifier blocks any ungrounded prompt in <80ms and serves a pre-validated fallback branch."
                        ]},
                        {"header": "Pedagogical Equity & Human-in-the-Loop", "bg": "#059669", "bullets": [
                            "**Zero Accent/Stutter Penalty:** Evaluates causal logic and evidence consistency—never speech speed or regional dialect; includes 1 *'Rephrase'* button per turn.",
                            "**100% Faculty Final Authority:** AI recommends rubric scores with 30s audio proof; lecturers hold final sign-off."
                        ]},
                    ],
                },
                {
                    "layout": "split_image",
                    "title": "Sovereign Cloud Architecture & End-to-End Operational Flow",
                    "subtitle": "Containerized microservices on VNPT Cloud ready for LTI 1.3 LMS / vnEdu integration",
                    "badge": "Rubric 5.1 & 5.2 | 10 pts",
                    "card_header": "4-Step Closed-Loop Workflow",
                    "bullets": [
                        "**Step 1 (2m Setup):** Lecturer selects rubric & 5-minute viva rules.",
                        "**Step 2 (15s Ingest):** Student uploads PDF; `SmartReader` indexes Claim-Evidence Graph in Qdrant.",
                        "**Step 3 (5m Defense):** `eKYC` + `SmartVision` gate → 4 adaptive spoken turns via `SmartVoice` & `SmartBot`.",
                        "**Step 4 (45s Sign-off):** Faculty reviews Proof Card, 30s audio clips & Cohort Misconception Heatmap."
                    ],
                    "image_path": os.path.join(assets_dir, "arch_A_en.png"),
                },
                {
                    "layout": "table",
                    "title": "Round 2 MVP Scope (4-Day Sprint: Dec 29 – Jan 2) & Live Demo",
                    "subtitle": "Laser-focused 96-hour execution plan tailored for a 2-engineer team — 100% testable live on stage",
                    "badge": "Rubric 5.3 | 5 pts",
                    "widths": [1.8, 3.8, 3.8, 3.28],
                    "headers": ["Sprint Day", "Nguyen Ha Phuc (AI & Backend)", "Dao Van Huynh (Full-stack, UX & eKYC)", "Verifiable Daily Deliverable"],
                    "rows": [
                        ["**Day 1 (Dec 29)**", "`SmartReader` PDF/table pipeline → page-anchored Claim-Evidence JSON.", "Next.js upload portal + live webcam `VNPT eKYC` Face Match & Liveness.", "Upload any PDF & unlock viva room via real face ID."],
                        ["**Day 2 (Dec 30)**", "`SmartBot` agents (Counterfactual Mutator + Misconception) + `SmartVoice` STT/TTS.", "WebRTC low-latency voice room, latency timer & `SmartVision` 2nd-person alert.", "Live 4-turn Vietnamese voice defense citing exact PDF pages."],
                        ["**Day 3 (Dec 31)**", "Evidence Rubric Scorer + `SmartVoice Summary` + Class Misconception map.", "`SmartUX SDK` (Mock vs Verified UI) + Faculty Dashboard with 30s Audio Player.", "Complete student-to-lecturer grading & diagnostic loop."],
                        ["**Day 4 (Jan 1–2)**", "Benchmark WER, QWK & hallucination guard on 20 sample capstones.", "Cloud deployment, reconnect resilience testing & bilingual MVP demo video.", "Stage-ready MVP for judges to upload & test live."],
                    ],
                    "bottom_note": "Post-Hackathon Roadmap: Plug-and-play LTI 1.3 vnEdu Marketplace connector, Mobile App & Hardware/Circuit diagram viva extensions.",
                },
                {
                    "layout": "cards",
                    "title": "Data Feasibility, Risk Management & Decree 13 Compliance",
                    "subtitle": "Privacy-by-Design architecture meeting strict Vietnamese academic and personal data regulations",
                    "badge": "Rubric 6.1 & 6.2 | 10 pts",
                    "cards": [
                        {"header": "Zero-Dependency Data Feasibility", "bg": "#0B3D91", "bullets": [
                            "**No Private Training Corpus Required:** Operates via *Case-Specific Grounded RAG* on each uploaded submission and instructor rubric.",
                            "**Round 2 Benchmark Set:** 30 public/consented Vietnamese capstones (IT, Economics, Marketing) + 60 controlled voice test sessions."
                        ]},
                        {"header": "Decree 13/2023/ND-CP Compliance", "bg": "#0284C7", "bullets": [
                            "**Explicit Informed Consent** prior to webcam/microphone activation.",
                            "**On-Shore Residency & Auto-Purge:** AES-256 encrypted on **VNPT Cloud**; raw biometric frames purged automatically 14–30 days post grade appeal."
                        ]},
                        {"header": "Resilience & Clean IP Governance", "bg": "#059669", "bullets": [
                            "**Disconnect Recovery:** Turn-level Redis checkpointing resumes interrupted vivas without data loss.",
                            "**100% Clean Licensing:** Official VNPT AI APIs + permissive **MIT / Apache 2.0** open-source stack."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Team AetherVN & Post-Hackathon Commercialization Roadmap",
                    "subtitle": "Building Vietnam's Sovereign Competency Verification Standard with VNPT AI",
                    "badge": "Team & Vision",
                    "cards": [
                        {"header": "Agile Engineering Team: AetherVN", "bg": "#0B3D91", "bullets": [
                            "**Nguyen Ha Phuc (Team Lead – AI Architect & Backend):** Multi-Agent RAG orchestration, Counterfactual Socratic Mutation engine, `SmartBot` / `SmartVoice` / `SmartReader` integration & evaluation benchmarks.",
                            "**Dao Van Huynh (Full-stack, SmartUX & Security):** Low-latency WebRTC voice UI, `VNPT eKYC` / `SmartVision` / `SmartUX SDK` integration, Faculty Dashboard & VNPT Cloud deployment."
                        ]},
                        {"header": "6-Month Go-Live Roadmap with VNPT AI", "bg": "#0284C7", "bullets": [
                            "**Q1/2027:** Live 1,500-student pilot across 3 IT & Economics faculties powered by VNPT AI & VNPT Cloud vouchers.",
                            "**Q2/2027:** Production **vnEdu LTI 1.3** marketplace release & expansion into vocational certification and enterprise HR screening."
                        ]},
                    ],
                    "bottom_note": "VivaVerify AI — Empowering authentic human intellect in the generative AI era through Sovereign Vietnamese Intelligence!",
                },
            ],
        }


def build_option_a(base_dir, assets_dir):
    out_dir = os.path.join(base_dir, "Phuong_An_A_VivaVerify_AI")
    os.makedirs(out_dir, exist_ok=True)
    f1 = render_proposal_docx(get_docx_spec_a_vi(assets_dir), TEAM_CONFIG, os.path.join(out_dir, "Proposal_VivaVerify_AI_VI.docx"))
    f2 = render_proposal_docx(get_docx_spec_a_en(assets_dir), TEAM_CONFIG, os.path.join(out_dir, "Proposal_VivaVerify_AI_EN.docx"))
    f3 = render_pitch_pptx(get_pptx_spec_a(assets_dir, "vi"), TEAM_CONFIG, os.path.join(out_dir, "Slide_VivaVerify_AI_VI.pptx"))
    f4 = render_pitch_pptx(get_pptx_spec_a(assets_dir, "en"), TEAM_CONFIG, os.path.join(out_dir, "Slide_VivaVerify_AI_EN.pptx"))
    return [f1, f2, f3, f4]


if __name__ == "__main__":
    here = os.path.dirname(__file__)
    built = build_option_a(os.path.dirname(here), os.path.join(here, "assets"))
    for p in built:
        print("Built:", p)
