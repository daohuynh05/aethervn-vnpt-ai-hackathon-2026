# -*- coding: utf-8 -*-
"""
Option C: Living Credit File (Topic 01 - BFSI). Builds VI + EN DOCX and PPTX, three charts per
language, and a Markdown copy of the Vietnamese proposal for review on GitHub.

Every text is a (vi, en) pair so the two languages cannot drift apart.
Run: python generators/build_option_c.py
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from chart_builder import _arrow, _draw_box
from doc_slide_engine import render_pitch_pptx, render_proposal_docx
from team_config import TEAM_CONFIG

PRIMARY, ACCENT = "#134E4A", "#0D9488"
OUT_DIR = "Phuong_An_C_Ho_So_Tin_Dung_Song"


def pick(x, i):
    """Resolve every (vi, en) pair inside nested lists/dicts to one language."""
    if isinstance(x, tuple):
        return x[i]
    if isinstance(x, list):
        return [pick(v, i) for v in x]
    if isinstance(x, dict):
        return {k: pick(v, i) for k, v in x.items()}
    return x


def h1(vi, en): return {"type": "h1", "text": (vi, en)}
def h2(vi, en): return {"type": "h2", "text": (vi, en)}
def p(vi, en): return {"type": "p", "text": (vi, en)}
def bullets(*items): return {"type": "bullets", "items": list(items)}
def table(headers, widths, *rows): return {"type": "table", "headers": headers, "widths": widths, "rows": list(rows)}
def callout(title, *lines): return {"type": "callout", "title": title, "lines": list(lines), "bg": "#F0FDFA"}


# ------------------------------------------------------------------ PROPOSAL
COVER = {
    "primary_hex": PRIMARY,
    "accent_hex": ACCENT,
    "short_title": ("Hồ sơ Tín dụng Sống", "Living Credit File"),
    "topic_badge": ("Đề bài 01: Giải pháp AI cho tổ chức BFSI", "Topic 01: AI Solutions for BFSI"),
    "title": ("HỒ SƠ TÍN DỤNG SỐNG", "LIVING CREDIT FILE"),
    "subtitle": ("Biến hoạt động thật của cửa hàng nhỏ thành bằng chứng mà ngân hàng kiểm tra được",
                 "Turning a small shop's real activity into evidence a bank can check"),
    "cover_meta": [
        [("Tên đội", "Team"), "**" + TEAM_CONFIG["team_name"] + "**"],
        [("Thành viên", "Members"), ("**Nguyễn Hà Phúc** (Trưởng nhóm, AI & Backend)\n**Đào Văn Huỳnh** (Full-stack, UX & Bảo mật)",
                                     "**Nguyen Ha Phuc** (Team Lead, AI & Backend)\n**Dao Van Huynh** (Full-stack, UX & Security)")],
        [("Hạng mục", "Track"), ("Track 1 – The Dreamer | **Đề bài 01: BFSI**", "Track 1 – The Dreamer | **Topic 01: BFSI**")],
        [("Tài nguyên VNPT AI", "VNPT AI resources"), "VNPT eKYC • SmartReader • Camera AI • SmartVision • SmartVoice • SmartBot • SmartUX"],
        [("Ngày nộp", "Submission date"), TEAM_CONFIG["submission_date"]],
    ],
    "exec_summary": [
        ("**Vấn đề:** cửa hàng nhỏ khó vay vốn vì thiếu tài sản bảo đảm và sổ sách rõ ràng. Ngân hàng muốn cho vay nhưng tốn công kiểm chứng việc kinh doanh có thật hay không.",
         "**Problem:** small shops struggle to borrow because they lack collateral and clear books. Banks want to lend, but checking whether the business is real takes effort."),
        ("**Giải pháp:** AI đọc chứng từ, đối chiếu với hoạt động thực tế tại cửa hàng, hỏi lại chủ cửa hàng khi số liệu mâu thuẫn, rồi lập hồ sơ có dẫn chứng cho từng nhận định.",
         "**Solution:** AI reads the shop's documents, compares them with real activity on site, asks the owner about contradictions, and builds a file where every statement links to its evidence."),
        ("**Khác biệt:** các nền tảng hiện có chủ yếu dựa vào dữ liệu số có sẵn. Chúng tôi phục vụ cửa hàng còn dùng sổ tay, hóa đơn giấy và nhiều kênh bán.",
         "**Difference:** existing platforms mostly rely on data that is already digital. We serve shops that still use notebooks, paper invoices and several sales channels."),
        ("**Nguyên tắc:** AI không chấm đậu hay rớt. Chuyên viên ngân hàng xem bằng chứng và tự quyết định.",
         "**Principle:** the AI never approves or rejects a loan. A bank officer reviews the evidence and decides."),
    ],
}

BLOCKS = [
    h1("1. TÍNH PHÙ HỢP (20 điểm)", "1. RELEVANCE (20 points)"),
    h2("1.1. Mức độ phù hợp với đề bài", "1.1. Fit with the topic"),
    p("Đề bài 01 yêu cầu giải pháp AI giúp tổ chức BFSI nâng cao hiệu quả vận hành, quản trị rủi ro, tăng năng suất hoặc tối ưu trải nghiệm khách hàng. Hồ sơ Tín dụng Sống xử lý một khâu cụ thể: **thẩm định khoản vay nhỏ cho hộ kinh doanh**.",
      "Topic 01 asks for AI that helps BFSI organisations improve operations, manage risk, raise productivity or improve customer experience. The Living Credit File targets one specific step: **assessing small loans to household businesses**."),
    bullets(
        ("**Vận hành và năng suất:** chuyên viên nhận hồ sơ đã được đọc, đối chiếu và sắp xếp.", "**Operations and productivity:** officers receive a file that is already read, cross-checked and organised."),
        ("**Quản trị rủi ro:** mâu thuẫn giữa lời khai, chứng từ và hoạt động thực tế được nêu ra trước khi quyết định.", "**Risk management:** contradictions between statements, documents and real activity surface before the decision."),
        ("**Trải nghiệm khách hàng:** chủ cửa hàng chụp giấy tờ và trả lời bằng giọng nói, không cần lập báo cáo tài chính.", "**Customer experience:** owners take photos and answer by voice, with no financial statements to prepare."),
    ),
    h2("1.2. Đối tượng mục tiêu", "1.2. Target users"),
    table([("Đối tượng", "Who"), ("Bối cảnh", "Context"), ("Nhu cầu", "Need")], [1.6, 2.6, 2.7],
          [("**Người trả tiền:** ngân hàng, công ty tài chính", "**Payer:** banks and finance companies"),
           ("Muốn mở rộng cho vay hộ kinh doanh nhưng mỗi khoản vay nhỏ vẫn cần thẩm định", "Want to grow household-business lending, but every small loan still needs assessment"),
           ("Giảm công thẩm định mà vẫn kiểm soát rủi ro và có dấu vết kiểm toán", "Less assessment effort, with risk control and an audit trail")],
          [("**Người vận hành:** chuyên viên khách hàng, thẩm định", "**Operator:** relationship and credit officers"),
           ("Nhận ảnh hóa đơn, sổ tay, sao kê rời rạc", "Receive scattered photos of invoices, notebooks and statements"),
           ("Biết ngay điều gì khớp, điều gì thiếu, cần hỏi gì", "See at once what matches, what is missing and what to ask")],
          [("**Người dùng cuối:** chủ cửa hàng có mặt bằng cố định", "**End user:** owners of shops with fixed premises"),
           ("Bán tại quầy và online, ghi chép chưa đầy đủ, ngại thủ tục", "Sell over the counter and online, keep partial records, dislike paperwork"),
           ("Chứng minh việc kinh doanh bằng những gì đang có", "Prove the business with what they already have")]),
    p("Nhóm thử nghiệm đầu tiên là quán ăn, quán cà phê và tạp hóa, vì lượt khách tại chỗ có ý nghĩa để đối chiếu.",
      "The first pilot group is eateries, cafés and grocery shops, where on-site visits are a meaningful cross-check."),
    h2("1.3. Phân tích và xác thực vấn đề", "1.3. Problem analysis and validation"),
    bullets(
        ("**Quy mô lớn:** đến hết năm 2025 cả nước có khoảng **6,1 triệu hộ kinh doanh**, sử dụng gần 10 triệu lao động [1].", "**Large scale:** Vietnam had about **6.1 million household businesses** at the end of 2025, employing nearly 10 million people [1]."),
        ("**Khó tiếp cận vốn:** nghiên cứu trên Tạp chí Ngân hàng nêu ba hạn chế chính là tư cách pháp lý, tài sản bảo đảm và tính minh bạch tài chính [2].", "**Hard to borrow:** a Banking Review study names three main limits: legal status, collateral and financial transparency [2]."),
        ("**Phụ thuộc tài sản bảo đảm:** theo PCI 2025 của VCCI, khoảng **75% doanh nghiệp** được khảo sát không thể vay nếu thiếu tài sản bảo đảm, và **93,5% khoản vay** yêu cầu tài sản bảo đảm [3]. Đây là số liệu doanh nghiệp, dùng làm tham chiếu cho hộ kinh doanh.", "**Dependence on collateral:** in VCCI's PCI 2025, about **75% of surveyed enterprises** could not borrow without collateral, and **93.5% of loans** required it [3]. These figures cover enterprises and serve as a reference for household businesses."),
        ("**Chứng từ dễ sai:** khảo sát hộ kinh doanh 2026 của VCCI cho thấy **54,8%** không biết sửa hóa đơn khi có sai sót và **71,2%** khó thu thập thông tin khách hàng để hạch toán [1].", "**Error-prone records:** VCCI's 2026 household-business survey found **54.8%** did not know how to correct a wrong invoice and **71.2%** struggled to collect customer details for bookkeeping [1]."),
    ),
    callout(("Vấn đề cần giải quyết", "Problem statement"),
            ("Làm sao để cửa hàng nhỏ chứng minh được việc kinh doanh của mình, và ngân hàng tin được bằng chứng đó mà không phải xuống tận nơi nhiều lần?", "How can a small shop prove its business, and how can a bank trust that proof without repeated site visits?"),
            ("**Giới hạn hiện tại:** đội chưa phỏng vấn trực tiếp. Kế hoạch là phỏng vấn 5 chủ cửa hàng và 2 chuyên viên tín dụng trong ngày đầu Vòng 2 để điều chỉnh câu hỏi và mẫu hồ sơ.", "**Current limit:** the team has not yet run interviews. We plan to interview 5 shop owners and 2 credit officers on the first day of Round 2 to adjust the questions and file format.")),

    h1("2. GIÁ TRỊ ĐỀ XUẤT VÀ TIỀM NĂNG (15 điểm)", "2. VALUE AND POTENTIAL (15 points)"),
    h2("2.1. Giá trị đề xuất", "2.1. Value proposition"),
    p("**Một hồ sơ, mọi nhận định đều bấm được về bằng chứng gốc.** Giá trị này trả lời trực tiếp nhu cầu của từng bên:",
      "**One file where every statement clicks through to its original evidence.** This answers each party's need directly:"),
    bullets(
        ("**Chủ cửa hàng:** được đánh giá bằng hoạt động thật, và được giải thích trước khi bị hiểu sai.", "**Shop owner:** judged on real activity, with a chance to explain before being misread."),
        ("**Chuyên viên:** bớt thời gian nhập liệu và dò số, tập trung vào những điểm cần phán đoán.", "**Officer:** less typing and number-matching, more time for the points that need judgement."),
        ("**Tổ chức tín dụng:** quy trình thống nhất giữa các chi nhánh, có dấu vết kiểm toán.", "**Lender:** one consistent process across branches, with an audit trail."),
    ),
    h2("2.2. Tiềm năng ứng dụng thực tiễn", "2.2. Practical potential"),
    p("Quy mô được tính từ dưới lên theo **số hồ sơ mỗi năm × phí mỗi hồ sơ**. Số hộ kinh doanh có nguồn [1]; tỷ lệ và mức phí là giả định của đội, cần kiểm chứng khi thử nghiệm.",
      "Market size is bottom-up: **files per year × fee per file**. The number of household businesses is sourced [1]; the share and fee are team assumptions to test in the pilot."),
    table([("Mức", "Level"), ("Cách tính", "Calculation"), ("Quy mô/năm", "Size/year")], [0.9, 4.5, 1.5],
          ["**TAM**", ("6,1 triệu hộ × 1 hồ sơ × 100.000 đồng", "6.1M businesses × 1 file × VND 100,000"), ("**610 tỷ đồng**", "**VND 610 billion**")],
          ["**SAM**", ("Giả định 20% có mặt bằng cố định và nhu cầu vốn: 1,22 triệu hồ sơ", "Assume 20% have fixed premises and need capital: 1.22M files"), ("**122 tỷ đồng**", "**VND 122 billion**")],
          ["**SOM**", ("Mục tiêu đến năm 2: 30.000 hồ sơ/năm qua 2–3 tổ chức tín dụng", "Year-2 target: 30,000 files/year through 2–3 lenders"), ("**3 tỷ đồng**", "**VND 3 billion**")]),
    {"type": "image", "key": "market", "width": 5.6, "caption": ("Hình 1. TAM – SAM – SOM theo phí hồ sơ (tỷ đồng/năm)", "Figure 1. TAM – SAM – SOM by file fee (VND billion/year)")},
    h2("2.3. Tác động dự kiến", "2.3. Expected impact"),
    table([("Chỉ số", "Metric"), ("Giả định hiện tại", "Baseline assumption"), ("Mục tiêu", "Target"), ("Cách đo", "How measured")], [1.8, 1.5, 1.4, 2.2],
          [("Thời gian lập hồ sơ", "Time to prepare a file"), ("4 giờ", "4 hours"), ("≤ 1 giờ", "≤ 1 hour"), ("Bấm giờ chuyên viên trên cùng bộ hồ sơ", "Time officers on the same set of files")],
          [("Nhận định có dẫn chứng gốc", "Statements linked to evidence"), ("Chưa có số liệu", "Not measured"), "100%", ("Kiểm tra tự động", "Automated check")],
          [("Chủ cửa hàng tự hoàn tất", "Owners finishing unaided"), ("Chưa có số liệu", "Not measured"), "≥ 80%", ("Thử với 5 chủ cửa hàng", "Test with 5 shop owners")]),
    p("Nếu đạt mục tiêu, 1.000 hồ sơ sẽ tiết kiệm khoảng **3.000 giờ làm việc** (1.000 × 3 giờ). Mốc 4 giờ là giả định và sẽ được đo lại cùng chuyên viên tín dụng.",
      "If the target is met, 1,000 files save about **3,000 working hours** (1,000 × 3 hours). The 4-hour baseline is an assumption that we will re-measure with credit officers."),

    h1("3. TÍNH ĐỔI MỚI SÁNG TẠO (15 điểm)", "3. INNOVATION (15 points)"),
    h2("3.1. Bối cảnh cạnh tranh", "3.1. Competitive landscape"),
    table([("Giải pháp", "Solution"), ("Điểm mạnh", "Strength"), ("Khoảng trống", "Gap")], [1.7, 2.6, 2.6],
          ["**MISA Lending** [4][5]", ("Kết nối ngân hàng với khách dùng phần mềm MISA; công bố đã giải ngân 40.090 tỷ đồng", "Connects lenders with MISA software users; reports VND 40,090 billion disbursed"),
           ("Có gói vay yêu cầu dùng phần mềm từ 3 tháng, nên khó với cửa hàng còn dùng sổ tay", "At least one loan package requires 3+ months of software use, which is hard for shops on paper notebooks")],
          ["**Trusting Social** [6], **Kalapa**", ("Chấm điểm bằng dữ liệu thay thế, quy mô lớn", "Large-scale scoring with alternative data"),
           ("Kết quả là điểm số về người vay; không nhằm mô tả hoạt động tại cửa hàng", "Output is a score of the borrower, not a view of activity at the shop")],
          ["**FPT.AI eKYB**", ("Kiểm tra giấy tờ pháp lý và định danh", "Checks legal documents and identity"),
           ("Tập trung vào pháp lý, không phải tình hình kinh doanh", "Focuses on legal status, not trading activity")],
          ["**LLendify** (open source) [7]", ("Dùng LLM phân tích sao kê ngân hàng", "Uses an LLM to analyse bank statements"),
           ("Chỉ dựa vào sao kê, theo mẫu ngân hàng Mỹ", "Bank statements only, in US bank formats")],
          [("**Thẩm định thủ công**", "**Manual assessment**"), ("Linh hoạt, có phán đoán của con người", "Flexible, with human judgement"),
           ("Tốn thời gian, khó thống nhất giữa các chuyên viên", "Slow and hard to keep consistent between officers")]),
    h2("3.2. Khác biệt và lợi thế", "3.2. Differentiation"),
    p("So với phần mô tả công khai của các giải pháp trên, **3 trong 7 mô-đun cốt lõi (43%)** là điểm mới mà đội chưa tìm thấy, vượt mức 30% của tiêu chí. Bảng dựa trên rà soát tài liệu công khai, không phải dùng thử sản phẩm.",
      "Against the public descriptions of these solutions, **3 of our 7 core modules (43%)** are new elements we did not find elsewhere, above the 30% threshold. This is based on public material, not hands-on product tests."),
    table([("Mô-đun cốt lõi", "Core module"), ("Tình trạng trên thị trường", "On the market"), ("Điểm mới", "New")], [2.9, 3.0, 1.0],
          [("1. Định danh và ghi nhận đồng ý", "1. Identity and consent"), ("Phổ biến", "Common"), "–"],
          [("2. Đọc hóa đơn, sao kê, sổ bán hàng", "2. Reading invoices, statements, sales books"), ("Phổ biến", "Common"), "–"],
          [("3. Tín hiệu hoạt động từ metadata camera", "3. Activity signals from camera metadata"), ("Chưa tìm thấy trong hồ sơ vay", "Not found in loan files"), ("**Có**", "**Yes**")],
          [("4. Đối chiếu lời khai – chứng từ – hoạt động", "4. Cross-checking statements, documents and activity"), ("Có đối chiếu giấy tờ; chưa thấy đủ ba nguồn", "Document checks exist; not all three sources"), ("**Có**", "**Yes**")],
          [("5. Phỏng vấn bằng giọng nói theo từng mâu thuẫn", "5. Voice interview driven by each contradiction"), ("Chưa tìm thấy", "Not found"), ("**Có**", "**Yes**")],
          [("6. Hồ sơ tóm tắt cho chuyên viên", "6. Summary file for officers"), ("Có giải pháp tương tự", "Similar tools exist"), "–"],
          [("7. Chuyên viên quyết định, có nhật ký", "7. Officer decision with a log"), ("Phổ biến", "Common"), "–"]),
    h2("3.3. Mô hình giá trị và tiếp cận thị trường", "3.3. Business model and go-to-market"),
    bullets(
        ("**Doanh thu:** tổ chức tín dụng trả theo hồ sơ, dự kiến 100.000 đồng, kèm phí tích hợp ban đầu. Chủ cửa hàng không trả phí.", "**Revenue:** lenders pay per file, planned at VND 100,000, plus an initial integration fee. Shop owners pay nothing."),
        ("**Không thu hoa hồng theo khoản vay được duyệt,** để hệ thống không có động cơ làm đẹp hồ sơ.", "**No commission on approved loans,** so the system has no incentive to flatter a file."),
        ("**Chi phí:** mục tiêu không quá 40.000 đồng/hồ sơ; sẽ đo thực tế ở Vòng 2 vì BTC chưa công bố đơn giá API.", "**Cost:** target of at most VND 40,000 per file, to be measured in Round 2 because API prices are not published."),
        ("**Bước 1:** thử nghiệm với 1 tổ chức tín dụng và khoảng 50 cửa hàng. **Bước 2:** đề xuất VNPT giới thiệu tới khách hàng đang dùng Internet, camera. **Bước 3:** mở rộng sang gia hạn khoản vay.", "**Step 1:** pilot with 1 lender and about 50 shops. **Step 2:** propose that VNPT introduce the service to its Internet and camera customers. **Step 3:** extend to loan renewals."),
        ("**Bảo hiểm cửa hàng** là hướng mở rộng về sau, luôn tách biệt và tự nguyện, không gắn với điều kiện vay.", "**Shop insurance** is a later extension, always separate and voluntary, never a loan condition."),
    ),

    h1("4. PHƯƠNG PHÁP AI (25 điểm)", "4. AI METHOD (25 points)"),
    h2("4.1. Cơ sở ứng dụng AI", "4.1. Why AI"),
    bullets(
        ("**Đầu vào không theo mẫu:** hóa đơn chụp nghiêng, sổ viết tay và sao kê nhiều định dạng cần OCR và mô hình ngôn ngữ, biểu mẫu cố định không xử lý được.", "**Unstructured input:** tilted invoices, handwritten notebooks and varied statements need OCR and language models; fixed forms cannot handle them."),
        ("**Câu hỏi phụ thuộc tình huống:** mỗi mâu thuẫn cần một câu hỏi riêng, và chủ cửa hàng trả lời bằng lời nói tự nhiên.", "**Questions depend on context:** each contradiction needs its own question, and owners answer in natural speech."),
        ("**Nơi không dùng AI:** phép cộng, quy đổi kỳ và so sánh ngưỡng chạy bằng mã lệnh thông thường, để kết quả lặp lại và kiểm toán được.", "**Where we avoid AI:** sums, period conversion and threshold checks run in ordinary code, so results are repeatable and auditable."),
    ),
    h2("4.2. Phương pháp và công nghệ AI", "4.2. AI methods and technology"),
    p("Mọi dữ liệu được chuyển thành **thẻ bằng chứng** gồm: chỉ số, giá trị, kỳ thời gian, nguồn, độ tin cậy và liên kết về bản gốc. Các công nghệ phối hợp quanh thẻ này.",
      "All data becomes an **evidence card**: metric, value, period, source, confidence and a link to the original. Every technology works around this card."),
    table([("Công nghệ", "Technology"), ("Vai trò", "Role"), ("Giới hạn", "Limit"), ("Cách khắc phục", "Mitigation")], [1.2, 1.9, 1.8, 2.0],
          ["**VNPT eKYC**", ("Đọc CCCD, kiểm tra người thật, so khớp khuôn mặt chủ cửa hàng", "Reads the ID card, checks liveness, matches the owner's face"), ("Không xác nhận quyền sở hữu cửa hàng", "Does not prove shop ownership"), ("Đối chiếu tên với đăng ký kinh doanh", "Match the name with the business registration")],
          ["**VNPT SmartReader**", ("OCR hóa đơn, sao kê, sổ bán hàng", "OCR of invoices, statements and sales books"), ("Chữ viết tay, ảnh mờ; bóc tách tốt nhất với giấy tờ đã có mẫu", "Handwriting and blurry photos; extraction works best on known templates"), ("Hiển thị ảnh cạnh số đọc được; độ tin cậy thấp thì chủ cửa hàng xác nhận", "Show the photo beside the reading; owner confirms low-confidence values")],
          ["**Camera AI**", ("Metadata về lượt người và giờ hoạt động", "Metadata on visits and opening hours"), ("Người vào cửa chưa chắc mua; phụ thuộc dữ liệu BTC cung cấp", "A visitor may not buy; depends on the data provided"), ("Chỉ dùng khoảng ước lượng để đối chiếu, không suy ra doanh thu", "Use only a range for cross-checking, never to infer revenue")],
          ["**VNPT SmartVision**", ("Phát hiện người trong video mẫu khi metadata thiếu", "Detects people in sample video when metadata is missing"), ("Che khuất, đếm trùng, nhân viên đi lại", "Occlusion, double counting, staff movement"), ("Vạch đếm ở cửa, đo sai số bằng đếm tay", "Counting line at the door, error measured against manual counts")],
          ["**VNPT SmartVoice**", ("Đọc câu hỏi, chuyển câu trả lời thành văn bản", "Speaks questions and transcribes answers"), ("Tiếng ồn, giọng vùng miền, con số", "Noise, regional accents, numbers"), ("Đọc lại con số để xác nhận; luôn có lựa chọn gõ chữ", "Read numbers back for confirmation; typing always available")],
          ["**VNPT SmartBot**", ("Đặt câu hỏi theo mâu thuẫn, tóm tắt hồ sơ", "Asks about contradictions and summarises the file"), ("Có thể bịa thông tin", "May invent information"), ("Chỉ được dùng thẻ bằng chứng; câu không có nguồn bị loại tự động", "Restricted to evidence cards; unsourced sentences are removed automatically")],
          ["**VNPT SmartUX**", ("Điều chỉnh giao diện theo hành vi chủ cửa hàng", "Adapts the interface to the owner's behaviour"), ("Là SDK, không có API", "SDK only, no API"), ("Nhúng vào web; luồng chính vẫn chạy khi SDK tắt", "Embedded in the web app; the main flow works without it")]),
    p("**Cách phát hiện mâu thuẫn:** (1) đưa số liệu về cùng kỳ, ví dụ số giao dịch mỗi ngày; (2) mỗi nguồn cho một khoảng giá trị kèm độ tin cậy; (3) nếu các khoảng không giao nhau và lệch quá ngưỡng (ban đầu 20%), hệ thống tạo một điểm cần làm rõ; (4) SmartBot đặt câu hỏi trung lập; (5) câu trả lời thành thẻ bằng chứng mới, **không ghi đè** số liệu cũ.",
      "**How contradictions are found:** (1) convert figures to the same period, such as transactions per day; (2) each source gives a range with a confidence level; (3) if ranges do not overlap and differ beyond a threshold (initially 20%), the system opens a point to clarify; (4) SmartBot asks a neutral question; (5) the answer becomes a new evidence card and **never overwrites** earlier figures."),
    {"type": "image", "key": "demo", "width": 5.6, "caption": ("Hình 2. Kịch bản demo, số liệu giả lập: lời khai lệch với camera và hóa đơn", "Figure 2. Demo scenario with simulated data: the statement differs from camera and invoices")},
    p("Hướng dùng dữ liệu dòng tiền có cơ sở: một nghiên cứu về doanh nghiệp siêu nhỏ, nhỏ và vừa ở Malaysia đạt AUROC 0,806 khi thêm đặc trưng từ sao kê, cải thiện 24,6% so với chỉ dùng thông tin đăng ký vay [8]. **Lượt khách thì chưa có bằng chứng tương tự**, nên chúng tôi chỉ dùng để đối chiếu, không dự báo trả nợ.",
      "Using cash-flow data has support: a study of Malaysian micro, small and medium enterprises reached an AUROC of 0.806 after adding bank-statement features, 24.6% better than application data alone [8]. **We found no such evidence for footfall**, so we use it only for cross-checking, not to predict repayment."),
    h2("4.3. Đánh giá chất lượng", "4.3. Quality evaluation"),
    table([("Chỉ số", "Metric"), ("Mục tiêu MVP", "MVP target"), ("Phương pháp kiểm thử", "Test method")], [2.5, 1.4, 3.0],
          [("Đọc đúng trường chính (F1)", "Key-field extraction (F1)"), "≥ 0.90", ("30 chứng từ giả lập hoặc đã ẩn danh, gán nhãn tay", "30 simulated or anonymised documents, labelled by hand")],
          [("Phát hiện mâu thuẫn (recall)", "Contradictions found (recall)"), "≥ 90%", ("40 hồ sơ giả lập, một nửa cài sẵn mâu thuẫn", "40 simulated files, half with planted contradictions")],
          [("Cảnh báo đúng (precision)", "Correct alerts (precision)"), "≥ 80%", ("Cùng bộ 40 hồ sơ", "Same 40 files")],
          [("Nhận định có nguồn hợp lệ", "Statements with a valid source"), "100%", ("Kiểm tra tự động từng câu", "Automated check of every sentence")],
          [("Sai số đếm lượt người", "Visit-count error"), "≤ 15%", ("So với đếm tay trên video mẫu", "Against manual counts on sample video")],
          [("Nhận đúng con số qua giọng nói", "Spoken numbers captured correctly"), "≥ 95%", ("50 câu có số, sau bước xác nhận", "50 sentences with numbers, after confirmation")]),
    p("Đây là mục tiêu, chưa phải kết quả. Đội sẽ báo cáo cả trường hợp không đạt ở Vòng 2.", "These are targets, not results. The team will also report any misses in Round 2."),

    h1("5. THIẾT KẾ VÀ KIẾN TRÚC (15 điểm)", "5. DESIGN AND ARCHITECTURE (15 points)"),
    h2("5.1. Chức năng và luồng nghiệp vụ", "5.1. Functions and workflow"),
    bullets(
        ("**Bước 1 – Đồng ý và định danh:** chủ cửa hàng chọn từng loại dữ liệu muốn chia sẻ, rồi xác thực bằng eKYC.", "**Step 1 – Consent and identity:** the owner chooses which data to share, then verifies with eKYC."),
        ("**Bước 2 – Nộp bằng chứng:** chụp hóa đơn, sổ, sao kê; kết nối dữ liệu camera nếu có.", "**Step 2 – Submit evidence:** photograph invoices, notebooks and statements; connect camera data if available."),
        ("**Bước 3 – Đối chiếu:** hệ thống đánh dấu **khớp**, **thiếu** hoặc **cần làm rõ**.", "**Step 3 – Cross-check:** the system marks each item as **matched**, **missing** or **to clarify**."),
        ("**Bước 4 – Làm rõ:** trợ lý hỏi bằng giọng nói. Ví dụ: “Anh/chị cho biết 300 khách mỗi ngày, camera ghi nhận khoảng 80. Có phải phần còn lại là đơn online không?”", "**Step 4 – Clarify:** the assistant asks by voice. Example: “You mentioned 300 customers a day and the camera shows about 80. Are the rest online orders?”"),
        ("**Bước 5 – Quyết định:** chuyên viên mở hồ sơ, xem bằng chứng gốc, yêu cầu bổ sung hoặc quyết định. Mọi thao tác được ghi nhật ký.", "**Step 5 – Decide:** the officer opens the file, views original evidence, requests more or decides. Every action is logged."),
    ),
    p("Cửa hàng không có camera vẫn dùng được: hồ sơ ghi “không có dữ liệu” và **không bị trừ điểm**.", "Shops without a camera can still use the service: the file shows “no data” and there is **no penalty**."),
    h2("5.2. Kiến trúc giải pháp", "5.2. Solution architecture"),
    {"type": "image", "key": "arch", "width": 6.6, "caption": ("Hình 3. Kiến trúc tổng thể và luồng dữ liệu", "Figure 3. Overall architecture and data flow")},
    bullets(
        ("**Giao diện:** web di động cho chủ cửa hàng, bảng điều khiển cho chuyên viên (React, SmartUX SDK).", "**Interface:** mobile web for owners and a dashboard for officers (React, SmartUX SDK)."),
        ("**Điều phối:** dịch vụ FastAPI gọi API VNPT AI qua lớp trung gian, có hàng đợi và gọi lại khi lỗi.", "**Orchestration:** a FastAPI service calls VNPT AI APIs through an adapter layer with queues and retries."),
        ("**Dữ liệu:** PostgreSQL lưu thẻ bằng chứng và nhật ký; ảnh gốc lưu riêng, mã hóa, phân quyền theo vai trò.", "**Data:** PostgreSQL stores evidence cards and logs; originals are stored separately, encrypted, with role-based access."),
        ("**Triển khai:** đóng gói container, dự kiến chạy trên VNPT Cloud; ngân hàng tích hợp qua REST API.", "**Deployment:** containerised, planned for VNPT Cloud; banks integrate through a REST API."),
    ),
    h2("5.3. Phạm vi MVP Vòng 2", "5.3. Round 2 MVP scope"),
    table([("Thời gian", "When"), ("Nguyễn Hà Phúc", "Nguyen Ha Phuc"), ("Đào Văn Huỳnh", "Dao Van Huynh"), ("Đầu ra", "Output")], [1.0, 2.1, 2.1, 1.7],
          [("**Ngày 1** (30/12)", "**Day 1** (30 Dec)"), ("Mẫu thẻ bằng chứng, SmartReader", "Evidence card model, SmartReader"), ("Giao diện nộp hồ sơ, eKYC", "Submission screens, eKYC"), ("Đọc được 3 loại chứng từ", "3 document types read")],
          [("**Ngày 2** (31/12)", "**Day 2** (31 Dec)"), ("Bộ đối chiếu, metadata camera", "Cross-check engine, camera metadata"), ("Bảng điều khiển chuyên viên", "Officer dashboard"), ("Phát hiện mâu thuẫn từ đầu đến cuối", "End-to-end contradiction detection")],
          [("**Ngày 3** (01/01)", "**Day 3** (1 Jan)"), ("SmartBot, SmartVoice", "SmartBot, SmartVoice"), ("Màn hình phỏng vấn, liên kết bằng chứng", "Interview screen, evidence links"), ("Phỏng vấn và hồ sơ hoàn chỉnh", "Interview and complete file")],
          [("**Ngày 4** (02/01)", "**Day 4** (2 Jan)"), ("Đo chỉ số trên bộ kiểm thử", "Measure metrics on the test set"), ("Sửa lỗi, triển khai, quay video", "Fix, deploy, record video"), ("MVP và tài liệu song ngữ", "MVP and bilingual documents")]),
    p("**Không làm trong MVP:** tự duyệt khoản vay, dự báo vỡ nợ, kết nối CIC hay ngân hàng thật, dữ liệu viễn thông, bảo hiểm.",
      "**Out of MVP scope:** automatic approval, default prediction, connections to CIC or real banks, telecom data, insurance."),

    h1("6. TÍNH KHẢ THI VÀ RỦI RO (10 điểm)", "6. FEASIBILITY AND RISK (10 points)"),
    h2("6.1. Tính khả thi về dữ liệu", "6.1. Data feasibility"),
    table([("Dữ liệu", "Data"), ("Nguồn cho MVP", "MVP source"), ("Quyền sử dụng", "Right to use")], [1.8, 2.8, 2.3],
          [("Chứng từ kinh doanh", "Business documents"), ("Đội tự tạo 40 bộ hồ sơ giả lập", "40 simulated files made by the team"), ("Dữ liệu của đội, không có người thật", "Team-owned, no real people")],
          [("Hoạt động tại cửa hàng", "On-site activity"), ("Metadata Camera AI do BTC cấp; video tự quay nếu cần", "Camera AI metadata from the organisers; self-recorded video if needed"), ("Theo điều khoản BTC; người trong video đồng ý", "Organiser terms; people filmed give consent")],
          [("Giọng nói, khuôn mặt", "Voice and face"), ("Thành viên đội đóng vai", "Team members acting"), ("Đồng ý bằng văn bản, xóa sau cuộc thi", "Written consent, deleted after the contest")]),
    p("Khi triển khai thật, chủ cửa hàng cung cấp dữ liệu của chính mình sau khi đồng ý. **Dữ liệu viễn thông của VNPT không được giả định là có sẵn;** chỉ đưa vào sau khi có cơ sở pháp lý và sự đồng ý riêng.",
      "In production, owners provide their own data after giving consent. **We do not assume access to VNPT telecom data;** it would be added only with a legal basis and separate consent."),
    h2("6.2. Quản trị rủi ro và tuân thủ", "6.2. Risk management and compliance"),
    table([("Rủi ro", "Risk"), ("Biện pháp", "Mitigation")], [2.1, 4.8],
          [("**Dữ liệu cá nhân và hình ảnh khách**", "**Personal data and customer images**"), ("Chỉ nhận số đếm, không nhận diện khuôn mặt khách, không lưu video; có thông báo tại cửa hàng; chủ cửa hàng rút lại đồng ý được. Ẩn danh theo Nghị định 13/2023 như quy tắc cuộc thi, đồng thời áp dụng Luật 91/2025/QH15 và Nghị định 356/2025 đã thay thế nghị định này [9].", "Counts only, no recognition of customers' faces, no video stored; notice displayed in the shop; owners can withdraw consent. Anonymisation follows Decree 13/2023 as the contest rules require, and we also apply Law 91/2025/QH15 and Decree 356/2025, which replaced it [9].")],
          [("**Gian lận:** hóa đơn giả, thuê người ra vào", "**Fraud:** fake invoices, staged visitors"), ("Đối chiếu nhiều nguồn và nhiều ngày, phát hiện hóa đơn trùng hoặc bất thường. Hệ thống giảm rủi ro chứ không loại bỏ hoàn toàn.", "Cross-check several sources over many days and flag duplicate or unusual invoices. This lowers the risk but does not remove it.")],
          [("**Thiên lệch** với tiệm online, bán sỉ, không có camera", "**Bias** against online, wholesale or camera-less shops"), ("Lượt khách không tạo điểm trừ; so sánh theo loại hình; chủ cửa hàng luôn được giải thích.", "Footfall never lowers a rating; comparison is by shop type; owners can always explain.")],
          [("**AI sai hoặc bịa**", "**AI errors or invention**"), ("Mỗi nhận định phải có nguồn; tính toán bằng mã lệnh; chuyên viên quyết định cuối cùng.", "Every statement needs a source; calculations run in code; the officer makes the final decision.")],
          [("**Pháp lý ngành ngân hàng và AI**", "**Banking and AI law**"), ("Rà soát với tổ chức tín dụng xem có thuộc cơ chế thử nghiệm của Nghị định 94/2025, sửa đổi bởi Nghị định 382/2026 [10]. Tự phân loại rủi ro theo Luật Trí tuệ nhân tạo [11] và thiết kế theo hướng thận trọng như hệ thống rủi ro cao.", "Review with the lender whether the sandbox under Decree 94/2025, amended by Decree 382/2026, applies [10]. Classify risk under the Law on Artificial Intelligence [11] and design cautiously, as if the system were high-risk.")],
          [("**Bản quyền**", "**Intellectual property**"), ("Dùng thư viện giấy phép mở (React, FastAPI: MIT; PostgreSQL: PostgreSQL License) và ghi rõ giấy phép.", "Use openly licensed components (React, FastAPI: MIT; PostgreSQL: PostgreSQL License) and list all licences.")]),

    h1("NGUỒN THAM KHẢO", "REFERENCES"),
    bullets(
        ("[1] Doanh nhân trẻ Việt Nam (25/04/2026), dẫn khảo sát VCCI 2026: doanhnhantrevietnam.vn/nghich-ly-61-trieu-ho-kinh-doanh-hon-84-van-so-lon-vi-sao-d27748.html", "[1] Doanh nhan tre Viet Nam (25 Apr 2026), citing VCCI's 2026 survey: doanhnhantrevietnam.vn/nghich-ly-61-trieu-ho-kinh-doanh-hon-84-van-so-lon-vi-sao-d27748.html"),
        ("[2] Tạp chí Ngân hàng: tapchinganhang.gov.vn/nang-cao-hieu-qua-hoat-dong-cap-tin-dung-cho-ho-kinh-doanh-tai-viet-nam-16667.html", "[2] Banking Review: tapchinganhang.gov.vn/nang-cao-hieu-qua-hoat-dong-cap-tin-dung-cho-ho-kinh-doanh-tai-viet-nam-16667.html"),
        ("[3] VnExpress, dẫn PCI 2025: vnexpress.net/vcci-doanh-nghiep-khat-von-vi-rao-can-tai-san-the-chap-5093231.html", "[3] VnExpress, citing PCI 2025: vnexpress.net/vcci-doanh-nghiep-khat-von-vi-rao-can-tai-san-the-chap-5093231.html"),
        ("[4] Báo Chính phủ về MISA Lending: baochinhphu.vn/hang-tram-ngan-ho-kinh-doanh-duoc-giai-ngan-40090-ty-dong-voi-misa-lending-102260818160940306.htm", "[4] Government News on MISA Lending: baochinhphu.vn/hang-tram-ngan-ho-kinh-doanh-duoc-giai-ngan-40090-ty-dong-voi-misa-lending-102260818160940306.htm"),
        ("[5] Điều kiện gói vay trên MISA Lending: lending.misa.vn/1777/ra-mat-goi-vay-sieu-toc-cho-ho-kinh-doanh-tren-misa-lending-han-muc-toi-1-ty-dong/", "[5] Loan package conditions on MISA Lending: lending.misa.vn/1777/ra-mat-goi-vay-sieu-toc-cho-ho-kinh-doanh-tren-misa-lending-han-muc-toi-1-ty-dong/"),
        ("[6] VnExpress về VIB và Trusting Social: vnexpress.net/ngan-hang-dung-big-data-va-ai-de-cham-diem-tin-dung-4133297.html", "[6] VnExpress on VIB and Trusting Social: vnexpress.net/ngan-hang-dung-big-data-va-ai-de-cham-diem-tin-dung-4133297.html"),
        "[7] LLendify: junayed-hasan.github.io/projects/llendify",
        "[8] AI-BAAM, arXiv:2510.16066: arxiv.org/abs/2510.16066",
        ("[9] EY Việt Nam về Nghị định 356/2025: ey.com/vi_vn/technical/tax/tax-and-law-updates (mục Nghị định 356/2025/NĐ-CP)", "[9] EY Vietnam on Decree 356/2025: ey.com/vi_vn/technical/tax/tax-and-law-updates (Decree 356/2025/ND-CP entry)"),
        ("[10] Báo Chính phủ về Nghị định 382/2026: baochinhphu.vn/sua-doi-mot-so-quy-dinh-ve-co-che-thu-nghiem-co-kiem-soat-trong-linh-vuc-ngan-hang-102261007110836703.htm", "[10] Government News on Decree 382/2026: baochinhphu.vn/sua-doi-mot-so-quy-dinh-ve-co-che-thu-nghiem-co-kiem-soat-trong-linh-vuc-ngan-hang-102261007110836703.htm"),
        ("[11] Rajah & Tann về Luật Trí tuệ nhân tạo: rajahtannasia.com/?p=184653", "[11] Rajah & Tann on the Law on Artificial Intelligence: rajahtannasia.com/?p=184653"),
    ),
]


# -------------------------------------------------------------------- SLIDES
def card(vi, en, *b, bg=PRIMARY): return {"header": (vi, en), "bullets": list(b), "bg": bg}


SLIDES = [
    {"layout": "cover", "comp_tag": "VNPT AI HACKATHON 2026 – TRACK 1: THE DREAMER",
     "title": ("HỒ SƠ TÍN DỤNG SỐNG", "LIVING CREDIT FILE"), "subtitle": COVER["subtitle"],
     "topic_line": ("Đề bài 01 (BFSI): giúp ngân hàng thẩm định khoản vay nhỏ cho hộ kinh doanh", "Topic 01 (BFSI): helping banks assess small loans to household businesses"),
     "date_line": ("Ngày nộp: 26/12/2026", "Submitted: 26 December 2026"), "stack_title": ("TÀI NGUYÊN VNPT AI", "VNPT AI RESOURCES"),
     "stack_items": [("eKYC: xác thực chủ cửa hàng", "eKYC: verifies the owner"), ("SmartReader: đọc chứng từ", "SmartReader: reads documents"), ("Camera AI, SmartVision: lượt khách", "Camera AI, SmartVision: visits"), ("SmartVoice, SmartBot: hỏi làm rõ", "SmartVoice, SmartBot: clarifying questions"), ("SmartUX: giao diện dễ dùng", "SmartUX: easier interface")]},
    {"layout": "kpi_and_cards", "title": ("Cửa hàng có thật, bằng chứng thì rời rạc", "The shop is real, the proof is scattered"), "badge": ("Tiêu chí 1.3 | 10đ", "Criterion 1.3 | 10 pts"),
     "subtitle": ("Nguồn: VCCI 2026 (hộ kinh doanh) và PCI 2025 (doanh nghiệp)", "Sources: VCCI 2026 (household businesses) and PCI 2025 (enterprises)"),
     "kpis": [{"num": ("6,1 triệu", "6.1 million"), "label": ("hộ kinh doanh đến hết năm 2025", "household businesses at end of 2025")},
              {"num": ("54,8%", "54.8%"), "label": ("hộ không biết sửa hóa đơn sai", "do not know how to correct a wrong invoice"), "color": "#B45309"},
              {"num": "~75%", "label": ("doanh nghiệp không vay được nếu thiếu tài sản bảo đảm", "of enterprises cannot borrow without collateral"), "color": "#B91C1C"}],
     "cards": [card("Chủ cửa hàng", "Shop owner", ("Có khách, có doanh thu, thiếu sổ sách đầy đủ", "Has customers and income, lacks complete books"), ("Khó chứng minh năng lực trả nợ", "Struggles to show ability to repay")),
               card("Chuyên viên ngân hàng", "Bank officer", ("Nhận ảnh hóa đơn, sổ tay, sao kê rời rạc", "Receives scattered photos, notebooks and statements"), ("Phải tự dò số và xuống tận nơi", "Matches figures by hand and visits the shop")),
               card("Hệ quả", "Result", ("Cửa hàng tốt có thể bị bỏ lỡ", "Good shops may be missed"), ("Khoản vay nhỏ tốn nhiều công thẩm định", "Small loans take a lot of assessment effort"))], "font_pt": 19},
    {"layout": "cards", "title": ("Ba bên cùng cần một hồ sơ đáng tin", "Three parties need one file they can trust"), "badge": ("Tiêu chí 1.1, 1.2", "Criteria 1.1, 1.2"), "font_pt": 20,
     "cards": [card("Tổ chức tín dụng (trả tiền)", "Lender (payer)", ("Mở rộng cho vay hộ kinh doanh", "Grow household-business lending"), ("Kiểm soát rủi ro, có dấu vết kiểm toán", "Control risk with an audit trail")),
               card("Chuyên viên (vận hành)", "Officer (operator)", ("Biết điều gì khớp, thiếu, cần hỏi", "See what matches, is missing or needs asking"), ("Xem ngay bằng chứng gốc", "Open the original evidence at once")),
               card("Chủ cửa hàng (người dùng)", "Shop owner (user)", ("Chụp giấy tờ, trả lời bằng giọng nói", "Take photos and answer by voice"), ("Được giải thích trước khi bị hiểu sai", "Explain before being misread"))],
     "bottom_note": ("**Nhóm thử nghiệm đầu tiên:** quán ăn, quán cà phê và tạp hóa có mặt bằng cố định.", "**First pilot group:** eateries, cafés and grocery shops with fixed premises.")},
    {"layout": "cards", "title": ("Mọi nhận định đều dẫn về bằng chứng gốc", "Every statement leads back to its evidence"), "badge": ("Tiêu chí 2.1, 5.1", "Criteria 2.1, 5.1"), "font_pt": 17,
     "cards": [card("1. Thu thập", "1. Collect", ("Đồng ý chia sẻ từng loại dữ liệu", "Consent for each data type"), ("Hóa đơn, sổ, sao kê, metadata camera", "Invoices, notebooks, statements, camera metadata")),
               card("2. Đối chiếu", "2. Cross-check", ("Khớp, thiếu hoặc cần làm rõ", "Matched, missing or to clarify"), ("Tính toán bằng mã lệnh, kiểm tra lại được", "Calculated in code, repeatable")),
               card("3. Làm rõ", "3. Clarify", ("Trợ lý hỏi bằng giọng nói", "The assistant asks by voice"), ("Câu trả lời không ghi đè số cũ", "Answers never overwrite figures")),
               card("4. Quyết định", "4. Decide", ("Chuyên viên xem và quyết định", "The officer reviews and decides"), ("AI không duyệt hay từ chối", "The AI never approves or rejects"))]},
    {"layout": "split_image", "title": ("Demo: khai 300 khách, camera thấy 80", "Demo: 300 customers claimed, 80 on camera"), "badge": ("Kịch bản demo", "Demo scenario"), "image": "demo", "font_pt": 18,
     "subtitle": ("Số liệu giả lập", "Simulated data"), "card_header": ("AI hỏi lại thay vì kết luận", "The AI asks instead of judging"),
     "bullets": [("Ba nguồn cho ba con số khác nhau", "Three sources give three different figures"), ("Trợ lý hỏi: phần còn lại có phải đơn online không?", "The assistant asks: are the rest online orders?"), ("Nếu đúng, chủ cửa hàng bổ sung đơn online", "If so, the owner adds online order records"), ("Chuyên viên thấy cả mâu thuẫn lẫn lời giải thích", "The officer sees both the contradiction and the explanation")]},
    {"layout": "split_image", "title": ("Thị trường tính theo từng hồ sơ thẩm định", "Market sized by assessment file"), "badge": ("Tiêu chí 2.2 | 5đ", "Criterion 2.2 | 5 pts"), "image": "market", "font_pt": 18,
     "subtitle": ("Số hộ có nguồn; phí và tỷ lệ là giả định của đội", "Business count is sourced; fee and share are team assumptions"), "card_header": ("Cách tính", "Calculation"),
     "bullets": [("**TAM:** 6,1 triệu hộ × 100.000 đồng", "**TAM:** 6.1M businesses × VND 100,000"), ("**SAM:** 20% có mặt bằng cố định và nhu cầu vốn", "**SAM:** 20% with fixed premises and capital needs"), ("**SOM:** 30.000 hồ sơ/năm vào năm 2", "**SOM:** 30,000 files a year by year 2"), ("**Tác động mục tiêu:** từ 4 giờ xuống 1 giờ mỗi hồ sơ (mốc 4 giờ cần đo lại)", "**Target impact:** from 4 hours to 1 hour per file (4-hour baseline to be re-measured)")]},
    {"layout": "table", "title": ("Phục vụ cửa hàng mà dữ liệu số chưa chạm tới", "Serving shops that digital data does not reach"), "badge": ("Tiêu chí 3.1 | 5đ", "Criterion 3.1 | 5 pts"), "font_pt": 14, "widths": [2.9, 4.6, 5.18],
     "subtitle": ("Theo thông tin công khai", "Based on public information"),
     "headers": [("Giải pháp", "Solution"), ("Điểm mạnh", "Strength"), ("Khoảng trống", "Gap")],
     "rows": [["**MISA Lending**", ("Kết nối ngân hàng với khách dùng phần mềm MISA", "Connects lenders with MISA software users"), ("Có gói yêu cầu dùng phần mềm từ 3 tháng", "A loan package requires 3+ months of software use")],
              ["**Trusting Social, Kalapa**", ("Chấm điểm bằng dữ liệu thay thế", "Scoring with alternative data"), ("Cho điểm người vay, không mô tả hoạt động cửa hàng", "Scores the borrower, not the shop's activity")],
              ["**FPT.AI eKYB**", ("Kiểm tra pháp lý, định danh", "Checks legal status and identity"), ("Không tập trung vào tình hình kinh doanh", "Not focused on trading activity")],
              ["**LLendify** (open source)", ("LLM phân tích sao kê", "LLM analysis of bank statements"), ("Chỉ có sao kê, mẫu ngân hàng Mỹ", "Statements only, US bank formats")]]},
    {"layout": "cards", "title": ("3 trong 7 mô-đun cốt lõi là điểm mới (43%)", "3 of 7 core modules are new (43%)"), "badge": ("Tiêu chí 3.2 | 5đ", "Criterion 3.2 | 5 pts"), "font_pt": 20,
     "subtitle": ("Chưa tìm thấy trong tài liệu công khai của các giải pháp đã rà soát", "Not found in the public material of the solutions reviewed"),
     "cards": [card("Hoạt động thật tại cửa hàng", "Real activity on site", ("Lượt người và giờ mở cửa từ metadata camera", "Visits and opening hours from camera metadata"), ("Không nhận diện khuôn mặt khách", "No recognition of customers' faces")),
               card("Đối chiếu ba nguồn", "Three-way cross-check", ("Lời khai, chứng từ và hoạt động", "Statements, documents and activity"), ("Chỉ ra chỗ lệch kèm nguồn", "Shows each gap with its sources")),
               card("Phỏng vấn theo mâu thuẫn", "Contradiction-led interview", ("Hỏi đúng điểm chưa rõ bằng tiếng Việt", "Asks about the unclear point in Vietnamese"), ("Cho chủ cửa hàng cơ hội giải thích", "Gives the owner a chance to explain"))],
     "bottom_note": ("**Bốn mô-đun còn lại đã phổ biến:** định danh, đọc chứng từ, hồ sơ tóm tắt, quyết định có nhật ký.", "**The other four are common:** identity, document reading, summary file, logged decisions.")},
    {"layout": "cards", "title": ("Ngân hàng trả theo hồ sơ, không theo khoản duyệt", "Banks pay per file, not per approval"), "badge": ("Tiêu chí 3.3 | 5đ", "Criterion 3.3 | 5 pts"), "font_pt": 20,
     "cards": [card("Doanh thu", "Revenue", ("Dự kiến 100.000 đồng/hồ sơ, kèm phí tích hợp", "Planned VND 100,000 per file plus integration"), ("Chủ cửa hàng không trả phí", "Shop owners pay nothing"), ("Không hoa hồng, nên không có động cơ làm đẹp hồ sơ", "No commission, so no incentive to flatter files")),
               card("Tiếp cận", "Go-to-market", ("Thử nghiệm: 1 tổ chức tín dụng, khoảng 50 cửa hàng", "Pilot: 1 lender, about 50 shops"), ("Đề xuất VNPT giới thiệu tới khách dùng Internet, camera", "Propose VNPT referrals to Internet and camera customers")),
               card("Mở rộng", "Expansion", ("Theo dõi khi gia hạn khoản vay", "Reviews at loan renewal"), ("Bảo hiểm cửa hàng: tách biệt, tự nguyện", "Shop insurance: separate and voluntary"))]},
    {"layout": "table", "title": ("Mỗi công nghệ có vai trò và giới hạn rõ ràng", "Each technology has a clear role and limit"), "badge": ("Tiêu chí 4.1, 4.2 | 20đ", "Criteria 4.1, 4.2 | 20 pts"), "font_pt": 14, "widths": [2.5, 3.2, 3.2, 3.78],
     "headers": [("Công nghệ", "Technology"), ("Vai trò", "Role"), ("Giới hạn", "Limit"), ("Khắc phục", "Mitigation")],
     "rows": [["**eKYC**", ("Xác thực chủ cửa hàng", "Verifies the owner"), ("Không chứng minh quyền sở hữu", "Does not prove ownership"), ("Đối chiếu đăng ký kinh doanh", "Match business registration")],
              ["**SmartReader**", ("Đọc hóa đơn, sổ, sao kê", "Reads invoices, books, statements"), ("Chữ viết tay, ảnh mờ", "Handwriting, blurry photos"), ("Chủ cửa hàng xác nhận số khó đọc", "Owner confirms unclear figures")],
              ["**Camera AI, SmartVision**", ("Đếm lượt người", "Counts visits"), ("Vào cửa chưa chắc mua", "A visitor may not buy"), ("Chỉ đối chiếu, không suy ra doanh thu", "Cross-check only, never infer revenue")],
              ["**SmartVoice**", ("Hỏi và nghe trả lời", "Asks and listens"), ("Tiếng ồn, giọng vùng miền", "Noise, regional accents"), ("Đọc lại con số để xác nhận", "Reads numbers back")],
              ["**SmartBot**", ("Đặt câu hỏi, tóm tắt", "Asks and summarises"), ("Có thể bịa", "May invent facts"), ("Loại câu không có nguồn", "Removes unsourced sentences")],
              ["**SmartUX**", ("Giao diện thích ứng", "Adaptive interface"), ("Chỉ có SDK", "SDK only"), ("Luồng chính vẫn chạy khi tắt", "Main flow works without it")]]},
    {"layout": "table", "title": ("Chất lượng AI được đo bằng sáu chỉ số", "Six metrics measure AI quality"), "badge": ("Tiêu chí 4.3 | 5đ", "Criterion 4.3 | 5 pts"), "font_pt": 14, "widths": [4.8, 2.2, 5.68],
     "headers": [("Chỉ số", "Metric"), ("Mục tiêu", "Target"), ("Kiểm thử", "Test")],
     "rows": [[("Đọc đúng trường chính (F1)", "Key-field extraction (F1)"), "≥ 0.90", ("30 chứng từ gán nhãn tay", "30 hand-labelled documents")],
              [("Phát hiện mâu thuẫn", "Contradictions found"), "≥ 90%", ("40 hồ sơ giả lập", "40 simulated files")],
              [("Cảnh báo đúng", "Correct alerts"), "≥ 80%", ("40 hồ sơ giả lập", "40 simulated files")],
              [("Nhận định có nguồn", "Statements with a source"), "100%", ("Kiểm tra tự động", "Automated check")],
              [("Sai số đếm lượt người", "Visit-count error"), "≤ 15%", ("So với đếm tay", "Against manual counts")],
              [("Nhận đúng con số qua giọng nói", "Spoken numbers captured"), "≥ 95%", ("50 câu, sau xác nhận", "50 sentences, after confirmation")]],
     "bottom_note": ("Đây là **mục tiêu**, chưa phải kết quả. Đội sẽ báo cáo số đo thật ở Vòng 2.", "These are **targets**, not results. We will report measured figures in Round 2.")},
    {"layout": "split_image", "title": ("Thẻ bằng chứng là trung tâm của kiến trúc", "Evidence cards sit at the centre"), "badge": ("Tiêu chí 5.2 | 5đ", "Criterion 5.2 | 5 pts"), "image": "arch", "font_pt": 18,
     "card_header": ("Nguyên tắc thiết kế", "Design principles"),
     "bullets": [("Mỗi thẻ có giá trị, kỳ, nguồn, độ tin cậy", "Each card holds value, period, source and confidence"), ("Số liệu tính bằng mã lệnh, AI chỉ đọc và hỏi", "Code does the maths; AI reads and asks"), ("Ảnh gốc mã hóa, phân quyền theo vai trò", "Originals encrypted with role-based access"), ("Dự kiến chạy trên VNPT Cloud, tích hợp qua REST API", "Planned on VNPT Cloud, integrated by REST API")]},
    {"layout": "table", "title": ("MVP 4 ngày: một luồng chạy trọn vẹn", "4-day MVP: one complete flow"), "badge": ("Tiêu chí 5.3 | 5đ", "Criterion 5.3 | 5 pts"), "font_pt": 14, "widths": [1.9, 3.6, 3.6, 3.58],
     "headers": [("Thời gian", "When"), ("Nguyễn Hà Phúc", "Nguyen Ha Phuc"), ("Đào Văn Huỳnh", "Dao Van Huynh"), ("Đầu ra", "Output")],
     "rows": [[("**30/12**", "**30 Dec**"), ("Thẻ bằng chứng, SmartReader", "Evidence cards, SmartReader"), ("Giao diện nộp, eKYC", "Submission screens, eKYC"), ("Đọc 3 loại chứng từ", "3 document types read")],
              [("**31/12**", "**31 Dec**"), ("Bộ đối chiếu, camera", "Cross-check engine, camera"), ("Bảng điều khiển", "Officer dashboard"), ("Phát hiện mâu thuẫn", "Contradictions detected")],
              [("**01/01**", "**1 Jan**"), "SmartBot, SmartVoice", ("Màn hình phỏng vấn", "Interview screen"), ("Hồ sơ hoàn chỉnh", "Complete file")],
              [("**02/01**", "**2 Jan**"), ("Đo chỉ số", "Measure metrics"), ("Triển khai, video", "Deploy, video"), ("MVP và tài liệu", "MVP and documents")]],
     "bottom_note": ("**Không làm:** tự duyệt vay, dự báo vỡ nợ, kết nối ngân hàng thật, dữ liệu viễn thông, bảo hiểm.", "**Out of scope:** auto-approval, default prediction, real bank links, telecom data, insurance.")},
    {"layout": "cards", "title": ("Rủi ro lớn đã có cách kiểm soát", "The main risks have controls"), "badge": ("Tiêu chí 6.1, 6.2 | 10đ", "Criteria 6.1, 6.2 | 10 pts"), "font_pt": 17,
     "cards": [card("Quyền riêng tư", "Privacy", ("Chỉ nhận số đếm, không lưu video khách", "Counts only, no customer video stored"), ("Đồng ý theo từng loại dữ liệu, rút lại được", "Consent per data type, can be withdrawn"), ("Nghị định 13 theo quy tắc cuộc thi; Luật 91/2025, Nghị định 356/2025", "Decree 13 per contest rules; Law 91/2025, Decree 356/2025")),
               card("Gian lận", "Fraud", ("Đối chiếu nhiều nguồn, nhiều ngày", "Several sources over many days"), ("Phát hiện hóa đơn trùng", "Duplicate invoices flagged"), ("Giảm rủi ro, không loại bỏ hoàn toàn", "Lowers the risk, does not remove it")),
               card("Công bằng", "Fairness", ("Không có camera không bị trừ điểm", "No penalty without a camera"), ("Tiệm online, bán sỉ được giải thích", "Online and wholesale shops can explain"), ("Con người quyết định", "A person decides")),
               card("Dữ liệu MVP", "MVP data", ("40 hồ sơ giả lập, không có người thật", "40 simulated files, no real people"), ("Metadata camera do BTC cung cấp", "Camera metadata from the organisers"))],
     "bottom_note": ("**Hồ sơ Tín dụng Sống:** để cửa hàng nhỏ được nhìn nhận bằng việc kinh doanh thật của mình.", "**Living Credit File:** so small shops are seen for the business they really run.")},
]


# -------------------------------------------------------------------- CHARTS
def _save(fig, assets, name, i):
    path = os.path.join(assets, f"{name}_C_{('vi', 'en')[i]}.png")
    fig.savefig(path, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    return path


def _bars(labels, vals, colors, texts, title, ylabel):
    fig, ax = plt.subplots(figsize=(7.6, 5.2), dpi=220)
    b = ax.bar(labels, vals, color=colors, width=0.55)
    for r, t in zip(b, texts):
        ax.text(r.get_x() + r.get_width() / 2, r.get_height() + max(vals) * 0.02, t, ha="center", fontsize=15, fontweight="bold", color="#1E293B")
    ax.set_title(title, fontsize=14, fontweight="bold", color="#0F172A", pad=14)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.set_ylim(0, max(vals) * 1.15)
    ax.tick_params(labelsize=12)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def build_charts(assets, i):
    t = lambda vi, en: (vi, en)[i]
    demo = _bars([t("Chủ cửa hàng khai", "Owner's statement"), t("Camera đếm", "Camera count"), t("Theo hóa đơn", "From invoices")], [300, 80, 75],
                 ["#D97706", ACCENT, PRIMARY], ["300", "80", "75"], t("Số khách mỗi ngày theo từng nguồn (giả lập)", "Customers per day by source (simulated)"), t("Khách/ngày", "Customers/day"))
    market = _bars(["TAM", "SAM", t("SOM (năm 2)", "SOM (year 2)")], [610, 122, 3], ["#99F6E4", ACCENT, PRIMARY], ["610", "122", "3"],
                   t("Quy mô thị trường theo phí hồ sơ", "Market size by file fee"), t("Tỷ đồng/năm", "VND billion/year"))

    fig, ax = plt.subplots(figsize=(11.5, 7.2), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    kw = dict(fontsize_t=12.5, fontsize_b=11.5)
    _draw_box(ax, 0.02, 0.76, 0.46, 0.20, t("CHỦ CỬA HÀNG – Web di động", "SHOP OWNER – Mobile web"), t("Đồng ý, định danh, chụp chứng từ, trả lời\nSmartUX SDK", "Consent, identity, photos, answers\nSmartUX SDK"), bg="#F0FDFA", border=ACCENT, title_color=PRIMARY, **kw)
    _draw_box(ax, 0.52, 0.76, 0.46, 0.20, t("CỬA HÀNG – Camera AI", "SHOP – Camera AI"), t("Chỉ metadata: lượt người, giờ hoạt động\nKhông nhận diện khách", "Metadata only: visits, opening hours\nNo customer recognition"), bg="#F0FDFA", border=ACCENT, title_color=PRIMARY, **kw)
    _draw_box(ax, 0.02, 0.50, 0.96, 0.18, t("LỚP KẾT NỐI VNPT AI", "VNPT AI ADAPTER LAYER"), t("eKYC  |  SmartReader  |  SmartVision  |  SmartVoice  |  SmartBot\nHàng đợi, gọi lại khi lỗi", "eKYC  |  SmartReader  |  SmartVision  |  SmartVoice  |  SmartBot\nQueues and retries"), bg="#EFF6FF", border="#1D4ED8", title_color="#1D4ED8", **kw)
    _draw_box(ax, 0.02, 0.24, 0.30, 0.19, t("KHO BẰNG CHỨNG", "EVIDENCE STORE"), t("Thẻ bằng chứng, ảnh gốc\nMã hóa, phân quyền", "Evidence cards, originals\nEncrypted, role-based"), bg="#FFFBEB", border="#B45309", title_color="#B45309", **kw)
    _draw_box(ax, 0.35, 0.24, 0.30, 0.19, t("BỘ ĐỐI CHIẾU", "CROSS-CHECK ENGINE"), t("Cùng kỳ, so khoảng giá trị\nChạy bằng mã lệnh", "Same period, compare ranges\nRuns in ordinary code"), bg="#FFFFFF", border=PRIMARY, title_color=PRIMARY, **kw)
    _draw_box(ax, 0.68, 0.24, 0.30, 0.19, t("TRỢ LÝ LÀM RÕ", "CLARIFYING ASSISTANT"), t("Hỏi theo mâu thuẫn\nLoại câu không có nguồn", "Asks about contradictions\nRemoves unsourced text"), bg="#FFFFFF", border=PRIMARY, title_color=PRIMARY, **kw)
    _draw_box(ax, 0.02, 0.02, 0.96, 0.15, t("CHUYÊN VIÊN NGÂN HÀNG – Xem bằng chứng và quyết định", "BANK OFFICER – Reviews evidence and decides"), t("Bảng điều khiển, REST API, nhật ký kiểm toán", "Dashboard, REST API, audit log"), bg="#ECFDF5", border="#059669", title_color="#065F46", **kw)
    for a in ((0.25, 0.76, 0.25, 0.69), (0.75, 0.76, 0.75, 0.69), (0.17, 0.50, 0.17, 0.44), (0.32, 0.335, 0.35, 0.335), (0.65, 0.335, 0.68, 0.335), (0.83, 0.43, 0.83, 0.495), (0.50, 0.24, 0.50, 0.18)):
        _arrow(ax, *a, color=PRIMARY)
    return {"demo": _save(demo, assets, "demo", i), "market": _save(market, assets, "market", i), "arch": _save(fig, assets, "arch", i)}


# --------------------------------------------------------------------- BUILD
def _markdown(spec, base):
    out = [f"# {spec['title']}", "", f"**{spec['subtitle']}**", "",
           "> File này được tạo tự động từ `generators/build_option_c.py`. Không sửa trực tiếp.", "", "## TÓM TẮT", ""]
    out += [f"- {x}" for x in spec["exec_summary"]] + [""]
    cell = lambda s: s.replace("\n", "<br>").replace("|", "\\|")
    for b in spec["blocks"]:
        k = b["type"]
        if k in ("h1", "h2"): out += [("## " if k == "h1" else "### ") + b["text"], ""]
        elif k == "p": out += [b["text"], ""]
        elif k == "bullets": out += [f"- {x}" for x in b["items"]] + [""]
        elif k == "callout": out += [f"> **{b['title']}**"] + [f">\n> {x}" for x in b["lines"]] + [""]
        elif k == "table":
            out += ["| " + " | ".join(map(cell, b["headers"])) + " |", "|" + "---|" * len(b["headers"])]
            out += ["| " + " | ".join(map(cell, r)) + " |" for r in b["rows"]] + [""]
        elif k == "image": out += [f"![{b['caption']}](../{os.path.relpath(b['path'], base)})", "", f"*{b['caption']}*", ""]
    return "\n".join(out)


def build_option_c(base_dir, assets_dir):
    out = os.path.join(base_dir, OUT_DIR)
    os.makedirs(out, exist_ok=True)
    files = []
    for i, lang in enumerate(("vi", "en")):
        charts = build_charts(assets_dir, i)
        spec = pick(COVER, i)
        spec.update(lang=lang, blocks=pick(BLOCKS, i))
        for b in spec["blocks"]:
            if b["type"] == "image":
                b["path"] = charts[b["key"]]
        slides = pick(SLIDES, i)
        for s in slides:
            if "image" in s:
                s["image_path"] = charts[s["image"]]
        deck = {"lang": lang, "primary_hex": PRIMARY, "accent_hex": ACCENT, "short_title": spec["short_title"], "slides": slides}
        files.append(render_proposal_docx(spec, TEAM_CONFIG, os.path.join(out, f"Proposal_LivingCreditFile_{lang.upper()}.docx")))
        files.append(render_pitch_pptx(deck, TEAM_CONFIG, os.path.join(out, f"Slide_LivingCreditFile_{lang.upper()}.pptx")))
        if lang == "vi":
            path = os.path.join(out, "Noi_Dung_Proposal_VI.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(_markdown(spec, base_dir))
            files.append(path)
    return files


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for f in build_option_c(os.path.dirname(here), os.path.join(here, "assets")):
        print("Built:", f)
