import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def insert_after(doc, idx, text):
    new_p = OxmlElement("w:p")
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    new_p.append(r)
    doc.paragraphs[idx]._element.addnext(new_p)

# ===== 1. Add 辰夏 history + 宗历 to 00_设定总纲 =====
path = "E:/ZuoMian/奥贝维勒/设定/00_设定总纲.docx"
doc = docx.Document(path)

# Find 第五章 纪年法 section
for i,p in enumerate(doc.paragraphs):
    if p.text and "文历的前身" in p.text:
        # Add 宗历 reference after the current 文历 paragraph
        # Insert 宗历 info before the joint line
        for j in range(i, len(doc.paragraphs)):
            if doc.paragraphs[j].text and "文历元年与联合体成立年对齐" in doc.paragraphs[j].text:
                texts = [
                    "",
                    "辰夏在文历推行前使用的官方纪年法是「宗历」（宗家本历）。宗历以月相周期为基础，配合天干地支纪年体系，延续使用超过三千年。文历成为国际标准后，宗历在辰夏境内仍保留于传统节日、农事安排和礼仪场合——正文中不标注具体宗历日期，仅在需要传统时间感时使用「宗历X月」作为背景提示。",
                ]
                for t in reversed(texts):
                    insert_after(doc, j, t)
                print("Added 宗历 reference")
                break
        break

# Find 辰夏 大调整 section and add full history
for i,p in enumerate(doc.paragraphs):
    if p.text and "大调整结束后" in p.text:
        # Before this paragraph, insert 辰夏 modern history
        texts = [
            "",
            "辰夏现代政治体制的成型经历了三个关键阶段：第一阶段是建国初期的制度奠基期，确立了以辰夏民主建国联盟为领导核心的人民代表会议制度；第二阶段是大调整时期的社会重组，这一时期的官方名称不在正文中出现；第三阶段是重建期的改革开放，辰夏从封闭走向开放，经济快速增长，同时重新建立了与外部的学术和贸易联系。",
            "",
            "当代辰夏的最高权力机构是辰夏国家委员会，下设各职能部门。国家安全委员会在处理边缘行者事务中拥有跨部门协调权限——国家生物安全委员会（NBSC）的威胁评估、安界基金会的追踪执行、基因边界政策研究所的法律框架研究均归属其协调范围。",
            "",
            "辰夏的司法体系在边缘行者相关案件中面临的结构性困境在于：现行法律对混血种的定义框架成型于临界点爆发之后，但临界点爆发后基因激活浓度的持续上升意味着每一年都有新的法律盲区出现。立法速度永远追不上生物学变化速度——这不是制度的缺陷，是所有制度在这个问题上的共性。",
            "",
            "辰夏对边缘行者的核心策略是等级体制——法理平等但实质层级化管理。这一策略的执行主体是国家生物安全委员会，其合法性建立在「集体假说」的理论基础之上。辰夏内部三派（右派/中间派/左派）的分歧在于执行力度和时限，而非对等级体制本身的质疑。",
        ]
        for t in reversed(texts):
            insert_after(doc, i-1, t)
        print("Added 辰夏 modern history")
        break

doc.save(path)
print("00_设定总纲 done")
