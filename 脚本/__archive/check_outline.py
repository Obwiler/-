from docx import Document
doc = Document("E:/ZhuoMian/奥贝维勒/设定/02_大纲章纲.docx")
paras = [p.text for p in doc.paragraphs]
print("Total paragraphs:", len(paras))
for idx in [27, 59, 90, 183, 447]:
    if idx < len(paras):
        txt = paras[idx].text
        print("Para", idx, "(" + str(len(txt)) + " chars): ..." + txt[-80:])