import docx, os
from docx.shared import Pt, Emu

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.ch22bak.docx"
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)

src = docx.Document(bak)

dst = docx.Document()
s = dst.styles["Normal"]
s.font.name = "华文仿宋"
s.font.size = Pt(10.5)
for sec in dst.sections:
    sec.top_margin = Emu(37*36000)
    sec.bottom_margin = Emu(35*36000)
    sec.left_margin = Emu(28*36000)
    sec.right_margin = Emu(26*36000)

def cp(sp):
    p = dst.add_paragraph()
    for run in sp.runs:
        nr = p.add_run(run.text)
        nr.font.name = run.font.name or "华文仿宋"
        nr.font.size = run.font.size or Pt(10.5)
        nr.font.bold = run.font.bold
    return p

def ap(t, fn="华文仿宋", fs=10.5, b=False):
    p = dst.add_paragraph()
    r = p.add_run(t)
    r.font.name = fn; r.font.size = Pt(fs); r.font.bold = b
    return p
def h2(t): return ap(t, "黑体", 14, True)
def h3(t): return ap(t, "黑体", 14, True)
def bd(t): return ap(t, "华文仿宋", 10.5)

# Find arc descriptions position
arc3_start = -1
ch023_start = -1
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    if "\u5f27\u6bb5\u4e09" in t:
        arc3_start = i
    if "第023章" in t:
        ch023_start = i
        break

print(f"Arc3 at: {arc3_start}, Ch023 at: {ch023_start}")

# Copy everything before Ch023
for i in range(0, ch023_start):
    cp(src.paragraphs[i])

# Add Ch022 - 峰会开幕
h2("第022章\u201c峰会\u201d\u2605\u2605\u2605\u2605（4节约15000字）")
bd("\u3010因果链\u3011各方代表抵达沙勒姆\u2192峰会正式开幕\u2192议程首日建国方案讨论\u2192李景宜在场外观察协调。弧段三的启动章。")

h3("节一：抵达（锚定4000字）")
bd("前因：峰会开幕前一天。各方代表通过不同渠道先后抵达沙勒姆。联合指挥部的代表最先到场。加洛林和纽萨顿的代表在同一天内先后落地。安德烈在沙勒姆西南小镇完成中继点设置后向李景宜发了确认信号。")
bd("过程：李景宜在峰会开幕前一天的傍晚在沙勒姆外围观察了会场的周边环境。会场选址在沙勒姆老城的一座内部礼堂——外墙上有旧弹孔被填平后重新刷过漆的痕迹。他在距会场一段距离的茶馆里坐了片刻观察到场人员的入场顺序。联合指挥部的代表入场时先扫视全场确认了出口位置后才坐下。加洛林代表入场后没有直接坐到自己的位置而是先走到纽萨顿观察员桌前自我介绍。赵民生最后到场——穿了件洗到发白的外套进门后坐到了离门口最近的位置。李景宜在确认所有人的面貌后离开了茶馆。他的第一轮观察完成。")
bd("动机：李景宜在峰会正式开幕前完成会场外围的环境勘察和参会人员的行为基线记录。他在茶馆的入场观察是为了在会议开始前建立对每个人的第一印象基线。")
bd("后果：李景宜确认了各参会者的入场行为模式和空间定位偏好。峰会开幕前的环境基线被记录。")
bd("影响：为节二峰会首日议程中的行为变化观察提供对比基准。")

h3("节二：议程（锚定4000字）")
bd("前因：峰会正式开幕。第一天的议程在礼堂内进行。会议主持人宣布议程开始后第一个议题——建国方案的领土边界划定方案需要与会者确认是否接受。")
bd("过程：联合指挥部代表首先发言表示方案涉及的领土范围在整合之前就已经讨论过基础框架。加洛林代表追问领土内的居民在建国前后是否享有自由迁移权。纽萨顿观察员没有说话但在笔记本上全程记录。赵民生在整个时段内只开口了一次。他说边境无人区的居民需要被纳入方案的公共服务覆盖范围，否则建不建国对他们来说没有区别。他说话时没有人打断，但也没有人回应。李景宜在后排看到了这一幕。他在赵民生说完后注意到纽萨顿观察员在自己本子上写了一段比之前更长的记录。")
bd("动机：联合指挥部在提前锁定既有事实。加洛林在外交层面测试方案的自由度。赵民生提出了方案文本中没有覆盖但实际存在的人群问题。纽萨顿观察员在自己的学术框架内独立做评估。")
bd("后果：建国方案领土边界在第一天的议程中被正式确认。赵民生提出的无人区居民问题未被回应但已被记录。")
bd("影响：为节三第一天的休会后的动向和节四的场外信号提供议程基础。")

h3("节三：休会（锚定3500字）")
bd("前因：第一天的议程在下午结束前有一段自由交流时间。参会者在礼堂侧厅的茶歇区各自站立或交谈。")
bd("过程：李景宜没有进入茶歇区。他在礼堂侧门外的台阶上坐着。联合指挥部的副手从侧厅出来透气时看到了他。副手在台阶上站了一会儿后问了一句：你是哪边的。李景宜说路过。副手笑了一下说路过的人不会在会前花几天时间绕着会场走几圈。然后他转身回去了。李景宜没有回应。他低头看了一下自己手指上沾着的铁锈色——来自地下井盖的边沿。副手的话说明他的巡视被记录到了。")
bd("动机：副手的话不是威胁是在向李景宜传递一个事实——他已经被注意到了。李景宜的沉默回应是在确认对方没有进一步动作的信号。")
bd("后果：李景宜确认自己在峰会期间的行动被至少一方参会者记录和观察。他的地下空间探查行为不再是不被察觉的。")
bd("影响：为弧段三中李景宜在峰会期间的行动可见度提供预警。为后续地下监控系统的发现做人物层面的前置。")

h3("节四：信号（锚定3500字）")
bd("前因：第一天议程结束后李景宜回到修车厂。他在休息前最后一次检查通信终端。终端上有一条来自坎诺特的新消息。")
bd("过程：坎诺特的消息很简短：今天会议上被问最多的那个问题有人在灰桥上检索了不寻常的次数。第一个搜索来源是加洛林驻纽萨顿领事馆的IP段。第二个来源没有重复但初筛的地理解析指向辰夏境内。坎诺特在消息末尾附了一句话：你自己的领地有人在你出发前就开始找答案了。李景宜读完消息后在黑暗中坐了一会儿。辰夏境内有人在峰会第一天就在搜索加洛林去问的那个问题。这个人不是在关注峰会是在关注峰会上的信息走向。他不知道这个人是谁但知道这个人的信息获取速度和自己差不多快。")
bd("动机：坎诺特需要让李景宜知道辰夏境内有人在同步跟进峰会的议程细节——不是通过李景宜的信息通道是通过自己的独立渠道。李景宜的沉默是在消化这个信息并将其纳入自己的判断框架。")
bd("后果：李景宜确认辰夏境内存在一个不依赖他信息通道的独立观察者。节三副手的出现和坎诺特的消息形成双重确认——他的巡视和峰会的信息都被记录了。")
bd("影响：为弧段五归零行动触发后辰夏境内独立信息源的回收做前置。")

# Now copy Ch023 onwards
for i in range(ch023_start, len(src.paragraphs)):
    cp(src.paragraphs[i])

# Verify
chs = set()
for p in dst.paragraphs:
    t = p.text.strip()
    for n in range(1, 53):
        ch = f"第{n:03d}章"
        if t.startswith(ch) and "\u2605" in t:
            chs.add(n)
            break
print(f"Chapters: {len(chs)}")
missing = [c for c in range(1,53) if c not in chs]
if missing:
    print(f"Missing: {missing}")
else:
    print("All 52 chapters present!")

dst.save(path)
print(f"Saved: {len(dst.paragraphs)} paras, {os.path.getsize(path)} bytes")