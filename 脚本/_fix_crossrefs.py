import docx, os
from docx.shared import Pt

path = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.docx"
bak = r"E:\ZhuoMian\奥贝维勒\设定\02_大纲章纲.xrefbak.docx"
if os.path.exists(bak): os.remove(bak)
os.rename(path, bak)

doc = docx.Document(bak)
changes = 0

# Fix each cross-reference paragraph
fixes = {
    # Para 151: was pointing to Ch037 for training design
    151: ('为第037章王秋训练方案的设计逻辑提供理论基础',
          '为李景宜判断王秋需要系统教育而非继续跟随自己提供能力评估基础'),
    # Paras 404, 500, 697: was pointing to Ch037 for training
    404: ('为第037章王秋天赋开发和系统训练提供人物层面的前置',
          '为第039章王秋被英国家族接走提供师徒关系基础'),
    500: ('为第037章王秋天赋开发和系统训练提供人物层面的前置',
          '为第039章王秋被英国家族接走提供师徒关系基础'),
    697: ('为第037章王秋天赋开发和系统训练提供关系起点。为弧段四和弧段五中王秋在李景宜决策中的角色提供前置',
          '为第039章王秋被英国家族接走提供关系起点。为第二卷中王秋从英国家族接受教育后的成长线设置前置'),
    # Paras 232, 392, 444, 540, 737: was pointing to Ch049 for 变电房留言
    232: ('为第049章王秋在变电房墙上添加最后一行字提供呼应。为第051章周维安的最后一条消息做情感铺垫。',
          '为第039章王秋在变电房墙上告别留言提供呼应起点。为第051章周维安的最后一条消息做情感铺垫。'),
    392: ('为弧段三王秋抵达沙勒姆峰会现场提供地理起点。为第049章王秋变电房最后留言形成跨弧段呼应。',
          '为弧段三王秋抵达沙勒姆峰会现场提供地理起点。为第039章王秋变电房告别留言形成跨弧段呼应。'),
    444: ('为第049章王秋返回变电房添加最后一行字形成跨弧段张力。',
          '为第039章王秋变电房告别留言形成跨弧段张力。'),
    540: ('为第049章王秋返回变电房添加最后一行字形成跨弧段张力。',
          '为第039章王秋变电房告别留言形成跨弧段张力。'),
    737: ('为第049章王秋返回变电房墙上添加最后一行字时的符号使用习惯做人物行为层面的前置。',
          '为第039章王秋变电房告别留言时的书写习惯做人物行为层面的前置。'),
}

for para_idx, (old_text, new_text) in fixes.items():
    if para_idx < len(doc.paragraphs):
        p = doc.paragraphs[para_idx]
        if old_text in p.text:
            # Replace text in all runs
            for run in p.runs:
                if old_text in run.text:
                    run.text = run.text.replace(old_text, new_text)
                    changes += 1
                    print(f"Fixed para {para_idx}: {old_text[:50]}...")
                    break
        else:
            print(f"WARNING: para {para_idx} text doesn't match expected!")
            print(f"  Expected: {old_text[:60]}...")
            print(f"  Actual: {p.text[:80]}...")

print(f"\nTotal fixes: {changes}")
doc.save(path)
print(f"Saved: {os.path.getsize(path)} bytes")