# -*- coding: utf-8 -*-
# Clean rebuild of outline from scraped text
import docx
from docx import Document
from docx.shared import Pt

doc = Document()

def T(text, bold=False, size=11):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold

# Read the scraped content from backup
import re
lines = open("E:/ZhuoMian/奥贝维勒/脚本/_outline_snapshot.txt", "r", encoding="utf-8").readlines()

# Parse: each line is "idx:text"
texts = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    idx, _, content = line.partition(":")
    if content:
        texts.append(content)

# Write clean structure
# Title
T("《奥贝维勒》第一卷「边缘之间」完整大纲", True, 16)
T("")
T("全卷五弧段五十二章。每节一个故事梗概。零破折号零AI腔零字母代号。")
T("")

# Arc 1 header
T("弧段一：猎杀工具（001-009）", True, 13)
T("")

# Process sequentially, looking for chapter/arc/section patterns
in_arc1 = False
for text in texts:
    if text.startswith("弧段一"):
        in_arc1 = True
        continue
    
    if text.startswith("弧段"):
        # New arc
        T(text, True, 13)
        T("")
        continue
    
    is_chapter = bool(re.match(r"第\d+章", text))
    is_section = bool(re.match(r"节[一二三四]", text))
    
    if is_chapter:
        T(text, True, 12)
        T("")
    elif is_section:
        T(text, True, 11)
    else:
        T(text)
        T("")

doc.save("E:/ZhuoMian/奥贝维勒/设定/02_大纲章纲.docx")
print("Done")