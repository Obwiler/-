lines = open('E:/ZhuoMian/奥贝维勒/AI注意事项及规则/_clean_notbut.py', 'r', encoding='utf-8').read().split(chr(10))
# Line 89 (0-indexed 88) has syntax error
old = lines[88]
new = old.replace("非战术反应。）))]", "非战术反应。'))]")
lines[88] = new
open('E:/ZhuoMian/奥贝维勒/AI注意事项及规则/_clean_notbut.py', 'w', encoding='utf-8').write(chr(10).join(lines))
print('Line fixed:', new[:80])
