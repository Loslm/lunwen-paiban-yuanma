#!/usr/bin/env python3
"""课程论文生成入口 —— 改好 config.py 和 content.md 后直接跑这个文件"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from paper_engine import build_paper  # noqa: E402

import config  # noqa: E402

PAPER_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_MD = os.path.join(PAPER_DIR, 'content.md')
OUTPUT = os.path.join(PAPER_DIR, '课程论文.docx')

if __name__ == '__main__':
    cfg = config.get_config()
    build_paper(cfg, CONTENT_MD, OUTPUT)
    print(f'\n完成：{OUTPUT}')