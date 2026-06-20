import os, re
src = "E:/ZhuoMian/奥贝维勒/人工检查"
tpl = '<!DOCTYPE html>\n<html lang="zh-CN"><head><meta charset="utf-8"><title>{t}</title>\n<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>\n<style>body{margin:20px;background:#fff}.mermaid{max-width:100%;overflow:auto}</style>\n<script>mermaid.initialize({startOnLoad:true,theme:"default",securityLevel:"loose"})</script></head><body>\n<div class="mermaid">\n{d}\n</div>\n</body></html>'
for f in os.listdir(src):
    if not f.endswith(".md") or f == "README.md":
        continue
    c = open(os.path.join(src, f), "r", encoding="utf-8").read()
    m = re.search(r"```mermaid\n(.+?)```", c, re.DOTALL)
    if not m:
        continue
    d = m.group(1).strip()
    open(os.path.join(src, f.replace(".md", ".html")), "w", encoding="utf-8").write(tpl.format(t=f.replace(".md","").replace("_"," "), d=d))
    print(f.replace(".md", ".html"))
idx = '<!DOCTYPE html>\n<html lang="zh-CN"><head><meta charset="utf-8"><title>\u89c6\u56fe\u5bfc\u822a</title></head><body>\n<h2>\u5965\u8d1d\u7ef4\u52d2 \u4eba\u5de5\u68c0\u67e5\u89c6\u56fe</h2>\n'
for f in sorted(os.listdir(src)):
    if f.endswith(".html") and f != "index.html":
        idx += '<a href="' + f + '" style="display:block;margin:12px 0;font-size:18px" target="_blank">' + f.replace(".html","").replace("_"," ") + '</a>\n'
open(os.path.join(src, "index.html"), "w", encoding="utf-8").write(idx + "</body></html>")
print("index.html")
