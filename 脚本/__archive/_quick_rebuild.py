import docx
from docx.shared import Pt, Emu

doc = docx.Document()
s = doc.styles["Normal"]
s.font.name = "华文仿宋"
s.font.size = Pt(10.5)
for sec in doc.sections:
    sec.top_margin = Emu(37*36000)
    sec.bottom_margin = Emu(35*36000)
    sec.left_margin = Emu(28*36000)
    sec.right_margin = Emu(26*36000)

def ap(t, fn="华文仿宋", fs=10.5, b=False):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.font.name = fn; r.font.size = Pt(fs); r.font.bold = b
    return p
def h2(t): return ap(t, "黑体", 14, True)
def h3(t): return ap(t, "黑体", 14, True)
def bd(t): return ap(t, "华文仿宋", 10.5)

print("Building outline from scratch...")

h1 = lambda t: ap(t, "黑体", 16, True)

h1("第一卷 边缘之间")
bd("全卷五弧段五十二章。每段一个故事梗概，前因后果影响动机完整。零破折号零AI腔零字母代号。非因果关系的事件不写，无后果的行动不写。")

# === Ch001 ===
h2("第001章\u201c风卷残云\u201d\u2605\u2605\u2605\u2605（4节约18000字）")
bd("\u3010因果链\u3011机房取模块\u2192基石文件浮现\u2192认知裂缝出现。第一章同时完成能力展示、悬念铺设、情感锚定。")
h3("节一：暴露（锚定4500字）")
bd("前因：郑建国通过非正式渠道给了一个抹去来源的任务。目标数据模块被转移到辰夏境内一座私人安保公司的隔离机��。简报参数显示这是标准数据回收，但参数在时间和路径上都存在冗余信息。周维安的通信频段在简报中被标注为已协调，但这个标注本身是异常的\u2014\u2014正常情况下协调频段的操作不会出现在任务简报里。")
bd("过程：周维安的通信进入地下室后就被定向压制了。对方知道他们来了但没有开枪，只压制了通信频段。李景宜从呼吸节奏的变化判断他不是被俘而是被监听。对方在等他进入特定区域才动手。李景宜在十秒内评估了建筑振动频率、安保换岗间隔和入口通道的承重参数，决定放弃潜行。正面突破清除了拦截力量后他没有直接进入机房，而是折返救出被压制的周维安，再回头清理机房区域。回收的八块数据模块比简报参数多出一块。多出的模块上贴着一张纸条，写着\u201c王建平。冰箱。\u201d")

doc.save(r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx")
print("Saved test")
