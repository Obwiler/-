
import docx, os
from docx.shared import Pt

path = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx'

# Read file and check for 第022章
doc = docx.Document(path)
found_ch22 = False
found_ch23 = False
pos_ch23 = -1
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if '第022章' in t:
        found_ch22 = True
        print(f'Ch022 found at para {i}')
    if '第023章' in t:
        found_ch23 = True
        pos_ch23 = i
        print(f'Ch023 found at para {i}')
        
print(f'Ch022 present: {found_ch22}')
print(f'Ch023 present: {found_ch23} at para {pos_ch23}')
print(f'Total: {len(doc.paragraphs)}')

if not found_ch22:
    print('\nCh022 is MISSING. Need to insert.')
    print(f'Insert position: before para {pos_ch23}')
