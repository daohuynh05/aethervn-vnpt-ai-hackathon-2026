# -*- coding: utf-8 -*-
"""Formal report layout for proposals: A4, Times New Roman, framed cover, contents, numbered chapters."""
import os
import re
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
TEXT_W = 16.0  # cm: A4 minus 3 cm left and 2 cm right
TXT = {
    "vi": dict(kind="HỒ SƠ ĐỀ XUẤT Ý TƯỞNG", team="Đội thi", members="Thành viên", date="Ngày nộp", toc="MỤC LỤC",
               summary="TÓM TẮT ĐIỀU HÀNH", page="Trang ", table="Bảng"),
    "en": dict(kind="IDEA PROPOSAL", team="Team", members="Members", date="Submission date", toc="TABLE OF CONTENTS",
               summary="EXECUTIVE SUMMARY", page="Page ", table="Table"),
}


def _font(target, size=None, bold=None, italic=None, color=None):
    f = target.font
    f.name = FONT
    if size:
        f.size = Pt(size)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    if color:
        f.color.rgb = RGBColor.from_string(color)
    rpr = target.element.get_or_add_rPr() if hasattr(target.element, "get_or_add_rPr") else target._element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        rf.attrib.pop(qn(a), None)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)


def rich(p, text, **kw):
    """**bold**, *italic*; backticks are dropped."""
    text = text.replace("`", "")
    for part in re.split(r"(\*\*.+?\*\*|(?<![\w*])\*[^*\n]+?\*(?![\w*]))", text):
        if not part:
            continue
        k = dict(kw)
        if part.startswith("**"):
            k["bold"] = True
            for sub in re.split(r"(\*[^*]+\*)", part[2:-2]):
                if sub:
                    k2 = dict(k, italic=True) if sub.startswith("*") else k
                    _font(p.add_run(sub.strip("*") if sub.startswith("*") else sub), **k2)
            continue
        if part.startswith("*") and part.endswith("*") and len(part) > 2:
            part, k["italic"] = part[1:-1], True
        _font(p.add_run(part), **k)
    return p


def _borders(tbl, sz=4):
    tbl._tbl.tblPr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}>' + "".join(
        f'<w:{s} w:val="single" w:sz="{sz}" w:space="0" w:color="000000"/>'
        for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + "</w:tblBorders>"))


def _field(p, code, shown="1", **kw):
    for kind, val in (("begin", None), (None, code), ("separate", None), ("t", shown), ("end", None)):
        r = p.add_run()
        _font(r, **kw)
        if kind == "t":
            r.text = val
        elif kind is None:
            e = OxmlElement("w:instrText")
            e.set(qn("xml:space"), "preserve")
            e.text = val
            r._r.append(e)
        else:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), kind)
            r._r.append(e)


def _para(doc, text="", align=AL.JUSTIFY, before=0, after=6, line=1.3, **kw):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    p.alignment, pf.space_before, pf.space_after, pf.line_spacing = align, Pt(before), Pt(after), line
    if text:
        rich(p, text, **dict(dict(size=12), **kw))
    return p


def _table(doc, headers, rows, widths, header_row=True):
    data = ([headers] if header_row else []) + rows
    t = doc.add_table(rows=len(data), cols=len(data[0]))
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    _borders(t)
    scale = TEXT_W / sum(widths)
    for j, w in enumerate(widths):
        t.columns[j].width = Cm(w * scale)
    for i, row in enumerate(data):
        trpr = t.rows[i]._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        head = header_row and i == 0
        if head:
            trpr.append(OxmlElement("w:tblHeader"))
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Cm(widths[j] * scale)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER if head else WD_ALIGN_VERTICAL.TOP
            if head:
                c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="E7E6E6"/>'))
            for n, ln in enumerate(val.split("\n")):
                p = c.paragraphs[0] if n == 0 else c.add_paragraph()
                p.alignment = AL.CENTER if head else AL.LEFT
                p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2)
                rich(p, ln, size=11, bold=True if head else None)
    _para(doc, after=4, line=1.0)


def render_report_docx(spec, team, out_path):
    lang = spec.get("lang", "vi")
    L = TXT[lang]
    doc = Document()
    _font(doc.styles["Normal"], size=12)
    for name, size, italic, before, after in (("Heading 1", 15, False, 18, 10), ("Heading 2", 13, False, 12, 6), ("Heading 3", 12, True, 10, 5)):
        st = doc.styles[name]
        _font(st, size=size, bold=True, italic=italic, color="000000")
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(before), Pt(after)
        st.paragraph_format.keep_with_next = True

    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(2), Cm(2), Cm(2)

    # cover
    t = doc.add_table(rows=1, cols=1)
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    _borders(t, 12)
    t.rows[0].height = Cm(24.3)
    c = t.cell(0, 0)
    c.width = Cm(TEXT_W)

    def cov(text, size, before=0, first=False, **kw):
        p = c.paragraphs[0] if first else c.add_paragraph()
        p.alignment = AL.CENTER
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(before), Pt(6)
        rich(p, text, size=size, **kw)

    cov("VNPT AI HACKATHON 2026", 16, before=36, first=True, bold=True)
    cov("SOVEREIGN INTELLIGENCE, NOW!", 13, bold=True)
    cov(L["kind"], 14, before=70, bold=True)
    cov(team["track_" + lang], 13)
    cov(spec["title"], 26, before=50, bold=True, color="C00000")
    cov(spec["subtitle"], 14, bold=True)
    cov(spec["topic_badge"], 12, before=14, italic=True)
    cov(f"{L['team']}: {team['team_name']}", 13, before=70, bold=True)
    for m in team["members"]:
        cov(f"**{m['name']}** – {m['role_' + lang].replace(' | ', ', ')}", 12)
    cov(f"{L['date']}: {team['submission_date']}", 12, before=30, italic=True)

    # body section with header and page number
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    s.header.is_linked_to_previous = s.footer.is_linked_to_previous = False
    h = s.header.paragraphs[0]
    h.alignment = AL.RIGHT
    rich(h, f"{spec['title'].title().replace('Ai', 'AI').replace('Skillforge', 'SkillForge')} – VNPT AI Hackathon 2026", size=10, italic=True, color="7F7F7F")
    f = s.footer.paragraphs[0]
    f.alignment = AL.CENTER
    rich(f, L["page"], size=10)
    _field(f, "PAGE", size=10)
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:start"), "1")
    s._sectPr.append(pg)

    # contents: clickable entries without page numbers, so nothing is stale before Word refreshes it
    _para(doc, L["toc"], align=AL.CENTER, after=10, size=15, bold=True)
    heads = [("h1", L["summary"])] + [(b["type"], b["text"]) for b in spec["blocks"] if b["type"] in ("h1", "h2")]
    for i, (lv, text) in enumerate(heads):
        p = _para(doc, align=AL.LEFT, after=3, line=1.15)
        p.paragraph_format.left_indent = Cm(0 if lv == "h1" else 0.8)
        if i == 0:
            for kind in ("begin", None, "separate"):
                r = p.add_run()
                e = OxmlElement("w:fldChar" if kind else "w:instrText")
                if kind:
                    e.set(qn("w:fldCharType"), kind)
                else:
                    e.set(qn("xml:space"), "preserve")
                    e.text = ' TOC \\o "1-2" \\h \\n '
                r._r.append(e)
        a = OxmlElement("w:hyperlink")
        a.set(qn("w:anchor"), f"_Toc{i:04d}")
        p._p.append(a)
        r = p.add_run(text)
        _font(r, size=12, bold=lv == "h1")
        a.append(r._r)
        if i == len(heads) - 1:
            r = p.add_run()
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), "end")
            r._r.append(e)

    count = {"i": 0}

    def heading(text, level):
        p = doc.add_heading(level=level)
        _font(p.add_run(text))
        if level == 1:
            p.paragraph_format.page_break_before = True
        if level < 3:
            i = count["i"]
            count["i"] += 1
            for tag, first in (("w:bookmarkStart", True), ("w:bookmarkEnd", False)):
                e = OxmlElement(tag)
                e.set(qn("w:id"), str(i))
                if first:
                    e.set(qn("w:name"), f"_Toc{i:04d}")
                    p._p.insert(1, e)
                else:
                    p._p.append(e)

    def bullet(text):
        p = _para(doc, align=AL.JUSTIFY, after=4)
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1), Cm(-0.5)
        rich(p, "–  " + text, size=12)

    heading(L["summary"], 1)
    _table(doc, None, [["**%s**" % k, v] for k, v in spec["cover_meta"][2:4]], [4.2, 11.8], header_row=False)
    for line in spec["exec_summary"]:
        _para(doc, line)

    chap, ntab = 0, 0
    captions = list(spec.get("table_captions", []))
    for b in spec["blocks"]:
        k = b["type"]
        if k == "h1":
            chap, ntab = chap + 1, 0
            heading(b["text"], 1)
        elif k in ("h2", "h3"):
            heading(b["text"], int(k[1]))
        elif k == "p":
            _para(doc, b["text"])
        elif k == "bullets":
            for it in b["items"]:
                if re.match(r"\[\d+\] ", it):
                    _para(doc, it, align=AL.LEFT, after=4, line=1.15, size=11)
                else:
                    bullet(it)
        elif k == "callout":
            t = doc.add_table(rows=1, cols=1)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            _borders(t)
            c = t.cell(0, 0)
            rich(c.paragraphs[0], b["title"], size=12, bold=True)
            for ln in b["lines"]:
                p = c.add_paragraph()
                p.alignment = AL.JUSTIFY
                rich(p, ln, size=12, italic=True)
            _para(doc, after=4, line=1.0)
        elif k == "table":
            ntab += 1
            cap = _para(doc, f"{L['table']} {chap}.{ntab}: {captions.pop(0)}", align=AL.CENTER, before=6, after=4, size=11, bold=True)
            cap.paragraph_format.keep_with_next = True
            _table(doc, b["headers"], b["rows"], b["widths"])
        elif k == "image":
            p = _para(doc, align=AL.CENTER, before=6, after=2, line=1.0)
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(b["path"], width=Cm(min(TEXT_W, b.get("width", 6.3) * 2.54)))
            _para(doc, b["caption"], align=AL.CENTER, after=8, size=11, italic=True)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    doc.save(out_path)
    return out_path
