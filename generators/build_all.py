# -*- coding: utf-8 -*-
"""
Master Builder: Regenerates all charts and all 12 DOCX/PPTX deliverables for Option A (VivaVerify AI),
Option B (SkillForge AI) and Option C (Living Credit File) for Team AetherVN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(HERE)
ASSETS_DIR = os.path.join(HERE, "assets")
sys.path.insert(0, HERE)

from chart_builder import build_all_charts
from build_option_a import build_option_a
from build_option_b import build_option_b
from build_option_c import build_option_c


def main():
    print("[1/4] Generating 12 visual charts & architecture diagrams (300 DPI)...")
    charts = build_all_charts(ASSETS_DIR)
    print(f"      -> Generated {len(charts)} PNG charts cleanly.")

    print("[2/4] Building Option A (VivaVerify AI - Topic 03 Education) [VI & EN DOCX + PPTX]...")
    files_a = build_option_a(BASE_DIR, ASSETS_DIR)
    for f in files_a:
        print(f"      -> {f} ({os.path.getsize(f):,} bytes)")

    print("[3/4] Building Option B (SkillForge AI - Topic 01 BFSI) [VI & EN DOCX + PPTX]...")
    files_b = build_option_b(BASE_DIR, ASSETS_DIR)
    for f in files_b:
        print(f"      -> {f} ({os.path.getsize(f):,} bytes)")

    print("[4/4] Building Option C (Living Credit File - Topic 01 BFSI) [VI & EN DOCX + PPTX]...")
    for f in build_option_c(BASE_DIR, ASSETS_DIR):
        print(f"      -> {f} ({os.path.getsize(f):,} bytes)")

    print("ALL_12_DELIVERABLES_READY")


if __name__ == "__main__":
    main()
