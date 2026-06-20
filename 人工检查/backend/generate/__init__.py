import os, json

BK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(BK, "frontend", "data")

def load_json(fn):
    p = os.path.join(BK, "backend", fn + ".json")
    return json.load(open(p, "r", encoding="utf-8"))

def load_canonical():
    p = os.path.join(OUT, "canonical.json")
    return json.load(open(p, "r", encoding="utf-8"))

def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"  {name}: {os.path.getsize(p)//1024} KB")

def gen_relations(chars):
    return {"characters": chars}

def gen_timeline(tl):
    return {"events": tl}

def gen_foreshadow(fs):
    links = []
    for f in fs:
        if f.get("recover"):
            links.append({"source": f["bury"], "target": f["recover"], "id": f["id"]})
    return {"items": fs, "links": links, "counts": {"buried": sum(1 for f in fs if f["status"]=="已埋"), "pending": sum(1 for f in fs if f["status"]=="待回收")}}

def gen_tech(tech):
    return {"technologies": tech}

def gen_plot(chapters):
    nodes = [{"id":"ch"+str(c["number"]).zfill(3), "label":"Ch"+str(c["number"]).zfill(3)+" "+c["title"], "arc":c["arc"], "weight":c["weight"]} for c in chapters]
    edges = []
    for i in range(len(chapters)-1):
        lbl = "transition" if chapters[i]["arc"] != chapters[i+1]["arc"] else "forward"
        edges.append({"source":"ch"+str(chapters[i]["number"]).zfill(3), "target":"ch"+str(chapters[i+1]["number"]).zfill(3), "label":lbl})
    return {"nodes": nodes, "edges": edges}

def gen_factions(facs):
    return {"factions": facs}

def gen_arc(arcs):
    return {"arcs": arcs}

def run():
    print("=== Generating views ===")
    try:
        cdata = load_canonical()
    except:
        print("ERROR: Run pipeline first!")
        return
    ch = cdata["chapters"]
    gens = [
        ("relations.json", gen_relations(cdata["characters"])),
        ("timeline.json", gen_timeline(cdata["timeline"])),
        ("foreshadow.json", gen_foreshadow(cdata["foreshadow"])),
        ("tech.json", gen_tech(load_json("tech"))),
        ("plot.json", gen_plot(ch)),
        ("factions.json", gen_factions(cdata["factions"])),
        ("arc.json", gen_arc(cdata["arc_structure"])),
    ]
    for name, data in gens:
        save(name, data)
    print("Done generating views")

if __name__ == "__main__":
    run()
