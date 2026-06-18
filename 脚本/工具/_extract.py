import zipfile, xml.etree.ElementTree as ET, os

def extract(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    tree = ET.fromstring(xml)
    paras = []
    for p in tree.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
        texts = []
        for t in p.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
            if t.text: texts.append(t.text)
        if texts: paras.append("".join(texts))
    return "\n".join(paras)

base = r"E:\ZhuoMian\奥贝维勒"
files = [
    ("04_世界观与势力.docx", "设定"),
    ("01_人物档案.docx", "设定"),
]
for name, sub in files:
    path = os.path.join(base, sub, name)
    print(f"=== {name} ===")
    try:
        text = extract(path)
        print(text[:12000])
    except Exception as e:
        print(f"Error: {e}")
    print("=== END ===\n")
