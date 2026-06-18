from docx import Document
from docx.shared import Pt

doc = Document("E:/ZhuoMian/奥贝维勒/设定/01_人物档案.docx")

# Read all paragraph data
para_data = []
for p in doc.paragraphs:
    para_data.append({'text': p.text, 'style': p.style.name if p.style else 'Normal'})

# Find insertion index: after the last character entry (before 第二章 故事骨架)
insert_before = -1
for i, pd in enumerate(para_data):
    if '第二章' in pd.get('text', ''):
        insert_before = i
        break
print(f"Insert before paragraph {insert_before}: {para_data[insert_before]['text'][:40]}")

# Build new character entries
new_texts = []

# 九、周明远
new_texts.append("九、周明远 · 右派文职首脑")
new_texts.append("结构性位置：国委会副书记，右派阵营的文职首脑。负责将右派的清除方案包装为国家安全政策，为特种作战体系和压制者芯片计划争取预算空间。与郑建国是合作关系而非隶属关系——两人在路线选择上存在根本分歧：郑建国倾向直接武装清除，周明远主张渐进式制度压迫（信息管控加经济依赖加法律绞杀）。")
new_texts.append("内在矛盾：周明远在体制内接近权力顶峰，但他知道自己主持的每一次政策讨论都在为灭绝行动做合规性背书。他用国家安全四个字说服自己，但他比任何人都清楚这四个字在多大程度上只是遮羞布。他不是道德上有问题的人——他是在系统里待了太久，已经分不清哪部分是系统、哪部分是自己。")

# 十、马磊
new_texts.append("十、马磊 · 技术情报副官")
new_texts.append("结构性位置：郑建国的技术情报主管。负责追踪所有清除行动的技术数据——基因信号定位、通信拦截分析、任务执行参数。他是郑建国手下唯一一个知道部分真相的人：他知道郑建国在执行一些不在正式记录中的操作，但不知道全貌。")
new_texts.append("内在矛盾：马磊的技术能力足以让他察觉到系统中存在被刻意隐藏的层级，但他选择只跟踪自己想跟踪的那条线，不过问超出自己权限的信息。他的生存策略是知道得够多以保证不可替代，但绝不多到成为清理目标。")

# 十一、林婉
new_texts.append("十一、林婉 · 副研究员")
new_texts.append("结构性位置：沈渡在生物研究所的实验助理，负责基因波形分析的日常操作。她是除了沈渡之外第二个接触到双频数据的人——但沈渡只给了她部分数据，去掉了关键标记。")
new_texts.append("内在矛盾：林婉的技术水平足以意识到沈渡给她看的数据是不完整的。她不知道沈渡隐藏了什么，但她确定他在隐藏。继续分析不完整的数据等于自我欺骗，追问沈渡可能失去工作或更糟，沉默是最安全的选择。她选了安全，但安全让她每晚都在想那段缺失的波形长什么样。")

# 十二、陈国栋
new_texts.append("十二、陈国栋 · 研究所行政所长")
new_texts.append("结构性位置：生物研究所的名义负责人，行政型管理者。不参与具体科研工作，掌握预算审批和方向决策权。是体制安插在沈渡头顶的制度性眼睛——他不一定知道沈渡在做什么，但他有权在任何时候查看任何课题的进度。")
new_texts.append("内在矛盾：陈国栋的行政级别让他有权力过问沈渡的研究方向，但他的专业背景不足以理解沈渡的数据含义。他被夹在上级要求的定期汇报研究进展和沈渡的不需要外部介入之间，两边都推不动。")

# 十三、威廉·卡特
new_texts.append("十三、威廉·卡特 · 纽萨顿学院院长")
new_texts.append("结构性位置：纽萨顿混血种学院的行政管理负责人。对辰夏持务实态度——学院的存在本身已经是对辰夏等级体制的批评，但他不赞成林子涵直接在课堂上对比两组数据。")
new_texts.append("内在矛盾：卡特认同林子涵的学术立场，但他作为院长必须考虑学院与辰夏的外交关系。他不能公开限制林子涵的教学内容，也不能允许课堂讨论演变为外交事件。他的策略是私下提醒林子涵注意影响，但不采取任何制度性约束。他知道自己在做一个两不相帮的姿态，但他找不到更好的选择。")

# 十四、安妮·福斯特
new_texts.append("十四、安妮·福斯特 · 使馆参赞")
new_texts.append("结构性位置：纽萨顿驻辰夏使馆文化参赞，负责学院体系与外交系统的联络。在林子涵课堂争议发生后介入，提醒林子涵控制讨论方向以避免影响两国学术合作。")
new_texts.append("内在矛盾：福斯特在纽萨顿外交圈内是少数了解辰夏体制真实运作方式的人——她读过顾铭远的档案，知道那些数据是真的。但她作为外交官不能公开承认。她在私人笔记中记录了自己的观察，但从未在任何正式场合引用过。")

# 十五、亨利·克劳福德
new_texts.append("十五、亨利·克劳福德 · 研究所所长")
new_texts.append("结构性位置：克劳福德研究所的实际负责人。研究所与辰夏沈渡的研究所保持着长期的样本换技术冷合作——辰夏提供基因样本数据，克劳福德研究所提供分析方法论。他是塞西尔在混血种研究领域最具影响力的角色。")
new_texts.append("内在矛盾：克劳福德知道自己与辰夏的合作正在被塞西尔外交部用作对赫曼局势的情报依据。他只是一个做研究的人，但他的研究数据落在外交官手里后会变成什么，他控制不了。他选择继续提供数据，因为他认为科学信息的中立性高于它被使用的后果。")

# 十六、马蒂尔德·贝特朗
new_texts.append("十六、马蒂尔德·贝特朗 · 外交部司长")
new_texts.append("结构性位置：塞西尔外交部混血种事务司负责人。负责起草塞西尔对赫曼局势的所有照会和声明。风格温和但实质内容强硬——塞西尔在文字上表示理解，在条款上不给任何承诺。")
new_texts.append("内在矛盾：贝特朗个人的同情立场偏左，但她起草的每一份文件都在维护塞西尔的利益边界。她越来越难说服自己措辞温和就是立场进步。")

# 十七、赤隼
new_texts.append("十七、赤隼 · 加洛林情报局分析员")
new_texts.append("结构性位置：加洛林情报局混血种事务处分析员，在灰桥上有活跃的信息交易记录。立场务实——承认赫曼建国对加洛林在南砂的利益有利有弊。")
new_texts.append("内在矛盾：赤隼在灰桥上的交易既有情报局的任务成分，也有个人立场的驱动。他提供的加洛林外交部内部信息既是在帮助赫曼，也是在为加洛林留后路——他判断赫曼建国大概率会成功，加洛林需要和赢家保持通信。")

# 十八、赫尔穆特·瓦格纳
new_texts.append("十八、赫尔穆特·瓦格纳 · 外交部亚洲司司长")
new_texts.append("结构性位置：加洛林外交部亚洲司司长，在加洛林对赫曼政策上持保守立场——主张不介入，认为赫曼局势不会直接影响加洛林核心利益。")
new_texts.append("内在矛盾：瓦格纳的保守立场是真实的，但他不是出于排外或冷漠——他判断加洛林的军事实力不足以在赫曼问题上发挥影响力，提早站队只会消耗外交资源。他的策略是等局势明朗再表态，而这句话在他退休之前可以一直用下去。")

# 十九、钱程
new_texts.append("十九、钱程 · 安界基金会运营总监")
new_texts.append("结构性位置：安界基金会在辰夏区的运营总监，前军方后勤背景。负责安界在辰夏的所有安保合同——包括为隔离机房提供安保、为矫正中心运输物资、追踪逃逸边缘行者。")
new_texts.append("内在矛盾：钱程对公司的灰色业务半知半解——他知道自己在运输的货物登记为医疗废物但实际内容与登记不符，他知道自己公司的追踪设备出现在一些奇怪的地点。他没有追问过，因为他知道追问的结果要么是知道不该知道的事，要么是失去这份工作。他不知道的是，他的犹豫本身就是坎诺特利用安界基金会内部渠道植入基石文件的切入点。")

# 二十、肖扬
new_texts.append("二十、肖扬 · 安界基金会技术主管")
new_texts.append("结构性位置：安界基金会技术执行层面的负责人。负责追捕设备的安装和维护、追踪数据的初步筛选。执行过追捕王秋和追踪安德烈的技术操作。")
new_texts.append("内在矛盾：肖扬是执行层面的技术员，他收到的指令永远只说定位目标，不说为什么要定位。他疑心越来越重，但他的技术水平在安界基金会范围内算顶尖，辞了职找不到同等收入的工作。他继续干活，开始私下保留追踪日志的副本。")

# 二十一、赵文斌
new_texts.append("二十一、赵文斌 · 明镜媒体新闻主编")
new_texts.append("结构性位置：明镜媒体新闻终审主编，负责所有边缘行者相关报道的签发。他接到的指令是不能明确否认也不必主动证实——在灰色界限中操作，让集体假说既不遭到质疑也得不到确证。")
new_texts.append("内在矛盾：赵文斌在这个位置上干了足够久，已经形成了职业性的麻木。他签发了一千篇关于边缘行者潜在威胁的报道，但没有一篇他真正相信过。他晚上不关办公室的灯。")

# 二十二、方静
new_texts.append("二十二、方静 · 明镜媒体调查记者")
new_texts.append("结构性位置：明镜媒体内部少数接触过聚居区居民的调查记者。她以了解敌情为名义申请了聚居区的采访许可，实际目的是记录边缘行者侧的真实生活。")
new_texts.append("内在矛盾：方静签了一年保密协议才能进入聚居区。她拍的每一张照片、写的每一篇笔记都被法务部门审核后才允许发表。审回来的内容已经不是她想写的东西了。但她保留了两套记录——一套提交，一套自己留着。")

# 二十三、顾峰
new_texts.append("二十三、顾峰 · 血缘社辰夏联络人")
new_texts.append("结构性位置：血缘社在辰夏的接头人之一。他的家人在猎杀中丧生，加入血缘社的目的是追踪凶手。安德烈入境辰夏后与顾峰建立了地面联系，顾峰负责为安德烈提供栖息点和信息传递渠道。")
new_texts.append("内在矛盾：顾峰的驱动是仇恨，但他执行任务时是理性的——他清楚血缘社的复仇型操作不可能改变体制，他只是想在自己有限的生命里让那些人付出代价。他帮安德烈不因为理念认同，因为安德烈要揭露的真相也是他要的。")

# 二十四、哈立德·阿卜杜勒
new_texts.append("二十四、哈立德·阿卜杜勒 · 联合指挥部温和派")
new_texts.append("结构性位置：联合指挥部内温和派的代表。主张建国后政权下放，行政管理权转交给市民委员会。反对维持战时指挥架构在和平时期的延续。")
new_texts.append("内在矛盾：哈立德的主张在逻辑上是对的——建国后不还政于民意味着独立运动没有改变权力结构。但他的方案在实践中面临的问题是市民委员会没有管理经验，移交过程可能被强硬派和外部势力同时利用。他知道自己的方案不够成熟，但他相信方向比速度重要。")

# 二十五、马尔万·侯赛尼
new_texts.append("二十五、马尔万·侯赛尼 · 联合指挥部强硬派")
new_texts.append("结构性位置：联合指挥部内强硬派的代表。主张维持现行军事编制，不急于权力过渡。认为建国未完成之前谈论政治架构转移为时过早。")
new_texts.append("内在矛盾：马尔万的立场不完全出于权力欲望——他亲眼见过辰夏安全部门如何利用混血种组织的内部分裂逐个击破。他不信任和平过渡。但怀疑他的人也可以说他把建国等同于自己掌权。")

print(f"Total new paragraphs: {len(new_texts)}")

# Now rebuild the document
# Find the paragraph element to insert before
body = doc.element.body
children = list(body)

# Get the index of the paragraph to insert before in the body children
insert_elem_idx = -1
para_counter = 0
for idx, child in enumerate(children):
    if child.tag.endswith('p'):
        para_counter += 1
    if para_counter == insert_before:
        insert_elem_idx = idx
        break

print(f"Body child index to insert before: {insert_elem_idx}")

# Actually, let me take a simpler approach - rebuild using clear and re-add
# Since all paragraphs are Normal style with no special formatting, this is safe

# Create new ordered list of paragraph texts
all_texts = []
for i, pd in enumerate(para_data):
    if i == insert_before:
        all_texts.extend(new_texts)
    all_texts.append(pd['text'])

# Clear the document body
for child in list(body):
    body.remove(child)

# Add all paragraphs back
for text in all_texts:
    p = doc.add_paragraph(text)
    p.style = doc.styles['Normal']

doc.save("E:/ZhuoMian/奥贝维勒/设定/01_人物档案.docx")
print(f"Saved. Total paragraphs: {len(all_texts)}")
