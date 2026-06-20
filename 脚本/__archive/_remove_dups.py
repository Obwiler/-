import docx, os
from docx.shared import Pt, Emu

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.dupfix.docx"
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)

src = docx.Document(bak)

dst = docx.Document()
s = dst.styles["Normal"]
s.font.name = "华文仿宋"
s.font.size = Pt(10.5)
for sec in dst.sections:
    sec.top_margin = Emu(37*36000)
    sec.bottom_margin = Emu(35*36000)
    sec.left_margin = Emu(28*36000)
    sec.right_margin = Emu(26*36000)

print(f"Source: {len(src.paragraphs)} paras")
print("Removing duplicate Ch019-Ch021 at paras 501-559...")

for i, sp in enumerate(src.paragraphs):
    if 501 <= i < 560:
        continue  # Skip duplicate section
    p = dst.add_paragraph()
    for run in sp.runs:
        nr = p.add_run(run.text)
        nr.font.name = run.font.name or "华文仿宋"
        nr.font.size = run.font.size or Pt(10.5)
        nr.font.bold = run.font.bold

# Verify
chs = set()
for p in dst.paragraphs:
    t = p.text.strip()
    for n in range(1, 53):
        ch = f"第{n:03d}章"
        if t.startswith(ch) and "\u2605" in t:
            chs.add(n)
            break
missing = [c for c in range(1,53) if c not in chs]
print(f"Chapters: {len(chs)}, Missing: {missing}")
print(f"Final paras: {len(dst.paragraphs)}")

dst.save(path)
print(f"Saved: {os.path.getsize(path)} bytes")