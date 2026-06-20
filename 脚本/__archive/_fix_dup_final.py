
import docx, os
from docx.shared import Pt

# Read the cleanbak version (which has the duplicate)
src = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.cleanbak.docx')

# Find the second duplicate Ch014 at para 482
# By checking what comes after the arc段 descriptions, find the exact position
dup_start = -1
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    if i >= 470 and i <= 490 and '第014章' in t:
        dup_start = i
        print(f'Duplicate start at para {i}: {t[:80]}')

# Find where the real Ch024 starts (after the duplicate)
ch024_pos = -1
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    if '第024章' in t:
        ch024_pos = i
        print(f'Real Ch024 at para {i}')
        break

if dup_start > 0 and ch024_pos > dup_start:
    print(f'Removing paras {dup_start} to {ch024_pos-1}')

# Build new doc without duplicate
doc = docx.Document()
s = doc.styles['Normal']; s.font.name = '华文仿宋'; s.font.size = Pt(10.5)
for section in doc.sections:
    section.top_margin = __import__('docx.shared', fromlist=['Emu']).Emu(37*36000)
    section.bottom_margin = __import__('docx.shared', fromlist=['Emu']).Emu(35*36000)
    section.left_margin = __import__('docx.shared', fromlist=['Emu']).Emu(28*36000)
    section.right_margin = __import__('docx.shared', fromlist=['Emu']).Emu(26*36000)

for i, sp in enumerate(src.paragraphs):
    if dup_start > 0 and dup_start <= i < ch024_pos:
        continue  # Skip duplicate section
    p = doc.add_paragraph()
    for run in sp.runs:
        nr = p.add_run(run.text)
        nr.font.name = run.font.name or '华文仿宋'
        nr.font.size = run.font.size or Pt(10.5)
        nr.font.bold = run.font.bold

print(f'Final paragraph count: {len(doc.paragraphs)}')
out = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx'
doc.save(out)
print(f'Saved to {out}')
print(f'Size: {os.path.getsize(out)} bytes')
