import docx, os
from docx.shared import Pt, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.original.docx"
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)
print(f"Backed up to {bak}")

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

def ap(t, fn="华文仿宋", fs=10.5, b=False):
    p = dst.add_paragraph()
    r = p.add_run(t)
    r.font.name = fn
    r.font.size = Pt(fs)
    r.font.bold = b
    return p
def h2(t): return ap(t, "黑体", 14, True)
def h3(t): return ap(t, "黑体", 14, True)
def bd(t): return ap(t, "华文仿宋", 10.5)

print("Copying 0-464 (Ch001 through Ch021 end)...")
for i in range(0, 465):
    cp(src.paragraphs[i], dst)

print("Adding arc descriptions...")
bd("弧段三：建国峰会（第022-033章）")
bd("主线：李景宜进入沙勒姆。峰会三天内完成建国辩论和决议。归零行动在第三天执行。建国宣言在湮灭脉冲后宣布。王秋抵达沙勒姆并在峰会后正式拜师。")
bd("支线：联合指挥部内部路线分歧表面化、血缘社直播链全程记录、中枢教会的观察和立场声明、各国代表的立场博弈、王志强在沙勒姆外围的观测和分析。")
bd("弧段四：湮灭与回应（第034-043章）")
bd("主线：归零脉冲后的技术复盘和压制器芯片加速研发。国际社会反应分化。王秋训练跨越四季。李景宜体内信号融合加速。")
bd("支线：赵永祥埋藏证据、沈渡结案、王秋天赋开发、压制器芯片第一次实地测试、聚居区防控体系建立、国际观察员报告推动纽萨顿政策调整。")
bd("弧段五：边缘之间（第044-052章）")
bd("主线：压制器芯片首轮部署后出现死亡案例。李景宜与法尔肯的终极对抗。王秋通过考核离开辰夏。李景宜与奥贝维勒建立稳定共存关系。")
bd("支线：安德烈地面活动转入暗线、沈渡封存数据、方国栋发现基因活性整体上升、陆静澜闭门会议作结构性判断、王志强教育方案获得批复。")

# Add Ch023 fresh (from known content)
print("Adding Ch023 (采石场)...")
h2("第023章\u201c采石场\u201d\u2605\u2605\u2605\u2605（4节约15000字）")
bd("\u3010因果链\u3011王志强采石场约见李景宜\u2192交手确认框架外参数\u2192沙针当面见证\u2192报告离开系统。评估者与被评估者的正式接触。")
h3("节一：交手（锚定4000字）")
bd("前因：王志强通过张建国的安排在废弃采石场约见了李景宜。目的不是战斗测试，是当面确认评估框架无法覆盖的那部分参数。")
bd("过程：两人在碎石地面上做了短暂的接触。三分钟后王志强坐在地上说了一句：你控制了自己的出力程度，你在交手前就已经决定了每一次碰撞的力度上限。李景宜没有否认。王志强站起来拍了拍裤子上的灰说：你是我见过第一个能在我全力施压时精确控制输出的人，大多数人做不到因为他们怕输。你不怕输，你怕的是控制不住。")
bd("动机：王志强需要面对面的接触来验证数据分析无法覆盖的变量——李景宜在物理对抗中的信息输出管理。")
bd("后果：王志强确认了自己的判断：李景宜不是在隐藏实力，他是在主动管理自己出手的影响范围。")
bd("影响：为节四王志强报告最终版本提供核心结论。")
h3("节二：框架外（锚定4000字）")
bd("前因：王志强在交手中注意到李景宜在承受冲击时有一个微反应，左手在压力达到峰值的瞬间轻微颤抖然后立刻恢复。")
bd("过程：王志强没有现场问。他回到营地后在笔记本上画出了左手颤抖的时间点和压力曲线，发现每次颤抖的触发节点对应的是体内另一个力量在接管力学缓冲的瞬间。他的身体在经历一个自适应过程，每一次压力事件都在加速这个进度。王志强在笔记本上写了一句：他在变。")
bd("动机：王志强不是沈渡没有设备可测量体内信号，但他有自己的工具：对微反应的观察和解读。")
bd("后果：王志强确认李景宜的身体正在经历某种无法解释但可追踪的变化，与战斗力无关，与耐受性有关。")
bd("影响：为第042章李景宜体内信号阶梯式上升提供王志强视角的外部验证。")
h3("节三：沙针见证（锚定3500字）")
bd("前因：王志强在交手中启动了随身携带的沙针设备，这次直接看到了沙针信号在李景宜身上的衰减全过程。")
bd("过程：监控终端显示信号强度在接触李景宜体表的瞬间出现异常的跃升然后急剧下降至零。跃升说明信号被某种介质吸收而非反射，下降至零说明吸收过程完整。王志强关掉终端说了一句：我的设备没有坏，是你的身体在把信号吃掉了。他停了一下又说了一句：你知道这件事吗。李景宜说不知道。王志强说现在你知道了。")
bd("动机：王志强需要当面确认沙针数据不是设备误差。当面确认让他不得不接受一个无法解释的事实。")
bd("后果：李景宜确认了自己对压制信号的异常耐受性。王志强有了当面验证的数据记录。")
bd("影响：为弧段五压制器对抗提供最早的双方面确认。")
h3("节四：报告（锚定3500字）")
bd("前因：王志强在交手和测试后完成报告最终版，在末尾加了一段不在任何标准格式中的个人意见。")
bd("过程：报告提交后没有进入常规流转渠道。郑建国收到后没有下发回应，王志强也没有追问去向。两人之间形成了默契：这份报告的内容不适合进入任何系统。王志强在工作日志中写了一句：评估已完成，结论无法归档。他在封面上贴了一张便利贴，写了日期和一行字：如果有一天有人问起这份报告去哪了，就说我从来没有写过。")
bd("动机：王志强知道报告一旦进入正式系统就会引发不可控的连锁反应。郑建国也知道。两人都选择让报告停在只有自己能访问的位置。")
bd("后果：报告在官方系统中不存在。李景宜的异常耐受性没有进入辰夏的正式评估记录。")
bd("影响：为弧段五中压制器问题时两人绕过系统直接沟通提供前置关系。")

# Copy Ch024-Ch052 from source (paras 500+)
print("Copying Ch024-Ch052 (paras 500+)...")
for i in range(500, len(src.paragraphs)):
    cp(src.paragraphs[i], dst)

print(f"Final para count: {len(dst.paragraphs)}")
dst.save(path)
print(f"Saved: {os.path.getsize(path)} bytes")

# Verify
doc2 = docx.Document(path)
chs = []
for i, p in enumerate(doc2.paragraphs):
    t = p.text.strip()
    for ch in range(1, 53):
        if f"第{ch:03d}章" in t[:10] and ch not in chs:
            chs.append(ch)
            break
print(f"Chapters found: {len(chs)}")
missing = [c for c in range(1,53) if c not in chs]
if missing:
    print(f"Missing: {missing}")
else:
    print("All 52 chapters present!")