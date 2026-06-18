from docx import Document
from docx.shared import Pt
OUT = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
doc = Document(OUT)
def add_p(t,b=False,s=11):
    p=doc.add_paragraph();r=p.add_run(t);r.font.size=Pt(s);r.bold=b
def ch(name,stars,secs):
    ss=chr(9733)*stars;tw=sum(s[1] for s in secs)
    add_p(f"{name} {ss}（{len(secs)}节，约{tw}字）",True,13);add_p("")
    for ti,w,ns in secs:
        add_p(f"{ti}（锚定{w}字，{len(ns)}节点）",True,11)
        add_p("。".join(ns)+"。");add_p("");add_p("")

ch("第003章「双线觉醒」",3,[
("节一：沈渡推导",4000,["沈渡用自编算法重新分析李景宜三个月异常波形，输出三条无法解释的特征。",
"第二频率与第一频率呈互补波形，存在零点八秒规律脉冲。",
"他确认感知实体通过李景宜身体进行观察和信号传输。不是病变不是干扰。",
"他锁入加密文件夹。文件名：缝。",
"三个月波形连成演化线。信号在学习如何在李景宜体内稳定存在。学习意味着意图。"]),
("节二：安德烈",3500,["安德烈转发顾铭远演讲推送。林子涵将演讲与明镜报道并列为课堂对比材料。",
"辰夏留学生站起来说了一句话。这句话触发加洛林外交部后续反应。",
"沙狐告知安德烈：王秋用药中出现的化合物与纽萨顿叫停的基因抑制药物高度相似。",
"安德烈在地面小组任务中新增一项：寻找王秋。"]),
("节三：对视",3500,["李景宜走进研究所。沈渡在接待室见他。",
"对话五分钟。李景宜问第二频率波形结论。沈渡沉默后说仅存在于内部工作文件。",
"李景宜说谢谢。两人对视一秒。",
"双方在沉默中选择了保护对方。不是信任，是一种计算。"]),
])

doc.save(OUT)
print("Ch003 done")
