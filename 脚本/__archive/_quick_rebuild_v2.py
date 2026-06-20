
import docx
from docx.shared import Pt, Emu

path = r'E:\ZhuoMian\奥贝维勒\设定_大纲章纲.docx'
doc = docx.Document()
s = doc.styles['Normal']
s.font.name = '华文仿宋'
s.font.size = Pt(10.5)
for sec in doc.sections:
    sec.top_margin = Emu(37*36000)
    sec.bottom_margin = Emu(35*36000)
    sec.left_margin = Emu(28*36000)
    sec.right_margin = Emu(26*36000)

def ap(t, fn='华文仿宋', fs=10.5, b=False):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.font.name = fn; r.font.size = Pt(fs); r.font.bold = b
    return p

def h1(t): return ap(t, '黑体', 16, True)
def h2(t): return ap(t, '黑体', 14, True)
def h3(t): return ap(t, '黑体', 14, True)
def bd(t): return ap(t, '华文仿宋', 10.5)

h1('\u7b2c\u4e00\u5377 \u8fb9\u7f18\u4e4b\u95f4')

# Use the pre-reform content as base
pre = docx.Document(r'E:\ZhuoMian\奥贝维勒\存档_大纲章纲_pre_reform.docx')
raw = pre.paragraphs[0].text

for line in raw.split('\n'):
    t = line.strip()
    if not t:
        continue
    if t.startswith('\u7b2c') and '\u7ae0' in t[:6]:
        t2 = t.replace('\u300c', '\u201c').replace('\u300d', '\u201d')
        h2(t2)
    elif t.startswith('\u8282'):
        h3(t)
    elif t.startswith('\u5f27\u6bb5') or t.startswith('\u4e3b\u7ebf') or t.startswith('\u652f\u7ebf') or t.startswith('\u5168\u5377'):
        bd(t)
    elif t.startswith('\u524d\u56e0') or t.startswith('\u8fc7\u7a0b') or t.startswith('\u52a8\u673a') or t.startswith('\u540e\u679c') or t.startswith('\u5f71\u54cd'):
        bd(t)
    elif t.startswith('\u8bb0\u5fc6\u70b9'):
        bd(t)
    else:
        bd(t)

doc.save(path)
print(f'Done: {len(doc.paragraphs)} paras')
