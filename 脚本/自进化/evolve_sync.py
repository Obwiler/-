# -*- coding: utf-8 -*-
"""
自进化同步脚本 · evolve_sync.py
===============================
功能：扫描 09_吸取教训.md 的最新条目，分类（新规则/规则补充/案例记录），
      自动同步到 00_写作风格规范.md 和 03_写作模式规程.md。

用法：python 脚本/自进化/evolve_sync.py
      可选参数 --dry-run：仅报告不修改
      可选参数 --last=N：只检查最近N条吸取教训

工作流：
  1. 读取 09_吸取教训.md 全文
  2. 按日期区块分段解析最新条目
  3. 每条判定类型（新规则/规则补充/案例记录）
  4. 新规则 → 写入 00_写作风格规范.md 对应节
  5. 规则补充 → 更新 00_写作风格规范.md 已有节
  6. 案例记录 → 归档到 正文_技巧积累.md
  7. 更新 03_写作模式规程.md 的P0/P1/P2列表
  8. 输出同步报告

依赖：无外部依赖，仅使用标准库 os/re/datetime
"""

import os
import re
import sys
import datetime

PROJECT = "E:/ZhuoMian/奥贝维勒"
LESSONS_FILE = os.path.join(PROJECT, "AI注意事项及规则", "09_吸取教训.md")
STYLE_FILE = os.path.join(PROJECT, "AI注意事项及规则", "00_写作风格规范.md")
PROCEDURE_FILE = os.path.join(PROJECT, "AI注意事项及规则", "03_写作模式规程.md")
TIPS_FILE = os.path.join(PROJECT, "AI注意事项及规则", "正文_技巧积累.md")

DRY_RUN = "--dry-run" in sys.argv
LAST_N = None
for a in sys.argv:
    if a.startswith("--last="):
        try: LAST_N = int(a.split("=")[1])
        except: pass

def log(msg, level="INFO"):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] [{level}] {msg}")

def parse_lessons(text):
    """将吸取教训逐条解析为结构化字典"""
    entries = []
    # 按日期区块切分（## 2026-xx-xx 格式）
    date_blocks = re.split(r'\n##\s+(\d{4}-\d{2}-\d{2})', text)
    if len(date_blocks) < 2:
        # 尝试另一种格式
        date_blocks = re.split(r'##\s+(\d{4}-\d{2}-\d{2})', text)
    
    current_date = "unknown"
    for i, block in enumerate(date_blocks):
        block = block.strip()
        if not block:
            continue
        if re.match(r'^\d{4}-\d{2}-\d{2}', block[:12]):
            current_date = block[:10]
            continue
        
        # In this block, find individual lessons
        # 教训命名规则: ### 教训X：标题 或 ### 教训：标题
        lessons = re.findall(r'###\s*教训.*?\n(.*?)(?=\n###\s*教训|\n##\s*\d{4}|\Z)', block, re.DOTALL)
        
        # Also look for inline 教训： pattern
        inline_lessons = re.findall(r'###?\s*教训[：:](.*?)(?=\n###?\s|\Z)', block, re.DOTALL)
        
        for ls in lessons:
            ls = ls.strip()
            if ls and len(ls) > 20:
                entries.append({"date": current_date, "text": ls, "type": classify_lesson(ls)})
        
        for ls in inline_lessons:
            ls = ls.strip()
            if ls and len(ls) > 20:
                entries.append({"date": current_date, "text": ls, "type": classify_lesson(ls)})
    
    # Remove duplicates by text
    seen = set()
    unique = []
    for e in entries:
        key = e["text"][:60]
        if key not in seen:
            seen.add(key)
            unique.append(e)
    
    return unique

def classify_lesson(text):
    """判定条目类型"""
    # 关键字判定
    lower = text.lower()
    
    # 如果包含"发现时间"但不含"纠正" → 可能是不完整条目
    if "发现时间" in lower and "纠正" not in lower:
        return "incomplete"
    
    # 新规则判定：包含"禁止/禁用/必须/不允许/一律"等明确命令词
    rule_keywords = ["禁止", "禁用", "必须", "不允许", "一律", "绝对", "全文",
                     "不能出现", "不得", "严禁", "应当", "需要", "写作时"]
    # 规则补充判定：包含"纠正：""纠正一""新的规则"
    supplement_keywords = ["补充", "追加", "修正为", "调整", "改为"]
    
    has_rule = any(kw in text for kw in rule_keywords)
    has_supplement = any(kw in text for kw in supplement_keywords)
    has_problem = "问题" in text[:200]
    
    if has_rule and not has_supplement:
        # 检查是否有明确的禁止性内容
        if any(kw in text[:300] for kw in ["禁止", "禁用", "不使用", "不能"]):
            return "new_rule"
        return "rule_supplement"
    elif has_supplement:
        return "rule_supplement"
    elif "案例" in text[:200] or "示例" in text[:200]:
        return "case_example"
    elif has_problem:
        # 有问题描述+纠正 → 规则补充
        if "纠正" in text:
            return "rule_supplement"
        return "case_example"
    else:
        return "case_example"

def sync_to_style_file(entries, dry_run):
    """将新规则/规则补充同步到 00_写作风格规范.md"""
    if not os.path.exists(STYLE_FILE):
        log(f"样式文件不存在: {STYLE_FILE}", "WARN")
        return
    
    style = open(STYLE_FILE, encoding="utf-8").read()
    changes_made = 0
    
    for entry in entries:
        if entry["type"] in ("new_rule", "rule_supplement"):
            # 提取前三行作为规则标题
            lines = entry["text"].split("\n")
            title_candidate = lines[0][:60] if lines else "未命名规则"
            
            # 如果样式文件中包含同样标题前缀，视为补充；否则视为新增
            if title_candidate[:20] in style:
                log(f"  规则已存在: {title_candidate[:40]}... → 跳过（如需补充请手动处理）", "INFO")
                continue
            
            if not dry_run:
                # 追加到文件末尾（请在后续手动整理到对应节）
                with open(STYLE_FILE, "a", encoding="utf-8") as f:
                    f.write(f"\n\n### 自进化新增: {title_candidate}\n{entry['text']}\n")
                log(f"  已追加到样式文件: {title_candidate[:40]}...", "OK")
            else:
                log(f"  [干运行] 将追加: {title_candidate[:40]}...", "INFO")
            changes_made += 1
    
    if changes_made == 0 and not dry_run:
        log("  样式文件无新规则需要同步", "INFO")
    return changes_made

def sync_to_procedure(entries, dry_run):
    """将新P0/P1规则同步到 03_写作模式规程.md"""
    if not os.path.exists(PROCEDURE_FILE):
        log(f"规程文件不存在: {PROCEDURE_FILE}", "WARN")
        return
    
    proc = open(PROCEDURE_FILE, encoding="utf-8").read()
    changes = 0
    
    for entry in entries:
        if entry["type"] != "new_rule":
            continue
        
        # 检测是否涉及P0规则关键词
        text = entry["text"]
        is_p0 = any(kw in text[:200] for kw in ["禁止", "禁用", "不使用", "不能", "绝对"])
        section = "### P0绝对禁止" if is_p0 else "### P1硬性要求"
        
        # 检查P0/P1节是否存在
        if section not in proc:
            log(f"  规程文件中无 {section} 节", "WARN")
            continue
        
        # 提取规则要点（第一行或"纠正"后的第一行）
        lines = text.split("\n")
        rule_point = ""
        for line in lines:
            line = line.strip()
            if line.startswith("纠正") or line.startswith("教训") or line.startswith("问题"):
                continue
            if line and len(line) > 15:
                rule_point = line[:80]
                break
        if not rule_point:
            rule_point = lines[1][:80] if len(lines) > 1 else lines[0][:80]
        
        # 检查是否已存在
        if rule_point[:15] in proc:
            log(f"  规程已包含: {rule_point[:40]}... → 跳过", "INFO")
            continue
        
        if not dry_run:
            # 插入到对应节的第一条之后
            marker = section + "\n"
            idx = proc.find(marker)
            if idx > 0:
                insert_pos = idx + len(marker)
                new_entry = f"- {rule_point} [P0]\n" if is_p0 else f"- {rule_point} [P1]\n"
                if new_entry not in proc:
                    proc = proc[:insert_pos] + new_entry + proc[insert_pos:]
                    open(PROCEDURE_FILE, "w", encoding="utf-8").write(proc)
                    log(f"  已插入规程: {rule_point[:40]}...", "OK")
                    changes += 1
        else:
            log(f"  [干运行] 将插入规程: {rule_point[:40]}...", "INFO")
            changes += 1
    
    return changes

def archive_to_tips(entries, dry_run):
    """将案例记录同步到 正文_技巧积累.md"""
    if not os.path.exists(TIPS_FILE):
        log(f"技巧文件不存在: {TIPS_FILE}", "WARN")
        return
    
    tips = open(TIPS_FILE, encoding="utf-8").read()
    changes = 0
    today = datetime.date.today().isoformat()
    
    for entry in entries:
        if entry["type"] not in ("case_example",):
            continue
        
        # 提取标题
        lines = entry["text"].split("\n")
        title = lines[0][:60] if lines else "未命名案例"
        
        # 检查重复
        if title[:20] in tips:
            continue
        
        if not dry_run:
            with open(TIPS_FILE, "a", encoding="utf-8") as f:
                f.write(f"\n\n## 自进化同步 · {today}\n### {title}\n{entry['text']}\n")
            log(f"  已归档到技巧积累: {title[:40]}...", "OK")
        else:
            log(f"  [干运行] 将归档: {title[:40]}...", "INFO")
        changes += 1
    
    return changes

def main():
    log("=== evolve_sync: 自进化同步开始 ===")
    if DRY_RUN:
        log("干运行模式：仅报告不修改")
    
    if not os.path.exists(LESSONS_FILE):
        log(f"吸取教训文件不存在: {LESSONS_FILE}", "ERROR")
        return 1
    
    text = open(LESSONS_FILE, encoding="utf-8").read()
    entries = parse_lessons(text)
    log(f"共解析出 {len(entries)} 条吸取教训条目")
    
    # 分类统计
    types = {}
    for e in entries:
        types[e["type"]] = types.get(e["type"], 0) + 1
    for t, c in types.items():
        log(f"  {t}: {c}条")
    
    # 如果指定 --last=N，只取最近N条
    if LAST_N and LAST_N < len(entries):
        entries = entries[-LAST_N:]
        log(f"限制为最近{LAST_N}条")
    
    # 1. 同步到样式文件
    new_rules = [e for e in entries if e["type"] in ("new_rule", "rule_supplement")]
    if new_rules:
        log(f"\n--- 同步到 00_写作风格规范.md ({len(new_rules)}条) ---")
        c1 = sync_to_style_file(new_rules, DRY_RUN)
    else:
        log("\n--- 同步到 00_写作风格规范.md: 无新规则 ---")
        c1 = 0
    
    # 2. 同步到规程文件
    if new_rules:
        log(f"\n--- 同步到 03_写作模式规程.md ({len(new_rules)}条) ---")
        c2 = sync_to_procedure(new_rules, DRY_RUN)
    else:
        log("\n--- 同步到 03_写作模式规程.md: 无新规则 ---")
        c2 = 0
    
    # 3. 归档案例到技巧积累
    cases = [e for e in entries if e["type"] == "case_example"]
    if cases:
        log(f"\n--- 归档到 正文_技巧积累.md ({len(cases)}条) ---")
        c3 = archive_to_tips(cases, DRY_RUN)
    else:
        log("\n--- 归档到 正文_技巧积累.md: 无新案例 ---")
        c3 = 0
    
    log(f"\n=== 同步完成: 样式{c1}/规程{c2}/技巧{c3} ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())
