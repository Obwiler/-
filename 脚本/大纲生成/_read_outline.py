import zipfile, xml.etree.ElementTree as ET, os, sys

# Read existing outline to understand the format used
base = r"E:\ZhuoMian\奥贝维勒"
path = os.path.join(base, "设定", "02_大纲章纲.docx")

# Extract text to understand current structure
with zipfile.ZipFile(path) as z:
    xml = z.read("word/document.xml")
tree = ET.fromstring(xml)
paras = []
for p in tree.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
    texts = []
    for t in p.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
        if t.text: texts.append(t.text)
    if texts: paras.append("".join(texts))
text = "\n".join(paras)
print(text[:3000])
print(f"\n--- Total chars: {len(text)} ---")
