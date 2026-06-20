import docx, copy
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

path = 'E:/ZhuoMian/奥贝维勒/设定/02_大纲章纲.docx'
doc = docx.Document(path)

# Paragraph index -> character activation text
insertions = {
    22: '马磊在监控日志上看到了异常侧信道数据。他翻到常规记录的下一行，把那条记录从正式存档中移除了。',
    29: '陈国栋周五前需要沈渡交进度摘要。沈渡交了一份只有三行的版本。陈国栋没有退回。林婉在关机前多看了一眼自己复原的那个文件夹。没有点开。她关上了。',
    52: '卡特在课后收到了辰夏使馆的问询函。他在回复中用了一个技术性但无实质内容的措辞。福斯特在起草时已经预见到了他的选择。',
    59: '事后肖扬检查追踪日志，把几段标记为"目标消失"的记录从正式数据中移除了。他看不出自己是否有必要这么做。',
    110: '赵文斌签发完当天的评论稿。他把笔放回笔筒时发现手在轻微发抖。方静翻到下一份稿件继续校对。她手里的那份已经被法务删掉了三段。两人的办公桌相距三米。',
    135: '克劳福德在代表团出发前把一段关于异常基因序列的发现报告锁进了保险柜。他没告诉任何人。贝特朗在起草特使方案时把一处措辞从严重关切改为了注意到局势发展。',
    144: '周明远在审查王志强的方案时批注了一段评估意见。措辞隐晦，核心意思是现阶段不适合启动。他在批注末尾写了自己的全名，下笔很重。',
    185: '瓦格纳在午餐后收到了一条来自赫曼方向的信号——秘密通道已与接驳人建立联系。这件事他在档案里没有留下任何痕迹。',
    219: '安德烈在出发前让顾峰留一个备用通道。顾峰留了。他用了假名。那个假名是他全家的姓氏变体。',
    253: '赤隼在交易完成后关闭了加密终端。他在靠背上坐了很久。然后他在系统里留下了一个隐蔽的二次验证标记——一条只有他自己知道怎么读的后门。',
    377: '钱程在那天下午的压制器部署风险评估会上提交了分析报告。他的语气没有异常。他的西装内袋里装着女儿的体检通知。',
}

# Sort reverse to insert from bottom up (preserve indices)
for idx in sorted(insertions.keys(), reverse=True):
    text = insertions[idx]
    # Create new paragraph element
    new_p = OxmlElement('w:p')
    run_el = OxmlElement('w:r')
    text_el = OxmlElement('w:t')
    text_el.text = text
    text_el.set(qn('xml:space'), 'preserve')
    run_el.append(text_el)
    new_p.append(run_el)
    # Insert after target
    target = doc.paragraphs[idx]._element
    target.addnext(new_p)

doc.save(path)
print(f'Inserted {len(insertions)} character activation blocks')
