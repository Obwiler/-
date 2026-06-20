import docx
from docx.shared import Pt, Emu

src = docx.Document(r"E:\ZhuoMian\奥贝维勒\存档\02_大纲章纲_pre_reform.docx")
doc = docx.Document()
s = doc.styles["Normal"]
s.font.name = "华文仿宋"
s.font.size = Pt(10.5)
for sec in doc.sections:
    sec.top_margin = Emu(37 * 36000)
    sec.bottom_margin = Emu(35 * 36000)
    sec.left_margin = Emu(28 * 36000)
    sec.right_margin = Emu(26 * 36000)

def ap(t, fn="华文仿宋", fs=10.5, b=False):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.font.name = fn
    r.font.size = Pt(fs)
    r.font.bold = b
    return p

def h2(t): return ap(t, "黑体", 14, True)
def h3(t): return ap(t, "黑体", 14, True)
def bd(t): return ap(t, "华文仿宋", 10.5)

raw = src.paragraphs[0].text
lines = raw.splitlines()

ap("第一卷 边缘之间", "黑体", 16, True)
capture = False

for line in lines:
    t = line.strip()
    if not t:
        continue
    if t.startswith("弧段一"):
        capture = True
        bd(t)
        continue
    if "弧段二" in t:
        break
    if capture:
        if t.startswith("主线") or t.startswith("支线"):
            bd(t)
        elif t.startswith("第") and "章" in t[:6]:
            t2 = t.replace("\u300c", "\u201c").replace("\u300d", "\u201d")
            h2(t2)
        elif t.startswith("节"):
            h3(t)
        elif t.startswith("记忆点"):
            bd(t)
        elif t:
            bd(t)

print(f"Phase 1 done: {len(doc.paragraphs)} paras")
doc.save(r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx")
print("Saved")
