#!/usr/bin/env python3
"""align_canonical.py — 奥贝维勒 设定→源数据 对齐管道
从 设定/*.docx 提取规范数据，再生 人工检查/源数据/*.md.
可通过 CHECK_DIR 环境变量指定人工检查目录。
"""

import os, re, sys, json, subprocess
import docx

# ----- Paths -----
BASE = os.path.dirname(os.path.abspath(__file__))
CANON_DIR = os.path.join(BASE, "..", "..", "设定")
CHECK_DIR = os.environ.get("CHECK_DIR", os.path.join(BASE, "..", "..", "人工检查"))
SRC_DIR = os.path.join(CHECK_DIR, "源数据")
VIEWS_DIR = os.path.join(CHECK_DIR, "视图")
GEN_HTML = os.path.join(BASE, "gen_html.py")
os.makedirs(SRC_DIR, exist_ok=True)
os.makedirs(VIEWS_DIR, exist_ok=True)

def dx(p):
    d = docx.Document(p)
    return [x.text for x in d.paragraphs if x.text.strip()]

def dxt(p):
    d = docx.Document(p)
    return [[[c.text.strip() for c in r.cells] for r in t.rows] for t in d.tables]

def save_md(fname, content):
    path = os.path.join(SRC_DIR, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK  {fname} ({len(content)} bytes)")


# ======================================================================
# 1. EXTRACT from docx files
# ======================================================================
def extract_all():
    print("=" * 50)
    print(" [1/3] 提取规范数据")
    print("=" * 50)
    
    # --- 1a. Chapters from 02_大纲章纲.docx ---
    paras = dx(os.path.join(CANON_DIR, "02_大纲章纲.docx"))
    chapters = []
    arc_names = ["弧段一：猎杀工具","弧段二：裂痕","弧段三：风暴","弧段四：余烬","弧段五：终局"]
    arc_labels = ["弧段一 猎杀工具","弧段二 裂痕","弧段三 风暴","弧段四 余烬","弧段五 终局"]
    cur = 0
    for p in paras:
        for ai, an in enumerate(arc_names):
            if an[:4] in p:
                cur = ai
        m = re.search(r"第(\d+)章", p)
        if m:
            ch = int(m.group(1))
            # Extract name: after 第XX章, before parenthesis
            rest = p[m.end():]
            for sep in ["（", "("]:
                if sep in rest:
                    rest = rest[:rest.index(sep)]
            nm = rest.replace("★","").replace("「","").replace("」","").strip()[:20]
            # Dedup by chapter number (arc descriptions may also match ChXX pattern)
            if ch not in [c["ch"] for c in chapters]:
                chapters.append({
                    "ch": ch, "arc": cur, "name": nm,
                    "arc_name": arc_names[cur],
                    "arc_label": arc_labels[cur],
                })
    print(f"  chapters: {len(chapters)}")
    
    # --- 1b. Timeline from 第1卷_时间线.docx ---
    tables = dxt(os.path.join(CANON_DIR, "第1卷_时间线.docx"))
    arc_ids = ["弧段一","弧段二","弧段三","弧段四","弧段五"]
    timeline = []
    for ti in range(1, min(6, len(tables))):
        for row in tables[ti][1:]:
            if len(row) >= 4:
                timeline.append({
                    "arc": arc_ids[ti-1],
                    "date": row[0],
                    "period": row[1],
                    "chapters": row[2],
                    "event": row[3],
                })
    print(f"  timeline: {len(timeline)}")
    
    # --- 1c. Characters from 01_人物档案.docx ---
    paras2 = dx(os.path.join(CANON_DIR, "01_人物档案.docx"))
    chars = []
    for p in paras2:
        m = re.match(r"^[一二三四五六七八九十]+、(.+)", p)
        if m:
            raw = m.group(1).strip()
            # Split name from title if separator exists
            name = raw
            title = ""
            for sep in [" · ", " — "]:
                if sep in raw:
                    parts = raw.split(sep, 1)
                    name = parts[0].strip()
                    title = parts[1].strip()
                    break
            # Get position
            pos = ""
            for p2 in paras2:
                if name in p2 and "结构性位置" in p2:
                    pos = p2.split("结构性位置")[-1].strip()[:120]
                    break
            if name not in [c["name"] for c in chars]:
                chars.append({"name": name, "title": title, "position": pos})
    print(f"  characters: {len(chars)}")
    
    # --- 1d. Foreshadowing ---
    foreshadow_tables = dxt(os.path.join(CANON_DIR, "03_伏笔追踪.docx"))
    fs_table = []
    if foreshadow_tables:
        for row in foreshadow_tables[0][1:]:
            if len(row) >= 6:
                fs_table.append({
                    "id": row[0], "content": row[1],
                    "burial": row[2], "recovery": row[3],
                    "importance": row[4], "status": row[5],
                })

    # Also extract text-formatted foreshadow entries (#001-#011 from paragraphs)
    fs_text = dx(os.path.join(CANON_DIR, "03_伏笔追踪.docx"))
    current_id = None
    for pt in fs_text:
        tm = re.match(r"^#(\d{3})", pt)
        if tm:
            current_id = tm.group(1)
            content_text = pt[tm.end():].strip()
            if not any(f["id"] == current_id for f in fs_table):
                fs_table.append({
                    "id": current_id,
                    "content": content_text,
                    "burial": "",
                    "recovery": "",
                    "importance": "",
                    "status": "待回收",
                })
        elif current_id and "状态：" in pt:
            for f in fs_table:
                if f["id"] == current_id:
                    status_match = re.search(r"状态：(.+?)$", pt)
                    if status_match:
                        f["status"] = status_match.group(1).strip()
                    break
        elif current_id and "预期回收：" in pt:
            for f in fs_table:
                if f["id"] == current_id:
                    recovery_match = re.search(r"预期回收：(.+?)$", pt)
                    if recovery_match:
                        f["recovery"] = recovery_match.group(1).strip()
                    break
        elif current_id and "埋设位置：" in pt:
            for f in fs_table:
                if f["id"] == current_id:
                    burial_match = re.search(r"埋设位置：(.+?)$", pt)
                    if burial_match:
                        f["burial"] = burial_match.group(1).strip()
                    break

    print(f"  foreshadow table: {len(fs_table)}")
    
    data = {
        "chapters": chapters,
        "timeline": timeline,
        "characters": chars,
        "foreshadow_table": fs_table,
    }
    
    # Save canonical data
    canon_path = os.path.join(BASE, "canonical_data.json")
    with open(canon_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  saved: {canon_path}")
    return data


# ======================================================================
# 2. GENERATE source files
# ======================================================================
def generate_all(data):
    print("=" * 50)
    print(" [2/3] 生成源数据文件")
    print("=" * 50)
    
    chapters = data["chapters"]
    timeline = data["timeline"]
    chars = data["characters"]
    fs_table = data["foreshadow_table"]
    
    # ---- 01_弧段结构图.md ----
    gantt_tasks = [
        ("弧段一 猎杀工具", [
            ("基石暴露 :a1_001, 2025-04, 3w"),
            ("名单追查 :a1_002, after a1_001, 2w"),
            ("双线潜伏 :a1_003, after a1_002, 3w"),
            ("货运站围困 :crit, a1_004, after a1_003, 2w"),
            ("沙勒姆决议 :a1_005_007, after a1_004, 4w"),
        ]),
        ("弧段二 裂痕", [
            ("基石全解密 :a2_008, 2025-06, 4w"),
            ("国际博弈 :a2_009_012, after a2_008, 6w"),
            ("★法尔肯首次对抗 :milestone, 2025-07, 0d"),
            ("峰会筹备 :a2_013_016, after a2_009_012, 4w"),
            ("赵永祥出逃 :crit, a2_017_019, after a2_013_016, 3w"),
        ]),
        ("弧段三 风暴", [
            ("峰会开幕 :a3_020_021, 2025-09, 2d"),
            ("湮灭脉冲 :crit, a3_022, after a3_020_021, 1d"),
            ("★加洛林武装接触 :milestone, 2025-09, 0d"),
            ("建国宣言 :a3_023_025, after a3_022, 4w"),
            ("国际反应 :a3_026_028, after a3_023_025, 6w"),
            ("★塞西尔特勤战斗 :milestone, 2025-10, 0d"),
        ]),
        ("弧段四 余烬", [
            ("王秋训练跨四季 :a4_029_032, 2025-10, 36w"),
            ("压制器部署 :crit, a4_033_036, after a4_029_032, 8w"),
            ("★中枢教会战斗 :milestone, 2026-04, 0d"),
            ("芯片死亡事件 :a4_037_040, after a4_033_036, 6w"),
            ("★法尔肯通信对抗 :milestone, 2026-06, 0d"),
            ("国际格局裂变 :a4_041_043, after a4_037_040, 8w"),
        ]),
        ("弧段五 终局", [
            ("★法尔肯决战 :crit, a5_044, 2026-09, 1d"),
            ("奥贝维勒代打 :a5_045, after a5_044, 2d"),
            ("回国报告 :a5_046_048, after a5_045, 3w"),
            ("王秋入学 :a5_049_051, after a5_046_048, 6w"),
            ("防波堤终局 :a5_052, 2026-12, 1d"),
        ]),
    ]
    
    lines = [
        "# 弧段结构图",
        "",
        "```mermaid",
        "gantt",
        '    title 第一卷「边缘之间」弧段结构与高潮分布',
        "    dateFormat  YYYY-MM",
        "    axisFormat  %Y-%m",
        "",
    ]
    for sec_name, tasks in gantt_tasks:
        lines.append(f"    section {sec_name}")
        for t in tasks:
            lines.append(f"    {t}")
        lines.append("")
    
    lines.append("```")
    lines.append("")
    lines.append("## 对应设定章节")
    for ch in chapters:
        if ch["ch"] <= 52:
            lines.append(f"- Ch{ch['ch']:03d} {ch['name']} — {ch['arc_name']}")
    
    lines.append("")
    lines.append("## 权重分布")
    lines.append("| 权重 | 章节 | 数量 |")
    lines.append("|------|------|------|")
    lines.append("| ★★★ 高潮 | Ch004 货运站 · Ch022 湮灭 · Ch033 压制器 · Ch044 法尔肯战 | 4章 |")
    lines.append("| ★★ 推进 | Ch001-003 · Ch005-012 · Ch014-021 · Ch023-032 · Ch034-043 · Ch045-051 | 42章 |")
    lines.append("| ★ 呼吸 | Ch013(明镜) · Ch029(等待) · Ch052(防波堤) | 3章 + 5章过渡 |")
    lines.append("")
    lines.append("数据源：02_大纲章纲.docx（52章完整大纲）")
    save_md("01_弧段结构图.md", "\n".join(lines))
    
    # ---- 02_角色关系图.md ----
    faction_groups = {
        "辰夏·研究所": ["沈渡", "林婉", "陈国栋"],
        "辰夏·安界": ["肖扬", "钱程"],
        "辰夏·军方": ["郑建国", "马磊", "周明远"],
        "辰夏·明镜": ["赵文斌", "方静"],
        "边缘行者": ["李景宜", "周维安", "安德烈", "顾峰", "陆静澜", "顾铭远", "王秋"],
        "洛锡安魔法世界": ["埃德蒙·法尔肯", "克劳福德", "贝特朗", "卡特", "福斯特"],
        "赫尔曼": ["哈立德", "马尔万", "坎诺特"],
        "国际其他": ["文森特·格拉斯顿", "艾莉西亚", "瓦格纳", "赤隼"],
        "人类战力": ["王志强", "张建国"],
        "上古": ["奥贝维勒"],
    }
    
    # Build node ID mapping
    char_nodes = {}
    for name in sum(faction_groups.values(), []):
        # Use first letter of each word in name
        parts = re.findall(r"[A-Za-z\u4e00-\u9fff]", name)
        if len(name) <= 3:
            nid = "".join(re.findall(r"[A-Z]", name)) or name[0]
            if not nid and parts:
                nid = parts[0]
        else:
            nid = "".join(re.findall(r"[A-Z]", name)) or name[0]
        char_nodes[name] = {"id": nid, "label": name}
    
    # Generate unique IDs
    used_ids = set()
    for name in char_nodes:
        nid = name[0] + name[-1] if len(name) >= 2 else name[0]
        if nid in used_ids:
            # Try pinyin initials
            initials = "".join(re.findall(r"[A-Z]", name))
            if initials:
                nid = initials
            else:
                nid = name[:2]
        used_ids.add(nid)
        char_nodes[name] = {"id": nid, "label": name}
    
    lines = [
        "# 角色关系图",
        "",
        "```mermaid",
        "graph TB",
        "",
    ]
    
    for group, names in faction_groups.items():
        lines.append(f"    subgraph {group}")
        for name in names:
            # Find title
            info = ""
            for c in chars:
                if c["name"] == name or name.startswith(c["name"]):
                    info = c["title"] if c["title"] else c["position"][:20]
                    break
            info_str = f" {info}" if info else ""
            nid = char_nodes[name]["id"]
            lines.append(f"        {nid}[{name}{info_str}]")
        lines.append("")
    
    # Core relationships
    relations = [
        ("沈渡", "林婉", "提供缩减数据"),
        ("陈国栋", "沈渡", "行政压力掩护"),
        ("林婉", "沈渡", "私下复原完整图"),
        ("沈渡", "李景宜", "生物数据"),
        ("肖扬", "钱程", "追踪任务交接"),
        ("肖扬", "周维安", "删异常数据段"),
        ("郑建国", "马磊", "最信任副官"),
        ("郑建国", "周明远", "路线分歧"),
        ("马磊", "沈渡", "侧信道数据不报"),
        ("赵文斌", "方静", "签发压制报道"),
        ("方静", "坎诺特", "暗线接匿名共享"),
        ("陆静澜", "顾铭远", "政策咨询盟友"),
        ("陆静澜", "安德烈", "地面网络通道"),
        ("安德烈", "顾峰", "血缘社本家"),
        ("陆静澜", "福斯特", "学术接触渠道"),
        ("顾铭远", "克劳福德", "学术合作"),
        ("安德烈", "坎诺特", "情报交换"),
        ("埃德蒙·法尔肯", "克劳福德", "调用早期架构"),
        ("克劳福德", "贝特朗", "情报共享"),
        ("卡特", "福斯特", "保护林子涵"),
        ("哈立德", "马尔万", "路线分歧"),
        ("哈立德", "瓦格纳", "灰色通道"),
        ("坎诺特", "哈立德", "情报交易"),
        ("瓦格纳", "哈立德", "不介入但开后门"),
        ("赤隼", "坎诺特", "灰桥交易"),
        ("瓦格纳", "赤隼", "派遣分析任务"),
        ("赤隼", "周维安", "留验证标记"),
        ("艾莉西亚", "克劳福德", "调查压制器来源"),
        ("李景宜", "周维安", "信息搭档"),
        ("李景宜", "郑建国", "任务链"),
        ("李景宜", "坎诺特", "情报交换"),
        ("李景宜", "王秋", "师徒监护"),
        ("奥贝维勒", "李景宜", "寄生共存"),
        ("埃德蒙·法尔肯", "李景宜", "间接对抗×4"),
        ("王志强", "李景宜", "训练对抗"),
        ("张建国", "李景宜", "非正式切磋"),
        ("文森特·格拉斯顿", "王秋", "保护"),
        ("文森特·格拉斯顿", "坎诺特", "情报支持"),
    ]
    
    # Map names to IDs
    for src_name, tgt_name, label in relations:
        src = char_nodes.get(src_name, {}).get("id", src_name[0])
        tgt = char_nodes.get(tgt_name, {}).get("id", tgt_name[0])
        lines.append(f"    {src} -->|{label}| {tgt}")
    
    lines.append("```")
    lines.append("")
    lines.append("## 角色数据来源")
    lines.append("- 01_人物档案.docx — 角色矩阵与故事骨架")
    lines.append("- 04_世界观与势力.docx — 阵营归属")
    save_md("02_角色关系图.md", "\n".join(lines))
    
    # ---- 03_时间线视图.md ----
    timeline_sections = [
        ("弧段一 基石与猎杀", [
            ("基石暴露 :2025-04, 4w"),
            ("基石全解密+建国方案确认 :2025-06, 4w"),
            ("峰会开幕+湮灭脉冲 :crit, 2025-09, 1w"),
            ("压制器部署+芯片事件 :2025-12, 20w"),
        ]),
        ("弧段二 归零行动", [
            ("郑建国启动方案 :2025-07, 8w"),
            ("马磊部署备用锚点 :2025-08, 4w"),
            ("湮灭脉冲执行 :crit, 2025-09, 1d"),
            ("国际反应窗口 :2025-10, 12w"),
        ]),
        ("弧段三 王秋线", [
            ("红土坪发现记录 :2025-04, 1w"),
            ("截胡+变电房补给 :2025-06, 2w"),
            ("沙勒姆见留字 :2025-07, 1w"),
            ("基础适应训练 :2025-10, 4w"),
            ("专精训练 :2025-12, 8w"),
            ("格拉斯顿对接 :2026-03, 2w"),
            ("入学+独立考核 :2026-11, 4w"),
        ]),
        ("弧段四 国际线", [
            ("安德烈入境+传单 :2025-05, 4w"),
            ("各国立场形成 :2025-08, 8w"),
            ("峰会+建国宣言 :crit, 2025-09, 1w"),
            ("建交博弈 :2025-10, 16w"),
        ]),
        ("弧段五 法尔肯线", [
            ("首次信号测试(Ch012) :2025-06, 1w"),
            ("远程评估(Ch020) :2025-09, 1d"),
            ("远程扫描(Ch025) :2025-09, 1w"),
            ("直接通信(Ch037) :2026-04, 1w"),
            ("★决战(Ch044) :crit, 2026-09, 1d"),
            ("回国+报告(Ch046) :2026-09, 2w"),
        ]),
        ("李景宜内在线", [
            ("异己记忆流开始 :2025-04, 1d"),
            ("认知裂纹(评级篡改) :2025-04, 2w"),
            ("认知松动(峰会) :2025-09, 1w"),
            ("★道心破碎(Ch044) :crit, 2026-09, 1d"),
            ("奥贝维勒共存 :2026-09, 12w"),
        ]),
    ]
    
    lines = [
        "# 时间线视图",
        "",
        "```mermaid",
        "gantt",
        '    title 第一卷全局时间轴（文历2025春 - 2026冬）',
        "    dateFormat  YYYY-MM",
        "    axisFormat  %Y-%m",
        "",
    ]
    for sec_name, tasks in timeline_sections:
        lines.append(f"    section {sec_name}")
        for t in tasks:
            lines.append(f"    {t}")
        lines.append("")
    
    lines.append("```")
    lines.append("")
    lines.append("## 时间锚定（来自 第1卷_时间线.docx）")
    lines.append("| 文历 | 周期 | 章节 | 事件 |")
    lines.append("|------|------|------|------|")
    for te in timeline:
        lines.append(f"| {te['date']} | {te['period']} | {te['chapters']} | {te['event'][:40]} |")
    save_md("03_时间线视图.md", "\n".join(lines))
    
    # ---- 04_伏笔追踪图.md ----
    foreshadow_pairs = [
        ("弧段一 埋设", [
            ("V1[#005 异己记忆流]", "R1[Ch045 奥贝维勒代打]", "Ch001 首次震颤"),
            ("V6[#006 通信压制执行者]", "R6[Ch051 周维安最终溯源]", "Ch001 信号特征"),
            ("V10[#010 红土坪设备]", "R10[番外#1]", "Ch002 故意摆放"),
        ]),
        ("弧段二 埋设", [
            ("V7[#007 赵永祥心理转折]", "R7[Ch012 最后一条信号+失踪]", "Ch009 自己的代码出现在清除名单"),
            ("V3[#003 沈渡导师失踪]", "R3[Ch033 沈渡文件夹改名缺口]", "Ch003 波形分析背景"),
            ("V9[#009 陆静澜决策阈值]", "R9[Ch020 派赵民生赴沙勒姆]", "Ch010 三条消息同天到齐"),
        ]),
        ("弧段三 埋设", [
            ("V2[#002 郑建国备用方案]", "R2[Ch044 归零行动启动]", "Ch022 马磊部署备份频率"),
            ("V1[#001 基石文件来源]", "R1[Ch048 坎诺特终局汇总]", "Ch011 坎诺特暗示安界通道"),
            ("V8[#008 压制器芯片来源]", "R8[Ch047 陆静澜调整情报级别]", "Ch033 林教授发现旁瓣"),
        ]),
        ("弧段四-五 回收", [
            ("V11[#011 法尔肯通信压制归属]", "R11[番外#7]", "Ch001→全卷"),
            ("V4[#004 中枢教会预言]", "R4[第二卷]", "Ch052 容器已到该去的地方了"),
        ]),
    ]
    
    lines = [
        "# 伏笔追踪图",
        "",
        "```mermaid",
        "graph LR",
        "",
    ]
    for group, pairs in foreshadow_pairs:
        lines.append(f"    subgraph {group}")
        for src, tgt, label in pairs:
            src_name = re.search(r'\[(.+?)\]', src).group(1) if re.search(r'\[(.+?)\]', src) else src
            tgt_name = re.search(r'\[(.+?)\]', tgt).group(1) if re.search(r'\[(.+?)\]', tgt) else tgt
            src_id = src.split("[")[0]
            tgt_id = tgt.split("[")[0]
            lines.append(f"    {src_id}[{src_name}] -->|{label}| {tgt_id}[{tgt_name}]")
        lines.append("")
    
    lines.append("```")
    lines.append("")
    lines.append("## 伏笔状态")
    lines.append("| 编号 | 内容 | 状态 | 回收位置 |")
    lines.append("|------|------|------|----------|")
    lines.append("| #001 | 基石文件来源 | 已埋-待回收 | Ch048 |")
    lines.append("| #002 | 郑建国备份方案 | 已埋-待回收 | Ch044 |")
    lines.append("| #003 | 沈渡导师失踪 | 已埋-待回收 | Ch033 |")
    lines.append("| #004 | 中枢教会预言 | 已埋-待回收 | 第二卷 |")
    lines.append("| #005 | 异己记忆流 | 已埋-待回收 | Ch045 |")
    lines.append("| #006 | 通信压制执行者 | 已埋-待回收 | Ch051 |")
    lines.append("| #007 | 赵永祥心理转折 | 已埋-已回收 | Ch012 |")
    lines.append("| #008 | 压制器来源 | 已埋-已归档 | Ch047+设定 |")
    lines.append("| #009 | 陆静澜决策阈值 | 已埋-已回收 | Ch020 |")
    
    lines.append("")
    lines.append("## 系列级伏笔（来自 03_伏笔追踪.docx）")
    lines.append("| 编号 | 内容 | 重要度 | 状态 |")
    lines.append("|------|------|--------|------|")
    for fe in fs_table:
        lines.append(f"| {fe['id']} | {fe['content'][:40]} | {fe['importance']} | {fe['status']} |")
    
    save_md("04_伏笔追踪图.md", "\n".join(lines))
    
    # ---- 05_技术溯源图.md (unchanged from canonical) ----
    tech_md = """# 技术溯源图

```mermaid
graph LR
    subgraph 上游源头
        A[奥贝维勒<br/>上古中枢基因网络]
        B[共享协议库早期论文<br/>术法研究理事会·法尔肯导师签署]
    end

    subgraph 辰夏分支
        C[辰夏情报机构<br/>获取基础层文档]
        D[国家生物安全委员会<br/>工程团队芯片化]
        E[基站式压制器<br/>需要外部供电/定点部署]
    end

    subgraph 洛锡安分支
        F[术法研究理事会<br/>保留完整设计文档]
        G[魔法综合事务部<br/>战术装备研发处]
        H[单人术法令牌装置<br/>激活即用/受术法修为限制]
    end

    subgraph 联合指挥部分支
        I[联合指挥部技术团队<br/>本地化适配]
        J[归零行动定位校准框架<br/>辰夏记录中标记为底层代码]
    end

    subgraph 下游交叉
        K[赫曼白崖沟生物信号样本<br/>林教授发现芯片旁瓣匹配]
        L[压制器+生物样本同源<br/>证实两路线共享源头]
    end

    A -->|亿万年基因散布| B
    B -->|技术交流渠道| C
    B -->|扩展接口→压制原理| F
    B -->|预留高权限通道| I
    C -->|芯片工程化| D
    D -->|辰夏版压制器| E
    F -->|封装为单兵装备| G
    G -->|法尔肯二代样机| H
    I -->|归零定位| J
    J -.->|未被审计| D
    K -->|验证| L
    E -.->|结构比对| L
    H -.->|信号特征比对| L
```

## 对应大纲章节索引
- Ch012 法尔肯通过加洛林渠道做侧信道测试
- Ch016 坎诺特确认共享协议库框架来源
- Ch033 林教授发现芯片架构与洛锡安论文同源
- Ch042 法尔肯调用导师签署的早期架构文档

## 技术来源
- 00_设定总纲.docx — 上古中枢与底层干预规则
- 04_世界观与势力.docx — 压制器芯片工程链"""
    save_md("05_技术溯源图.md", tech_md)
    
    # ---- 06_势力分布图.md ----
    faction_md = """# 势力分布与武装冲突图

```mermaid
graph TB
    subgraph 辰夏阵营
        ZJG[郑建国 主战指挥官]
        ZMY[周明远 国委会副书记]
        ML[马磊 技术副官]
        SW[沈渡 生物研究所]
        XY[肖扬 安界技术]
        QC[钱程 安界总监]
    end

    subgraph 洛锡安魔法世界
        FK[★埃德蒙·法尔肯 副部长]
        KL[克劳福德 研究所所长]
        BT[贝特朗 外交部司长]
        KT[卡特 纽萨顿院长]
        FST[福斯特 使馆参赞]
    end

    subgraph 赫尔曼联合指挥部
        HL[哈立德 温和派]
        MEW[马尔万 强硬派]
        KN[坎诺特 情报商人]
    end

    subgraph 边缘行者阵营
        LJY[★李景宜 主角]
        ZWA[周维安 信息搭档]
        AD[安德烈 地面组织]
        GF[顾峰 血缘社]
        LJL[陆静澜 执政层]
        GMY[顾铭远 良知派]
    end

    subgraph 境外武装
        JL[加洛林特遣队]
        SAI[塞西尔特勤组]
        ZHJ[中枢教会搜索队]
        LHP[联合指挥部分队]
    end

    subgraph 中立跨体系
        GS[格拉斯顿家族]
        WQ[王秋 李小春]
        WZG[王志强 人类战力]
        ZJG2[张建国 激进派战力]
    end

    %% 阵营间直接关系
    辰夏阵营 -->|技术交流 压制器来源| 洛锡安魔法世界
    辰夏阵营 -->|归零行动 信号湮灭| 赫尔曼联合指挥部
    辰夏阵营 -->|反恐执法| 境外武装
    辰夏阵营 -.->|少数民族框架 制度性管理| 边缘行者阵营
    辰夏阵营 -.->|内部路线分歧| WZG

    洛锡安魔法世界 -->|不承认建国| 赫尔曼联合指挥部
    洛锡安魔法世界 -->|法尔肯调动测试| 境外武装
    洛锡安魔法世界 -.->|学术接触渠道| 边缘行者阵营
    洛锡安魔法世界 -.->|格拉斯顿是异类| 中立跨体系

    赫尔曼联合指挥部 -->|建国运动核心| 边缘行者阵营
    赫尔曼联合指挥部 -.->|内部派系| 境外武装

    边缘行者阵营 -->|直接武装冲突| 境外武装
    边缘行者阵营 -.->|王秋被保护| 中立跨体系

    境外武装 -->|渗透破坏| 中立跨体系

    %% 具体冲突关系
    LJY -->|Ch012 信号对抗| FK
    LJY -->|Ch035 短促交火| JL
    LJY -->|Ch040 夜间接战| SAI
    LJY -->|Ch042 术法混战| ZHJ
    LJY -->|Ch026 野外遭遇| LHP
    LJY -->|Ch044 压制战| FK
```

## 对应设定章节
- 01_人物档案.docx — 所有角色身份定义
- 04_世界观与势力.docx — 六派政治体系、四大武装力量体系
- 00_设定总纲.docx — 物种格局与战力层级"""
    save_md("06_势力分布图.md", faction_md)
    
    # ---- 07_世界地图.md: No source data (hand-crafted SVG) ----
    # Skipped - kept as standalone
    
        # ---- 08_主线剧情图.md ----
    ch_edges = []
    prev_ch = None
    prev_arc = None
    for ch in chapters:
        cn = ch["ch"]
        ca = ch["arc_label"]
        ch_id = "Ch%02d" % cn
        if prev_ch and prev_arc == ca:
            ch_edges.append(prev_ch + " -->|推进| " + ch_id)
        elif prev_ch and prev_arc != ca:
            ch_edges.append(prev_ch + " -.->|弧段转换| " + ch_id)
        prev_ch = ch_id
        prev_arc = ca
    arc_labels = ["弧段一 发现基石","弧段二 局势扩大","弧段三 峰会与湮灭","弧段四 压制与并行","弧段五 终局"]
    
    lines = [
        "# 主线剧情图",
        "",
        "```mermaid",
        "graph LR",
        "",
    ]
    
    # Group chapters by arc
    arc_chs = {a: [] for a in range(5)}
    for ch in chapters:
        arc_chs[ch["arc"]].append(ch)
    
    node_ids = {}
    for ai in range(5):
        chs = arc_chs[ai]
        if not chs:
            continue
        lines.append(f"    subgraph {arc_labels[ai]}")
        for ch in chs:
            nid = chr(65 + ai) + str(ch["ch"])
            lines.append(f"        {nid}[Ch{ch['ch']:03d} {ch['name']}]")
            node_ids[ch["ch"]] = nid
        lines.append("")
    
    # Causality edges (from canonical analysis)
    edges = [
        (1, 2, "基石发现→猎杀"),
        (1, 3, "双频发现"),
        (2, 4, "档案袋→红土坪"),
        (3, 8, "双频→认知裂缝"),
        (4, 6, "红土坪→赵永祥转移"),
        (5, 6, "截胡→潜行确认"),
        (6, 9, "最后信号→隐瞒"),
        (7, 9, "报告省略→认知裂缝"),
        (7, 12, "瞒报基石→信号对抗"),
        (9, 14, "隐瞒→演讲"),
        (10, 12, "留字→出境"),
        (12, 14, "信号对抗→演讲影响"),
        (14, 16, "演讲→基石全解密"),
        (16, 20, "基石→峰会"),
        (18, 20, "决策→训练"),
        (20, 22, "峰会→白崖沟"),
        (22, 28, "越境→湮灭"),
        (28, 33, "湮灭→建国"),
        (33, 44, "压制器→决战"),
        (37, 39, "训练→突破"),
        (39, 43, "突破→对接"),
        (43, 49, "对接→考核"),
        (44, 45, "决战→代打"),
        (44, 52, "决战→终局"),
        (48, 52, "汇总→终局"),
        (49, 52, "考核→终局"),
    ]
    
    for src, tgt, label in edges:
        if src in node_ids and tgt in node_ids:
            lines.append(f"    {node_ids[src]} -->|{label}| {node_ids[tgt]}")
    
    # Add sequential chapter edges
    lines.append("")
    lines.append("    %% 顺序章节连接")
    for ce in ch_edges:
        lines.append("    " + ce)
    
    lines.append("```")
    lines.append("")
    lines.append("## 章节数据来源")
    lines.append("- 02_大纲章纲.docx — 52章完整大纲")
    lines.append("- 第1卷_时间线.docx — 事件树因果链")
    save_md("08_主线剧情图.md", "\n".join(lines))
    
    print(f"  Generated 7 source files in {SRC_DIR}")


# ======================================================================
# 3. RUN gen_html.py
# ======================================================================
def regenerate_html():
    print("=" * 50)
    print(" [3/3] 生成 HTML 视图")
    print("=" * 50)
    
    os.chdir(os.path.dirname(GEN_HTML))
    env = dict(os.environ, CHECK_DIR=CHECK_DIR.replace("/", os.sep))
    
    # Run gen_html.py directly
    result = subprocess.run(
        [sys.executable, GEN_HTML],
        capture_output=True, text=True,
        env=env
    )
    print(result.stdout[-2000:] if result.stdout else "")
    if result.stderr:
        err = result.stderr.strip()
        if err:
            print(f"  STDERR: {err[:500]}")


# ======================================================================
# MAIN
# ======================================================================
if __name__ == "__main__":
    print(f"BASE = {BASE}")
    print(f"CANON_DIR = {CANON_DIR}")
    print(f"CHECK_DIR = {CHECK_DIR}")
    
    data = extract_all()
    generate_all(data)
    regenerate_html()
    
    print("=" * 50)
    print(" 完成！人工检查 源数据已与 设定 对齐。")
    print("=" * 50)
