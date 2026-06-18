from docx import Document

doc = Document(r'e:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx')

# Search the FULL text for specific character names
full = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t:
        full.append((i, t))

targets = ['克劳福德','贝特朗','周明远','顾峰','赤隼']

for target in targets:
    print(f'\n=== 搜索 "{target}" ===')
    for idx, text in full:
        if target in text:
            # Show surrounding context
            pos = text.find(target)
            start = max(0, pos-20)
            end = min(len(text), pos+100)
            # Get chapter context
            ch_info = "???"
            for ci in range(max(0, idx-10), idx):
                for cn in range(1, 53):
                    if f'第{cn:03d}章' in full[ci][1]:
                        ch_info = f'Ch{cn:03d}'
                        break
                if ch_info != "???":
                    break
            print(f'  P{idx} [{ch_info}]: ...{text[start:end]}...')
