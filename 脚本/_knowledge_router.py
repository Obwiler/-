# -*- coding: utf-8 -*-
"""
规则仲裁路由 · knowledge_router.py
==================================
功能：当写作过程中出现规则冲突或模糊场景时，查询本路由确定
      以哪个文件/规则为准。

用法：
  python 脚本/_knowledge_router.py "查询内容"
  例如：python 脚本/_knowledge_router.py "战斗字数"
        python 脚本/_knowledge_router.py "逗号句号规则"

路由逻辑：
  1. 提取查询关键词
  2. 按优先级搜索各规范文件
  3. 输出匹配的规则原文+来源+P等级

文档优先级（从高到低）：
  1. 03_项目规范整合.md    （全书最高级）
  2. 00_写作风格规范.md    （写作风格细则）
  3. 03_写作模式规程.md    （快速查表）
  4. 正文_技巧积累.md       （经验技巧）
  5. 04_角色声音指南.md     （角色相关）
  6. 09_吸取教训.md         （背景参考）
"""

import os
import sys
import re

PROJECT = "E:/ZhuoMian/奥贝维勒"
RULES_DIR = os.path.join(PROJECT, "AI注意事项及规则")

# 搜索优先级
PRIORITY = [
    ("03_项目规范整合.md", "最高优先级"),
    ("00_写作风格规范.md", "写作风格细则"),
    ("03_写作模式规程.md", "快速规程"),
    ("04_角色声音指南.md", "角色声音"),
    ("正文_技巧积累.md", "写作技巧"),
    ("01_项目规则与约束.md", "项目约束"),
    ("10_角色声音自查.md", "角色自查"),
    ("11_终局写法策略.md", "终局策略"),
    ("09_吸取教训.md", "吸取教训"),
]

def search_in_file(filepath, query, priority_label):
    """在单个文件中搜索匹配的规则段落"""
    if not os.path.exists(filepath):
        return []
    
    try:
        text = open(filepath, encoding="utf-8").read()
    except:
        return []
    
    results = []
    lines = text.split("\n")
    
    # 拆分成以 ## 或 ### 开头的节段
    sections = re.split(r'\n(?=##+\s)', text)
    
    for sec in sections:
        sec_lower = sec.lower()
        query_lower = query.lower()
        
        # 检查标题或前300字符是否匹配
        header = sec.split("\n")[0] if sec else ""
        body = sec[:300] if len(sec) > 300 else sec
        
        # 精准匹配：关键词在标题中
        if query in header or query in body[:150]:
            # 提取节标题
            title_match = re.match(r'#+\s*(.+?)(?:\n|$)', sec)
            title = title_match.group(1).strip() if title_match else header[:60]
            
            # 提取规则前5行
            rule_lines = sec.split("\n")[:5]
            excerpt = "\n".join(line for line in rule_lines if line.strip())[:200]
            
            results.append({
                "file": os.path.basename(filepath),
                "title": title,
                "priority": priority_label,
                "excerpt": excerpt
            })
    
    return results


def main():
    if len(sys.argv) < 2:
        print("用法: python 脚本/_knowledge_router.py \"查询内容\"")
        print("示例: python 脚本/_knowledge_router.py \"战斗字数\"")
        return 1
    
    query = sys.argv[1]
    print(f"=== 规则仲裁路由 ===\n查询: \"{query}\"\n")
    
    all_results = []
    
    for filename, label in PRIORITY:
        filepath = os.path.join(RULES_DIR, filename)
        results = search_in_file(filepath, query, label)
        all_results.extend(results)
        
        for r in results:
            print(f"[优先级] {r['priority']}")
            print(f"[来源] {r['file']} → {r['title']}")
            print(f"[原文] {r['excerpt']}...")
            print()
    
    if not all_results:
        print("未找到匹配规则。请尝试其他关键词查询。")
        print("\n常用查询词：")
        common = [
            "字数", "战斗", "逗号", "句号", "破折号", "不是而是",
            "引号", "对话", "食堂", "P0", "P1", "角色声音",
            "五要素", "前因", "后果", "动机", "影响",
            "公文格式", "字体", "行距", "三线表",
            "李景宜", "周维安", "沈渡"
        ]
        print("  " + " / ".join(common))
        return 1
    
    # 命中排序
    print(f"共 {len(all_results)} 条匹配结果")
    return 0


if __name__ == "__main__":
    sys.exit(main())
