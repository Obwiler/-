import docx, os
from docx.shared import Pt, Emu

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.ch25bak.docx"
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

# Find Ch025 position
ch25_start = -1
ch26_start = -1
for i, p in enumerate(src.paragraphs):
    t = p.text.strip()
    if "第025章" in t[:10]:
        ch25_start = i
    if "第026章" in t[:10] and i > ch25_start:
        ch26_start = i
        break

print(f"Ch025 at: {ch25_start}, Ch026 at: {ch26_start}")

# Copy everything before Ch025
for i in range(0, ch25_start):
    cp(src.paragraphs[i])

# New Ch025: 直播 (血缘社 live broadcast of summit)
h2("第025章\u201c直播\u201d\u2605\u2605\u2605（3节约11000字）")
bd("\u3010因果链\u3011血缘社在峰会期间展开信息直播链\u2192聚居区同步接收议程动态\u2192峰会信息突破封闭空间向外部扩散。")

h3("节一：链路（锚定4000字）")
bd("前因：血缘社的一名联络人在峰会开幕前就已经在沙勒姆外围布置了一条从会场到聚居区的信息传输链路。链路不依赖任何数字通信设备全程通过人力和中继节点接力传递。")
bd("过程：血缘社的传输方案分三段。会场内部——一名持有基层工作证件的联络人坐在礼堂后排观众席上用纸笔记录议程要点和各方发言的定性摘要。外围中转点——记录内容在散会后被带出会场由一名在外等候的骑手沿预设路线送至沙勒姆郊区的一家小旅馆。第三段——旅馆内的一名信息员将内容逐字抄录后以口述方式传给下一站接力人。接力人再传给下一个。全程不用任何电子设备。到当天傍晚聚居区信息栏上已经贴出了峰会第一天的议程概要。内容中没有标注信息来源。但信息栏前围着的居民比平时多出一倍。")
bd("动机：血缘社的信息传输方案基于不使用任何电子设备所以不会被信号监测系统捕获的设计逻辑。骑手的路线预设基于他在沙勒姆本地生活积累的街道网络知识。")
bd("后果：峰会第一天的议程概要当天即到达聚居区。居民在峰会信息栏前看到了自己的命运正在被人讨论的实时记录。信息的速度比任何官方通告都快。")
bd("影响：为节二的信息接收和节三的信息扩散效果提供叙事基础。")

h3("节二：接收（锚定3500字）")
bd("前因：信息链在峰会进行期间持续运转。第二天白天第二天的议程内容在当天下午通过同一条链路传到了聚居区。信息栏前的人流没有减少。")
bd("过程：信息在传递过程中出现了一定程度的信息丢失和偏移。赵民生谈到的边境无人区居民权益问题在第三段传递后变成了有人提了边境居民的事但没有被回应。丢失的细节是赵民生的具体措辞但保留的信息核心——边境居民被讨论但未被回应——在实际覆盖范围内比完整措辞产生了更直接的情感冲击。一名老人在读到这条信息后在信息栏前站了很久然后开口说了一句：他们跑到那么远的地方去开会结果边境上的人还是没人管。他说话的声量不大但周围的人都听见了。当天晚上聚居区的匿名信箱回收量再次上升。")
bd("动机：血缘社信息链的信息偏移不是传递失误而是人传人信息系统的固有特性。但偏移后的信息保留的核心比精确措辞在人群中产生了更强的传播势能。老人的话代表了聚居区居民对这信息的解读方式。")
bd("后果：峰会信息在聚居区以口述和手写方式持续扩散。信息偏移的存在未影响核心信息的传递效率。同居者的主动解读使信息在传递过程中被附加了情感权重。")
bd("影响：为第040章陆静澜评估聚居区形势时的民意数据提供来源——居民的意愿方向开始从等待转向表态。")

h3("节三：扩散（锚定3500字）")
bd("前因：峰会信息通过血缘社链条传至聚居区的消息被坎诺特在灰桥上监测到。他在信息流中注意到一个模式——峰会信息从沙勒姆到聚居区的传递时间在首轮后开始缩短。传递者在多次操作中熟悉了路线。")
bd("过程：坎诺特通过灰桥向李景宜发送了一条简短的消息：沙勒姆到聚居区那条人肉链已经跑了几个来回。没有人被拦。没有人被查。李景宜在看到这条消息后的反应不是确认传递链的可靠性而是确认了一个推论——辰夏安全部门对峰会的信息管控预留了某种程度的容忍空间。他们在是否拦截信息的问题上没有形成统一决策所以链跑了几个来回没有人拦。这个容忍窗口可能在任何时间被关闭但它的存在本身已经提供了足够的信息出口。李景宜在收到消息后没有回复。他在自己的笔记本的页边写下了一行字：窗口开着，但不知道能开多久。")
bd("动机：坎诺特在用自己的信息网络监测血缘社传输链被拦截的可能性。李景宜的推论指向辰夏安全体系内部在峰会信息管控上的决策不一致。")
bd("后果：峰会信息向聚居区的持续外流被确认不受拦截。血缘社传输链的持续运行验证了辰夏安全部门在峰会信息管控上的决策分散。李景宜在他的行动时间表上增加了一个变量——信息窗口关闭的时间未知。")
bd("影响：为弧段三峰会辩论和决议期间外部民意干扰对峰会进程的潜在影响做叙事线前置。")

# Copy Ch026 onwards
for i in range(ch26_start, len(src.paragraphs)):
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
missing = [c for c in range(1,53) if c not in chs]
print(f"Chapters: {len(chs)}, Missing: {missing}")

dst.save(path)
print(f"Saved: {len(dst.paragraphs)} paras")