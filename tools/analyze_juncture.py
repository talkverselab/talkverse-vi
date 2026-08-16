# -*- coding: utf-8 -*-
"""(호환용 래퍼) 로컬 영상 분석 → tools/prepare_link.py 로 통합됨.
   python tools/prepare_link.py media/grit_trim.mp4 --title Grit
"""
import sys, os, runpy
sys.argv = [sys.argv[0]] + (sys.argv[1:] or [os.path.join(os.path.dirname(__file__), "..", "media", "grit_trim.mp4")])
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prepare_link.py"), run_name="__main__")
