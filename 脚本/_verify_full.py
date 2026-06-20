
import docx
doc = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx')
chapters = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if '\u7b2c' in t[:5]:
        ch_idx = t.find('\u7ae0')
        if ch_idx > 0 and ch_idx < 8:
            chapters.append((i, t[:65]))
print(f'Chapters: {len(chapters)}')
for n, (i, t) in enumerate(chapters):
    # Cross-reference: check if the chapter ID matches expected sequence
    print(f'  {n+1}. {t}')
