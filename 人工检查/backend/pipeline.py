import os, re, json, docx
from datetime import datetime

BK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BK, "..", "frontend", "data")

def rd(p):
    doc = docx.Document(p)
    return "\n".join(t.text for t in doc.paragraphs)

def sv(name, data):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  {name}: {os.path.getsize(p)//1024} KB")

def load_json(fn):
    p = os.path.join(BK, fn + ".json")
    return json.load(open(p, "r", encoding="utf-8"))

def run():
    print("=== Obeweiler Pipeline v3 ===")
    chars = load_json("characters") + load_json("scene_chars")
    rels = load_json("relationships")
    chs = load_json("chapters")
    world = load_json("world")
    facs = load_json("factions")
    fsh = load_json("foreshadow")

    # Build relationship map
    rm = {}
    for src, tgt, lab, rt in rels:
        rm.setdefault(src, []).append({"target": tgt, "type": lab, "rtype": rt})
        rm.setdefault(tgt, []).append({"target": src, "type": lab, "rtype": rt})
    for c in chars:
        c["relationships"] = rm.get(c["id"], [])

    arcs = [
        ("arc1. H", 1, 13, "late spring 2025", "3mo"),
        ("arc2. F", 14, 21, "summer 2025", "3mo"),
        ("arc3. S", 22, 33, "early autumn 2025", "3d+2mo"),
        ("arc4. E", 34, 43, "f-autumn 2025 to s-2026", "12mo"),
        ("arc5. T", 44, 52, "s-2026 to winter", "4mo"),
    ]
    arc_data = [{"name": n, "start": s, "end": e, "time": t, "dur": d} for n,s,e,t,d in arcs]

    tl = [{"id": "ev"+str(i).zfill(3), "ch": "Ch"+str(d["number"]).zfill(3),
           "title": d["title"], "arc": d["arc"]} for i, d in enumerate(chs[:30])]

    result = {
        "metadata": {"title": "Obeweiler", "generated": datetime.now().isoformat(), "version": "3.0.0"},
        "world": world, "characters": chars, "chapters": chs,
        "arc_structure": arc_data, "foreshadow": fsh, "factions": facs,
        "timeline": tl,
    }
    sv("canonical.json", result)
    print(f"Done: {len(chars)} chars, {len(chs)} ch, {len(fsh)} fsh, {len(facs)} fac")

if __name__ == "__main__":
    run()
