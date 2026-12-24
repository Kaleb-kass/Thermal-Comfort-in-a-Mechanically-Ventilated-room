# -*- coding: utf-8 -*-
"""Builds the compact (about 15 pages) version: python3 -B build_compact.py"""
import os, sys, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import rep_lib
from rep_lib import *
class _L(dict):
    def __missing__(self, k): return ("", "the full report")
import compact
rep_lib.STRICT = False
number_doc(); check_glyphs()
OUT = os.path.join(HERE, "output"); BASE = "Office_CFD_report_compact"
build_pdf(os.path.join(OUT, BASE + ".pdf")); print("pdf done")
