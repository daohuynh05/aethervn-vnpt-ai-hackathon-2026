# -*- coding: utf-8 -*-
"""
Generates complete Vietnamese and English Proposal (.docx) and Pitch Deck (.pptx)
for Option B: SkillForge AI (Topic 01 - BFSI Frontline Enablement & Compliance Risk Governance).
"""
import os
from team_config import TEAM_CONFIG
from doc_slide_engine import render_proposal_docx, render_pitch_pptx


def get_docx_spec_b_vi(assets_dir):
    return {
        "lang": "vi",
        "primary_hex": "#1E1B4B",
        "accent_hex": "#2563EB",
        "short_title": "SkillForge AI – Phòng Sát hạch SOP & Tuân thủ Tuyến đầu BFSI",
        "topic_badge": "Đề bài 01: AI Nâng cao Vận hành, Quản trị Rủi ro & Năng suất Tổ chức BFSI",
        "title": "SKILLFORGE AI",
        "subtitle": "Nền tảng Huấn luyện Đóng vai Thực chiến & Chốt chặn Rủi ro Tuân thủ Tuyến đầu BFSI theo Thời gian thực từ Tín hiệu Mạng xã hội và Cuộc gọi Thực tế",
        "cover_meta": [
            ("Tên đội dự thi", f"**{TEAM_CONFIG['team_name']}**"),
            ("Thành viên đội thi", "**Nguyễn Hà Phúc** (Trưởng nhóm – AI Architect & Backend)\n**Đào Văn Huỳnh** (Full-stack, SmartUX & Biometric Security)"),
            ("Hạng mục & Đề bài", "Track 1 – The Dreamer | **Đề bài 01: BFSI – Quản trị Rủi ro, Gia tăng Năng suất Lao động & Tối ưu Trải nghiệm Khách hàng**"),
            ("Tổ hợp VNPT AI sử dụng", "**6 Nền tảng:** VNPT vnSocial • VNPT SmartVoice • VNPT SmartReader • VNPT SmartBot • VNPT SmartUX • vnFace (trên **VNPT Cloud**)"),
            ("Ngày nộp hồ sơ", TEAM_CONFIG["submission_date"]),
        ],
        "exec_summary": [
            "**Bài toán sống còn của khối BFSI:** Tỷ lệ biến động nhân sự tuyến đầu (tư vấn bảo hiểm Bancassurance, thu hồi nợ, tổng đài CSKH, RM) lên tới 30–45%/năm, trong khi quy định pháp lý (**Thông tư 67/2023/TT-BTC**, **Thông tư 18/2019/TT-NHNN**, **Nghị định 13/2023**) ngày càng khắt khe. Các hệ thống chấm QA cuộc gọi hiện nay chỉ phát hiện sai phạm **sau khi nhân viên đã nói hớ với khách hàng thật**, gây rủi ro phạt nặng và khủng hoảng truyền thông.",
            "**Giải pháp SkillForge AI:** Đảo ngược quy trình quản trị rủi ro từ *'Hậu kiểm thụ động'* sang **'Phòng vệ chủ động trước ca trực'**. Hệ thống tự động bắt các luồng khiếu nại/tin đồn mới bùng lên trên MXH sáng nay (`vnSocial`) cùng các cuộc gọi thất bại hôm qua (`SmartVoice`), biên dịch thành **'Bot Khách hàng Khó tính của Ca trực hôm nay'** chỉ trong 5 phút để nhân viên luyện tập và vượt qua bài sát hạch 3 phút trước khi mở quầy/nhận line.",
            "**Khác biệt 57% tính năng cốt lõi:** Vượt qua các nền tảng Sales Roleplay Mỹ (Hyperbound, Second Nature, Yoodli), repo Open-Source (EasyMED) và công cụ QA nội địa (FPT AI Enhance) nhờ 4 trụ cột: Vòng lặp tự động `vnSocial + Real-Call -> Sim`, Chốt chặn Pháp lý Tử thần BFSI Việt Nam (*Kill-Switch*), Động cơ Cảm xúc Đa phương ngữ 3 miền và Thao tác Đa nhiệm *Vừa nói vừa tra soát chứng từ lỗi*.",
            "**Giá trị kinh doanh rõ nét:** Rút ngắn **60% thời gian đào tạo nhân viên mới**, giảm **>75% lỗi vi phạm câu chữ pháp lý** trên cuộc gọi thật và triển khai an toàn 100% trên **VNPT Cloud** (chuẩn PCI DSS / ISO 27001).",
        ],
        "blocks": [
            {"type": "h1", "text": "CHƯƠNG 1. TÍNH PHÙ HỢP & XÁC THỰC BÀI TOÁN DOANH NGHIỆP BFSI [20 ĐIỂM]"},
            {"type": "h2", "text": "1.1. Mức độ phù hợp trực diện với Đề bài 01 của Ban Tổ chức (5 điểm)"},
            {"type": "p", "text": "Đề bài 01 yêu cầu xây dựng giải pháp AI giúp tổ chức **Ngân hàng – Tài chính – Chứng khoán – Bảo hiểm (BFSI)** *nâng cao hiệu quả vận hành, quản trị rủi ro, gia tăng năng suất lao động và tối ưu trải nghiệm khách hàng*. **SkillForge AI** đánh thẳng vào mắt xích quyết định đồng thời cả 4 chỉ tiêu này là **Đội ngũ nhân sự tuyến đầu tiếp xúc khách hàng (Frontline Workforce)**:"},
            {"type": "bullets", "items": [
                "**Quản trị rủi ro tuân thủ chủ động (Pre-emptive Compliance Risk):** Ngăn chặn từ trong trứng nước các lỗi tư vấn lập lờ tiền gửi – bảo hiểm (Thông tư 67), cam kết lợi nhuận sai hoặc nhắc nợ sai chuẩn mực (Thông tư 18) trước khi nhân viên nhấc máy gọi khách hàng thật.",
                "**Gia tăng đột biến năng suất lao động & đào tạo:** Tự động hóa 85% thời lượng đóng vai kèm cặp 1:1 của đội ngũ Quản lý/Trainer, rút ngắn thời gian hội nhập nhân sự mới (Ramp-up time) từ 8 tuần xuống 3 tuần.",
                "**Tối ưu vận hành & Trải nghiệm khách hàng (CX):** Khi xuất hiện sự cố dịch vụ hoặc tin đồn mới trên mạng xã hội, toàn bộ 1.000 tổng đài viên được huấn luyện kịch bản ứng phó thống nhất chỉ trong 15 phút đầu ca, chấm dứt cảnh trả lời lúng túng làm bùng phát khủng hoảng.",
            ]},

            {"type": "h2", "text": "1.2. Xác định đối tượng mục tiêu & Chân dung khách hàng B2B (5 điểm)"},
            {"type": "table", "widths": [1.55, 2.65, 2.7],
             "headers": ["Nhóm đối tượng", "Đặc điểm & Áp lực vận hành thực tế", "Nhu cầu cốt lõi cần giải quyết"],
             "rows": [
                 ["**1. Khách hàng chi trả (Buyer)**\nKhối Quản trị Rủi ro/Tuân thủ, Học viện Đào tạo nội bộ & Khối CSKH (Ngân hàng, Bảo hiểm, Công ty Tài chính, Ví điện tử)",
                  "Quản lý từ 1.000 – 15.000 nhân sự tuyến đầu; chịu sự thanh tra gắt gao của NHNN & Bộ Tài chính; tốn hàng chục tỷ đồng mỗi năm tuyển dụng bù đắp tỷ lệ nghỉ việc cao.",
                  "Cần một 'Chốt chặn sát hạch tự động' đảm bảo 100% nhân viên nắm vững quy trình và câu chữ pháp lý trước khi gặp khách, lưu trữ nội bộ an toàn tuyệt đối."],
                 ["**2. Người vận hành (Operator)**\nTrưởng phòng QA Tổng đài, Giám đốc PGD & Chuyên gia Đào tạo (L&D)",
                  "Không thể tự ngồi đóng vai khách hàng khó tính với hàng trăm nhân viên mới mỗi tháng; mất hàng tuần để viết lại giáo án mỗi khi có sản phẩm hoặc thông tư mới.",
                  "Cần công cụ nạp file SOP PDF hoặc hút thẳng ca lỗi/tin nóng MXH để sinh bài thi giả lập trong 5 phút kèm bảng Heatmap điểm yếu từng chi nhánh."],
                 ["**3. Người dùng cuối (End-User)**\nTư vấn viên Bancassurance, Nhân viên Thu hồi nợ, Giao dịch viên, CSKH",
                  "Học e-Learning lý thuyết rất khô khan; khi ra thực tế gặp khách hàng la mắng, bắt bẻ phí ẩn hoặc dọa bóc phốt dễ hoảng loạn, nói hớ dẫn đến bị phạt KPI.",
                  "Cần môi trường 'thử lửa' an toàn với AI đa tính cách để rèn phản xạ bình tĩnh và thuộc lòng các câu chốt tuân thủ mà không sợ mất khách thật."],
             ]},

            {"type": "h2", "text": "1.3. Phân tích & Xác thực vấn đề từ thực trạng ngành BFSI Việt Nam (10 điểm)"},
            {"type": "bullets", "items": [
                "**Áp lực pháp lý chưa từng có lên tuyến đầu BFSI Việt Nam:** Sau cuộc khủng hoảng niềm tin Bancassurance (khiến doanh thu phí bảo hiểm khai thác mới qua ngân hàng sụt giảm hơn 40% giai đoạn 2023–2024 theo số liệu Hiệp hội Bảo hiểm Việt Nam IAV), **Thông tư 67/2023/TT-BTC** bắt buộc ghi âm quá trình tư vấn bảo hiểm liên kết đầu tư và giải thích minh bạch rủi ro, phí khấu trừ, quyền cân nhắc 21 ngày; **Luật Các TCTD 2024** cấm gắn bảo hiểm không bắt buộc với cấp tín dụng. Ở mảng tài chính tiêu dùng, **Thông tư 18/2019/TT-NHNN** quy định khắt khe tần suất, khung giờ (07:00–21:00) và chuẩn mực ứng xử nhắc nợ.",
                "**Điểm mù chí mạng của hệ thống QA Tổng đài hiện tại ('Khám nghiệm sau tai nạn'):** Các tổ chức BFSI hiện nay đầu tư vào Speech Analytics (như FPT AI Enhance, Viettel AI) để hậu kiểm file ghi âm. Tuy nhiên, hậu kiểm chỉ phát hiện lỗi **sau khi cuộc nói chuyện với khách hàng thật đã kết thúc** — lúc đó khách đã ghi âm tung lên mạng xã hội hoặc gửi đơn khiếu nại lên cơ quan quản lý, thiệt hại uy tín và pháp lý đã xảy ra không thể thu hồi.",
                "**Tỷ lệ thay máu nhân sự cao (30–45%/năm) & Khoảng cách từ Lý thuyết đến Thực chiến:** Theo các báo cáo nhân sự ngành Tài chính – Contact Center tại Việt Nam, vị trí Telesales, Thu hồi nợ và CSKH có tỷ lệ nghỉ việc cao nhất ngành. Đào tạo qua slide/video trắc nghiệm một chiều (LMS truyền thống) chỉ kiểm tra trí nhớ ngắn hạn; 70% lỗi vi phạm quy trình xảy ra trong 60 ngày đầu làm việc khi nhân viên mới gặp khách hàng bức xúc hoặc gài bẫy câu chữ.",
                "**Độ trễ cập nhật kịch bản trước khủng hoảng mạng xã hội:** Trong kỷ nguyên số, một tin đồn thất thiệt về lộ dữ liệu, trừ phí ví điện tử hay thủ đoạn lừa đảo Deepfake mới lan truyền trên Facebook/TikTok chỉ trong 2 giờ, nhưng bộ phận L&D truyền thống mất 1–2 tuần mới soạn xong tài liệu tập huấn cho tuyến đầu.",
            ]},
            {"type": "callout", "bg": "#EEF2FF", "border": "#4F46E5",
             "title": "NHẬN ĐỊNH CỐT LÕI TỪ THỰC TIỄN DOANH NGHIỆP",
             "lines": [
                 "Ngành hàng không không bao giờ cho phi công mới lái máy bay chở khách thật rồi mới chấm lỗi hộp đen; họ bắt buộc bay hàng trăm giờ trên Buồng lái Giả lập (Flight Simulator). SkillForge AI chính là 'Buồng lái Giả lập Thời gian thực' đầu tiên dành cho hàng trăm nghìn nhân sự tuyến đầu BFSI Việt Nam."
             ]},

            {"type": "h1", "text": "CHƯƠNG 2. GIÁ TRỊ ĐỀ XUẤT, QUY MÔ THỊ TRƯỜNG & TÁC ĐỘNG KINH TẾ [15 ĐIỂM]"},
            {"type": "h2", "text": "2.1. Giá trị đề xuất cốt lõi (5 điểm)"},
            {"type": "p", "text": "**SkillForge AI** khép kín vòng lặp giữa **Lắng nghe rủi ro thị trường – Huấn luyện phản xạ thực chiến – Cấp phép mở ca trực**, giúp tổ chức BFSI chuyển hóa mọi sai lầm hôm qua thành năng lực miễn dịch cho toàn bộ đội ngũ vào sáng hôm sau mà không tốn một khách hàng thật nào để thử sai."},

            {"type": "h2", "text": "2.2. Tiềm năng ứng dụng & Ước tính quy mô TAM – SAM – SOM (5 điểm)"},
            {"type": "image", "path": os.path.join(assets_dir, "market_B_vi.png"), "width": 6.4,
             "caption": "Hình 2.1. Ước tính quy mô thị trường B2B SaaS TAM – SAM – SOM và dự phóng doanh thu ARR 3 năm của SkillForge AI."},
            {"type": "bullets", "items": [
                "**TAM – Tổng thị trường khả dụng (~1.450 Tỷ VNĐ/năm ~ 58 triệu USD):** Tính trên tổng quy mô >650.000 nhân sự tuyến đầu cần đào tạo chuẩn hóa SOP định kỳ tại Việt Nam gồm: ~300.000 nhân sự Ngân hàng, ~150.000 nhân sự/đại lý Bảo hiểm chuyên nghiệp & Công ty Tài chính/Chứng khoán/Fintech, cộng với ~200.000 giao dịch viên Viễn thông, Chuỗi nhà thuốc GPP và Bán lẻ hiện đại (với mức chi SaaS bình quân ~185.000 VNĐ/nhân sự/tháng).",
                "**SAM – Thị trường phục vụ khả dụng (~460 Tỷ VNĐ/năm ~ 18,4 triệu USD):** Tập trung vào ~200.000 nhân sự rủi ro tuân thủ cao nhất tại 45 Ngân hàng TMCP, 16 Công ty Tài chính tiêu dùng, 19 Bảo hiểm nhân thọ, các Ví điện tử lớn (MoMo, VNPT Money) và hệ thống Tổng đài/Điểm giao dịch toàn quốc của Tập đoàn VNPT.",
                "**SOM – Thị trường mục tiêu Năm 1–2 (~42 Tỷ VNĐ/năm ~ 1,68 triệu USD):** Ký kết triển khai cho **hệ thống CSKH/Điểm giao dịch VNPT** (khách hàng neo nội bộ) cùng **10–15 tổ chức Ngân hàng, Tài chính tiêu dùng & Bảo hiểm** đang dùng hạ tầng viễn thông/SIP Trunking của VNPT (quy mô hợp đồng trung bình 2,2 – 3,5 tỷ VNĐ/doanh nghiệp/năm).",
            ]},

            {"type": "h2", "text": "2.3. Tác động dự kiến & Chỉ số ROI cho Tổ chức BFSI (5 điểm)"},
            {"type": "table", "widths": [1.85, 1.65, 1.7, 1.7],
             "headers": ["Chỉ số Hiệu quả Nghiệp vụ", "Trước khi có SkillForge AI", "Sau khi áp dụng SkillForge AI", "Tác động Kinh tế Đo lường"],
             "rows": [
                 ["**Thời gian nhân viên mới đạt chuẩn ra quầy/nhận line**", "6 – 8 tuần kèm cặp thủ công", "**2,5 – 3 tuần** luyện cường độ cao với AI", "**Rút ngắn ~60%** thời gian đào tạo hội nhập"],
                 ["**Tỷ lệ cuộc gọi thật vi phạm câu chữ pháp lý (TT67/TT18)**", "3,5% – 6,0% ở nhóm nhân sự dưới 6 tháng", "**< 0,8%** nhờ chốt chặn Pre-Shift Readiness Gate", "**Giảm > 75% rủi ro phạt** & tranh chấp pháp lý"],
                 ["**Thời gian phủ kịch bản ứng phó sự cố MXH mới**", "5 – 10 ngày họp & soạn slide đào tạo", "**15 phút** từ tín hiệu `vnSocial` tới bài tập đầu ca", "**Tốc độ phản ứng nhanh gấp 50 lần**"],
                 ["**Tỷ lệ chốt hẹn / giữ chân khách hàng bức xúc**", "Phụ thuộc may rủi từng điện thoại viên", "Đồng bộ theo best-practice của Top 5% nhân viên giỏi", "**Tăng 15–22%** tỷ lệ chuyển đổi & CSAT"],
             ]},

            {"type": "h1", "text": "CHƯƠNG 3. ĐỔI MỚI SÁNG TẠO, PHÂN TÍCH ĐỐI THỦ & GO-TO-MARKET [15 ĐIỂM]"},
            {"type": "h2", "text": "3.1. Phân tích bối cảnh cạnh tranh (SaaS Quốc tế, Nội địa & Open-Source) (5 điểm)"},
            {"type": "table", "widths": [1.65, 1.85, 1.6, 1.8],
             "headers": ["Nhóm giải pháp", "Đại diện trên thị trường", "Ưu điểm hiện có", "Khoảng trống / Hạn chế tại BFSI Việt Nam"],
             "rows": [
                 ["**SaaS Sales Roleplay Quốc tế**", "**Hyperbound**, **Second Nature**, **Yoodli**, **PitchMonster**", "Đóng vai khách hàng B2B tiếng Anh, chấm tốc độ nói & khung bán hàng MEDDPICC.", "**Kịch bản tĩnh lạc hậu so với sự cố mới ngoài đời**; tiếng Việt và luật BFSI Việt Nam (TT67/TT18) rất yếu; giá USD quá đắt cho đội ngũ đại trà; lưu dữ liệu ngoài VN."],
                 ["**Open-Source Roleplay (GitHub)**", "`FreedomIntelligence/EasyMED`, `osce-tutor`, `AIPatient`", "Khung multi-agent giả lập bệnh nhân chuẩn hóa hỏi đáp y khoa cơ bản.", "Chủ yếu dạng text tiếng Anh; cảm xúc bot dễ dãi, không có lớp bắt lỗi pháp lý tử thần (Kill-Switch) và không nối được Social Listening."],
                 ["**AI QA Tổng đài Nội địa**", "**FPT AI Enhance**, **Viettel AI**, **OmiCall QA**", "Bóc băng tiếng Việt chuẩn, chấm điểm 100% cuộc gọi thật đã diễn ra.", "**Chỉ hậu kiểm sau khi lỗi đã xảy ra với khách thật**; không có môi trường giả lập tương tác hai chiều để nhân viên luyện sửa lỗi."],
                 ["**Phòng luyện nói AI Nội địa**", "**Prep.vn** (Phòng ảo IELTS Speaking)", "Trải nghiệm luyện nói ngoại ngữ mượt cho học viên cá nhân.", "Thiết kế chuyên biệt cho đề thi tiếng Anh học thuật, không phục vụ nghiệp vụ SOP, tra soát chứng từ và quản trị rủi ro B2B."],
             ]},

            {"type": "h2", "text": "3.2. Tính khác biệt & Chứng minh vượt ngưỡng ≥ 30% tính năng cốt lõi (5 điểm)"},
            {"type": "image", "path": os.path.join(assets_dir, "comp_B_vi.png"), "width": 6.3,
             "caption": "Hình 3.1. Đối sánh định lượng 6 trục năng lực cốt lõi của SkillForge AI so với SaaS Mỹ, GitHub Open-Source và QA truyền thống."},
            {"type": "p", "text": "SkillForge AI không phải là bản Việt hóa của *Hyperbound* hay *Yoodli*. Hệ thống kiến tạo **4/7 mô-đun nghiệp vụ hoàn toàn mới (đạt 57,1% tính năng cốt lõi khác biệt, vượt xa mốc 30%)**:"},
            {"type": "bullets", "items": [
                "**1. Vòng lặp Khép kín 'Khủng hoảng Thật ngoài đời -> Phòng Tập Giả lập trong 5 phút' (`vnSocial` + `Real-Call` -> Sim):** Tự động hút xu hướng khiếu nại/tin đồn nóng trên mạng xã hội từ `vnSocial` và transcript các ca gọi thất bại hôm qua từ `SmartVoice` (đã xóa PII) để tổng hợp thành Bot Khách hàng của ca trực hôm nay. Không một đối thủ quốc tế hay open-source nào có cầu nối thời gian thực này.",
                "**2. Cơ chế Chấm Kép với 'Chốt chặn Pháp lý Tử thần' (Hard Regulatory Kill-Switch):** Tách bạch *Điểm Kỹ năng Mềm/Thuyết phục* và *Luật Cấm Tuyệt đối của BFSI Việt Nam*. Chỉ cần nhân viên lỡ miệng nói *'Cam kết lãi suất bảo hiểm cố định 10%/năm'* (vi phạm TT67) hoặc *'Không trả tôi gọi cho sếp công ty anh'* (vi phạm TT18), trạm thi lập tức kích hoạt Kill-Switch dừng cuộc gọi và báo trượt tại đúng giây vi phạm.",
                "**3. Động cơ Leo thang Cảm xúc Đa vùng miền (Dynamic Escalation State-Machine):** Bot sở hữu thanh **Anger/Trust Meter** biến thiên liên tục theo thái độ và tính chính xác nghiệp vụ của nhân viên, kết hợp giọng nói Bắc – Trung – Nam qua `SmartVoice` sát thực tế đời thường.",
                "**4. Sát hạch Đa nhiệm 'Vừa Đối thoại Vừa Tra soát Chứng từ' + Cổng Mở ca `vnFace`:** Nhân viên vừa phải xoa dịu khách qua giọng nói, vừa phải nhìn sao kê thẻ/bảng minh họa hợp đồng trên màn hình (`SmartReader`) để chỉ ra đúng khoản phí khách thắc mắc trong 180 giây, xác thực đúng người thi bằng `vnFace` trước khi mở quầy.",
            ]},

            {"type": "h2", "text": "3.3. Mô hình kinh doanh & Chiến lược Go-to-Market B2B (5 điểm)"},
            {"type": "bullets", "items": [
                "**Mô hình Định giá B2B SaaS + On-Premise/Private Cloud:** (1) *Gói Pro Contact Center:* 180.000 VNĐ/nhân sự/tháng; (2) *Gói Enterprise BFSI (Ngân hàng/Bảo hiểm quy mô >1.500 seat):* 2,2 – 3,8 tỷ VNĐ/năm triển khai trên **VNPT Private Cloud** tích hợp thẳng hệ thống tổng đài IPCallCenter & LMS nội bộ.",
                "**Chiến lược Tiếp cận Thị trường 'Upsell trên Tệp Khách hàng Viễn thông VNPT':** Tập đoàn VNPT hiện đang cung cấp hạ tầng SIP Trunking, Brandname, Cloud và Tổng đài cho hầu hết các Ngân hàng, Công ty Bảo hiểm và Fintech lớn tại Việt Nam. SkillForge AI đi kèm như **Mô-đun Nâng cấp Tuân thủ & Đào tạo AI** bán chéo trực tiếp qua lực lượng Account Manager B2B sẵn có của VNPT, đồng thời áp dụng ngay cho hàng vạn giao dịch viên VinaPhone để làm Case Study sống.",
            ]},

            {"type": "h1", "text": "CHƯƠNG 4. PHƯƠNG PHÁP AI & KHAI THÁC HỆ SINH THÁI VNPT AI [25 ĐIỂM]"},
            {"type": "h2", "text": "4.1. Cơ sở ứng dụng AI (Vì sao E-Learning kịch bản nhánh truyền thống thất bại?) (5 điểm)"},
            {"type": "p", "text": "Các bài trắc nghiệm chọn đáp án A/B/C trên LMS truyền thống thất bại vì **nhận biết đáp án đúng trên màn hình hoàn toàn khác với phản xạ phát ngôn dưới áp lực cảm xúc thời gian thực**. Để giả lập một khách hàng đang bức xúc biết bắt bẻ lại chính câu vừa nói hớ của nhân viên, đồng thời đánh giá ngữ nghĩa pháp lý tiếng Việt nhiều hàm ý lách luật, bắt buộc phải kết hợp LLM suy luận trạng thái, nhận dạng/tổng hợp tiếng nói độ trễ thấp và phân tích cảm xúc mạng xã hội."},

            {"type": "h2", "text": "4.2. Phối hợp chuyên sâu 6 nền tảng VNPT AI trong một vòng lặp khép kín (15 điểm)"},
            {"type": "table", "widths": [1.35, 1.95, 1.8, 1.8],
             "headers": ["Nền tảng VNPT AI", "Vai trò trong Vòng lặp SkillForge AI", "Giới hạn Kỹ thuật Nhận diện", "Giải pháp Khắc phục & Tối ưu"],
             "rows": [
                 ["**1. VNPT vnSocial**\n(Trending & Sentiment)", "Quét chủ đề phàn nàn, tin đồn phí ẩn/lỗi giao dịch mới nổi liên quan ngành BFSI; lọc bình luận tiêu cực (Sentiment < -0.6) làm nguyên liệu sinh kịch bản nóng.", "Dữ liệu MXH chứa nhiều tiếng lóng, viết tắt và nhiễu quảng cáo rác.", "Áp tầng lọc thực thể ngành tài chính & gom cụm chủ đề (Topic Clustering) trước khi đưa vào Agent sinh kịch bản."],
                 ["**2. VNPT SmartReader**\n(OCR & Tóm tắt)", "Số hóa sổ tay sản phẩm, quy chế SOP, văn bản Thông tư 67/Thông tư 18 và bóc tách các mẫu sao kê/hợp đồng đưa vào bài thi đa nhiệm.", "Văn bản pháp quy dài, nhiều điều khoản tham chiếu chéo phức tạp.", "Cấu trúc hóa thành **Rulebook JSON** phân tách rõ: *Câu bắt buộc nói (Mandatory)* vs *Câu cấm tuyệt đối (Forbidden)*."],
                 ["**3. VNPT SmartVoice**\n(STT, TTS, Summary)", "STT bóc băng cuộc gọi lỗi thực tế để rút trích tình huống; TTS phát giọng khách hàng giả lập; STT thu lời nhân viên và `Summary` xuất nhận xét coaching.", "LLM đóng vai nếu chờ sinh hết cả đoạn dài mới đọc TTS sẽ gây trễ >3 giây mất tự nhiên.", "Tách câu ngắn theo luồng (Sentence-chunked TTS Streaming) giúp khách hàng AI phản hồi chỉ trong **< 1.5 giây**."],
                 ["**4. VNPT SmartBot**\n(LLM + RAG)", "Vận hành 3 Agent: *(1) Crisis-to-Persona Synthesizer*, *(2) Emotion State-Machine Actor*, *(3) Dual-Rubric & Kill-Switch Auditor*.", "LLM thông thường có xu hướng 'quá lịch sự, dễ bị thuyết phục' không giống khách khó tính thật.", "Khóa chặt bằng biến trạng thái toán học `anger_score ∈ [0,100]`: LLM chỉ giảm `anger_score` khi bộ kiểm chứng xác nhận nhân viên đã đáp ứng đủ bước SOP."],
                 ["**5. VNPT SmartUX**\n(Adaptive UI SDK)", "Tự động điều chỉnh giao diện phòng tập: nhân viên mới được hiện thanh gợi ý từ khóa mờ; nhân viên thi sát hạch chuyển sang giao diện áp lực thật không gợi ý.", "Cần đồng bộ mượt với hồ sơ năng lực lịch sử của từng nhân viên.", "Kết nối SDK với ma trận điểm yếu cá nhân để tự động ưu tiên giao diện bài tập ở nhóm kỹ năng hay sai nhất."],
                 ["**6. vnFace**\n(Face Check-in & OTT)", "Xác thực đúng nhân viên thực hiện bài sát hạch 3 phút đầu ca (chống nhờ đồng nghiệp thi hộ) và bắn thông báo bài tập khẩn qua kênh **OTT**.", "Nhân viên làm việc phân tán tại nhiều quầy giao dịch/chi nhánh.", "Hỗ trợ check-in nhanh ngay trên camera máy tính quầy giao dịch hoặc tablet nội bộ trong 2 giây."],
             ]},

            {"type": "h2", "text": "4.3. Phương pháp đánh giá chất lượng & Bộ chỉ số đo lường AI (5 điểm)"},
            {"type": "bullets", "items": [
                "**Độ chính xác bắt lỗi Pháp lý Tử thần (Regulatory Kill-Switch Recall & Precision):** Kiểm thử trên tập 200 phát ngôn gài bẫy vi phạm TT67/TT18. *Mục tiêu: Recall ≥ 97%, Precision ≥ 95%* (ưu tiên tuyệt đối không bỏ lọt phát ngôn vi phạm pháp luật).",
                "**Độ đồng thuận chấm điểm với Chuyên gia Đào tạo QA (Human-AI Agreement):** *Mục tiêu: Quadratic Weighted Kappa (QWK) ≥ 0.82* so với điểm chấm độc lập của QA Master Trainer.",
                "**Độ trễ hội thoại đóng vai thời gian thực:** Thời gian phản hồi lượt lời **P95 < 1.6 giây**; tỷ lệ lỗi nhận dạng từ ngữ tài chính tiếng Việt **WER ≤ 7.0%**.",
                "**Chỉ số chuyển hóa hiệu quả nghiệp vụ (Transfer-to-Live-Call Lift):** Giảm **≥ 50% tỷ lệ lỗi QA trên cuộc gọi thật** trong 30 ngày đầu sau khi áp dụng cổng sát hạch trước ca.",
            ]},

            {"type": "h1", "text": "CHƯƠNG 5. THIẾT KẾ NGHIỆP VỤ, KIẾN TRÚC HỆ THỐNG & PHẠM VI MVP [15 ĐIỂM]"},
            {"type": "h2", "text": "5.1. Luồng nghiệp vụ xuyên suốt (End-to-End Closed-Loop Workflow) (5 điểm)"},
            {"type": "bullets", "items": [
                "**Bước 1 – Bắt tín hiệu & Sinh kịch bản tự động (5 phút):** Mỗi sáng, hệ thống quét cảnh báo mới từ `vnSocial` hoặc quản lý QA chọn 1 ca gọi khiếu nại khó hôm qua → `SmartBot` tự sinh kịch bản Persona khách hàng kèm bộ tiêu chí SOP từ `SmartReader` → Quản lý bấm duyệt 1-click và đẩy thông báo qua `vnFace OTT`.",
                "**Bước 2 – Sát hạch 3 phút trước ca trực (Nhân viên ↔ AI):** Nhân viên check-in khuôn mặt `vnFace` → vào phòng giả lập `SmartUX` → đối thoại giọng nói trực tiếp với khách hàng AI qua `SmartVoice`, đồng thời mở tab chứng từ sao kê/hợp đồng bên cạnh để giải thích chính xác khoản mục khách bức xúc.",
                "**Bước 3 – Chấm điểm Kép & Coaching Tức thì (10 giây):** Ngay khi cúp máy, hệ thống hiển thị biểu đồ biến thiên Anger Meter, bảng chấm từng tiêu chí SOP, khoanh đỏ câu nói vi phạm Kill-Switch (nếu có) và phát giọng mẫu hướng dẫn cách nói chuẩn để nhân viên thi lại ngay.",
                "**Bước 4 – Cấp quyền Mở ca & Báo cáo Rủi ro Chi nhánh:** Nhân viên đạt ngưỡng điểm quy định được ghi nhận *Ready-for-Shift*; Ban Quản trị rủi ro theo dõi Heatmap tuân thủ toàn hệ thống theo thời gian thực.",
            ]},

            {"type": "h2", "text": "5.2. Kiến trúc tổng thể hệ thống trên hạ tầng VNPT Cloud (5 điểm)"},
            {"type": "image", "path": os.path.join(assets_dir, "arch_B_vi.png"), "width": 6.45,
             "caption": "Hình 5.1. Kiến trúc SkillForge AI hợp nhất 6 nền tảng VNPT AI trên đám mây chủ quyền VNPT Cloud đạt chuẩn PCI DSS / ISO 27001."},
            {"type": "p", "text": "Hệ thống triển khai dạng Microservices trên **VNPT Cloud** đáp ứng tiêu chuẩn an toàn thông tin khắt khe nhất của ngành Ngân hàng – Tài chính (**ISO/IEC 27001, PCI DSS, ATTT Cấp độ 3**): Web/Tablet Client tích hợp WebRTC & **SmartUX SDK**; tầng điều phối **FastAPI** bất đồng bộ quản lý State-Machine cảm xúc trên Redis; Vector Store **Qdrant** lưu trữ kho điều khoản SOP/Thông tư; và cổng Webhook kết nối hai chiều với hệ thống Tổng đài doanh nghiệp (IPCC/CRM)."},

            {"type": "h2", "text": "5.3. Xác định phạm vi MVP Vòng 2 (4 ngày: 29/12/2026 – 02/01/2027) (5 điểm)"},
            {"type": "table", "widths": [1.3, 2.8, 2.8],
             "headers": ["Giai đoạn 4 ngày", "Nguyễn Hà Phúc (AI Architect & Backend)", "Đào Văn Huỳnh (Full-stack, SmartUX & vnFace)"],
             "rows": [
                 ["**Ngày 1 (29/12)**\nSOP & Crisis Ingest", "Tích hợp `SmartReader` nạp SOP/Thông tư 67-18 thành Rulebook JSON + nối `vnSocial` lấy trending phàn nàn mẫu để tự sinh Persona.", "Xây dựng giao diện Web App quản trị kịch bản, luồng check-in khuôn mặt `vnFace` mở phiên thi & gửi thông báo OTT."],
                 ["**Ngày 2 (30/12)**\nVoice Roleplay Core", "Xây dựng `SmartBot` Dynamic Emotion State-Machine (`anger_score`) + bộ bắt lỗi Kill-Switch nối `SmartVoice` STT/TTS.", "Xây dựng màn hình Sát hạch Đa nhiệm: luồng thoại WebRTC + đồng hồ Anger Meter nhảy realtime + khung xem chứng từ lỗi."],
                 ["**Ngày 3 (31/12)**\nScoring & SmartUX", "Hoàn thiện bộ chấm điểm kép + gọi `SmartVoice Summary` sinh lời khuyên sửa lỗi từng câu + Dashboard Heatmap rủi ro chi nhánh.", "Nhúng `SmartUX SDK` tự đổi chế độ Tập sự (có gợi ý) vs Sát hạch (áp lực cao) + màn hình Replay tua lại đúng giây nói hớ."],
                 ["**Ngày 4 (01–02/01)**\nKiểm thử & Đóng gói", "Kiểm thử độ chính xác Kill-Switch & độ trễ thoại trên 3 kịch bản BFSI điển hình (Bancassurance TT67, Nhắc nợ TT18, Khiếu nại phí Ví).", "Deploy lên Cloud, tối ưu UX mượt cho màn Live Demo mời BGK thử đóng vai trên sân khấu, hoàn tất hồ sơ song ngữ Vòng 2."],
             ]},

            {"type": "h1", "text": "CHƯƠNG 6. TÍNH KHẢ THI DỮ LIỆU, QUẢN TRỊ RỦI RO & TUÂN THỦ [10 ĐIỂM]"},
            {"type": "h2", "text": "6.1. Tính khả thi về dữ liệu cho MVP & Vận hành thực tế (5 điểm)"},
            {"type": "bullets", "items": [
                "**Nguồn dữ liệu Pháp quy & SOP sẵn sàng 100%:** Toàn bộ văn bản pháp luật cốt lõi (**Thông tư 67/2023/TT-BTC**, **Thông tư 18/2019/TT-NHNN**, Luật Các TCTD 2024, quy tắc ứng xử Hiệp hội Ngân hàng VNBA), biểu phí sản phẩm công khai của các ngân hàng/ví điện tử và luồng dữ liệu mạng xã hội công khai từ `vnSocial` đều hoàn toàn hợp pháp và tiếp cận được ngay.",
                "**Dữ liệu cuộc gọi mẫu sạch PII:** Trong Vòng 2, đội xây dựng 25 bản ghi âm cuộc gọi thất bại giả lập (simulated failed calls) bám sát các tình huống tranh chấp thực tế trên báo chí chính thống để chứng minh trọn vẹn luồng `Failed Call -> Auto Sim` mà không chạm vào dữ liệu mật của bất kỳ ngân hàng nào.",
            ]},

            {"type": "h2", "text": "6.2. Quản trị rủi ro, Bảo mật BFSI & Tuân thủ Nghị định 13/2023/NĐ-CP (5 điểm)"},
            {"type": "table", "widths": [1.8, 2.2, 2.9],
             "headers": ["Nhóm rủi ro trọng yếu", "Tác động đối với Tổ chức BFSI", "Cơ chế kiểm soát & Phòng vệ kỹ thuật"],
             "rows": [
                 ["**1. Rò rỉ dữ liệu khách hàng khi nạp Log cuộc gọi thật (Nghị định 13/2023/NĐ-CP)**", "Transcript cuộc gọi CSKH thật chứa họ tên, số CCCD, số thẻ, số dư tài khoản của khách hàng.", "• Bắt buộc chạy tầng **Automated PII Redaction Pipeline** ngay tại biên trước khi đưa vào bộ sinh kịch bản: tự động thay thế mọi tên riêng, SĐT, số thẻ, số tài khoản bằng token giả lập (`[KHACH_HANG_A]`, `[SO_THE_XXXX]`)."],
                 ["**2. Bảo mật bí mật kinh doanh & Quy trình nội bộ Ngân hàng**", "Tài liệu SOP xử lý khủng hoảng là tài sản mật không được đẩy ra API nước ngoài.", "• Toàn bộ pipeline LLM, Speech, OCR và lưu trữ chạy khép kín 100% trên **VNPT Cloud** nội địa (hỗ trợ VPC riêng / On-Premise cho ngân hàng lớn), cam kết Zero-Training trên dữ liệu khách hàng."],
                 ["**3. Bot AI phản ứng lệch chuẩn hoặc chấm sót câu lách luật tinh vi**", "Tạo thói quen xử lý sai cho nhân viên tuyến đầu.", "• Kết hợp **Hybrid Rule + LLM Verifier** cho danh mục từ khóa cấm pháp lý.\n• **Human-in-the-Loop:** Mọi kịch bản tự sinh từ `vnSocial` đều qua bước Trưởng bộ phận QA/Tuân thủ duyệt 1-click trước khi phát hành cho toàn mạng lưới."],
                 ["**4. Bản quyền phần mềm (IP)**", "Rủi ro giấy phép mã nguồn mở trong môi trường doanh nghiệp.", "• Sử dụng 100% API thương mại của VNPT AI kết hợp framework mã nguồn mở giấy phép sạch **MIT / Apache 2.0**, đảm bảo quyền thương mại hóa toàn diện."],
             ]},
        ],
    }


def get_docx_spec_b_en(assets_dir):
    return {
        "lang": "en",
        "primary_hex": "#1E1B4B",
        "accent_hex": "#2563EB",
        "short_title": "SkillForge AI – Sovereign BFSI Frontline Roleplay & Guardrail Platform",
        "topic_badge": "Topic 01: AI for BFSI Operational Efficiency, Risk Governance & Productivity",
        "title": "SKILLFORGE AI",
        "subtitle": "Real-Time Crisis-to-Simulation Roleplay & Regulatory Guardrail Platform for BFSI Frontline Teams",
        "cover_meta": [
            ("Team Name", f"**{TEAM_CONFIG['team_name']}**"),
            ("Team Members", "**Nguyen Ha Phuc** (Team Lead – AI Architect & Backend Integration)\n**Dao Van Huynh** (Full-stack Engineer, SmartUX & Biometric Security)"),
            ("Track & Official Topic", "Track 1 – The Dreamer | **Topic 01: BFSI – Operational Efficiency, Risk Management, Workforce Productivity & CX**"),
            ("VNPT AI Stack Leveraged", "**6 Core Platforms:** VNPT vnSocial • VNPT SmartVoice • VNPT SmartReader • VNPT SmartBot • VNPT SmartUX • vnFace (on **VNPT Cloud**)"),
            ("Submission Date", TEAM_CONFIG["submission_date"]),
        ],
        "exec_summary": [
            "**The BFSI Pain Point:** Vietnamese banks, insurers, consumer lenders, and e-wallets suffer 30–45% annual frontline staff turnover while facing severe regulatory enforcement (**Circular 67/2023/TT-BTC** on Bancassurance, **Circular 18/2019/TT-NHNN** on debt collection, and **Decree 13/2023**). Existing call-center QA tools only detect violations **after an agent has already misspoken to a real customer**.",
            "**The Sovereign Solution:** **SkillForge AI** flips compliance from *'post-mortem call auditing'* to **'pre-shift immunity'**. It ingests emerging social media complaints (`vnSocial`) and yesterday's failed calls (`SmartVoice`), automatically synthesizing them within 5 minutes into **Today's Difficult AI Customer**—requiring frontline agents to pass a 3-minute voice & document-audit simulation before opening their counter or phone line.",
            "**57% Core Feature Differentiation:** Surpasses US sales-roleplay SaaS (Hyperbound, Second Nature, Yoodli), GitHub open-source OSCE repos (`EasyMED`), and local QA tools (FPT AI Enhance) via 4 net-new pillars: Automated `vnSocial + Real-Call -> Sim` loop, Vietnamese BFSI Hard Regulatory Kill-Switch, Multi-accent Dynamic Anger/Trust State-Machine, and Multimodal Voice + Document Multitasking.",
            "**Measurable Business ROI:** Slashes **new-hire ramp-up time by 60%**, reduces **live-call regulatory violations by >75%**, and runs 100% onshore on **VNPT Cloud** (PCI DSS / ISO 27001).",
        ],
        "blocks": [
            {"type": "h1", "text": "CHAPTER 1. RELEVANCE & BFSI ENTERPRISE PROBLEM VALIDATION [20 POINTS]"},
            {"type": "h2", "text": "1.1. Direct Alignment with Competition Topic 01 (BFSI) (5 points)"},
            {"type": "p", "text": "Topic 01 seeks AI solutions helping **BFSI institutions** improve *operational efficiency, risk governance, labor productivity, and customer experience*. **SkillForge AI** targets the single operational bottleneck governing all four metrics—**frontline customer-facing personnel**:"},
            {"type": "bullets", "items": [
                "**Pre-emptive Compliance Risk Governance:** Eliminates illegal Bancassurance savings-vs-insurance misrepresentation (Circular 67) and abusive debt-collection phrasing (Circular 18) in a simulated sandbox before real customers are exposed.",
                "**Workforce Productivity Acceleration:** Automates 85% of manual 1-on-1 manager roleplay coaching, cutting new-agent onboarding ramp-up from 8 weeks down to 3 weeks.",
                "**Operational Agility & CX Protection:** When a new service outage, fee rumor, or scam pattern trends online in the morning, 1,000+ support agents practice the exact de-escalation SOP within 15 minutes.",
            ]},

            {"type": "h2", "text": "1.2. Target Audience & B2B Enterprise Personas (5 points)"},
            {"type": "table", "widths": [1.55, 2.65, 2.7],
             "headers": ["Stakeholder Segment", "Operational Context & Pressures", "Core Unmet Needs"],
             "rows": [
                 ["**1. Economic Buyers**\nChief Risk/Compliance Officers, L&D Academies & Contact Center Heads (Banks, Insurers, Consumer Finance, E-Wallets)",
                  "Oversee 1,000–15,000 frontline reps; scrutinized by SBV & Ministry of Finance; spend billions of VND annually replacing churned frontline staff.",
                  "An automated pre-shift certification gate guaranteeing 100% regulatory script readiness with strict domestic data sovereignty."],
                 ["**2. Daily Operators**\nQA Managers, Branch Directors & Corporate Trainers",
                  "Cannot manually roleplay with hundreds of hires monthly; take weeks to update static LMS slides when new circulars or product tariffs launch.",
                  "Upload a PDF SOP or select a trending complaint to generate a live graded voice simulation in 5 minutes plus branch risk heatmaps."],
                 ["**3. End-Users**\nBancassurance Advisors, Debt Collectors, Tellers & CS Agents",
                  "Passive video e-learning fails under real pressure; panic or misspeak when confronted by angry or manipulative customers, losing KPIs.",
                  "A psychologically safe 'flight simulator' to master emotional de-escalation and mandatory legal disclosures before live calls."],
             ]},

            {"type": "h2", "text": "1.3. Problem Analysis & Empirical Industry Validation (10 points)"},
            {"type": "bullets", "items": [
                "**Strict Vietnamese BFSI Regulatory Mandates:** Following the 2022–2024 Bancassurance crisis (where new banca premium volume dropped over 40% per Vietnam Insurance Association IAV reports), **Circular 67/2023/TT-BTC** mandates recorded consultations clearly disclosing investment risks, fees, and the 21-day free-look period, while the **Law on Credit Institutions 2024** bans tying non-compulsory insurance to loans. In consumer lending, **Circular 18/2019/TT-NHNN** enforces strict call caps (max 5/day, 07:00–21:00) and prohibits third-party harassment.",
                "**The 'Post-Mortem' Blind Spot of Current Speech QA:** Vietnamese banks use Speech Analytics (e.g., FPT AI Enhance, Viettel AI) to audit recorded calls. Yet auditing happens **after the live customer interaction is over**—once an agent promises guaranteed returns or threatens a borrower, viral social media backlash and regulatory penalties are already irreversible.",
                "**High Frontline Churn (30–45%/yr) & The Theory-Practice Chasm:** Contact center, collection, and retail sales roles experience the highest attrition in BFSI. Multiple-choice LMS quizzes test passive recall, not real-time spoken composure under hostility.",
                "**Slow Response to Viral Social Crises:** A payment rumor or new scam vector spreads across Facebook/TikTok in 2 hours, whereas traditional L&D teams require 5–10 days to roll out updated training workshops.",
            ]},
            {"type": "callout", "bg": "#EEF2FF", "border": "#4F46E5",
             "title": "ENTERPRISE INSIGHT",
             "lines": [
                 "Airlines never train pilots on live passenger flights and wait to inspect the black box afterward—they mandate Flight Simulators. SkillForge AI is the Sovereign Flight Simulator for Vietnam's BFSI frontline."
             ]},

            {"type": "h1", "text": "CHAPTER 2. VALUE PROPOSITION, MARKET SIZING & QUANTIFIED ROI [15 POINTS]"},
            {"type": "h2", "text": "2.1. Core Value Proposition (5 points)"},
            {"type": "p", "text": "**SkillForge AI** closes the loop between **external crisis sensing, realistic voice/document roleplay, and pre-shift readiness gating**—converting yesterday's costly frontline failures into today's organization-wide immunity."},

            {"type": "h2", "text": "2.2. Market Potential & Bottom-Up TAM – SAM – SOM (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "market_B_en.png"), "width": 6.4,
             "caption": "Figure 2.1. Bottom-up Vietnam B2B SaaS TAM – SAM – SOM and 3-year ARR projection for SkillForge AI."},
            {"type": "bullets", "items": [
                "**TAM (~1,450 Billion VND/yr ~ $58M):** >650,000 SOP-governed frontline staff across Vietnamese Banking (~300k), Insurance/Consumer Finance/Securities/Fintech (~150k), and Telecom/Pharmacy/Retail chains (~200k) at ~185,000 VND/seat/month.",
                "**SAM (~460 Billion VND/yr ~ $18.4M):** ~200,000 high-compliance frontline seats across 45 commercial banks, 16 consumer finance firms, 19 life insurers, major e-wallets (MoMo, VNPT Money), and VNPT's nationwide contact centers & transaction offices.",
                "**SOM Year 1–2 (~42 Billion VND/yr ~ $1.68M):** Anchor deployment inside **VNPT VinaPhone / VNPT Money** plus **10–15 commercial banks, insurers, and consumer lenders** (~2.2–3.8B VND annual enterprise contracts).",
            ]},

            {"type": "h2", "text": "2.3. Expected Economic & Operational Impact (5 points)"},
            {"type": "table", "widths": [1.85, 1.65, 1.7, 1.7],
             "headers": ["Operational KPI", "Traditional Baseline", "With SkillForge AI", "Net Quantified Impact"],
             "rows": [
                 ["**New-Hire Onboarding Ramp-Up**", "6 – 8 weeks manual shadowing", "**2.5 – 3 weeks** intensive AI drills", "**~60% faster** time-to-productivity"],
                 ["**Live-Call Legal Breach Rate (TT67/18)**", "3.5% – 6.0% among <6-month reps", "**< 0.8%** via Pre-Shift Readiness Gate", "**> 75% reduction** in compliance breaches"],
                 ["**Crisis-Response Rollout Lead Time**", "5 – 10 days manual slide prep", "**15 minutes** (`vnSocial` -> shift drill)", "**50x faster** organizational alignment"],
                 ["**First-Call De-escalation & Conversion**", "Highly inconsistent across branches", "Standardized to top-5% rep playbooks", "**+15–22% lift** in retention & CSAT"],
             ]},

            {"type": "h1", "text": "CHAPTER 3. INNOVATION, COMPETITIVE BENCHMARK & GTM STRATEGY [15 POINTS]"},
            {"type": "h2", "text": "3.1. Competitive Landscape (Global SaaS, Open-Source & Local Vendors) (5 points)"},
            {"type": "table", "widths": [1.65, 1.85, 1.6, 1.8],
             "headers": ["Competitor Group", "Representative Tools", "Current Strengths", "Critical Gaps in Vietnamese BFSI"],
             "rows": [
                 ["**US Sales Roleplay SaaS**", "**Hyperbound**, **Second Nature**, **Yoodli**, **Quotain**", "English B2B sales pitch practice & delivery pacing analytics.", "**Static scenarios detached from live social crises**; poor Vietnamese dialect/BFSI legal nuance; expensive USD pricing; offshore cloud."],
                 ["**Open-Source GitHub**", "`FreedomIntelligence/EasyMED`, `osce-tutor`, `AIPatient`", "Multi-agent clinical patient history-taking frameworks.", "Text/English-centric; overly cooperative LLM personas; zero BFSI legal kill-switch or social listening ingestion."],
                 ["**Local Call-Center QA**", "**FPT AI Enhance**, **Viettel AI**, **OmiCall QA**", "Accurate Vietnamese STT & 100% post-call compliance scoring.", "**Purely post-mortem** (scores failures after real customers were harmed); no interactive 2-way simulation sandbox."],
                 ["**Local Speaking EdTech**", "**Prep.vn** (Virtual IELTS Room)", "Polished B2C English speaking exam practice.", "Built strictly for standardized language tests—no SOP document ingestion, financial exhibit audit, or B2B governance."],
             ]},

            {"type": "h2", "text": "3.2. Proof of ≥ 30% Core Feature Differentiation (Achieving 57% Novelty) (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "comp_B_en.png"), "width": 6.3,
             "caption": "Figure 3.1. Core capability comparison across global roleplay SaaS, GitHub open-source, local QA, and SkillForge AI."},
            {"type": "bullets", "items": [
                "**1. Closed-Loop 'Live Crisis -> 5-Minute Simulation' (`vnSocial` + `Failed Call` -> Persona):** Automatically converts trending complaints detected by `vnSocial` and PII-scrubbed failed call transcripts from `SmartVoice` into an active roleplay bot before the next shift begins.",
                "**2. Hard Regulatory Kill-Switch for Vietnamese BFSI:** Separates soft empathy grading from zero-tolerance Vietnamese statutory violations (Circular 67 / Circular 18)—instantly halting the simulation at the exact second an illegal promise or threat is uttered.",
                "**3. Multi-Accent Dynamic Escalation State-Machine:** Governs customer hostility via an explicit mathematical `anger_score` paired with Northern, Central, and Southern Vietnamese `SmartVoice` TTS.",
                "**4. Multimodal Voice + Document Audit & `vnFace` Shift Gate:** Forces agents to simultaneously calm an irate caller via voice while spotting hidden discrepancies on a mock statement/policy (`SmartReader`), gated by `vnFace` identity verification.",
            ]},

            {"type": "h2", "text": "3.3. B2B Business Model & VNPT Co-Selling Go-to-Market (5 points)"},
            {"type": "bullets", "items": [
                "**Monetization:** Enterprise SaaS (~180,000 VND/agent/month) or Dedicated VPC License on **VNPT Cloud** (2.2–3.8B VND/year for major banks & insurers), yielding **~75% software gross margin**.",
                "**VNPT Enterprise Channel Advantage:** Bundled directly onto VNPT's existing B2B SIP Trunking, Cloud Contact Center (IPCC), and VNPT Cloud relationships across Vietnam's top 40 banks and insurers—validated first across VNPT VinaPhone & VNPT Money frontline teams.",
            ]},

            {"type": "h1", "text": "CHAPTER 4. AI METHODOLOGY & VNPT AI ECOSYSTEM SYNERGY [25 POINTS]"},
            {"type": "h2", "text": "4.1. Why AI Is Essential Over Branching LMS Scripts (5 points)"},
            {"type": "p", "text": "Static branching trees fail because recognizing a correct multiple-choice option bears zero resemblance to speaking accurately under emotional pressure. Simulating an unpredictable, irate customer who reacts dynamically to subtle legal phrasing while grading spoken Vietnamese regional dialects requires stateful LLM reasoning, low-latency speech synthesis/recognition, and live social sentiment ingestion."},

            {"type": "h2", "text": "4.2. Deep Orchestration of 6 VNPT AI Platforms (15 points)"},
            {"type": "table", "widths": [1.35, 1.95, 1.8, 1.8],
             "headers": ["VNPT AI Platform", "Specific Role in SkillForge AI", "Technical Limitation", "Engineering Mitigation & Synergy"],
             "rows": [
                 ["**1. VNPT vnSocial**", "Detects trending BFSI complaints & negative sentiment spikes (`< -0.6`) to seed urgent daily drills.", "Noisy social slang and spam posts.", "Entity-filtered topic clustering extracts verified product/fee complaints before scenario synthesis."],
                 ["**2. VNPT SmartReader**", "Ingests PDF SOPs, Circular 67/18 texts & mock account statements into structured **Rulebook JSON**.", "Complex cross-clause legal conditionals.", "Splits rules into deterministic *Mandatory Disclosures* vs *Zero-Tolerance Forbidden Claims*."],
                 ["**3. VNPT SmartVoice**", "Transcribes failed calls, renders emotional multi-accent customer TTS, captures agent STT & generates coaching `Summary`.", "Full-paragraph TTS synthesis can exceed 3s latency.", "Sentence-chunked streaming pipeline keeps conversational turn latency **< 1.6 seconds**."],
                 ["**4. VNPT SmartBot**", "Drives 3 agents: *Crisis-to-Persona Synthesizer*, *Emotion State-Machine Actor*, and *Dual Kill-Switch Auditor*.", "Default LLMs become overly polite and capitulate too easily.", "Externalized `anger_score ∈ [0,100]` state transitions only de-escalate when verified SOP steps are met."],
                 ["**5. VNPT SmartUX**", "Adapts drill UI: subtle keyword scaffolding for rookies vs high-pressure zero-hint exam UI for certification.", "Requires tight coupling with historical agent skill gaps.", "Feeds individual competency decay vectors into SmartUX SDK to auto-prioritize weak compliance scenarios."],
                 ["**6. vnFace**", "Biometric check-in preventing proxy exam taking + instant **OTT** push alerts for urgent pre-shift drills.", "Distributed branch counters nationwide.", "Lightweight 2-second browser webcam verification at any teller workstation or tablet."],
             ]},

            {"type": "h2", "text": "4.3. AI Evaluation Metrics & Operational Benchmarks (5 points)"},
            {"type": "bullets", "items": [
                "**Regulatory Kill-Switch Recall & Precision:** **Recall ≥ 97%, Precision ≥ 95%** tested on 200 adversarial Circular 67/18 violation utterances.",
                "**Trainer Grading Alignment:** **Quadratic Weighted Kappa (QWK) ≥ 0.82** vs. senior QA Master Trainers.",
                "**Real-Time Voice Performance:** **P95 Turn Latency < 1.6s**; BFSI-domain Vietnamese **WER ≤ 7.0%**.",
                "**Business Outcome Metric:** **≥ 50% drop in live-call QA compliance defects** within 30 days of pre-shift gating.",
            ]},

            {"type": "h1", "text": "CHAPTER 5. SOLUTION DESIGN, CLOUD ARCHITECTURE & 4-DAY MVP [15 POINTS]"},
            {"type": "h2", "text": "5.1. End-to-End Closed-Loop Operational Workflow (5 points)"},
            {"type": "bullets", "items": [
                "**1. Signal-to-Scenario (5 mins):** `vnSocial` spike or failed call transcript → `SmartBot` drafts Persona + `SmartReader` SOP checklist → QA Manager 1-click approves → `vnFace OTT` notifies shift.",
                "**2. 3-Minute Pre-Shift Drill:** Agent verifies identity via `vnFace` → speaks live with AI Customer (`SmartVoice`) inside adaptive `SmartUX` console while auditing mock statement exhibit.",
                "**3. Instant Dual Audit & Replay (10s):** Displays Anger-Meter trajectory, SOP checklist, exact Kill-Switch violation timestamp, and model TTS exemplar response.",
                "**4. Shift Readiness Gate & Risk Heatmap:** Passing unlocks *Ready-for-Shift* status; Compliance HQ monitors real-time branch risk heatmaps.",
            ]},

            {"type": "h2", "text": "5.2. System Architecture on Sovereign VNPT Cloud (5 points)"},
            {"type": "image", "path": os.path.join(assets_dir, "arch_B_en.png"), "width": 6.45,
             "caption": "Figure 5.1. SkillForge AI microservice architecture orchestrating 6 VNPT AI platforms on PCI-DSS / ISO-27001 VNPT Cloud."},
            {"type": "p", "text": "Containerized on **VNPT Cloud** (meeting banking-grade **PCI DSS, ISO/IEC 27001, and Level-3 Information Security**): Next.js WebRTC workstation with **SmartUX SDK**; Python **FastAPI** state-machine orchestrator backed by Redis; **Qdrant** SOP/regulatory vector index; and webhook connectors to enterprise IPCC/CRM platforms."},

            {"type": "h2", "text": "5.3. Round 2 MVP Scope (4-Day Sprint: Dec 29, 2026 – Jan 2, 2027) (5 points)"},
            {"type": "table", "widths": [1.35, 2.75, 2.8],
             "headers": ["4-Day Sprint", "Nguyen Ha Phuc (AI Architect & Backend)", "Dao Van Huynh (Full-stack, SmartUX & vnFace)"],
             "rows": [
                 ["**Day 1 (Dec 29)**\nSOP & Crisis Feed", "Integrate `SmartReader` (Circular 67/18 Rulebook JSON) + `vnSocial` trending feed -> Auto-Persona Synthesizer.", "Build Scenario Studio UI, `vnFace` webcam shift check-in & OTT notification trigger."],
                 ["**Day 2 (Dec 30)**\nVoice Sim Engine", "Implement `SmartBot` Anger/Trust State-Machine + Regulatory Kill-Switch wired to `SmartVoice` STT/TTS.", "Build Multitask Drill Console: live WebRTC voice + real-time Anger Meter + interactive statement exhibit viewer."],
                 ["**Day 3 (Dec 31)**\nAudit & SmartUX", "Build Dual Scorer, `SmartVoice Summary` line-by-line coach, and Branch Compliance Heatmap API.", "Embed `SmartUX SDK` (Rookie Hint vs Certification UI) + violation timestamp audio replay dashboard."],
                 ["**Day 4 (Jan 1–2)**\nQA & Cloud Deploy", "Benchmark Kill-Switch recall & <1.6s turn latency across 3 BFSI scenarios (Banca TT67, Collection TT18, E-wallet dispute).", "Deploy on Cloud, polish live stage demo for judges to test speaking directly, and finalize Round 2 docs."],
             ]},

            {"type": "h1", "text": "CHAPTER 6. DATA FEASIBILITY, RISK GOVERNANCE & COMPLIANCE [10 POINTS]"},
            {"type": "h2", "text": "6.1. Data Feasibility & Clean Benchmarking Plan (5 points)"},
            {"type": "p", "text": "All statutory texts (**Circular 67/2023/TT-BTC**, **Circular 18/2019/TT-NHNN**, Law on Credit Institutions 2024, VNBA Code of Conduct), public retail banking fee schedules, and `vnSocial` public trends are 100% legally accessible today. For Round 2, Team AetherVN pairs these with 25 synthetic failed-call recordings modeled on documented public banking disputes—zero confidential bank PII required."},

            {"type": "h2", "text": "6.2. Risk Management & Decree 13/2023/ND-CP Safeguards (5 points)"},
            {"type": "table", "widths": [1.8, 2.1, 3.0],
             "headers": ["Key Risk Area", "BFSI Enterprise Impact", "Architectural Safeguard & Mitigation"],
             "rows": [
                 ["**1. Customer PII Leakage from Historical Call Logs (Decree 13/2023)**", "Raw support calls contain customer names, IDs, card numbers, and balances.", "Mandatory edge **PII Redaction Pipeline** masks all names, phone numbers, IDs, and account numbers into synthetic tokens before scenario synthesis."],
                 ["**2. Confidentiality of Internal Bank Playbooks**", "Proprietary crisis SOPs cannot leave domestic jurisdiction.", "100% onshore execution & storage on **VNPT Cloud** (VPC / On-Premise ready) with strict Zero-Model-Training guarantees."],
                 ["**3. Unintended AI Persona Drift or Subtle Legal Evasion**", "Training agents on inaccurate regulatory feedback.", "Hybrid deterministic regex/ontology + LLM verifier for statutory rules, plus **100% Human-in-the-Loop** QA Manager 1-click sign-off before publishing new drills."],
                 ["**4. IP & Open-Source Compliance**", "Enterprise procurement audit blocks.", "Built strictly on official VNPT AI APIs and permissive **MIT / Apache 2.0** open-source packages."],
             ]},
        ],
    }


def get_pptx_spec_b(assets_dir, lang="vi"):
    if lang == "vi":
        return {
            "lang": "vi",
            "primary_hex": "#1E1B4B",
            "accent_hex": "#2563EB",
            "short_title": "SkillForge AI (Đề bài 01 - BFSI)",
            "slides": [
                {
                    "layout": "cover",
                    "comp_tag": "VNPT AI HACKATHON 2026 • TRACK 1: THE DREAMER",
                    "title": "SKILLFORGE AI",
                    "subtitle": "Nền tảng Huấn luyện Đóng vai Thực chiến & Chốt chặn Rủi ro Tuân thủ Tuyến đầu BFSI theo Thời gian thực",
                    "topic_line": "Đề bài 01: Giải pháp AI giúp tổ chức BFSI nâng cao hiệu quả vận hành, quản trị rủi ro, gia tăng năng suất & tối ưu CX",
                    "date_line": "Ngày nộp: **26/12/2026** | Hồ sơ Vòng 1: Heat It Up",
                    "stack_title": "VÒNG LẶP 6 NỀN TẢNG VNPT AI & HẠ TẦNG",
                    "stack_items": [
                        "**VNPT vnSocial:** Bắt khủng hoảng/khiếu nại MXH mới làm đề bài nóng",
                        "**VNPT SmartVoice:** Bóc băng ca lỗi & hội thoại khách khó tính đa vùng miền",
                        "**VNPT SmartReader:** Số hóa SOP, Thông tư 67/18 & chứng từ tình huống",
                        "**VNPT SmartBot:** Động cơ cảm xúc & Chốt chặn pháp lý Kill-Switch",
                        "**SmartUX + vnFace + VNPT Cloud:** Sát hạch mở ca & Bảo mật PCI DSS",
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Tóm tắt Điều hành: 'Buồng lái Giả lập' Cho Tuyến đầu BFSI Việt Nam",
                    "subtitle": "Chuyển đổi quản trị rủi ro từ 'Hậu kiểm sau tai nạn' sang 'Miễn dịch tuân thủ trước ca trực'",
                    "badge": "Tổng quan | 100đ",
                    "kpis": [
                        {"num": "30–45%", "label": "Tỷ lệ biến động nhân sự tuyến đầu BFSI/năm; rủi ro nói hớ cực cao", "color": "#E11D48"},
                        {"num": "5 Phút", "label": "Biến tin khủng hoảng vnSocial & ca gọi lỗi thành Bot sát hạch đầu ca", "color": "#1E1B4B"},
                        {"num": "-75%", "label": "Giảm lỗi vi phạm câu chữ Thông tư 67 & Thông tư 18 trên cuộc gọi thật", "color": "#0D9488"},
                        {"num": "57%", "label": "Tính năng cốt lõi mới vượt Hyperbound/Yoodli & GitHub OS (≥30%)", "color": "#2563EB"},
                    ],
                    "cards": [
                        {"header": "1. Vòng lặp Khủng hoảng Thật -> Phòng Tập Tức thì", "bg": "#1E1B4B", "bullets": [
                            "`vnSocial` bắt tin đồn phí ẩn/lừa đảo sáng nay + `SmartVoice` rút lỗi cuộc gọi hôm qua.",
                            "Tự sinh **Bot Khách hàng Khó tính của Ca trực hôm nay** có thanh Anger Meter biến thiên.",
                            "1.000 tổng đài viên/RM vượt qua bài tập 3 phút trước khi mở line gặp khách thật."
                        ]},
                        {"header": "2. Chốt chặn Pháp lý Tử thần (Regulatory Kill-Switch)", "bg": "#E11D48", "bullets": [
                            "Mã hóa quy tắc cứng **Thông tư 67/2023/TT-BTC** (bảo hiểm) & **Thông tư 18/2019/TT-NHNN** (nhắc nợ).",
                            "Lỡ lời cam kết lãi suất cố định hoặc đe dọa người thân → dừng trạm & chỉ rõ giây vi phạm.",
                            "Kết hợp tra soát chứng từ sao kê lỗi trên màn hình (`SmartReader`) sát áp lực thực tế."
                        ]},
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Xác thực Bài toán: Nỗi đau Pháp lý & Năng suất Tuyến đầu BFSI",
                    "subtitle": "Vì sao LMS truyền thống và hệ thống chấm QA hậu kiểm hiện nay không ngăn được khủng hoảng?",
                    "badge": "Tiêu chí 1.1 & 1.3 | 15đ",
                    "kpis": [
                        {"num": "-40%", "label": "Sụt giảm phí bảo hiểm mới qua ngân hàng sau khủng hoảng tư vấn sai (IAV)", "color": "#E11D48"},
                        {"num": "6–8 Tuần", "label": "Thời gian kèm cặp thủ công để 1 nhân viên mới đủ chuẩn nghiệp vụ", "color": "#D97706"},
                        {"num": "Hậu kiểm", "label": "QA cuộc gọi hiện tại chỉ báo lỗi SAU KHI khách thật đã bị nói sai/ghi âm", "color": "#1E1B4B"},
                        {"num": "2 Giờ", "label": "Tốc độ lan truyền khủng hoảng MXH vs 7 ngày soạn slide đào tạo lại", "color": "#2563EB"},
                    ],
                    "cards": [
                        {"header": "Áp lực Pháp lý Siết chặt Năm 2024–2026", "bg": "#1E1B4B", "bullets": [
                            "**Thông tư 67/2023/TT-BTC & Luật Các TCTD 2024:** Bắt buộc ghi âm tư vấn bảo hiểm liên kết đầu tư, cấm ép mua bảo hiểm gắn khoản vay, bắt buộc nêu rõ rủi ro & 21 ngày cân nhắc.",
                            "**Thông tư 18/2019/TT-NHNN & NĐ 13/2023:** Giới hạn nhắc nợ ≤5 lần/ngày (07:00–21:00), nghiêm cấm gọi người thân hoặc đe dọa."
                        ]},
                        {"header": "Khoảng trống Giữa E-Learning & Thực chiến", "bg": "#2563EB", "bullets": [
                            "Nhân viên khoanh đúng 100% câu trắc nghiệm LMS nhưng khi gặp khách hàng la mắng, gài bẫy vẫn hoảng loạn hứa hớ.",
                            "Trưởng nhóm mất hàng chục giờ mỗi tuần ngồi đóng vai 1:1 mà vẫn không kiểm soát hết chất lượng chi nhánh xa."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Đối tượng Mục tiêu & Giá trị Đồng bộ Cho Tổ chức BFSI",
                    "subtitle": "Giải quyết đúng bài toán P&L của Lãnh đạo Rủi ro, Phòng Đào tạo và Nhân viên Tuyến đầu",
                    "badge": "Tiêu chí 1.2 | 5đ",
                    "cards": [
                        {"header": "Khách hàng Chi trả (Buyer)\nCRO, Học viện L&D & Khối CSKH", "bg": "#1E1B4B", "bullets": [
                            "**Khách hàng:** 45 Ngân hàng, 16 Công ty Tài chính, 50+ Bảo hiểm & Ví điện tử (MoMo, VNPT Money).",
                            "**Động lực mua:** Cắt giảm án phạt tuân thủ, rút ngắn 60% chi phí đào tạo nhân sự mới, bảo mật SOP trên **VNPT Cloud**."
                        ]},
                        {"header": "Người Vận hành (Operator)\nTrưởng QA, Giám đốc PGD, Trainer", "bg": "#2563EB", "bullets": [
                            "**Đau đầu cũ:** Mất cả tuần viết kịch bản tập huấn; không biết nhân viên chi nhánh nào sắp gây lỗi.",
                            "**Trải nghiệm mới:** 5 phút biến file Thông tư/ca lỗi thành phòng thi toàn hệ thống; nhìn ngay **Heatmap Rủi ro Chi nhánh**."
                        ]},
                        {"header": "Người dùng Cuối (End-User)\nRM, Tư vấn Bảo hiểm, Collector, CSKH", "bg": "#0D9488", "bullets": [
                            "**Đau đầu cũ:** Sợ bị khách mắng, sợ nói sai bị trừ thưởng KPI.",
                            "**Trải nghiệm mới:** Luyện phản xạ an toàn với AI trên giao diện `SmartUX` cá nhân hóa, nghe mẫu câu chuẩn để tự tin chốt đơn."
                        ]},
                    ],
                    "bottom_note": "Khả năng mở rộng đa ngành ngay lập tức: Giao dịch viên VNPT VinaPhone, Dược sĩ chuỗi nhà thuốc GPP & Sinh viên Y thi hỏi bệnh OSCE.",
                },
                {
                    "layout": "split_image",
                    "title": "Quy mô Thị trường TAM – SAM – SOM & Hiệu quả ROI Doanh nghiệp",
                    "subtitle": "Thị trường B2B tiền tươi thóc thật với khả năng bán chéo trực tiếp trên tập khách hàng doanh nghiệp VNPT",
                    "badge": "Tiêu chí 2.1–2.3 | 15đ",
                    "card_header": "Ước tính Bottom-Up & Chỉ số Tác động",
                    "bullets": [
                        "**TAM (1.450 Tỷ VNĐ/năm):** >650.000 nhân sự tuyến đầu BFSI, Viễn thông, Nhà thuốc & Bán lẻ chuỗi (~185k/seat/tháng).",
                        "**SAM (460 Tỷ VNĐ/năm):** ~200.000 seat rủi ro tuân thủ cao tại Ngân hàng, Bảo hiểm, Fintech & Tổng đài VNPT.",
                        "**SOM Năm 1–2 (42 Tỷ VNĐ/năm):** Nội bộ VNPT + 10–15 Ngân hàng/Bảo hiểm đối tác (2,2–3,5 tỷ/hợp đồng/năm).",
                        "**ROI Thực tế:** Giảm 60% thời gian onboarding, giảm >75% lỗi pháp lý, tăng 15–22% tỷ lệ giữ chân khách hàng."
                    ],
                    "image_path": os.path.join(assets_dir, "market_B_vi.png"),
                },
                {
                    "layout": "table",
                    "title": "Bối cảnh Cạnh tranh: SaaS Quốc tế, Open-Source & Công cụ Nội địa",
                    "subtitle": "Khảo sát sâu chứng minh chưa có giải pháp nào khép kín vòng lặp Khủng hoảng MXH -> Sát hạch Pháp lý BFSI VN",
                    "badge": "Tiêu chí 3.1 | 5đ",
                    "widths": [2.2, 2.5, 3.4, 4.58],
                    "headers": ["Nhóm đối thủ", "Sản phẩm đại diện", "Thế mạnh hiện có", "Điểm khuyết tại thị trường BFSI Việt Nam"],
                    "rows": [
                        ["**SaaS Sales Roleplay (Mỹ)**", "**Hyperbound**, **Second Nature**, **Yoodli**", "Luyện pitch bán hàng B2B tiếng Anh, đo tốc độ nói.", "**Kịch bản tĩnh tách rời khủng hoảng MXH mới**; không hiểu luật TT67/TT18 & giọng vùng miền VN; giá USD quá đắt; Cloud ngoại."],
                        ["**Open-Source (GitHub)**", "`EasyMED`, `osce-tutor`, `AIPatient`", "Khung hỏi bệnh nhân ảo y khoa cơ bản.", "Chủ yếu chat text tiếng Anh; bot dễ tính, không có chốt chặn Kill-Switch pháp lý và không nối Social Listening."],
                        ["**AI QA Tổng đài Nội địa**", "**FPT AI Enhance**, **Viettel AI**, **OmiCall**", "STT tiếng Việt tốt, chấm điểm 100% cuộc gọi thật.", "**Chỉ hậu kiểm sau khi thảm họa đã xảy ra với khách thật**; thiếu hoàn toàn phòng giả lập 2 chiều trước ca trực."],
                        ["**Luyện nói AI Nội địa**", "**Prep.vn** (Phòng ảo IELTS)", "Chấm phát âm ngoại ngữ B2C mượt mà.", "Chỉ phục vụ thi ngoại ngữ chuẩn hóa; không đọc SOP doanh nghiệp hay kiểm tra chứng từ tài chính đa nhiệm."],
                    ],
                    "bottom_note": "SkillForge AI không cạnh tranh trực diện với QA hậu kiểm mà trở thành mảnh ghép 'Phòng vệ Trước ca trực' hoàn hảo đi kèm tổng đài.",
                },
                {
                    "layout": "split_image",
                    "title": "Chứng minh Đổi mới Sáng tạo: Khác biệt 57% Tính năng Cốt lõi (≥ 30%)",
                    "subtitle": "4/7 mô-đun kiến trúc lõi hoàn toàn mới so với Hyperbound, Yoodli và GitHub EasyMED",
                    "badge": "Tiêu chí 3.2 | 5đ",
                    "card_header": "4 Đột phá Nghiệp vụ Độc quyền",
                    "bullets": [
                        "**1. Vòng lặp `vnSocial + Ca gọi lỗi` -> Sim trong 5 phút:** Hút tự động tin phàn nàn nóng trên MXH sáng nay để luyện toàn quân ngay đầu ca trưa.",
                        "**2. Chốt chặn Pháp lý Tử thần (Kill-Switch TT67/TT18):** Tách điểm kỹ năng mềm khỏi lỗi vi phạm luật cấm — nói hớ 1 câu là dừng trạm báo trượt ngay.",
                        "**3. Động cơ Cảm xúc Đa phương ngữ:** Biến trạng thái `anger_score` điều khiển giọng khách Bắc-Trung-Nam khó tính thật.",
                        "**4. Sát hạch Đa nhiệm + Cổng `vnFace`:** Vừa nói vừa soi lỗi trên sao kê PDF (`SmartReader`), xác thực mặt chống thi hộ."
                    ],
                    "image_path": os.path.join(assets_dir, "comp_B_vi.png"),
                },
                {
                    "layout": "cards",
                    "title": "Mô hình Kinh doanh & Chiến lược Go-to-Market qua Kênh B2B VNPT",
                    "subtitle": "Đòn bẩy phân phối độc quyền trên hạ tầng Viễn thông & Tổng đài doanh nghiệp sẵn có của Tập đoàn VNPT",
                    "badge": "Tiêu chí 3.3 | 5đ",
                    "cards": [
                        {"header": "Mô hình Doanh thu B2B Hiệu quả Cao", "bg": "#1E1B4B", "bullets": [
                            "**Gói Contact Center SaaS:** 180.000 VNĐ/nhân sự/tháng.",
                            "**Gói Enterprise BFSI Private VPC:** 2,2 – 3,8 tỷ VNĐ/năm cho Ngân hàng & Bảo hiểm lớn trên **VNPT Cloud**.",
                            "**Biên lợi nhuận gộp ~75%** nhờ kịch bản ngắn 3 phút tối ưu token."
                        ]},
                        {"header": "Kênh Bán chéo Độc quyền cùng VNPT", "bg": "#2563EB", "bullets": [
                            "**Bước 1 (Internal Flagship):** Triển khai ngay cho tổng đài CSKH **VNPT VinaPhone & VNPT Money** làm hình mẫu thực chứng.",
                            "**Bước 2 (Bundle B2B):** Đóng gói kèm dịch vụ **VNPT SIP Trunking / Cloud Contact Center** đang cấp cho Top 40 Ngân hàng – Bảo hiểm."
                        ]},
                        {"header": "Lợi thế Cạnh tranh Bền vững (Moat)", "bg": "#0D9488", "bullets": [
                            "**Chủ quyền dữ liệu Ngân hàng:** Hạ tầng **VNPT Cloud** đạt chuẩn PCI DSS / ISO 27001 vượt qua rào cản thẩm định an ninh IT mà SaaS Mỹ bị chặn.",
                            "**Kho Tình huống Pháp lý BFSI Việt Nam** liên tục tự làm giàu mỗi ngày qua `vnSocial`."
                        ]},
                    ],
                },
                {
                    "layout": "table",
                    "title": "Phương pháp AI: Vòng lặp Khép kín 6 Nền tảng VNPT AI",
                    "subtitle": "Phối hợp đa phương thức giải quyết bài toán phản xạ áp lực thời gian thực mà LMS tĩnh bất lực",
                    "badge": "Tiêu chí 4.1 & 4.2 | 20đ",
                    "widths": [2.0, 3.7, 3.3, 3.68],
                    "headers": ["Tài nguyên VNPT AI", "Vai trò trong SkillForge AI", "Giới hạn Kỹ thuật Nhận diện", "Giải pháp Khắc phục & Tối ưu"],
                    "rows": [
                        ["**1. vnSocial**", "Bắt trending khiếu nại/tin đồn tài chính & Sentiment tiêu cực làm đề bài nóng.", "Nhiễu tiếng lóng MXH & bài đăng quảng cáo rác.", "Lọc thực thể tài chính & gom cụm chủ đề trước khi sinh kịch bản."],
                        ["**2. SmartReader**", "Số hóa SOP, Thông tư 67/18 & chứng từ sao kê mẫu thành **Rulebook JSON**.", "Điều khoản pháp lý tham chiếu chéo phức tạp.", "Tách bạch rõ tập luật *Bắt buộc nêu* vs *Cấm tuyệt đối (Kill-Switch)*."],
                        ["**3. SmartVoice**", "STT bóc băng ca lỗi; TTS giọng khách cảm xúc; STT thu lời nhân viên & `Summary`.", "Đợi sinh hết đoạn dài mới đọc TTS gây trễ >3 giây.", "Streaming TTS theo từng mệnh đề ngắn giữ độ trễ phản hồi **< 1.6 giây**."],
                        ["**4. SmartBot (LLM)**", "3 Agent: *Crisis-to-Persona*, *Emotion State-Machine*, *Dual Legal Auditor*.", "LLM mặc định quá hiền, dễ bị nhân viên thuyết phục.", "Khóa biến toán học `anger_score ∈ [0,100]` chỉ giảm khi đủ bước SOP."],
                        ["**5. SmartUX SDK**", "Đổi UI tự động: hiện gợi ý mờ cho lính mới vs giao diện áp lực cao khi thi cấp phép.", "Cần gắn chặt với lịch sử lỗi riêng của từng người.", "Đồng bộ vector điểm yếu cá nhân vào SDK để ưu tiên bài tập hay sai."],
                        ["**6. vnFace**", "Xác thực khuôn mặt chống thi hộ đầu ca + bắn bài tập khẩn qua kênh **OTT**.", "Nhân sự phân tán tại hàng trăm phòng giao dịch.", "Check-in 2 giây ngay trên webcam máy tính quầy hoặc tablet nội bộ."],
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Đo lường Chất lượng AI & Cơ chế Kiểm soát Rủi ro Mô hình",
                    "subtitle": "Cam kết độ chính xác bắt lỗi pháp lý mức cao nhất cho môi trường tài chính – ngân hàng",
                    "badge": "Tiêu chí 4.3 | 5đ",
                    "kpis": [
                        {"num": "≥ 97%", "label": "Recall bắt phát ngôn vi phạm Kill-Switch pháp lý TT67/TT18 (Precision ≥95%)", "color": "#E11D48"},
                        {"num": "≥ 0.82", "label": "Quadratic Weighted Kappa (QWK) đồng thuận điểm với QA Master Trainer", "color": "#1E1B4B"},
                        {"num": "< 1.6s", "label": "Độ trễ phản hồi giọng nói P95 (WER thuật ngữ tài chính tiếng Việt ≤ 7%)", "color": "#2563EB"},
                        {"num": "-50%", "label": "Giảm lỗi QA thực tế trong 30 ngày đầu sau khi bật cổng sát hạch đầu ca", "color": "#0D9488"},
                    ],
                    "cards": [
                        {"header": "Kiểm định Kép Hybrid (Ontology + LLM Judge)", "bg": "#1E1B4B", "bullets": [
                            "Kết hợp bộ lọc mẫu câu cấm pháp lý xác định (Deterministic Ontology) với suy luận ngữ cảnh của `SmartBot` để không bỏ lọt hành vi lách chữ tinh vi.",
                            "Mọi nhận xét trừ điểm đều neo chính xác vào timestamp âm thanh và trích dẫn điều khoản Thông tư gốc."
                        ]},
                        {"header": "Con người Kiểm soát Kịch bản (Human-in-the-Loop)", "bg": "#0D9488", "bullets": [
                            "Kịch bản tự sinh từ `vnSocial` luôn qua bước Trưởng bộ phận QA/Tuân thủ duyệt 1-click trước khi phát hành xuống toàn mạng lưới.",
                            "Nhân viên có nút gửi yêu cầu giảng viên phúc tra nếu không đồng tình với kết quả chấm."
                        ]},
                    ],
                },
                {
                    "layout": "split_image",
                    "title": "Kiến trúc Hệ thống trên VNPT Cloud & Luồng Vận hành Khép kín",
                    "subtitle": "Đáp ứng tiêu chuẩn bảo mật cấp Ngân hàng (PCI DSS, ISO 27001, ATTT Cấp độ 3)",
                    "badge": "Tiêu chí 5.1 & 5.2 | 10đ",
                    "card_header": "Chu trình 4 Bước Trong 1 Ca Trực",
                    "bullets": [
                        "**B1 (5p Sinh đề):** `vnSocial` / Ca lỗi hôm qua → `SmartBot` tạo Persona + Checklist SOP → OTT báo toàn ca.",
                        "**B2 (3p Sát hạch):** Check-in `vnFace` → Đối thoại `SmartVoice` + tra soát sao kê lỗi trên giao diện `SmartUX`.",
                        "**B3 (10s Coaching):** Xem đồ thị Anger Meter, lỗi Kill-Switch & nghe câu nói mẫu chuẩn để sửa ngay.",
                        "**B4 (Governance):** Mở khóa trạng thái *Ready-for-Shift* & cập nhật Heatmap Rủi ro Chi nhánh."
                    ],
                    "image_path": os.path.join(assets_dir, "arch_B_vi.png"),
                },
                {
                    "layout": "table",
                    "title": "Phạm vi MVP 4 Ngày Vòng 2 (29/12/2026 – 02/01/2027) & Kịch bản Demo",
                    "subtitle": "Lộ trình 96 giờ khả thi cao cho đội hình 2 kỹ sư — Sẵn sàng để BGK trực tiếp cầm mic đóng vai",
                    "badge": "Tiêu chí 5.3 | 5đ",
                    "widths": [1.8, 3.8, 3.8, 3.28],
                    "headers": ["Mốc Sprint", "Nguyễn Hà Phúc (AI & Backend)", "Đào Văn Huỳnh (Full-stack, UX & vnFace)", "Đầu ra Kiểm thử Trực quan"],
                    "rows": [
                        ["**Ngày 1 (29/12)**", "`SmartReader` bóc SOP/TT67-18 thành Rulebook JSON + nối `vnSocial` sinh Persona.", "Studio tạo kịch bản + check-in khuôn mặt `vnFace` & bắn thông báo OTT.", "1-click biến 1 tin khiếu nại MXH thành Bot Khách hàng."],
                        ["**Ngày 2 (30/12)**", "`SmartBot` Anger State-Machine + Kill-Switch nối luồng `SmartVoice` STT/TTS.", "Màn hình Sát hạch Đa nhiệm: WebRTC thoại + thanh Anger Meter + khung sao kê PDF.", "Đóng vai giọng nói mượt <1.6s, nói hớ là bật còi Kill-Switch."],
                        ["**Ngày 3 (31/12)**", "Chấm điểm kép + `SmartVoice Summary` sửa lỗi từng câu + API Heatmap chi nhánh.", "Nhúng `SmartUX SDK` (Tập sự vs Sát hạch) + trình Replay tua đúng giây lỗi.", "Hoàn chỉnh luồng nhân viên thi → nhận bài chữa → báo cáo sếp."],
                        ["**Ngày 4 (01–02/01)**", "Test 3 kịch bản BFSI (Banca TT67, Nhắc nợ TT18, Khiếu nại phí Ví); tối ưu token.", "Deploy Cloud, hoàn thiện trải nghiệm sân khấu & tài liệu song ngữ Vòng 2.", "Bản MVP hoàn chỉnh sẵn sàng trình diễn Chung kết."],
                    ],
                    "bottom_note": "Lộ trình mở rộng sau cuộc thi: Kết nối Webhook tự động với tổng đài VNPT IPCC, CRM Salesforce/Dynamics & App Mobile luyện tập.",
                },
                {
                    "layout": "cards",
                    "title": "Tính Khả thi Dữ liệu, Bảo mật Ngân hàng & Tuân thủ Nghị định 13",
                    "subtitle": "Giải quyết triệt để rào cản dữ liệu mật trong ngành Tài chính – Ngân hàng ngay từ thiết kế",
                    "badge": "Tiêu chí 6.1 & 6.2 | 10đ",
                    "cards": [
                        {"header": "Dữ liệu Sẵn sàng & Sạch Pháp lý 100%", "bg": "#1E1B4B", "bullets": [
                            "**Văn bản luật & SOP công khai:** Thông tư 67, Thông tư 18, Quy tắc VNBA, biểu phí ngân hàng và trending công khai từ `vnSocial`.",
                            "**Bộ kiểm thử Vòng 2:** 25 cuộc gọi thất bại giả lập dựng từ các ca tranh chấp điển hình trên báo chí — không chạm dữ liệu mật."
                        ]},
                        {"header": "Ẩn danh PII Tự động (Nghị định 13/2023)", "bg": "#2563EB", "bullets": [
                            "Khi doanh nghiệp nối log cuộc gọi thật, tầng **Edge PII Redaction** tự động xóa mọi tên riêng, CCCD, SĐT, số thẻ thành token ẩn danh trước khi tạo bài tập.",
                            "Lưu trữ 100% nội địa trên **VNPT Cloud** (PCI DSS / ISO 27001), Zero-Training ra ngoài."
                        ]},
                        {"header": "Sở hữu Trí tuệ & Vận hành An toàn", "bg": "#0D9488", "bullets": [
                            "100% API chính thống của VNPT AI kết hợp thư viện Open-Source giấy phép thương mại sạch (**MIT / Apache 2.0**).",
                            "Cơ chế fallback kịch bản chuẩn đảm bảo không bao giờ gián đoạn giờ vào ca của nhân viên."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Đội ngũ AetherVN & Lộ trình Thương mại hóa Cùng VNPT AI",
                    "subtitle": "Kiến tạo chuẩn mực Quản trị Rủi ro Con người cho ngành Tài chính – Dịch vụ Việt Nam",
                    "badge": "Đội ngũ & Tầm nhìn",
                    "cards": [
                        {"header": "Đội ngũ Thực chiến: Team AetherVN", "bg": "#1E1B4B", "bullets": [
                            "**Nguyễn Hà Phúc (Trưởng nhóm – AI Architect & Backend):** Kiến trúc sư Multi-Agent State-Machine, tích hợp `vnSocial`, `SmartBot`, `SmartVoice`, `SmartReader` và thiết kế bộ kiểm định pháp lý Kill-Switch.",
                            "**Đào Văn Huỳnh (Full-stack, SmartUX & Security):** Phát triển buồng lái WebRTC đa nhiệm độ trễ thấp, tích hợp `SmartUX SDK`, `vnFace`, Dashboard Quản trị rủi ro và hạ tầng Cloud."
                        ]},
                        {"header": "Kế hoạch 6 Tháng Thương mại hóa Sau Cuộc thi", "bg": "#2563EB", "bullets": [
                            "**Quý 1/2027:** Thí điểm thực tế trên 500 điện thoại viên CSKH/Tư vấn tài chính (tận dụng gói Voucher VNPT AI & VNPT Cloud) đo độ giảm lỗi QA thực tế.",
                            "**Quý 2/2027:** Tích hợp sâu vào gói giải pháp **VNPT Cloud Contact Center** chào bán cho khối Ngân hàng, Bảo hiểm, Fintech và Chuỗi nhà thuốc."
                        ]},
                    ],
                    "bottom_note": "SkillForge AI — Biến mọi rủi ro thị trường hôm nay thành bản lĩnh tuân thủ vững chắc của đội ngũ tuyến đầu ngay ngày mai!",
                },
            ],
        }
    else:
        return {
            "lang": "en",
            "primary_hex": "#1E1B4B",
            "accent_hex": "#2563EB",
            "short_title": "SkillForge AI (Topic 01 - BFSI)",
            "slides": [
                {
                    "layout": "cover",
                    "comp_tag": "VNPT AI HACKATHON 2026 • TRACK 1: THE DREAMER",
                    "title": "SKILLFORGE AI",
                    "subtitle": "Real-Time Crisis-to-Simulation Roleplay & Regulatory Guardrail Platform for BFSI Frontline Teams",
                    "topic_line": "Topic 01: AI Solutions for BFSI Operational Efficiency, Risk Governance, Workforce Productivity & Customer Experience",
                    "date_line": "Submission Date: **Dec 26, 2026** | Round 1: Heat It Up",
                    "stack_title": "CLOSED-LOOP 6 VNPT AI PLATFORMS & CLOUD",
                    "stack_items": [
                        "**VNPT vnSocial:** Live social crisis & complaint sensing for daily drills",
                        "**VNPT SmartVoice:** Failed-call STT & multi-accent emotional customer TTS",
                        "**VNPT SmartReader:** SOP, Circular 67/18 & statement exhibit ingestion",
                        "**VNPT SmartBot:** Dynamic Anger State-Machine & Legal Kill-Switch",
                        "**SmartUX + vnFace + VNPT Cloud:** Shift readiness gate & PCI-DSS hosting",
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Executive Summary: The 'Flight Simulator' for Vietnam's BFSI Frontline",
                    "subtitle": "Flipping compliance risk from 'post-mortem call auditing' to 'pre-shift organizational immunity'",
                    "badge": "Overview | 100 pts",
                    "kpis": [
                        {"num": "30–45%", "label": "Annual frontline turnover in BFSI; high legal misspeaking exposure", "color": "#E11D48"},
                        {"num": "5 Mins", "label": "Turns a live vnSocial crisis or failed call into a playable AI Customer", "color": "#1E1B4B"},
                        {"num": "-75%", "label": "Drop in live-call Circular 67 & Circular 18 compliance breaches", "color": "#0D9488"},
                        {"num": "57%", "label": "Net-new core modules vs. Hyperbound/Yoodli & GitHub OS (≥30% rule)", "color": "#2563EB"},
                    ],
                    "cards": [
                        {"header": "1. Real-Time Crisis-to-Simulation Loop", "bg": "#1E1B4B", "bullets": [
                            "Ingests trending fee/scam complaints from `vnSocial` + yesterday's failed calls via `SmartVoice`.",
                            "Synthesizes **Today's Difficult AI Customer** with a live mathematical Anger/Trust Meter.",
                            "1,000+ agents complete a 3-minute pre-shift drill before taking live customer calls."
                        ]},
                        {"header": "2. Zero-Tolerance Regulatory Kill-Switch", "bg": "#E11D48", "bullets": [
                            "Codifies **Circular 67/2023/TT-BTC** (Bancassurance) & **Circular 18/2019/TT-NHNN** (Collections).",
                            "Instantly halts simulation & flags the exact timestamp if an illegal return promise or threat is spoken.",
                            "Requires multitasking: vocal de-escalation while auditing a mock statement (`SmartReader`)."
                        ]},
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "Problem Validation: Compliance & Productivity Crises in BFSI",
                    "subtitle": "Why passive LMS quizzes and post-call QA analytics fail to prevent costly frontline incidents",
                    "badge": "Rubric 1.1 & 1.3 | 15 pts",
                    "kpis": [
                        {"num": "-40%", "label": "Drop in new Bancassurance premiums post mis-selling scandals (IAV)", "color": "#E11D48"},
                        {"num": "6–8 Wks", "label": "Manual shadowing required before a new BFSI rep reaches full readiness", "color": "#D97706"},
                        {"num": "Too Late", "label": "Post-call QA only flags violations AFTER a real customer was harmed", "color": "#1E1B4B"},
                        {"num": "2 Hours", "label": "Social media crisis virality vs. 7 days for manual L&D retraining", "color": "#2563EB"},
                    ],
                    "cards": [
                        {"header": "Unprecedented Regulatory Enforcement", "bg": "#1E1B4B", "bullets": [
                            "**Circular 67/2023 & Credit Institutions Law 2024:** Mandatory recorded investment-linked insurance consultations, ban on loan-tied coercion, strict risk & 21-day free-look disclosures.",
                            "**Circular 18/2019 & Decree 13/2023:** Strict cap of 5 collection calls/day (07:00–21:00) and zero third-party harassment."
                        ]},
                        {"header": "The Passive E-Learning Failure", "bg": "#2563EB", "bullets": [
                            "Reps score 100% on multiple-choice LMS slides yet panic and improvise illegal promises when yelled at by an irate caller.",
                            "Branch managers lack bandwidth to roleplay 1-on-1 across high-churn frontline cohorts."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Target Enterprise Stakeholders & Multi-Role Value Alignment",
                    "subtitle": "Directly tied to P&L, risk reduction, and frontline confidence across BFSI institutions",
                    "badge": "Rubric 1.2 | 5 pts",
                    "cards": [
                        {"header": "Economic Buyers\nCROs, L&D Heads & Contact Center VPs", "bg": "#1E1B4B", "bullets": [
                            "**Target:** 45 Banks, 16 Consumer Lenders, 50+ Insurers & E-Wallets (MoMo, VNPT Money).",
                            "**Buying Trigger:** Eliminate regulatory fines, slash onboarding cost by 60%, keep playbooks onshore on **VNPT Cloud**."
                        ]},
                        {"header": "Daily Operators\nQA Managers, Branch Leads & Trainers", "bg": "#2563EB", "bullets": [
                            "**Old Pain:** Weeks spent drafting static training decks; blind to which branch will breach next.",
                            "**New Gain:** 5-minute SOP/crisis-to-bot creation + live **Branch Compliance Risk Heatmap**."
                        ]},
                        {"header": "End-Users\nRMs, Banca Advisors, Collectors, CS Reps", "bg": "#0D9488", "bullets": [
                            "**Old Pain:** Fear of hostile callers and losing monthly KPI bonuses over accidental phrasing errors.",
                            "**New Gain:** Safe adaptive practice via `SmartUX` with instant audio exemplars to build confidence."
                        ]},
                    ],
                    "bottom_note": "Immediate cross-vertical expansion: VNPT VinaPhone retail counters, GPP Pharmacy chains & Medical OSCE training.",
                },
                {
                    "layout": "split_image",
                    "title": "Bottom-Up TAM – SAM – SOM & Quantified Enterprise ROI",
                    "subtitle": "High-margin B2B SaaS leveraged across VNPT's existing enterprise telecom & cloud footprint",
                    "badge": "Rubric 2.1–2.3 | 15 pts",
                    "card_header": "Market Sizing & Enterprise Impact",
                    "bullets": [
                        "**TAM ($58M / 1,450B VND/yr):** >650,000 SOP-governed frontline reps in BFSI, Telecom, Pharmacy & Retail (~185k VND/seat/mo).",
                        "**SAM ($18.4M / 460B VND/yr):** ~200,000 high-compliance seats in Banks, Insurers, Fintechs & VNPT Contact Centers.",
                        "**SOM Yr 1–2 ($1.68M / 42B VND/yr):** VNPT anchor + 10–15 BFSI enterprise accounts (2.2–3.8B VND/yr).",
                        "**Enterprise ROI:** 60% faster ramp-up, >75% fewer legal breaches, +15–22% retention/CSAT lift."
                    ],
                    "image_path": os.path.join(assets_dir, "market_B_en.png"),
                },
                {
                    "layout": "table",
                    "title": "Competitive Landscape: Global SaaS, Open-Source & Local QA",
                    "subtitle": "Market audit confirms zero competitors connect live Vietnamese social crises to pre-shift BFSI legal gating",
                    "badge": "Rubric 3.1 | 5 pts",
                    "widths": [2.2, 2.5, 3.4, 4.58],
                    "headers": ["Segment", "Representative Tools", "Current Strengths", "Gaps in Vietnamese BFSI Operations"],
                    "rows": [
                        ["**US Sales Roleplay SaaS**", "**Hyperbound**, **Second Nature**, **Yoodli**", "English B2B pitch coaching & speaking pace metrics.", "**Static scenarios blind to breaking social crises**; lacks Circular 67/18 rules & VN dialects; costly USD seats; offshore cloud."],
                        ["**GitHub Open-Source**", "`EasyMED`, `osce-tutor`, `AIPatient`", "Clinical patient interview starter frameworks.", "English/text focus; overly agreeable personas; zero legal kill-switch or social listening pipeline."],
                        ["**Local Call-Center QA**", "**FPT AI Enhance**, **Viettel AI**, **OmiCall**", "Strong Vietnamese STT & 100% post-call scoring.", "**Strictly post-mortem** (flags errors after real customer damage); zero interactive 2-way simulation sandbox."],
                        ["**Local Speaking EdTech**", "**Prep.vn** (Virtual IELTS Room)", "Polished B2C English exam speaking practice.", "Built for standardized academic tests—no enterprise SOP ingestion, financial exhibit audit, or B2B risk heatmaps."],
                    ],
                    "bottom_note": "Complementary positioning: SkillForge AI plugs directly upstream of existing Contact Center QA systems as the Pre-Shift Prevention Layer.",
                },
                {
                    "layout": "split_image",
                    "title": "Proof of Innovation: 57% Core Feature Differentiation (≥ 30% Rule)",
                    "subtitle": "4 of 7 core modules are net-new beyond Hyperbound, Yoodli, and open-source EasyMED",
                    "badge": "Rubric 3.2 | 5 pts",
                    "card_header": "4 Proprietary Enterprise Breakthroughs",
                    "bullets": [
                        "**1. `vnSocial + Failed Call` -> 5-Min Auto-Sim:** Converts breaking social complaints into playable customer bots before the next shift.",
                        "**2. Vietnamese BFSI Legal Kill-Switch:** Zero-tolerance statutory guardrail for Circular 67 & Circular 18 violations.",
                        "**3. Multi-Accent Dynamic Escalation Engine:** Mathematical `anger_score` driving Northern/Central/Southern `SmartVoice` TTS.",
                        "**4. Voice + Document Multitasking & `vnFace` Gate:** Simultaneous verbal de-escalation & statement audit with biometric check-in."
                    ],
                    "image_path": os.path.join(assets_dir, "comp_B_en.png"),
                },
                {
                    "layout": "cards",
                    "title": "B2B Business Model & VNPT Enterprise Co-Selling GTM",
                    "subtitle": "Piggybacking on VNPT's dominant SIP Trunking, Cloud Contact Center, and B2B banking channels",
                    "badge": "Rubric 3.3 | 5 pts",
                    "cards": [
                        {"header": "Scalable B2B SaaS & VPC Pricing", "bg": "#1E1B4B", "bullets": [
                            "**Pro Contact Center Tier:** 180,000 VND/agent/month.",
                            "**Enterprise Private VPC Tier:** 2.2–3.8B VND/year for major banks & insurers hosted on **VNPT Cloud**.",
                            "**~75% Gross Margin** enabled by concise 3-minute drill sessions."
                        ]},
                        {"header": "Zero-Friction VNPT Co-Selling", "bg": "#2563EB", "bullets": [
                            "**Step 1 (Internal Showcase):** Deploy across **VNPT VinaPhone & VNPT Money** support centers.",
                            "**Step 2 (Enterprise Bundle):** Upsell as an AI Compliance Add-on to top 40 banks/insurers already using **VNPT SIP Trunk / IPCC**."
                        ]},
                        {"header": "Long-Term Competitive Moats", "bg": "#0D9488", "bullets": [
                            "**PCI-DSS / Onshore Sovereignty:** Clears banking IT security audits that block foreign cloud SaaS.",
                            "**Compounding Vietnamese BFSI Regulatory Library** continuously enriched by `vnSocial`."
                        ]},
                    ],
                },
                {
                    "layout": "table",
                    "title": "AI Methodology: Closed-Loop Synergy of 6 VNPT AI Platforms",
                    "subtitle": "Orchestrating social intelligence, document rules, low-latency voice, and adaptive UX",
                    "badge": "Rubric 4.1 & 4.2 | 20 pts",
                    "widths": [2.0, 3.7, 3.3, 3.68],
                    "headers": ["VNPT AI Platform", "Core Role in SkillForge AI", "Technical Constraint", "Engineering Mitigation & Optimization"],
                    "rows": [
                        ["**1. vnSocial**", "Captures trending BFSI complaints & negative sentiment (`< -0.6`) for urgent drills.", "Social slang & promotional spam noise.", "Financial entity filtering + topic clustering prior to persona synthesis."],
                        ["**2. SmartReader**", "Converts PDF SOPs, Circulars 67/18 & mock statements into **Rulebook JSON**.", "Cross-referenced legal sub-clauses.", "Separates *Mandatory Disclosures* from *Zero-Tolerance Kill-Switch Rules*."],
                        ["**3. SmartVoice**", "Failed-call STT, emotional multi-accent customer TTS, agent STT & `Summary`.", "Full-response TTS wait causes >3s lag.", "Sentence-chunked TTS streaming keeps turn latency **< 1.6 seconds**."],
                        ["**4. SmartBot (LLM)**", "3 Agents: *Crisis-to-Persona*, *Emotion State-Machine*, *Dual Legal Auditor*.", "Default LLMs capitulate too politely.", "Locked mathematical `anger_score ∈ [0,100]` de-escalates only on verified SOP steps."],
                        ["**5. SmartUX SDK**", "Adapts console: subtle keyword hints for rookies vs zero-hint certification mode.", "Needs real-time link to agent skill history.", "Feeds per-agent competency decay vectors into SmartUX SDK."],
                        ["**6. vnFace**", "2-second webcam identity check-in + **OTT** push dispatch for urgent shift drills.", "Distributed nationwide branch workstations.", "Browser-native webcam check-in requiring zero specialized hardware."],
                    ],
                },
                {
                    "layout": "kpi_and_cards",
                    "title": "AI Quality Evaluation Framework & Safety Guardrails",
                    "subtitle": "Banking-grade accuracy benchmarks prioritizing zero missed statutory violations",
                    "badge": "Rubric 4.3 | 5 pts",
                    "kpis": [
                        {"num": "≥ 97%", "label": "Recall on Circular 67/18 Kill-Switch legal violations (Precision ≥ 95%)", "color": "#E11D48"},
                        {"num": "≥ 0.82", "label": "Quadratic Weighted Kappa (QWK) grading alignment with Master Trainers", "color": "#1E1B4B"},
                        {"num": "< 1.6s", "label": "P95 Voice Turn Latency (BFSI-domain Vietnamese WER ≤ 7.0%)", "color": "#2563EB"},
                        {"num": "-50%", "label": "Reduction in live-call QA compliance defects within 30 days", "color": "#0D9488"},
                    ],
                    "cards": [
                        {"header": "Hybrid Ontology + LLM Legal Verification", "bg": "#1E1B4B", "bullets": [
                            "Pairs deterministic statutory phrase matching with `SmartBot` semantic intent verification to catch subtle regulatory evasion.",
                            "Every deduction links directly to an audio timestamp and the exact Circular clause."
                        ]},
                        {"header": "Human-in-the-Loop Governance", "bg": "#0D9488", "bullets": [
                            "Auto-synthesized `vnSocial` drills require 1-click QA/Compliance Manager approval before nationwide broadcast.",
                            "Built-in dispute workflow lets reps flag edge cases for human trainer review."
                        ]},
                    ],
                },
                {
                    "layout": "split_image",
                    "title": "Banking-Grade Architecture on VNPT Cloud & Shift Workflow",
                    "subtitle": "Microservices deployed on PCI-DSS / ISO-27001 VNPT Cloud with IPCC/CRM webhooks",
                    "badge": "Rubric 5.1 & 5.2 | 10 pts",
                    "card_header": "4-Step Pre-Shift Immunity Loop",
                    "bullets": [
                        "**1 (5m Synthesis):** `vnSocial` spike / failed call → `SmartBot` Persona + SOP rules → `vnFace OTT` alert.",
                        "**2 (3m Drill):** `vnFace` check-in → live `SmartVoice` dialogue + statement audit inside `SmartUX` console.",
                        "**3 (10s Debrief):** View Anger trajectory, Kill-Switch timestamp & model TTS exemplar.",
                        "**4 (Readiness Gate):** Unlocks shift status & updates HQ Branch Compliance Heatmap."
                    ],
                    "image_path": os.path.join(assets_dir, "arch_B_en.png"),
                },
                {
                    "layout": "table",
                    "title": "Round 2 MVP Scope (4-Day Sprint: Dec 29 – Jan 2) & Stage Demo",
                    "subtitle": "High-certainty 96-hour build plan for a 2-engineer team — Judges can speak live with the AI Customer",
                    "badge": "Rubric 5.3 | 5 pts",
                    "widths": [1.8, 3.8, 3.8, 3.28],
                    "headers": ["Sprint Day", "Nguyen Ha Phuc (AI & Backend)", "Dao Van Huynh (Full-stack, UX & vnFace)", "Verifiable Daily Output"],
                    "rows": [
                        ["**Day 1 (Dec 29)**", "`SmartReader` Circular 67/18 Rulebook JSON + `vnSocial` -> Auto-Persona pipeline.", "Scenario Studio UI + `vnFace` webcam check-in & OTT dispatch.", "1-click turn social complaint into playable AI Customer."],
                        ["**Day 2 (Dec 30)**", "`SmartBot` Anger State-Machine + Kill-Switch wired to `SmartVoice` STT/TTS.", "Multitask Drill UI: WebRTC voice + live Anger Meter + PDF statement viewer.", "<1.6s voice roleplay; illegal phrase triggers Kill-Switch alarm."],
                        ["**Day 3 (Dec 31)**", "Dual Scorer + `SmartVoice Summary` coach + Branch Risk Heatmap endpoint.", "`SmartUX SDK` (Rookie vs Exam UI) + violation timestamp audio replay.", "End-to-end rep drill -> instant coaching -> manager heatmap."],
                        ["**Day 4 (Jan 1–2)**", "Benchmark 3 BFSI scenarios (Banca TT67, Collection TT18, Wallet fee); tune tokens.", "Deploy on Cloud, harden live stage demo & finalize bilingual Round 2 package.", "Production-grade MVP ready for live Finalist judging."],
                    ],
                    "bottom_note": "Post-Hackathon Roadmap: Bi-directional VNPT IPCC call-center webhook connectors, CRM sync & mobile micro-drill app.",
                },
                {
                    "layout": "cards",
                    "title": "Data Feasibility, Banking Security & Decree 13 Compliance",
                    "subtitle": "Zero reliance on confidential customer data for MVP; edge PII masking for enterprise rollout",
                    "badge": "Rubric 6.1 & 6.2 | 10 pts",
                    "cards": [
                        {"header": "100% Accessible & Clean MVP Data", "bg": "#1E1B4B", "bullets": [
                            "**Public Regulations & Tariffs:** Circular 67, Circular 18, VNBA Code, public bank fee schedules & `vnSocial` trends.",
                            "**Round 2 Test Corpus:** 25 synthetic failed-call recordings modeled on public BFSI disputes—zero confidential bank PII."
                        ]},
                        {"header": "Decree 13/2023 Edge PII Redaction", "bg": "#2563EB", "bullets": [
                            "Automated **PII Scrubbing Pipeline** strips customer names, IDs, phone numbers & card digits into synthetic tokens before scenario synthesis.",
                            "100% domestic hosting on **VNPT Cloud** (PCI DSS / ISO 27001) with Zero-Training isolation."
                        ]},
                        {"header": "IP Cleanliness & Shift Continuity", "bg": "#0D9488", "bullets": [
                            "Built exclusively on official VNPT AI APIs and commercial-friendly **MIT / Apache 2.0** libraries.",
                            "Cached fallback scenarios guarantee zero disruption to morning shift handovers."
                        ]},
                    ],
                },
                {
                    "layout": "cards",
                    "title": "Team AetherVN & Post-Hackathon Commercialization Plan",
                    "subtitle": "Delivering Sovereign Human-Risk Governance for Vietnam's Financial & Service Enterprises",
                    "badge": "Team & Vision",
                    "cards": [
                        {"header": "Agile Engineering Team: AetherVN", "bg": "#1E1B4B", "bullets": [
                            "**Nguyen Ha Phuc (Team Lead – AI Architect & Backend):** Multi-Agent Emotion State-Machine, `vnSocial` / `SmartBot` / `SmartVoice` / `SmartReader` integration & Regulatory Kill-Switch verification.",
                            "**Dao Van Huynh (Full-stack, SmartUX & Security):** Low-latency WebRTC multitask console, `SmartUX SDK` & `vnFace` integration, Risk Heatmap Dashboard & VNPT Cloud ops."
                        ]},
                        {"header": "6-Month Go-Live Roadmap with VNPT AI", "bg": "#2563EB", "bullets": [
                            "**Q1/2027:** 500-seat live pilot across contact center & financial advisory teams powered by VNPT AI & VNPT Cloud vouchers.",
                            "**Q2/2027:** Native integration with **VNPT Cloud Contact Center (IPCC)** for nationwide BFSI, Telecom, and Pharmacy enterprise rollout."
                        ]},
                    ],
                    "bottom_note": "SkillForge AI — Turning today's emerging market risks into tomorrow's frontline compliance excellence!",
                },
            ],
        }


def build_option_b(base_dir, assets_dir):
    out_dir = os.path.join(base_dir, "Phuong_An_B_SkillForge_AI")
    os.makedirs(out_dir, exist_ok=True)
    f1 = render_proposal_docx(get_docx_spec_b_vi(assets_dir), TEAM_CONFIG, os.path.join(out_dir, "Proposal_SkillForge_AI_VI.docx"))
    f2 = render_proposal_docx(get_docx_spec_b_en(assets_dir), TEAM_CONFIG, os.path.join(out_dir, "Proposal_SkillForge_AI_EN.docx"))
    f3 = render_pitch_pptx(get_pptx_spec_b(assets_dir, "vi"), TEAM_CONFIG, os.path.join(out_dir, "Slide_SkillForge_AI_VI.pptx"))
    f4 = render_pitch_pptx(get_pptx_spec_b(assets_dir, "en"), TEAM_CONFIG, os.path.join(out_dir, "Slide_SkillForge_AI_EN.pptx"))
    return [f1, f2, f3, f4]


if __name__ == "__main__":
    here = os.path.dirname(__file__)
    built = build_option_b(os.path.dirname(here), os.path.join(here, "assets"))
    for p in built:
        print("Built:", p)
