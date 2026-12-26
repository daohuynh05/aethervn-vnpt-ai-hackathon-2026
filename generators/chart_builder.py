# -*- coding: utf-8 -*-
"""
Generates high-resolution (300 DPI) architecture diagrams, TAM-SAM-SOM charts,
competitive differentiation charts, and 4-day MVP roadmaps in both VI and EN.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "Calibri", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _draw_box(ax, x, y, w, h, title, body, bg="#FFFFFF", border="#0B3D91", title_color="#0B3D91", body_color="#1E293B", fontsize_t=9.5, fontsize_b=8.0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        linewidth=1.6, edgecolor=border, facecolor=bg
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h - 0.016, title, ha="center", va="top",
            fontsize=fontsize_t, fontweight="bold", color=title_color)
    if body:
        ax.text(x + w / 2, y + (h - 0.038) / 2, body, ha="center", va="center",
                fontsize=fontsize_b, color=body_color, linespacing=1.25)


def _arrow(ax, x1, y1, x2, y2, color="#005BAC"):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.55", lw=1.8, color=color)
    )


def generate_arch_a(out_dir, lang="vi"):
    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    if lang == "vi":
        header = "KIẾN TRÚC TỔNG THỂ VIVAVERIFY AI TRÊN HẠ TẦNG SOVEREIGN VNPT CLOUD"
        b_in = ("TẦNG ĐẦU VÀO", "Báo cáo PDF / Đồ án / Code\nWebcam & Micro Sinh viên\nRubric Môn học & Nhóm SV")
        b_ux = ("VNPT SmartUX SDK", "Giao diện tự thích ứng:\n• Mock Viva (Luyện tập)\n• Verified Viva (Thi 5 phút)\n• Đo hành vi tương tác UI")
        b_kyc = ("VNPT eKYC + SmartVision", "• Face Compare thẻ SV/CCCD\n• Continuous Liveness\n• Phát hiện người thứ 2\n  nhắc bài / nhìn màn phụ")
        b_ocr = ("VNPT SmartReader", "• OCR PDF / Ảnh bài làm\n• Bóc tách bảng số liệu,\n  luận điểm, tọa độ trang")
        b_voice = ("VNPT SmartVoice", "• TTS hỏi Socratic tự nhiên\n• STT thu lời giải thích\n• Đo độ trễ phản xạ (Latency)\n• Tóm tắt biên bản bảo vệ")
        b_agent = ("LÕI ĐIỀU PHỐI ĐA TÁC TỬ (VNPT SmartBot LLM + Citation RAG)",
                   "[1] Claim-Evidence Graph Builder  -->  [2] Counterfactual Question Mutator (Bẻ lái giả định số liệu)\n"
                   "[3] Cross-Viva Group Probe (Kiểm chứng đóng góp nhóm)  -->  [4] Misconception vs AI-Copy Classifier")
        b_sec = ("BẢO MẬT & TUÂN THỦ (VNPT Cloud - ATTT Cấp độ 3 / ISO 27001)",
                 "Mã hóa AES-256 / TLS 1.3  |  Ẩn danh PII theo Nghị định 13/2023/NĐ-CP  |  Không rò rỉ dữ liệu học thuật ra nước ngoài")
        b_out = ("ĐẦU RA CHO GIẢNG VIÊN & NHÀ TRƯỜNG (Human-in-the-Loop)",
                 "• Chứng thư Xác thực Năng lực + Audio Highlight 30s  |  • Bản đồ Ngộ nhận Tư duy Lớp học  |  • Tích hợp LMS / vnEdu")
    else:
        header = "VIVAVERIFY AI – SYSTEM ARCHITECTURE ON SOVEREIGN VNPT CLOUD"
        b_in = ("INPUT & USER LAYER", "PDF Report / Thesis / Code\nStudent Webcam & Mic\nCourse Rubric & Team Roles")
        b_ux = ("VNPT SmartUX SDK", "Adaptive Interface:\n• Mock Viva (Low-anxiety)\n• Verified Viva (5-min exam)\n• UI Behavioral Telemetry")
        b_kyc = ("VNPT eKYC + SmartVision", "• Student ID Face Match\n• Continuous Liveness\n• 2nd-Person / Secondary\n  Screen Coaching Detection")
        b_ocr = ("VNPT SmartReader", "• Document & Table OCR\n• Page-Coordinate Extraction\n  of Claims & Figures")
        b_voice = ("VNPT SmartVoice", "• Natural Socratic TTS\n• Real-time Vietnamese STT\n• Cognitive Latency Check\n• Viva Executive Summary")
        b_agent = ("MULTI-AGENT ORCHESTRATION CORE (VNPT SmartBot LLM + Citation RAG)",
                   "[1] Claim-Evidence Graph Builder  -->  [2] Counterfactual Question Mutator (Anti-2nd-Screen AI)\n"
                   "[3] Cross-Viva Group Probe (Free-rider Detection)  -->  [4] Misconception vs AI-Copy Classifier")
        b_sec = ("SECURITY & SOVEREIGN COMPLIANCE (VNPT Cloud - ISO 27001)",
                 "AES-256 / TLS 1.3 Encryption  |  Decree 13/2023/ND-CP PII Masking  |  100% Domestic Academic Data Residency")
        b_out = ("FACULTY & INSTITUTIONAL OUTPUTS (Human-in-the-Loop)",
                 "• Verified Competency Card + 30s Audio Clips  |  • Cohort Misconception Heatmap  |  • LMS / vnEdu Integration")

    ax.text(0.5, 0.965, header, ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0B3D91")

    _draw_box(ax, 0.03, 0.67, 0.21, 0.23, b_in[0], b_in[1], bg="#EFF6FF", border="#1D4ED8")
    _draw_box(ax, 0.27, 0.67, 0.21, 0.23, b_ux[0], b_ux[1], bg="#ECFEFF", border="#0284C7", title_color="#0369A1")
    _draw_box(ax, 0.51, 0.67, 0.22, 0.23, b_kyc[0], b_kyc[1], bg="#ECFDF5", border="#059669", title_color="#047857")
    _draw_box(ax, 0.76, 0.67, 0.21, 0.23, b_ocr[0], b_ocr[1], bg="#FFFBEB", border="#D97706", title_color="#B45309")

    _draw_box(ax, 0.03, 0.34, 0.25, 0.25, b_voice[0], b_voice[1], bg="#EEF2FF", border="#4338CA", title_color="#3730A3")
    _draw_box(ax, 0.31, 0.34, 0.66, 0.25, b_agent[0], b_agent[1], bg="#FFFFFF", border="#0B3D91", title_color="#0B3D91", fontsize_t=10, fontsize_b=8.5)

    _draw_box(ax, 0.03, 0.17, 0.94, 0.11, b_sec[0], b_sec[1], bg="#F1F5F9", border="#475569", title_color="#1E293B", fontsize_t=9.0, fontsize_b=8.0)
    _draw_box(ax, 0.05, 0.02, 0.90, 0.11, b_out[0], b_out[1], bg="#ECFDF5", border="#059669", title_color="#065F46", fontsize_t=9.5, fontsize_b=8.0)

    _arrow(ax, 0.24, 0.78, 0.27, 0.78)
    _arrow(ax, 0.48, 0.78, 0.51, 0.78)
    _arrow(ax, 0.73, 0.78, 0.76, 0.78)
    _arrow(ax, 0.86, 0.67, 0.75, 0.59)
    _arrow(ax, 0.62, 0.67, 0.62, 0.59)
    _arrow(ax, 0.28, 0.46, 0.31, 0.46)
    _arrow(ax, 0.31, 0.42, 0.28, 0.42)
    _arrow(ax, 0.50, 0.34, 0.50, 0.28)
    _arrow(ax, 0.50, 0.17, 0.50, 0.13)

    path = os.path.join(out_dir, f"arch_A_{lang}.png")
    fig.savefig(path, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    return path


def generate_arch_b(out_dir, lang="vi"):
    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    if lang == "vi":
        header = "KIẾN TRÚC SKILLFORGE AI: VÒNG LẶP KHỦNG HOẢNG THỰC TẾ --> PHÒNG SÁT HẠCH SOP BFSI"
        b_soc = ("VNPT vnSocial API", "• Bắt Trending khiếu nại,\n  tin đồn phí ẩn/lừa đảo mới\n• Phân tích Sentiment MXH")
        b_call = ("Log Cuộc gọi lỗi + SmartVoice", "• STT bóc băng ca thất bại\n• Tóm tắt nguyên nhân lỗi\n• Đã ẩn danh PII khách hàng")
        b_sop = ("VNPT SmartReader", "• Số hóa SOP sản phẩm,\n  Thông tư 67 & Thông tư 18\n• Chứng từ/sao kê tình huống")
        b_face = ("vnFace + SmartUX SDK", "• vnFace xác thực nhân sự\n  vào ca & gửi bài qua OTT\n• SmartUX đổi độ khó bài tập")
        b_core = ("ĐỘNG CƠ GIẢ LẬP & CHẤM ĐIỂM KÉP (VNPT SmartBot LLM + State-Machine)",
                  "[1] Instant Scenario Synthesizer (Biến sự cố nóng thành Bot Khách hàng trong 5 phút)\n"
                  "[2] Dynamic Anger/Trust Meter  -->  [3] Hard Regulatory Kill-Switch (Chốt chặn vi phạm TT67 / TT18)")
        b_sim = ("VNPT SmartVoice Realtime", "• TTS giọng khách đa vùng\n  miền & sắc thái bức xúc\n• STT thu lời tư vấn viên")
        b_sec = ("HẠ TẦNG VNPT CLOUD (DỰ KIẾN)",
                 "Dữ liệu nghiệp vụ lưu trong nước  |  Nghị định 13/2023, Luật 91/2025, Nghị định 356/2025")
        b_out = ("ĐẦU RA QUẢN TRỊ RỦI RO & ĐÀO TẠO TUYẾN ĐẦU",
                 "• Chứng nhận Sẵn sàng Mở ca (Readiness Gate)  |  • Heatmap Rủi ro Vi phạm Pháp lý theo Chi nhánh  |  • Coaching 1:1")
    else:
        header = "SKILLFORGE AI: REAL-TIME CRISIS-TO-SIMULATION & BFSI GUARDRAIL ARCHITECTURE"
        b_soc = ("VNPT vnSocial API", "• Live Trending Complaints,\n  Fee Rumors & Scam Signals\n• Social Sentiment Scoring")
        b_call = ("Failed Calls + SmartVoice", "• STT on Escalated Calls\n• Failure Root-Cause Summary\n• PII-Redacted Transcripts")
        b_sop = ("VNPT SmartReader", "• Ingest Product SOPs,\n  Circular 67 & Circular 18\n• Mock Statement Exhibits")
        b_face = ("vnFace + SmartUX SDK", "• vnFace Shift Check-in &\n  OTT Drill Dispatch\n• SmartUX Adaptive Difficulty")
        b_core = ("SIMULATION & DUAL-SCORING ENGINE (VNPT SmartBot LLM + State-Machine)",
                  "[1] Instant Scenario Synthesizer (Turns Today's Crisis into AI Persona in 5 Minutes)\n"
                  "[2] Dynamic Anger/Trust Meter  -->  [3] Hard Regulatory Kill-Switch (Zero-Tolerance Legal Guardrail)")
        b_sim = ("VNPT SmartVoice Realtime", "• Multi-accent Emotional\n  Customer TTS\n• Low-latency Agent STT")
        b_sec = ("VNPT CLOUD INFRASTRUCTURE (PLANNED)",
                 "On-shore BFSI data  |  Decree 13/2023, Law 91/2025, Decree 356/2025")
        b_out = ("RISK GOVERNANCE & FRONTLINE ENABLEMENT OUTPUTS",
                 "• Pre-Shift Readiness Gate  |  • Branch-Level Regulatory Risk Heatmap  |  • Automated Line-by-Line Coaching")

    ax.text(0.5, 0.965, header, ha="center", va="center", fontsize=12.0, fontweight="bold", color="#1E1B4B")

    _draw_box(ax, 0.03, 0.67, 0.21, 0.23, b_soc[0], b_soc[1], bg="#FFF1F2", border="#E11D48", title_color="#BE123C")
    _draw_box(ax, 0.27, 0.67, 0.22, 0.23, b_call[0], b_call[1], bg="#EFF6FF", border="#2563EB", title_color="#1D4ED8")
    _draw_box(ax, 0.52, 0.67, 0.21, 0.23, b_sop[0], b_sop[1], bg="#FFFBEB", border="#D97706", title_color="#B45309")
    _draw_box(ax, 0.76, 0.67, 0.21, 0.23, b_face[0], b_face[1], bg="#ECFDF5", border="#0D9488", title_color="#0F766E")

    _draw_box(ax, 0.03, 0.34, 0.66, 0.25, b_core[0], b_core[1], bg="#FFFFFF", border="#1E1B4B", title_color="#1E1B4B", fontsize_t=9.8, fontsize_b=8.4)
    _draw_box(ax, 0.72, 0.34, 0.25, 0.25, b_sim[0], b_sim[1], bg="#EEF2FF", border="#4F46E5", title_color="#3730A3")

    _draw_box(ax, 0.03, 0.17, 0.94, 0.11, b_sec[0], b_sec[1], bg="#F1F5F9", border="#475569", title_color="#1E293B", fontsize_t=9.0, fontsize_b=8.0)
    _draw_box(ax, 0.10, 0.02, 0.80, 0.11, b_out[0], b_out[1], bg="#F0FDFA", border="#0D9488", title_color="#115E59", fontsize_t=9.5, fontsize_b=8.0)

    _arrow(ax, 0.13, 0.67, 0.22, 0.59, "#E11D48")
    _arrow(ax, 0.38, 0.67, 0.38, 0.59, "#2563EB")
    _arrow(ax, 0.62, 0.67, 0.54, 0.59, "#D97706")
    _arrow(ax, 0.86, 0.67, 0.84, 0.59, "#0D9488")
    _arrow(ax, 0.69, 0.48, 0.72, 0.48, "#4F46E5")
    _arrow(ax, 0.72, 0.43, 0.69, 0.43, "#4F46E5")
    _arrow(ax, 0.50, 0.34, 0.50, 0.28, "#1E1B4B")
    _arrow(ax, 0.50, 0.17, 0.50, 0.13, "#0D9488")

    path = os.path.join(out_dir, f"arch_B_{lang}.png")
    fig.savefig(path, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    return path


def generate_comp_chart(out_dir, option="A", lang="vi"):
    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    if option == "A":
        if lang == "vi":
            title = "So sánh Điểm Năng lực Cốt lõi: VivaVerify AI vs Giải pháp Hiện hữu & Open-Source"
            cats = [
                "Hỏi xoáy Bẻ lái Giả định\n(Chống màn hình AI phụ)",
                "Chống Thi hộ Đa tầng\n(eKYC + Vision + Latency)",
                "Cross-Viva Đồ án Nhóm\n(Phát hiện 'Gánh team')",
                "Chẩn đoán Ngộ nhận Tư duy\nvs Sao chép AI rỗng",
                "Đọc Bảng số liệu & Code\nTiếng Việt (SmartReader)",
                "Chủ quyền Dữ liệu Học thuật\n(VNPT Cloud & NĐ 13)"
            ]
            ours_label = "VivaVerify AI (Đề xuất)"
            c1_label = "Vivaproof / Prova (SaaS Mỹ)"
            c2_label = "AI-Examination (GitHub OS)"
            c3_label = "Turnitin / VioEdu (Hiện tại)"
        else:
            title = "Core Capability Benchmark: VivaVerify AI vs Existing SaaS & Open-Source"
            cats = [
                "Counterfactual Mutation\n(Anti-2nd-Screen AI)",
                "Multi-layer Anti-Proxy\n(eKYC + Vision + Latency)",
                "Group Project Cross-Viva\n(Free-rider Detection)",
                "Cognitive Misconception\nvs Surface AI-Copy Triage",
                "Vietnamese Table/Report\nGrounding (SmartReader)",
                "Sovereign Data Residency\n(VNPT Cloud & Decree 13)"
            ]
            ours_label = "VivaVerify AI (Proposed)"
            c1_label = "Vivaproof / Prova (US SaaS)"
            c2_label = "AI-Examination (GitHub OS)"
            c3_label = "Turnitin / VioEdu (Legacy)"
        ours = [95, 96, 92, 90, 94, 98]
        c1 = [55, 25, 30, 40, 45, 20]
        c2 = [35, 15, 10, 25, 35, 50]
        c3 = [10, 35, 10, 50, 40, 60]
        main_color = "#005BAC"
    else:
        if lang == "vi":
            title = "So sánh Điểm Năng lực Cốt lõi: SkillForge AI vs SaaS Quốc tế, Nội địa & Open-Source"
            cats = [
                "Vòng lặp vnSocial + Ca lỗi\n→ Sim tự động trong 5 phút",
                "Chốt chặn Pháp lý BFSI VN\n(Kill-Switch TT67 / TT18)",
                "Động cơ Cảm xúc Khách Việt\nĐa vùng miền (SmartVoice)",
                "Thao tác Đa nhiệm: Vừa nói\nvừa tra soát chứng từ lỗi",
                "Giao diện Luyện tập Thích ứng\nĐiểm yếu (SmartUX + vnFace)",
                "Bảo mật Nghiệp vụ Ngân hàng\n(VNPT Cloud & NĐ 13)"
            ]
            ours_label = "SkillForge AI (Đề xuất)"
            c1_label = "Hyperbound / Yoodli (Mỹ)"
            c2_label = "EasyMED / OSCE (GitHub OS)"
            c3_label = "FPT AI Enhance / Prep.vn"
        else:
            title = "Core Capability Benchmark: SkillForge AI vs Global SaaS, Local & Open-Source"
            cats = [
                "vnSocial + Failed Call\n→ 5-Min Auto-Simulation",
                "VN BFSI Legal Kill-Switch\n(Circular 67 / Circular 18)",
                "Multi-Accent Vietnamese\nEmotion Engine (SmartVoice)",
                "Multimodal Multitasking\n(Voice + Document Audit)",
                "Adaptive Drill UX & Gate\n(SmartUX + vnFace)",
                "On-Shore BFSI Security\n(VNPT Cloud & Decree 13)"
            ]
            ours_label = "SkillForge AI (Proposed)"
            c1_label = "Hyperbound / Yoodli (US)"
            c2_label = "EasyMED / OSCE (GitHub OS)"
            c3_label = "FPT AI Enhance / Prep.vn"
        ours = [96, 95, 92, 90, 93, 98]
        c1 = [30, 35, 30, 40, 55, 20]
        c2 = [15, 20, 20, 35, 20, 50]
        c3 = [25, 65, 70, 20, 45, 75]
        main_color = "#1E3A8A"

    y = np.arange(len(cats))
    h = 0.20
    ax.barh(y + 1.5 * h, ours, h, label=ours_label, color=main_color)
    ax.barh(y + 0.5 * h, c1, h, label=c1_label, color="#38BDF8")
    ax.barh(y - 0.5 * h, c2, h, label=c2_label, color="#94A3B8")
    ax.barh(y - 1.5 * h, c3, h, label=c3_label, color="#CBD5E1")

    ax.set_yticks(y)
    ax.set_yticklabels(cats, fontsize=8.5, fontweight="bold", color="#1E293B")
    ax.invert_yaxis()
    ax.set_xlim(0, 108)
    ax.set_xlabel("Score /100" if option == "A" else ("Điểm đội tự đánh giá /100" if lang == "vi" else "Team self-assessment /100"), fontsize=8.5)
    ax.set_title(title, fontsize=10.5, fontweight="bold", color="#0F172A", pad=10)
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.2, frameon=True)

    for i, v in enumerate(ours):
        ax.text(v + 1.2, y[i] + 1.5 * h, f"{v}%" if option == "A" else f"{v}", va="center", fontsize=7.8, fontweight="bold", color=main_color)

    path = os.path.join(out_dir, f"comp_{option}_{lang}.png")
    fig.savefig(path, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    return path


def generate_market_chart(out_dir, option="A", lang="vi"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 4.0), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    if option == "A":
        # Vietnam EdTech Assessment + Higher Ed + Vocational + HR Tech Verification
        tiers = ["TAM\n(680 Tỷ VNĐ / $27.2M)", "SAM\n(210 Tỷ VNĐ / $8.4M)", "SOM Năm 1-2\n(24 Tỷ VNĐ / $0.96M)"] if lang == "vi" else \
                ["TAM\n($27.2M / 680B VND)", "SAM\n($8.4M / 210B VND)", "SOM Yr 1-2\n($0.96M / 24B VND)"]
        vals = [680, 210, 24]
        colors = ["#93C5FD", "#3B82F6", "#0B3D91"]
        t1 = "Quy mô Thị trường TAM - SAM - SOM (Tỷ VNĐ/năm)" if lang == "vi" else "Market Sizing TAM - SAM - SOM (Billion VND/yr)"
        yrs = ["Năm 1\n(18 Trường/Khoa)", "Năm 2\n(65 Trường + vnEdu)", "Năm 3\n(140 Trường + HR B2B)"] if lang == "vi" else \
              ["Year 1\n(18 Faculties/Unis)", "Year 2\n(65 Inst. + vnEdu)", "Year 3\n(140 Inst. + HR B2B)"]
        rev = [7.5, 24.0, 58.0]
        t2 = "Lộ trình Doanh thu Dự kiến (Tỷ VNĐ)" if lang == "vi" else "3-Year Projected ARR (Billion VND)"
    else:
        # Vietnam BFSI + Telecom + Retail Chain Frontline AI Training & Compliance SaaS
        tiers = ["TAM\n(1.450 Tỷ VNĐ / $58M)", "SAM\n(460 Tỷ VNĐ / $18.4M)", "SOM Năm 1-2\n(42 Tỷ VNĐ / $1.68M)"] if lang == "vi" else \
                ["TAM\n($58M / 1,450B VND)", "SAM\n($18.4M / 460B VND)", "SOM Yr 1-2\n($1.68M / 42B VND)"]
        vals = [1450, 460, 42]
        colors = ["#A5B4FC", "#4F46E5", "#1E1B4B"]
        t1 = "Quy mô Thị trường TAM - SAM - SOM (Tỷ VNĐ/năm)" if lang == "vi" else "Market Sizing TAM - SAM - SOM (Billion VND/yr)"
        yrs = ["Năm 1\n(VNPT + 4 Tổ chức BFSI)", "Năm 2\n(18 Ngân hàng/Bảo hiểm)", "Năm 3\n(45 Doanh nghiệp Chuỗi)"] if lang == "vi" else \
              ["Year 1\n(VNPT + 4 BFSI Pilots)", "Year 2\n(18 Banks/Insurers)", "Year 3\n(45 Enterprise Chains)"]
        rev = [14.0, 42.0, 96.0]
        t2 = "Lộ trình Doanh thu B2B SaaS Dự kiến (Tỷ VNĐ)" if lang == "vi" else "3-Year Projected B2B ARR (Billion VND)"

    bars1 = ax1.bar(tiers, vals, color=colors, width=0.52)
    ax1.set_title(t1, fontsize=9.8, fontweight="bold", color="#0F172A")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_ylim(0, max(vals) * 1.18)
    for b in bars1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + max(vals) * 0.03,
                 f"{int(b.get_height())}B", ha="center", fontsize=8.8, fontweight="bold", color="#1E293B")
    ax1.tick_params(labelsize=8.0)

    bars2 = ax2.bar(yrs, rev, color=colors[-1], width=0.48)
    ax2.plot(range(len(yrs)), rev, color="#E11D48", marker="o", lw=2)
    ax2.set_title(t2, fontsize=9.8, fontweight="bold", color="#0F172A")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.set_ylim(0, max(rev) * 1.22)
    for b in bars2:
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + max(rev) * 0.03,
                 f"{b.get_height():.1f}B", ha="center", fontsize=8.8, fontweight="bold", color="#1E293B")
    ax2.tick_params(labelsize=8.0)

    plt.tight_layout()
    path = os.path.join(out_dir, f"market_{option}_{lang}.png")
    fig.savefig(path, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    return path


def build_all_charts(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    paths = {}
    for lang in ("vi", "en"):
        paths[f"arch_A_{lang}"] = generate_arch_a(out_dir, lang)
        paths[f"arch_B_{lang}"] = generate_arch_b(out_dir, lang)
        paths[f"comp_A_{lang}"] = generate_comp_chart(out_dir, "A", lang)
        paths[f"comp_B_{lang}"] = generate_comp_chart(out_dir, "B", lang)
        paths[f"market_A_{lang}"] = generate_market_chart(out_dir, "A", lang)
        paths[f"market_B_{lang}"] = generate_market_chart(out_dir, "B", lang)
    return paths


if __name__ == "__main__":
    p = build_all_charts(os.path.join(os.path.dirname(__file__), "assets"))
    print("Generated charts:", len(p))
