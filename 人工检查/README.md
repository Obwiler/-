# 人工检查 — 第一卷可视化核查工具集（设定对齐版）

## 入口

打开 [index.html](index.html) 查看全部 8 个视图。

## 设计原则

**所有源数据严格对齐 E:\ZhuoMian\奥贝维勒\设定\ 内容。**
不手工编辑 源数据/ 下的 .md 文件，所有修改应通过以下流程完成：

1. 修改 设定/ 目录下的 docx 规范文档（如有需要）
2. 运行对齐管道自动更新 源数据/ 和 视图/
3. 刷新 index.html 查看全量视图

## 目录结构

`
人工检查/
├── index.html           # 所有视图的入口页面
├── PROJECT.yaml          # 子项目元数据（含设定对应关系）
├── README.md             # 本文件
├── 源数据/                # Mermaid 源文件（由对齐管道自动生成）
│   ├── 01_弧段结构图.md
│   ├── 02_角色关系图.md
│   ├── 03_时间线视图.md
│   ├── 04_伏笔追踪图.md
│   ├── 05_技术溯源图.md
│   ├── 06_势力分布图.md
│   └── 08_主线剧情图.md
├── 视图/                  # 生成的 HTML 视图
│   ├── 01_弧段结构图.html
│   ├── 02_角色关系图.html
│   ├── 03_时间线视图.html
│   ├── 04_伏笔追踪图.html
│   ├── 05_技术溯源图.html
│   ├── 06_势力分布图.html
│   ├── 07_世界地图.html    # 手工绘制 SVG（独立维护）
│   └── 08_主线剧情图.html
├── 日志/                  # 检查记录（新增此处）
└── _archive/             # 废弃的测试文件
`

## 生成流程

### 全量对齐管道（推荐）

`powershell
set CHECK_DIR=E:/ZhuoMian/奥贝维勒/人工检查
python ../脚本/工具/align_canonical.py
`

该命令依次：
1. 读取 设定/ 下 6 份 docx 规范文档
2. 提取规范数据并保存为 canonical_data.json
3. 重新生成 源数据/ 下全部 7 个 Mermaid 源文件
4. 调用 gen_html.py 重新生成 视图/ 下全部 8 个 HTML 视图
5. 更新 index.html

### 仅重新生成 HTML（不改源数据时用）

`powershell
set CHECK_DIR=E:/ZhuoMian/奥贝维勒/人工检查
python ../脚本/工具/gen_html.py
`

### 仅重新生成源数据（不改设定时用）

直接修改 源数据/ 下的 .md 后运行 gen_html.py 即可。
但请注意：下次运行 align_canonical.py 时所有手动修改会被覆盖。

## 视图与设定的对应关系

| 视图 | 源数据 | 渲染引擎 | 对应设定 docx |
|------|--------|----------|--------------|
| 弧段结构 | 01_.md | Mermaid（甘特图） | 02_大纲章纲.docx |
| 角色关系 | 02_.md | Cytoscape.js | 01_人物档案.docx + 04_世界观与势力.docx |
| 时间线 | 03_.md | ECharts（自定义） | 第1卷_时间线.docx |
| 伏笔追踪 | 04_.md | Cytoscape.js | 03_伏笔追踪.docx |
| 技术溯源 | 05_.md | Cytoscape.js | 04_世界观与势力.docx |
| 势力分布 | 06_.md | Cytoscape.js | 04_世界观与势力.docx + 01_人物档案.docx |
| 世界地图 | SVG（独立） | 手工绘制 | 04_世界观与势力.docx |
| 主线剧情 | 08_.md | Cytoscape.js | 02_大纲章纲.docx + 第1卷_时间线.docx |

## 已知问题

- dagre-d3 的 compound graph（setParent）在当前版本不支持中文子图名称，改用 cytoscape 渲染 04/05
- ECharts 时间线 gantt 解析器依赖 split(":") 而非正则，日期字段支持 "2025-04" 格式
- 所有视图依赖 CDN 加载三方库，首次加载需网络连接
- 07_世界地图.md 无 Mermaid 源数据，为手工绘制的独立 SVG
