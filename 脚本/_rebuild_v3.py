
import docx, os
from docx.shared import Pt, Emu

base = 'E:/ZhuoMian/奥贝维勒'
pre_path = base + '/存档/02_大纲章纲_pre_reform.docx'
out_path = base + '/设定/02_大纲章纲.docx'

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

pre = docx.Document(pre_path)
raw = pre.paragraphs[0].text

h1('第一卷 边缘之间')

for line in raw.splitlines():
    t = line.strip()
    if not t:
        continue
    if t.startswith('第') and '章' in t[:6]:
        t2 = t.replace('「', '“').replace('」', '”')
        h2(t2)
    elif t.startswith('节'):
        h3(t)
    elif t.startswith('弧段') or t.startswith('主线') or t.startswith('支线') or t.startswith('全卷'):
        bd(t)
    elif t.startswith('前因') or t.startswith('过程') or t.startswith('动机') or t.startswith('后果') or t.startswith('影响'):
        bd(t)
    elif t.startswith('记忆点'):
        bd(t)
    else:
        bd(t)

doc.save(out_path)
print(f'Done: {len(doc.paragraphs)} paras, {os.path.getsize(out_path)} bytes')
