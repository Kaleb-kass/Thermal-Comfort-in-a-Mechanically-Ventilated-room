# -*- coding: utf-8 -*-
"""Builds the report in all formats from the text modules c1 ... c7 (python3 build.py)."""
import os
import shutil
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)

import rep_lib
from rep_lib import *

for m in ("c1_front", "c2_intro_theory", "c3_methods", "c4_vv", "c5_results", "c6_discussion", "c7_end"):
    __import__(m)
number_doc()
check_glyphs()

OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)
BASE = "Office_CFD_airflow_energy_comfort_report"

targets = sys.argv[1:] or ["pdf", "html", "docx", "tex", "md"]
if "pdf" in targets:
    build_pdf(os.path.join(OUT, BASE + ".pdf")); print("pdf done")
USED = None


def used_figures():
    global USED
    if USED is None: USED = sorted({b["file"] for b in rep_lib.DOC if b["kind"] == "fig"})
    return USED


def copy_figures(dest):
    os.makedirs(os.path.join(dest, "figures"), exist_ok=True)
    for f in used_figures(): shutil.copy2(os.path.join(HERE, "figures", f), os.path.join(dest, "figures", f))


if "html" in targets or "docx" in targets:
    build_html(os.path.join(OUT, BASE + ".html")); copy_figures(OUT); print("html done")
if "docx" in targets:
    wd = os.path.join(OUT, "word"); os.makedirs(wd, exist_ok=True)
    build_html(os.path.join(wd, BASE + ".html"), for_word=True); copy_figures(wd)
    r = subprocess.run(["soffice", "--headless", "--infilter=HTML (StarWriter)", "--convert-to", "docx:MS Word 2007 XML", "--outdir", OUT, os.path.join(wd, BASE + ".html")], capture_output=True, text=True, timeout=600)
    print("docx:", r.stdout.strip() or r.stderr.strip())
if "tex" in targets:
    tex = os.path.join(OUT, BASE + ".tex")
    build_tex(tex)
    problems = lint_tex(tex)
    print("tex lint:", problems)
    used = sorted({b["file"] for b in rep_lib.DOC if b["kind"] == "fig"})
    with zipfile.ZipFile(os.path.join(OUT, BASE + "_latex.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        z.write(tex, BASE + ".tex")
        for f in used: z.write(os.path.join(HERE, "figures", f), "figures/" + f)
    print("latex zip with", len(used), "figures")
if "md" in targets:
    build_md(os.path.join(OUT, BASE + ".md")); print("md done")
