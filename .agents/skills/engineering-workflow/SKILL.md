---
name: engineering-workflow
description: "工程化工作流 — 对标 fullstack-workflow 标准化流程的小说/创作项目管理适配版。Trigger immediately when user mentions any of: 工程, 工程化, 按工程标准, 工程审计, 架构优化, git备份, 提交git, git commit, git push, 质量门禁, 跑质量门, 审计脚本, 统一口径, 版本管理, semver, changelog, PROJECT.yaml, 架构整改, 目录结构优化, 清理废弃文件, 代码提交规范, 规范化提交, 全量审计, 项目元数据, 标准流程处理。Also trigger when the user explicitly asks to follow the fullstack-workflow, engineering standards, or project management protocols. Use whenever the user transitions from casual content work to systematic engineering operations."
---

# Engineering Workflow — 小说项目工程化管理

适配 fullstack-workflow v3.1 的标准化流程，针对小说/创作类项目进行裁剪。

## 核心原则

1. **所有工程操作必须走完整流程** — 不允许跳过 Plan → Execute → Verify → Commit → Tag 中的任何一个环节
2. **质量门在提交前跑** — PROJECT.yaml 中定义的 4 个 gate 脚本一个不能少
3. **每次修改必须有独立 commit** — 不允许"改了一堆东西一次性交"
4. **每次发布必须有 semver tag** — 不允许有 commit 无 tag
5. **每次上下文切换前做 context sync** — 更新 PROJECT.yaml/CHANGELOG/记忆锚点

## 标准流程（5步）

### Step 1 — Plan（Plan Mode）

**必须先进入 Plan Mode，输出修改方案，确认后再动手。** 不允许直接切工具操作。

Plan 输出应包含：
- 修改范围（文件/模块/影响域）
- 风险点（特别是文件格式/编码/路径引用）
- 质量门计划（哪些gate需要跑）
- 提交策略（一个commit还是一个序列）

### Step 2 — Execute

按方案执行修改。每完成一个逻辑单元停一下检查结果。

### Step 3 — Quality Gates（提交前必跑）

`
# 必须依次执行
python 脚本/审核检查/_audit_not.py       # 不是句式检查
python 脚本/审核检查/_audit_voice.py      # 角色声音检查
python 脚本/审核检查/audit_logic_chains.py  # 逻辑硬伤检查
python 脚本/审核检查/_audit_full.py       # 全量审计

# 所有 gate 退出码必须为 0
# 有残留必须修复后再提交，不允许带病提交
`

### Step 4 — Commit & Tag

`
git add -A
git commit -m "type: 描述（符合conventional commit规范）"
git tag vMAJOR.MINOR.PATCH
`

commit type 使用：feat / fix / chore / docs / refactor

### Step 5 — Context Sync

更新以下文件以反映当前状态：
- PROJECT.yaml — 修订记录/完成项/待办
- CHANGELOG.md — 版本变更摘要
- 记忆锚点.md — 当前状态/完成节点

---

## 本项目工程质量门定义

引用 PROJECT.yaml 中的 quality_gates 配置：

`yaml
quality_gates:
  pre_commit:
    - check: "不是句式检查"
      script: "脚本/审核检查/_audit_not.py"
      rule: "禁止否定-纠正结构"
    - check: "角色声音检查"
      script: "脚本/审核检查/_audit_voice.py"
      rule: "7个核心角色对白长度/风格匹配"
    - check: "逻辑硬伤检查"
      script: "脚本/审核检查/audit_logic_chains.py"
      rule: "因果链完整/动机链完整"
  pre_release:
    - check: "全量审计"
      script: "脚本/审核检查/_audit_full.py"
    - check: "伏笔追踪核验"
      ref: "设定/03_伏笔追踪.docx"
`

**硬性规则**：以上脚本在 commit 前必须全部执行且退出码为 0。有残留不提交。

---

## 提交规范

`
feat: 新增功能/内容（如：新增5个角色档案）
fix: 修复问题（如：修复大纲中的句式残留）
chore: 工程维护（如：更新PROJECT.yaml/git tag/清理文件）
docs: 文档更新（如：更新CHANGELOG/CONTEXT）
refactor: 架构调整（如：目录结构重组/脚本分类）
`

禁止使用无 type 的 commit message，禁止使用"更新"、"修改"等模糊描述。

---

## 关联文档

- PROJECT.yaml — 项目元数据（版本/质量门/文件引用）
- FULLSTACK_PROJECT.yaml — fullstack-workflow 适配（人工检查工具集）
- CHANGELOG.md — 版本变更历史
- 记忆锚点.md — 当前状态和上下文
- 其他/项目承接.md — 新人接入点
- 脚本/审核检查/ — 质量门脚本目录
