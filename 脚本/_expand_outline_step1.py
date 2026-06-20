
import docx
from docx.shared import Pt, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH

src = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx')
dst = docx.Document()

style_normal = dst.styles['Normal']
style_normal.font.name = '华文仿宋'
style_normal.font.size = Pt(10.5)
style_normal.paragraph_format.space_before = Pt(0)
style_normal.paragraph_format.space_after = Pt(0)

for section in dst.sections:
    section.top_margin = Emu(37 * 36000)
    section.bottom_margin = Emu(35 * 36000)
    section.left_margin = Emu(28 * 36000)
    section.right_margin = Emu(26 * 36000)

add_count = 0
def add_para(text, font_name='华文仿宋', font_size=10.5, bold=False):
    global add_count
    p = dst.add_paragraph()
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    add_count += 1
    return p

def copy_para(src_p):
    p = dst.add_paragraph()
    for run in src_p.runs:
        new_run = p.add_run(run.text)
        fname = run.font.name if run.font.name else '华文仿宋'
        fsize = run.font.size if run.font.size else Pt(10.5)
        new_run.font.name = fname
        new_run.font.size = fsize
        new_run.font.bold = run.font.bold
    return p

copy_count = 0
for i in range(0, 233):
    copy_para(src.paragraphs[i])
    copy_count += 1

for i in range(236, 282):
    copy_para(src.paragraphs[i])
    copy_count += 1

print(f'Copied {copy_count} existing paragraphs')
print(f'Total paragraphs so far: {len(dst.paragraphs)}')
dst.save(r'E:\ZhuoMian\奥贝维勒\脚本\test_outline_partial.docx')
print('Saved successfully')
