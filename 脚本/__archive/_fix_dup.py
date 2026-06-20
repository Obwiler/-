
import docx, os
from docx.shared import Pt

path = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx'
bak = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.cleanbak.docx'
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)

doc = docx.Document(bak)

# Find and fix the duplicate 第014章 before Ch024
dup_idx = -1
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if '第014章' in t and '交叉' in t:
        # Check if this is the duplicate (not the real Ch014)
        # Real Ch014 should have '因果链' followers
        next_text = ''
        if i+1 < len(doc.paragraphs):
            next_text = doc.paragraphs[i+1].text.strip()
        
        if '纽萨顿照会' not in next_text and '因果链' not in next_text:
            dup_idx = i
            print(f'Duplicate Ch014 found at para {i}')
            print(f'  Text: {t[:80]}')

if dup_idx > 0:
    # Check context around dup
    for j in range(max(0,dup_idx-2), min(len(doc.paragraphs), dup_idx+5)):
        t = doc.paragraphs[j].text.strip()
        if t:
            print(f'  Context [{j}]: {t[:80]}')

print(f'Total: {len(doc.paragraphs)}')
