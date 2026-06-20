import docx, os
from docx.shared import Pt, Emu

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.reorderbak.docx"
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

def cp(sp):
    p = dst.add_paragraph()
    for run in sp.runs:
        nr = p.add_run(run.text)
        nr.font.name = run.font.name or "华文仿宋"
        nr.font.size = run.font.size or Pt(10.5)
        nr.font.bold = run.font.bold
    return p

# Find chapter boundaries
sections = {}
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    for n in range(22, 28):
        if f"第{n:03d}章" in t[:10]:
            sections[n] = i

print("Sections found:")
for n in sorted(sections.keys()):
    print(f"  Ch{n:03d}: para {sections[n]}")

# Find end of Ch027 (start of Ch028)
ch28_start = -1
for i, p in enumerate(src.paragraphs):
    if "第028章" in p.text.strip()[:10] and i > sections[27]:
        ch28_start = i
        break
print(f"Ch028 starts at: {ch28_start}")

# Determine ranges
ch021_end = sections[22]  # Ch022 starts here
ch022_end = sections[23]  # Ch023 starts here
ch023_end = sections[24]  # Ch024 starts here
ch024_end = sections[25]  # Ch025 starts here
ch025_end = sections[26]  # Ch026 starts here
ch026_end = sections[27]  # Ch027 starts here
ch027_end = ch28_start     # Ch028 starts here

print(f"Ch021: 0-{ch021_end-1}")
print(f"Ch024(pre-summit): {ch023_end}-{ch024_end-1}")
print(f"Ch022(summit): {ch021_end}-{ch022_end-1}")
print(f"Ch023(王志强): {ch022_end}-{ch023_end-1}")
print(f"Ch025(livestream): {ch024_end}-{ch025_end-1}")
print(f"Ch026(day2): {ch025_end}-{ch026_end-1}")
print(f"Ch027(day3): {ch026_end}-{ch027_end-1}")

# Copy 0 to start of Ch022
for i in range(0, ch021_end):
    cp(src.paragraphs[i])

# Insert Ch024 (pre-summit) - should come before summit
for i in range(ch023_end, ch024_end):
    cp(src.paragraphs[i])

# Then Ch022 (summit opening)
for i in range(ch021_end, ch022_end):
    cp(src.paragraphs[i])

# Then Ch023 (王志强 concurrent)
for i in range(ch022_end, ch023_end):
    cp(src.paragraphs[i])

# Then Ch025 (livestream concurrent)
for i in range(ch024_end, ch025_end):
    cp(src.paragraphs[i])

# Then Ch026 (day 2)
for i in range(ch025_end, ch026_end):
    cp(src.paragraphs[i])

# Then Ch027 (day 3)
for i in range(ch026_end, ch027_end):
    cp(src.paragraphs[i])

# Copy Ch028 onwards
for i in range(ch28_start, len(src.paragraphs)):
    cp(src.paragraphs[i])

# Verify
chs = []
for p in dst.paragraphs:
    t = p.text.strip()
    for n in range(1, 53):
        ch = f"第{n:03d}章"
        if t.startswith(ch) and "\u2605" in t:
            chs.append((p.text.strip()[:55], None))
            break

found_names = {}
for p in dst.paragraphs:
    t = p.text.strip()
    for n in range(22, 28):
        ch = f"第{n:03d}章"
        if t.startswith(ch) and "\u2605" in t:
            quote = t[t.find("\u201c"):t.find("\u201d")+1] if "\u201c" in t else "(?)"
            found_names[n] = (quote, t)

for n in sorted(found_names.keys()):
    q, t = found_names[n]
    print(f"  Ch{n:02d}: {q}")

dst.save(path)
print(f"Saved: {len(dst.paragraphs)} paras, {os.path.getsize(path)} bytes")