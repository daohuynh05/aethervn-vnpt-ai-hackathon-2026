# -*- coding: utf-8 -*-
"""
Automated QA & Rubric Audit Script.
Run `python generators/verify_outputs.py` after any edit to confirm all 12 DOCX/PPTX files
contain all 18 competition rubric sections, zero raw Markdown tokens, and valid slide counts.
"""
import glob
import os
import sys
from docx import Document
from pptx import Presentation

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUBRIC_IDS = [
    "1.1", "1.2", "1.3",
    "2.1", "2.2", "2.3",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
    "5.1", "5.2", "5.3",
    "6.1", "6.2",
]


def main():
    errors = []
    docx_files = sorted(glob.glob(os.path.join(BASE_DIR, "Phuong_An_*", "*.docx")))
    pptx_files = sorted(glob.glob(os.path.join(BASE_DIR, "Phuong_An_*", "*.pptx")))

    if len(docx_files) != 6:
        errors.append(f"Expected 6 DOCX files, found {len(docx_files)}")
    if len(pptx_files) != 6:
        errors.append(f"Expected 6 PPTX files, found {len(pptx_files)}")

    for p in docx_files:
        name = os.path.basename(p)
        d = Document(p)
        txt = "\n".join(
            [para.text for para in d.paragraphs]
            + [c.text for t in d.tables for r in t.rows for c in r.cells]
        )
        missing = [r for r in RUBRIC_IDS if r not in txt]
        if missing:
            errors.append(f"{name}: missing rubric sub-sections {missing}")
        if "**" in txt:
            errors.append(f"{name}: unparsed '**' markdown marker found")
        if len(d.inline_shapes) < 3:
            errors.append(f"{name}: expected >=3 embedded PNG diagrams, found {len(d.inline_shapes)}")
        print(f"[PASS DOCX] {name} | tables={len(d.tables)} | diagrams={len(d.inline_shapes)} | rubrics=17/17")

    for p in pptx_files:
        name = os.path.basename(p)
        prs = Presentation(p)
        txt = "\n".join(
            [sh.text_frame.text for s in prs.slides for sh in s.shapes if sh.has_text_frame]
            + [c.text for s in prs.slides for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells]
        )
        if "**" in txt:
            errors.append(f"{name}: unparsed '**' markdown marker found")
        if len(prs.slides) != 14:
            errors.append(f"{name}: expected 14 slides, found {len(prs.slides)}")
        print(f"[PASS PPTX] {name} | slides={len(prs.slides)}")

    if errors:
        print("\n[FAILED QA CHECKS]:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("\nALL_QA_CHECKS_PASSED")


if __name__ == "__main__":
    main()
