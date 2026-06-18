# Part 2 of outline generation - Ch013-033
from docx import Document
from docx.shared import Pt
OUT = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
doc = Document(OUT)
def add_p(t,b=False,s=11):
    p=doc.add_paragraph();r=p.add_run(t);r.font.size=Pt(s);r.bold=b
def clean(t):
    return t.replace("——","。")
def ch(name,stars,secs):
    ss=chr(9733)*stars;tw=sum(x[1] for x in secs)
    add_p(f"{name} {ss}（{len(secs)}节，约{tw}字）",True,13);add_p("")
    for ti,w,ns in secs:
        add_p(f"{ti}（锚定{w}字，{len(ns)}节点）",True,11)
        for n in ns: add_p(clean(n))
        add_p("")
    add_p("")

# Ch013-033 data omitted for brevity - will be in part 3
print("part2 placeholder")
doc.save(OUT)
