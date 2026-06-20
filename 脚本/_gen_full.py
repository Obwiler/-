# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt
doc = Document()
def add_p(t,b=False,s=11):
 p=doc.add_paragraph()
 r=p.add_run(t)
 r.font.size=Pt(s)
 r.bold=b
add_p(" test\,True,16)
doc.save(\E:/ZhuoMian/奥贝维勒/设定/02_大纲章纲.docx\)
print(\ok\)
