
import docx, os
doc = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx')
total = len(doc.paragraphs)
print(f'Total paragraphs: {total}')
chapters = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t.startswith('\u7b2c') and '\u7ae0' in t[:8]:
        chapters.append((i, t[:60]))
print(f'Chapters found: {len(chapters)}')
for n, (i, t) in enumerate(chapters[:5]):
    print(f'  {n+1}. {t}')
print(f'  ...')
for n, (i, t) in enumerate(chapters[-3:]):
    idx = len(chapters) - 3 + n
    print(f'  {idx+1}. {t}')
sz = os.path.getsize(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx')
print(f'File size: {sz} bytes')
