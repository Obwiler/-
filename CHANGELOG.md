# Changelog

## v0.2.0 (2026-06-20)

### 前端视图
- feat: 世界地图重构——基于 Natural Earth 110m 真实地理数据生成 SVG
- feat: 02_角色关系图增强——搜索聚焦、邻域模式、SVG 导出
- feat: 07_世界地图.md 源数据改为结构化表格（含 19 个关键地点坐标）
- fix: gen_html.py 地图集成修复（不再跳过 07 视图生成）
- docs: 更新 FULLSTACK_PROJECT.yaml 补齐所有必填字段

### 工具链
- feat: 恢复 gen_map_func.py 源码
- feat: 添加 mapdata/world_paths.json 地理路径数据资产
- fix: gen_html_tmpl/cytoscape.html 添加 cytoscape-svg 扩展 CDN

### 工程标准化
- docs: 创建 设计文档.md（Step 2 Design Phase）
- chore: 更新 .gitignore（移除过宽的 _*.py 模式）
- chore: 分支 codex/audit-worldmap-fix

## v0.1.0 (2026-06-19)
- 初始版本：8 个视图 + align_canonical.py 设定对齐管道