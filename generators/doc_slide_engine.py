# -*- coding: utf-8 -*-
"""
Executive-grade Word (.docx) and Widescreen 16:9 PowerPoint (.pptx) rendering engine
for VNPT AI Hackathon 2026 proposals (Team AetherVN).
"""
import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE


FONT_NAME = "Segoe UI"


def _hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _docx_rgb(h):
    r, g, b = _hex_to_rgb(h)
    return RGBColor(r, g, b)


def _pptx_rgb(h):
    r, g, b = _hex_to_rgb(h)
    return PRGB(r, g, b)


def _set_run_font(run, size_pt=10.5, bold=False, italic=False, color_hex="#1E293B"):
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = _docx_rgb(color_hex)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), FONT_NAME)


def _add_formatted_text(paragraph, text, size_pt=10.5, color_hex="#1E293B", base_bold=False, italic=False):
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            _set_run_font(run, size_pt=size_pt, bold=True, italic=italic, color_hex=color_hex)
        else:
            run = paragraph.add_run(part)
            _set_run_font(run, size_pt=size_pt, bold=base_bold, italic=italic, color_hex=color_hex)


def _set_cell_bg(cell, hex_color):
    hex_clean = hex_color.lstrip("#")
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_clean}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_borders(table, border_color="CBD5E1"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{border_color}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def render_proposal_docx(spec, team_cfg, out_path):
    doc = Document()
    primary = spec.get("primary_hex", "#0B3D91")
    accent = spec.get("accent_hex", "#0084C7")
    lang = spec.get("lang", "vi")

    for s in doc.sections:
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.78)
        s.right_margin = Inches(0.78)
        s.different_first_page_header_footer = True

        hdr = s.header.paragraphs[0]
        hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_h = hdr.add_run(f"{spec['short_title']}  |  Team {team_cfg['team_name']}  |  VNPT AI Hackathon 2026")
        _set_run_font(r_h, size_pt=8.5, italic=True, color_hex="#64748B")

        ftr = s.footer.paragraphs[0]
        ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_f = ftr.add_run(
            f"Sovereign Intelligence, NOW!  •  {spec['topic_badge']}  •  {team_cfg['team_name']} ({', '.join(m['name'] for m in team_cfg['members'])})"
        )
        _set_run_font(r_f, size_pt=8.5, color_hex="#64748B")

    # --- COVER PAGE ---
    banner_tbl = doc.add_table(rows=1, cols=1)
    banner_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c0 = banner_tbl.cell(0, 0)
    _set_cell_bg(c0, primary)
    _set_cell_margins(c0, top=180, bottom=180, left=220, right=220)
    p_comp = c0.paragraphs[0]
    p_comp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_comp.paragraph_format.space_after = Pt(2)
    _add_formatted_text(
        p_comp,
        team_cfg["competition_vi"] if lang == "vi" else team_cfg["competition_en"],
        size_pt=11.5, color_hex="#38BDF8", base_bold=True
    )
    p_trk = c0.add_paragraph()
    p_trk.paragraph_format.space_after = Pt(0)
    _add_formatted_text(
        p_trk,
        f"{team_cfg['track_vi'] if lang == 'vi' else team_cfg['track_en']}   •   {spec['topic_badge']}",
        size_pt=10.0, color_hex="#FFFFFF", base_bold=True
    )

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(10)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(4)
    _add_formatted_text(p_title, spec["title"], size_pt=22, color_hex=primary, base_bold=True)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    _add_formatted_text(p_sub, spec["subtitle"], size_pt=12.5, color_hex="#334155", base_bold=True)

    # Team Metadata Box
    meta_tbl = doc.add_table(rows=len(spec["cover_meta"]), cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(meta_tbl, "CBD5E1")
    for idx, (k, v) in enumerate(spec["cover_meta"]):
        row = meta_tbl.rows[idx]
        c_k, c_v = row.cells[0], row.cells[1]
        c_k.width = Inches(2.1)
        c_v.width = Inches(4.8)
        _set_cell_bg(c_k, "#F1F5F9")
        _set_cell_bg(c_v, "#FFFFFF")
        _set_cell_margins(c_k, 85, 85, 130, 130)
        _set_cell_margins(c_v, 85, 85, 130, 130)
        pk = c_k.paragraphs[0]
        pk.paragraph_format.space_after = Pt(0)
        _add_formatted_text(pk, k, size_pt=9.8, color_hex=primary, base_bold=True)
        pv = c_v.paragraphs[0]
        pv.paragraph_format.space_after = Pt(0)
        _add_formatted_text(pv, v, size_pt=9.8, color_hex="#0F172A")

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_after = Pt(8)

    # Executive Summary Box on Cover
    exec_tbl = doc.add_table(rows=1, cols=1)
    exec_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    ce = exec_tbl.cell(0, 0)
    _set_cell_bg(ce, "#EFF6FF")
    _set_cell_margins(ce, 150, 150, 180, 180)
    _set_table_borders(exec_tbl, accent.lstrip("#"))
    pe_t = ce.paragraphs[0]
    pe_t.paragraph_format.space_after = Pt(4)
    _add_formatted_text(
        pe_t,
        "TÓM TẮT ĐIỀU HÀNH (EXECUTIVE SUMMARY)" if lang == "vi" else "EXECUTIVE SUMMARY",
        size_pt=11.0, color_hex=primary, base_bold=True
    )
    for line in spec["exec_summary"]:
        pe_b = ce.add_paragraph()
        pe_b.paragraph_format.space_after = Pt(3)
        pe_b.paragraph_format.line_spacing = 1.2
        _add_formatted_text(pe_b, f"• {line}", size_pt=9.8, color_hex="#1E293B")

    doc.add_page_break()

    # --- BODY SECTIONS ---
    for block in spec["blocks"]:
        btype = block["type"]
        if btype == "page_break":
            doc.add_page_break()
        elif btype == "h1":
            p_pre = doc.add_paragraph()
            p_pre.paragraph_format.space_before = Pt(8)
            p_pre.paragraph_format.space_after = Pt(2)
            tbl_h = doc.add_table(rows=1, cols=1)
            tbl_h.alignment = WD_TABLE_ALIGNMENT.CENTER
            ch = tbl_h.cell(0, 0)
            _set_cell_bg(ch, primary)
            _set_cell_margins(ch, 100, 100, 150, 150)
            ph = ch.paragraphs[0]
            ph.paragraph_format.space_after = Pt(0)
            ph.paragraph_format.keep_with_next = True
            _add_formatted_text(ph, block["text"], size_pt=12.5, color_hex="#FFFFFF", base_bold=True)
        elif btype == "h2":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            _add_formatted_text(p, block["text"], size_pt=11.5, color_hex=primary, base_bold=True)
        elif btype == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            _add_formatted_text(p, block["text"], size_pt=10.5, color_hex=accent, base_bold=True)
        elif btype == "p":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(4.5)
            p.paragraph_format.line_spacing = 1.22
            _add_formatted_text(p, block["text"], size_pt=10.2, color_hex="#1E293B")
        elif btype == "bullets":
            for item in block["items"]:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.22)
                p.paragraph_format.first_line_indent = Inches(-0.14)
                p.paragraph_format.space_after = Pt(3.2)
                p.paragraph_format.line_spacing = 1.2
                _add_formatted_text(p, f"▪  {item}", size_pt=10.0, color_hex="#1E293B")
        elif btype == "callout":
            p_gap = doc.add_paragraph()
            p_gap.paragraph_format.space_after = Pt(2)
            tbl_c = doc.add_table(rows=1, cols=1)
            tbl_c.alignment = WD_TABLE_ALIGNMENT.CENTER
            cc = tbl_c.cell(0, 0)
            bg = block.get("bg", "#F0F9FF")
            bdr = block.get("border", accent).lstrip("#")
            _set_cell_bg(cc, bg)
            _set_cell_margins(cc, 110, 110, 150, 150)
            _set_table_borders(tbl_c, bdr)
            pc_t = cc.paragraphs[0]
            pc_t.paragraph_format.space_after = Pt(3)
            _add_formatted_text(pc_t, block["title"], size_pt=10.2, color_hex=primary, base_bold=True)
            for ln in block["lines"]:
                pc_l = cc.add_paragraph()
                pc_l.paragraph_format.space_after = Pt(2)
                pc_l.paragraph_format.line_spacing = 1.18
                _add_formatted_text(pc_l, ln, size_pt=9.6, color_hex="#1E293B")
            p_gap2 = doc.add_paragraph()
            p_gap2.paragraph_format.space_after = Pt(3)
        elif btype == "table":
            headers = block["headers"]
            rows = block["rows"]
            col_widths = block.get("widths", [6.9 / len(headers)] * len(headers))
            tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            _set_table_borders(tbl, "CBD5E1")

            # Header row
            hdr_row = tbl.rows[0]
            trPr = hdr_row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:tblHeader"))
            trPr.append(OxmlElement("w:cantSplit"))
            for j, h_text in enumerate(headers):
                cell = hdr_row.cells[j]
                cell.width = Inches(col_widths[j])
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                _set_cell_bg(cell, primary)
                _set_cell_margins(cell, 85, 85, 100, 100)
                ph = cell.paragraphs[0]
                ph.paragraph_format.space_after = Pt(0)
                _add_formatted_text(ph, h_text, size_pt=9.3, color_hex="#FFFFFF", base_bold=True)

            for i, r_data in enumerate(rows):
                r_obj = tbl.rows[i + 1]
                rPr = r_obj._tr.get_or_add_trPr()
                rPr.append(OxmlElement("w:cantSplit"))
                bg_row = "#FFFFFF" if i % 2 == 0 else "#F8FAFC"
                for j, val in enumerate(r_data):
                    cell = r_obj.cells[j]
                    cell.width = Inches(col_widths[j])
                    cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                    _set_cell_bg(cell, bg_row)
                    _set_cell_margins(cell, 75, 75, 100, 100)
                    pv = cell.paragraphs[0]
                    pv.paragraph_format.space_after = Pt(0)
                    pv.paragraph_format.line_spacing = 1.15
                    _add_formatted_text(pv, val, size_pt=9.1, color_hex="#1E293B")

            p_after = doc.add_paragraph()
            p_after.paragraph_format.space_after = Pt(4)
        elif btype == "image":
            img_path = block["path"]
            if os.path.exists(img_path):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(4)
                p_img.paragraph_format.space_after = Pt(2)
                run_img = p_img.add_run()
                run_img.add_picture(img_path, width=Inches(block.get("width", 6.45)))
                if block.get("caption"):
                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_after = Pt(6)
                    _add_formatted_text(p_cap, block["caption"], size_pt=9.0, color_hex="#475569", italic=True)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    doc.save(out_path)
    return out_path


# ==============================================================================
# POWERPOINT 16:9 WIDESCREEN BUILDER
# ==============================================================================

def _add_rect(slide, x, y, w, h, fill_hex, border_hex=None, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, PInches(x), PInches(y), PInches(w), PInches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = _pptx_rgb(fill_hex)
    if border_hex:
        shp.line.color.rgb = _pptx_rgb(border_hex)
        shp.line.width = PPt(1.2)
    else:
        shp.line.fill.background()
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.04
    return shp


def _set_pptx_para_formatted(p, text, size_pt=11.5, color_hex="#1E293B", base_bold=False, align=PP_ALIGN.LEFT):
    p.alignment = align
    # drop code ticks and single-asterisk emphasis, which PowerPoint would show literally
    text = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"\1", text.replace("`", ""))
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if not part:
            continue
        r = p.add_run()
        if part.startswith("**") and part.endswith("**"):
            r.text = part[2:-2]
            r.font.bold = True
        else:
            r.text = part
            r.font.bold = base_bold
        r.font.name = FONT_NAME
        r.font.size = PPt(size_pt)
        r.font.color.rgb = _pptx_rgb(color_hex)


def _add_textbox(slide, x, y, w, h, lines, size_pt=11.5, color_hex="#1E293B", bold_first=False, space_after=5, bullet=False, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(PInches(x), PInches(y), PInches(w), PInches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = PInches(0.05)
    tf.margin_right = PInches(0.05)
    tf.margin_top = PInches(0.03)
    tf.margin_bottom = PInches(0.03)
    for idx, ln in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = PPt(space_after)
        p.line_spacing = 1.18
        prefix = "▪ " if (bullet and not (bold_first and idx == 0)) else ""
        is_b = bold_first and idx == 0
        _set_pptx_para_formatted(p, prefix + ln, size_pt=size_pt, color_hex=color_hex, base_bold=is_b, align=align)
    return tb


def _decorate_chrome(slide, s_data, idx, total, primary, accent, team_cfg, short_title):
    # Background
    _add_rect(slide, 0, 0, 13.333, 7.5, "#F8FAFC")
    # Top bar
    _add_rect(slide, 0, 0, 13.333, 0.92, "#FFFFFF", border_hex="#E2E8F0")
    _add_rect(slide, 0, 0, 0.14, 0.92, primary)

    # Slide title & subtitle
    _add_textbox(slide, 0.32, 0.10, 9.8, 0.48, [s_data["title"]], size_pt=20, color_hex=primary, bold_first=True, space_after=0)
    if s_data.get("subtitle"):
        _add_textbox(slide, 0.32, 0.54, 9.8, 0.32, [s_data["subtitle"]], size_pt=10.5, color_hex="#475569", space_after=0)

    # Rubric badge top-right
    if s_data.get("badge"):
        pill = _add_rect(slide, 10.35, 0.22, 2.70, 0.46, "#EFF6FF", border_hex=accent, rounded=True)
        tf = pill.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        _set_pptx_para_formatted(p, s_data["badge"], size_pt=10.0, color_hex=primary, base_bold=True, align=PP_ALIGN.CENTER)

    # Footer bar
    _add_rect(slide, 0, 7.12, 13.333, 0.38, primary)
    members_str = " & ".join(m["name"] for m in team_cfg["members"])
    _add_textbox(
        slide, 0.32, 7.16, 10.5, 0.28,
        [f"VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!   |   {short_title}   |   Team {team_cfg['team_name']} ({members_str})"],
        size_pt=8.8, color_hex="#E2E8F0", space_after=0
    )
    _add_textbox(
        slide, 11.8, 7.16, 1.25, 0.28,
        [f"{idx} / {total}"],
        size_pt=9.2, color_hex="#38BDF8", bold_first=True, space_after=0, align=PP_ALIGN.RIGHT
    )


def _draw_card(slide, x, y, w, h, header_title, bullets, header_bg="#0B3D91", card_bg="#FFFFFF", border_hex="#CBD5E1", font_pt=10.8):
    if "\n" in header_title:  # header bar fits one line; the rest leads the card body
        header_title, extra = header_title.split("\n", 1)
        bullets = [f"**{extra}**"] + list(bullets)
    _add_rect(slide, x, y, w, h, card_bg, border_hex=border_hex, rounded=True)
    _add_rect(slide, x, y, w, 0.46, header_bg, rounded=False)
    _add_textbox(slide, x + 0.14, y + 0.08, w - 0.28, 0.34, [header_title], size_pt=11.5, color_hex="#FFFFFF", bold_first=True, space_after=0)
    _add_textbox(slide, x + 0.14, y + 0.56, w - 0.28, h - 0.66, bullets, size_pt=font_pt, color_hex="#1E293B", space_after=5.5, bullet=True)


def render_pitch_pptx(deck_spec, team_cfg, out_path):
    prs = Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)
    blank_layout = prs.slide_layouts[6]

    primary = deck_spec.get("primary_hex", "#0B3D91")
    accent = deck_spec.get("accent_hex", "#0284C7")
    slides_data = deck_spec["slides"]
    total = len(slides_data)

    for idx, s_data in enumerate(slides_data, start=1):
        slide = prs.slides.add_slide(blank_layout)
        layout = s_data["layout"]

        if layout == "cover":
            _add_rect(slide, 0, 0, 13.333, 7.5, primary)
            _add_rect(slide, 0, 0, 0.22, 7.5, "#38BDF8")
            _add_rect(slide, 0.65, 0.55, 5.8, 0.44, "#1E3A8A", border_hex="#38BDF8", rounded=True)
            _add_textbox(slide, 0.78, 0.62, 5.6, 0.32, [s_data["comp_tag"]], size_pt=10.5, color_hex="#38BDF8", bold_first=True, space_after=0)

            _add_textbox(slide, 0.65, 1.25, 11.8, 1.15, [s_data["title"]], size_pt=32, color_hex="#FFFFFF", bold_first=True, space_after=0)
            _add_textbox(slide, 0.65, 2.35, 11.5, 0.85, [s_data["subtitle"]], size_pt=15.5, color_hex="#BAE6FD", space_after=0)

            # Topic box
            _add_rect(slide, 0.65, 3.40, 12.0, 0.82, "#0F172A", border_hex="#38BDF8", rounded=True)
            _add_textbox(slide, 0.85, 3.52, 11.6, 0.62, [s_data["topic_line"]], size_pt=11.5, color_hex="#F8FAFC", bold_first=True, space_after=0)

            # Team Card (Left) & VNPT AI Stack Card (Right)
            _add_rect(slide, 0.65, 4.50, 5.75, 2.25, "#FFFFFF", rounded=True)
            _add_textbox(slide, 0.88, 4.65, 5.3, 0.38, [f"TEAM: {team_cfg['team_name']}"], size_pt=14, color_hex=primary, bold_first=True, space_after=2)
            member_lines = [f"**{m['name']}** — {m['role_vi'] if deck_spec['lang'] == 'vi' else m['role_en']}" for m in team_cfg["members"]]
            member_lines.append(s_data["date_line"])
            _add_textbox(slide, 0.88, 5.12, 5.3, 1.5, member_lines, size_pt=10.5, color_hex="#1E293B", space_after=6, bullet=True)

            _add_rect(slide, 6.65, 4.50, 6.00, 2.25, "#172554", border_hex="#38BDF8", rounded=True)
            _add_textbox(slide, 6.88, 4.65, 5.5, 0.38, [s_data["stack_title"]], size_pt=13, color_hex="#38BDF8", bold_first=True, space_after=2)
            _add_textbox(slide, 6.88, 5.10, 5.55, 1.55, s_data["stack_items"], size_pt=10.3, color_hex="#F1F5F9", space_after=5, bullet=True)
            continue

        _decorate_chrome(slide, s_data, idx, total, primary, accent, team_cfg, deck_spec["short_title"])

        if layout == "kpi_and_cards":
            kpis = s_data["kpis"]
            kw = (12.68 - 0.22 * (len(kpis) - 1)) / len(kpis)
            for i, k in enumerate(kpis):
                kx = 0.32 + i * (kw + 0.22)
                _add_rect(slide, kx, 1.12, kw, 1.38, "#FFFFFF", border_hex=accent, rounded=True)
                _add_rect(slide, kx, 1.12, 0.10, 1.38, k.get("color", primary))
                _add_textbox(slide, kx + 0.18, 1.18, kw - 0.26, 0.58, [k["num"]], size_pt=22, color_hex=k.get("color", primary), bold_first=True, space_after=0)
                _add_textbox(slide, kx + 0.18, 1.76, kw - 0.26, 0.68, [k["label"]], size_pt=9.6, color_hex="#334155", space_after=0)

            cards = s_data["cards"]
            cw = (12.68 - 0.24 * (len(cards) - 1)) / len(cards)
            for j, c in enumerate(cards):
                cx = 0.32 + j * (cw + 0.24)
                _draw_card(slide, cx, 2.70, cw, 4.22, c["header"], c["bullets"], header_bg=c.get("bg", primary), font_pt=s_data.get("font_pt", 10.5))

        elif layout == "cards":
            cards = s_data["cards"]
            cw = (12.68 - 0.24 * (len(cards) - 1)) / len(cards)
            h_card = 5.15 if s_data.get("bottom_note") else 5.75
            for j, c in enumerate(cards):
                cx = 0.32 + j * (cw + 0.24)
                _draw_card(slide, cx, 1.15, cw, h_card, c["header"], c["bullets"], header_bg=c.get("bg", primary), font_pt=s_data.get("font_pt", 10.6))
            if s_data.get("bottom_note"):
                _add_rect(slide, 0.32, 6.42, 12.68, 0.56, "#EFF6FF", border_hex=accent, rounded=True)
                _add_textbox(slide, 0.48, 6.50, 12.35, 0.42, [s_data["bottom_note"]], size_pt=10.2, color_hex=primary, bold_first=False, space_after=0)

        elif layout == "split_image":
            img_left = s_data.get("img_side", "right") == "left"
            if img_left:
                ix, tx = 0.32, 7.25
                iw, tw = 6.70, 5.75
            else:
                tx, ix = 0.32, 5.65
                tw, iw = 5.10, 7.35

            _draw_card(slide, tx, 1.15, tw, 5.75, s_data["card_header"], s_data["bullets"], header_bg=primary, font_pt=s_data.get("font_pt", 10.3))
            _add_rect(slide, ix, 1.15, iw, 5.75, "#FFFFFF", border_hex="#CBD5E1", rounded=True)
            if os.path.exists(s_data["image_path"]):
                slide.shapes.add_picture(s_data["image_path"], PInches(ix + 0.12), PInches(1.28), width=PInches(iw - 0.24))

        elif layout == "table":
            headers = s_data["headers"]
            rows = s_data["rows"]
            widths = s_data.get("widths", [12.68 / len(headers)] * len(headers))
            t_h = 4.95 if s_data.get("bottom_note") else 5.55
            shp_tbl = slide.shapes.add_table(1 + len(rows), len(headers), PInches(0.32), PInches(1.15), PInches(12.68), PInches(t_h))
            tbl = shp_tbl.table
            for j, w_col in enumerate(widths):
                tbl.columns[j].width = PInches(w_col)

            for j, h_text in enumerate(headers):
                cell = tbl.cell(0, j)
                cell.fill.solid()
                cell.fill.fore_color.rgb = _pptx_rgb(primary)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = cell.text_frame.paragraphs[0]
                _set_pptx_para_formatted(p, h_text, size_pt=10.0, color_hex="#FFFFFF", base_bold=True)

            font_tbl = s_data.get("font_pt", 9.4)
            for i, r_vals in enumerate(rows):
                bg_r = "#FFFFFF" if i % 2 == 0 else "#F1F5F9"
                for j, val in enumerate(r_vals):
                    cell = tbl.cell(i + 1, j)
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = _pptx_rgb(bg_r)
                    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                    p = cell.text_frame.paragraphs[0]
                    p.line_spacing = 1.12
                    _set_pptx_para_formatted(p, val, size_pt=font_tbl, color_hex="#1E293B")

            if s_data.get("bottom_note"):
                _add_rect(slide, 0.32, 6.32, 12.68, 0.64, "#ECFDF5", border_hex="#059669", rounded=True)
                _add_textbox(slide, 0.48, 6.40, 12.35, 0.50, [s_data["bottom_note"]], size_pt=10.2, color_hex="#065F46", space_after=0)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    prs.save(out_path)
    return out_path
