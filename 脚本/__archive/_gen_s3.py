import docx, re
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FN = "方正仿宋_GB2312"
HT = "黑体"

def sf(run, fn, fs, b=False):
    run.font.name = fn
    run.font.size = Pt(fs)
    run.font.bold = b
    rPr = run._element.get_or_add_rPr()
    rF = rPr.find(qn("w:rFonts"))
    if rF is None:
        rF = OxmlElement("w:rFonts")
        rPr.insert(0, rF)
    rF.set(qn("w:eastAsia"), fn)
    rF.set(qn("w:ascii"), fn)
    rF.set(qn("w:hAnsi"), fn)

def pf(p, a=None, i=None, s=None):
    f = p.paragraph_format
    if a:
        f.alignment = a
    if i is not None:
        f.first_line_indent = i
    if s:
        f.line_spacing = s
    f.space_before = Pt(0)
    f.space_after = Pt(0)

doc = docx.Document()
sec = doc.sections[0]
sec.top_margin = Cm(3.7)
sec.bottom_margin = Cm(3.5)
sec.left_margin = Cm(2.8)
sec.right_margin = Cm(2.6)

p = doc.add_paragraph()
pf(p, a=WD_ALIGN_PARAGRAPH.CENTER)
r = p.add_run("第一章 风卷残云")
sf(r, HT, 16, True)

p = doc.add_paragraph()
pf(p, a=WD_ALIGN_PARAGRAPH.CENTER)
r = p.add_run("节三 余波")
sf(r, HT, 14, True)

p = doc.add_paragraph()
pf(p)

lines = []
lines.append("郑建国在基地三楼的办公室里等着。")
lines.append("")
lines.append("办公桌上摆着七块模块，排成一列。郑建国没有看那些模块。他侧对着桌子坐着。李景宜进来之后汇报了任务。标准格式。没有提到第八块模块。没有提到基石。没有提到纸条。")
lines.append("")
lines.append("郑建国听完之后沉默了一段时间。不长，但足以让人注意到。他让李景宜先出去，说让周维安进来。")
lines.append("")
lines.append("走廊里。李景宜站在门边靠墙。办公室里郑建国的提问很具体。解码流程的每一步。加密的密钥入口怎么找到的。校验有没有异常。每个问题都精准。")
lines.append("")
lines.append("周维安全程用技术术语回答。语速比日常慢一些但不是犹豫。他在确认每一个用词都精确。提到协议库时说的是我加载了外部协议库。外部两个字说得很平。")
lines.append("")
lines.append("郑建国没有追问来源。问完之后他合上文件夹说了句你的工作很好。语调比平常低了半度。周维安说了声谢谢队长，语气和平时一样。他出去时关门动作很轻。")
lines.append("")
lines.append("走廊里。两人一前一后下楼。走到拐角时周维安用正常音量说了一句：他问得太细了。李景宜没有回答。")
lines.append("")
lines.append("回到宿舍。周维安打开设备箱检查设备。解码器外壳有划痕，他摸了摸确认不影响散热。焊枪接口松了，他用螺丝刀紧了紧。做完这些之后坐在床边拆开一袋压缩饼干。")
lines.append("")
lines.append("他嚼着饼干的时候想了一件事。郑建国没有要求看协议库的加载日志。如果他真的在乎技术细节，他会要日志。他没要。这意味着他关心的不是过程本身，而是过程中有没有出现他不希望出现的东西。")
lines.append("")
lines.append("这条推论想完之后他没有继续想。现在是下班时间。他拿起手机打开灰桥网络的技术论坛。一个帖子在讨论新出的频谱分析仪。他在下面回了一段自己的使用体验，写了几百字。回帖比原帖长。")
lines.append("")
lines.append("李景宜没有回宿舍。他在停车场车里坐着。拿出那块多出来的模块接上终端读属性页面。文件创建时间比任务简报早了几周。最后修改时间在任务简报发出之后几小时内。")
lines.append("")
lines.append("王建平更新过它。一个在追踪名单上的人，在被找到之前的最后几小时里打开文件做了修改。他不是在被动等待。")
lines.append("")
lines.append("李景宜把模块收起来。他下车锁门的时候看了左手腕内侧那道浅金色印记。还在。颜色比昨晚浅了一些。")
lines.append("")
lines.append("半夜。备用频道的灯亮了。消息来自周维安建的自动化监控程序。程序在灰桥上捕获到检索记录。关键词包括基石文件名中的部分字段。")
lines.append("")
lines.append("郑建国开始查了。")
lines.append("")
lines.append("李景宜读完消息删除缓存。没有回复。")
lines.append("")
lines.append("第二天早上。食堂。李景宜端着餐盘坐下。周维安已经在那边了。他面前放着一个煎蛋一碗粥。他抬头看了一眼李景宜然后开始说话。说食堂今天的煎蛋比平时老了一点但还行。说昨晚论坛上有人跟他杠起来了。说了好几分钟。直到煎蛋吃完。")
lines.append("")
lines.append("李景宜在对面喝粥。他不确定周维安说这些是什么意思。可能是说消息收到了处理掉了不用再提。也可能是单纯想聊煎蛋。李景宜分不清。他没有继续想。")
lines.append("")
lines.append("周维安端走盘子说了一句下午见。李景宜喝完粥。任务终端上弹出新推送。目标名称王建平。任务类型回收。备注栏写着活着带回。他关掉屏幕走向停车场。")
lines.append("")
lines.append("车子启动时周维安已经在副驾驶座上了。他正在检查设备箱的搭扣。嘴里含含糊糊地念叨着什么。语气像还在想那台机器。")

for line in lines:
    if not line:
        p = doc.add_paragraph()
        pf(p)
        continue
    p = doc.add_paragraph()
    pf(p, i=Pt(21), s=Pt(15.6))
    r = p.add_run(line)
    sf(r, FN, 10.5)

p = doc.add_paragraph()
pf(p)
p = doc.add_paragraph()
pf(p, i=Pt(21), s=Pt(15.6))
r = p.add_run("备注：本节完成郑建国询问周维安及暗查启动、王建平任务前更新基石文件的时间戳发现、周维安下班后话痨属性展示与工作状态的对比。")
sf(r, FN, 9)

out = r"E:\ZhuoMian\奥贝维勒\正文\第1卷_边缘之间\第001章_节三_余波.docx"
doc.save(out)
body = "\n".join(lines)
ch = len(re.findall(r"[\u4e00-\u9fff]", body))
print("Chinese chars:", ch)
print("Done")
