import docx, os
from docx.shared import Pt, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH

path = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx'
bak = r'E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.lastfixbak.docx'
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)

doc = docx.Document(bak)
src = docx.Document(bak)

def cp(sp, dst):
    p = dst.add_paragraph()
    for run in sp.runs:
        nr = p.add_run(run.text)
        nr.font.name = run.font.name or "华文仿宋"
        nr.font.size = run.font.size or Pt(10.5)
        nr.font.bold = run.font.bold
    return p

dst = docx.Document()
s = dst.styles["Normal"]
s.font.name = "华文仿宋"
s.font.size = Pt(10.5)
for sec in dst.sections:
    sec.top_margin = Emu(37*36000)
    sec.bottom_margin = Emu(35*36000)
    sec.left_margin = Emu(28*36000)
    sec.right_margin = Emu(26*36000)

print(f"Source paras: {len(src.paragraphs)}")

# Copy paras 0-464 (correct content through Ch021 end)
for i in range(0, 465):
    cp(src.paragraphs[i], dst)

# Add arc descriptions
arc_texts = [
    "弧段三：建国峰会（第022-033章）",
    "主线：李景宜进入沙勒姆。峰会三天内完成建国辩论和决议。归零行动在第三天执行。建国宣言在湮灭脉冲后宣布。王秋抵达沙勒姆并在峰会后正式拜师。",
    "支线：联合指挥部内部路线分歧表面化、血缘社直播链全程记录、中枢教会的观察和立场声明、各国代表的立场博弈、王志强在沙勒姆外围的观测和分析。",
    "弧段四：湮灭与回应（第034-043章）",
    "主线：归零脉冲后的技术复盘和压制器芯片加速研发。国际社会反应分化。王秋训练跨越四季。李景宜体内信号融合加速。",
    "支线：赵永祥埋藏证据、沈渡结案、王秋天赋开发、压制器芯片第一次实地测试、聚居区防控体系建立、国际观察员报告推动纽萨顿政策调整。",
    "弧段五：边缘之间（第044-052章）",
    "主线：压制器芯片首轮部署后出现死亡案例。李景宜与法尔肯的终极对抗。王秋通过考核离开辰夏。李景宜与奥贝维勒建立稳定共存关系。",
    "支线：安德烈地面活动转入暗线、沈渡封存数据、方国栋发现基因活性整体上升、陆静澜闭门会议作结构性判断、王志强教育方案获得批复。",
]
for t in arc_texts:
    p = dst.add_paragraph()
    r = p.add_run(t)
    r.font.name = "华文仿宋"
    r.font.size = Pt(10.5)

# Find Ch023 in source and copy it
ch023_start = -1
ch023_end = -1
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    if "第023章" in t:
        ch023_start = i
    if "第024章" in t and i > ch023_start and ch023_start > 0:
        ch023_end = i
        break

print(f"Ch023: para {ch023_start} to {ch023_end}")
if ch023_start > 0:
    for i in range(ch023_start, ch023_end):
        cp(src.paragraphs[i], dst)

# Copy Ch024 onwards from source (they are after para 500)
for i in range(500, len(src.paragraphs)):
    cp(src.paragraphs[i], dst)

print(f"Final: {len(dst.paragraphs)}")
dst.save(path)
print(f"Saved: {os.path.getsize(path)} bytes")

# Clean up backup
if os.path.exists(bak):
    os.remove(bak)
    print(f"Removed {bak}")