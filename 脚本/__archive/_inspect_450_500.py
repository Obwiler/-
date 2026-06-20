
import docx
doc = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.cleanbak.docx')
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if 450 <= i <= 500:
        if t:
            print(f'{i}: {t[:100]}')
