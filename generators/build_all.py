# -*- coding: utf-8 -*-
"""
Master Builder: Regenerates all 12 high-DPI charts and all 8 DOCX/PPTX deliverables
for both Option A (VivaVerify AI) and Option B (SkillForge AI) for Team AetherVN.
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


def main():
    print("[1/3] Generating 12 visual charts & architecture diagrams (300 DPI)...")
    charts = build_all_charts(ASSETS_DIR)
    print(f"      -> Generated {len(charts)} PNG charts cleanly.")

    print("[2/3] Building Option A (VivaVerify AI - Topic 03 Education) [VI & EN DOCX + PPTX]...")
    files_a = build_option_a(BASE_DIR, ASSETS_DIR)
    for f in files_a:
        print(f"      -> {f} ({os.path.getsize(f):,} bytes)")

    print("[3/3] Building Option B (SkillForge AI - Topic 01 BFSI) [VI & EN DOCX + PPTX]...")
    files_b = build_option_b(BASE_DIR, ASSETS_DIR)
    for f in files_b:
        print(f"      -> {f} ({os.path.getsize(f):,} bytes)")

    print("ALL_8_DELIVERABLES_READY")


if __name__ == "__main__":
    main()
