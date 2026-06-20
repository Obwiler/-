import re
path = 'E:/ZhuoMian/奥贝维勒/PROJECT.yaml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old = "  completed_gates:\n    - \"不是句式清零（64处全部清除）\"\n    - \"角色线程植入（15角色全部激活）\"\n    - \"架构整改（根目录46到3文件）\"\n    - \"Git 初始化（98文件/6252行）\"\n  pending:\n    - \"角色声音自查脚本\"\n    - \"全量审计脚本整合\"\n    - \"番茄正文写作\""

new = "  completed_gates:\n    - \"不是句式清零（世界观20处+人物12处，2026-06-18）\"\n    - \"角色线程植入（11角色活法植入大纲，2026-06-18）\"\n    - \"架构整改（根目录干净，脚本目录分类框架完整）\"\n    - \"Git 初始化（98文件/6252行）\"\n    - \"角色激活方案落地（15角色独立子线程）\"\n  pending:\n    - \"角色声音自查脚本\"\n    - \"全量审计脚本整合\"\n    - \"番茄正文写作\"\n    - \"正文质量门跑通\""

content = content.replace(old, new)
with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('PROJECT.yaml updated')
