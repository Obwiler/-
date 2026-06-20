
import docx
doc = docx.Document(r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.cleanbak.docx')
# Find the duplicate Ch014
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if '第014章' in t:
        # Check surrounding paragraphs
        context = []
        for j in range(max(0,i-1), min(len(doc.paragraphs), i+5)):
            ct = doc.paragraphs[j].text.strip()
            if ct: context.append((j, ct[:100]))
        print(f'Ch014 at para {i}:')
        for j, ct in context:
            print(f'  [{j}] {ct}')
        print('---')
