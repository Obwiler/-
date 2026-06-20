import re
path = 'E:/ZhuoMian/奥贝维勒/PROJECT.yaml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Update voice check reference
old_voice = '      script: "脚本/审核检查/（待创建）"'
new_voice = '      script: "脚本/审核检查/_audit_voice.py"'
content = content.replace(old_voice, new_voice)

# Update full audit reference
old_full = '      script: "脚本/审核检查/（全量脚本）"'
new_full = '      script: "脚本/审核检查/_audit_full.py"'
content = content.replace(old_full, new_full)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('PROJECT.yaml updated')
