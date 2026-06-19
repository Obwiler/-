# -*- coding: utf-8 -*-
"""Generate interactive HTML visualization pages from Mermaid .md files."""

import os, re, json, html as hlib
from gen_map_func import gen_world_svg

SRC = os.environ.get("CHECK_DIR", "E:/ZhuoMian/奥贝维勒/人工检查")
VIEWS_DIR = SRC + "/视图"
DATA_DIR = SRC + "/源数据"
TMPL_DIR = os.path.join(os.path.dirname(__file__), "gen_html_tmpl")

VIEWS = [
    ("01", "弧段结构", "gantt", "5个弧段的时间跨度与高潮分布", chr(128202)),
    ("02", "角色关系", "graph", "33个角色的阵营归属与联系", chr(128279)),
    ("03", "时间线", "gantt", "5条并行的主线时间轴", chr(9203)),
    ("04", "伏笔追踪", "graph", "9条伏笔的埋设到回收路径", chr(128269)),
    ("05", "技术溯源", "graph", "压制器技术的4个源头与交叉验证", chr(128300)),
    ("06", "势力分布", "graph", "4+阵营与武装冲突关系", chr(9876)),
    ("07", "世界地图", "map", "世界观地理与势力范围", chr(127758)),
    ("08", "主线剧情", "graph", "52章叙事推进与因果链", chr(128214)),
]

# Map view ID to filename base
FNAMES = {}
for num, label, _, _, _ in VIEWS:
    base = num + "_" + label
    # Check actual file on disk
    for f in os.listdir(DATA_DIR):
        if f.startswith(num + "_") and f.endswith(".md"):
            FNAMES[num] = f.replace(".md", "")
            break
    else:
        FNAMES[num] = base  # fallback

# Map view ID to template type
TMPL_MAP = {
    "01": "mermaid_gantt",
    "02": "cytoscape",
    "03": "echarts",
    "04": "cytoscape",
    "05": "cytoscape",
    "06": "cytoscape",
    "07": "map",
    "08": "cytoscape",
}

# ---- Template loading ----
TEMPLATES = {}
for tmpl_name in ["mermaid_gantt", "cytoscape", "echarts", "dagre", "map", "index"]:
    path = os.path.join(TMPL_DIR, tmpl_name + ".html")
    if os.path.exists(path):
        TEMPLATES[tmpl_name] = open(path, encoding="utf-8").read()
    else:
        print(f"WARNING: template not found: {path}")

# ---- Mermaid Parser ----
def parse_mermaid_graph(diagram):
    """Parse Mermaid graph (graph TB/LR) into nodes, edges, subgraphs."""
    nodes = {}
    edges = []
    current_subgraph = None
    subgraphs = {}
    
    for line in diagram.split("\n"):
        line = line.strip()
        if not line or line.startswith("%%"):
            continue
        
        # subgraph start
        sg = re.match(r"subgraph\s+(.+)", line)
        if sg:
            current_subgraph = sg.group(1).strip()
            subgraphs[current_subgraph] = current_subgraph
            continue
        if re.match(r"end", line):
            current_subgraph = None
            continue
        
        # Try edge first (handles A[label] -->|label| B[label] format)
        em = re.match(r"(\w+)\[([^\]]*)\]\s*([-.]*->)\s*\|?([^|]*)\|?\s*(\w+)\[([^\]]*)\]", line)
        if em:
            src, src_label, sty, lbl, dst, dst_label = em.group(1), em.group(2), em.group(3), em.group(4).strip(), em.group(5), em.group(6)
            edges.append({"from": src, "to": dst, "label": lbl, "style": sty, "type": "solid" if "-->" in sty else "dashed"})
            if src not in nodes:
                nodes[src] = {"id": src, "label": src_label.replace("<br/>", "\n"), "group": current_subgraph or "ungrouped"}
            if dst not in nodes:
                nodes[dst] = {"id": dst, "label": dst_label.replace("<br/>", "\n"), "group": current_subgraph or "ungrouped"}
            continue
        
        # Edge without labels: A --> B
        em2 = re.match(r"(\w+)\s*([-.]*->)\s*(\w+)", line)
        if em2:
            src, dst, sty = em2.group(1), em2.group(3), em2.group(2)
            edges.append({"from": src, "to": dst, "label": "", "style": sty, "type": "solid" if "-->" in sty else "dashed"})
            if src not in nodes:
                nodes[src] = {"id": src, "label": src, "group": current_subgraph or "ungrouped"}
            if dst not in nodes:
                nodes[dst] = {"id": dst, "label": dst, "group": current_subgraph or "ungrouped"}
            continue
        
        # Edge with label but no brackets: A -->|label| B
        em3 = re.match(r"(\w+)\s*([-.]*->)\s*\|?([^|]*)\|?\s*(\w+)", line)
        if em3:
            src, sty, lbl, dst = em3.group(1), em3.group(2), em3.group(3).strip(), em3.group(4)
            edges.append({"from": src, "to": dst, "label": lbl, "style": sty, "type": "solid" if "-->" in sty else "dashed"})
            if src not in nodes:
                nodes[src] = {"id": src, "label": src, "group": current_subgraph or "ungrouped"}
            if dst not in nodes:
                nodes[dst] = {"id": dst, "label": dst, "group": current_subgraph or "ungrouped"}
            continue
        
        # Standalone node: A[label]
        nm = re.match(r"(\w+)\[([^\]]+)\]", line)
        if nm:
            nid = nm.group(1)
            label = nm.group(2).replace("<br/>", "\n")
            group = current_subgraph or "ungrouped"
            if nid not in nodes:
                nodes[nid] = {"id": nid, "label": label, "group": group}
            continue
    
    return list(nodes.values()), edges, subgraphs

def parse_mermaid_gantt(diagram):
    """Parse Mermaid gantt diagram for ECharts timeline data."""
    sections = []
    current_section = None
    tasks = []
    milestones = []
    
    for line in diagram.split("\n"):
        line = line.strip()
        if not line or line.startswith("%%"):
            continue
        if line.startswith("title") or line.startswith("dateFormat") or line.startswith("axisFormat"):
            continue
        
        sg = re.match(r"section\s+(.+)", line)
        if sg:
            current_section = sg.group(1).strip()
            sections.append({"name": current_section})
            continue
        
        if ":" not in line:
            continue
        
        parts = line.split(":", 1)
        name = parts[0].strip()
        rest = parts[1].strip()
        
        is_crit = False
        if rest.startswith("crit"):
            is_crit = True
            rest = rest[4:].strip().lstrip(",").strip()
        elif rest.startswith("milestone"):
            rest = rest[9:].strip().lstrip(",").strip()
            fields = [f.strip() for f in rest.split(",")]
            if len(fields) >= 2:
                milestones.append({"name": name, "date": fields[0], "section": current_section})
            continue
        
        fields = [f.strip() for f in rest.split(",")]
        if len(fields) >= 3:
            tid = fields[0]
            date = fields[1]
            duration = fields[2]
        elif len(fields) == 2:
            tid = ""
            date = fields[0]
            duration = fields[1]
        else:
            continue
        
        tasks.append({
            "name": name,
            "id": tid,
            "date": date,
            "duration": duration,
            "section": current_section,
            "crit": is_crit
        })
    
    return sections, tasks, milestones

# ---- Nav generation ----
def gen_nav(current_vid):
    nav = []
    for num, label, ctype, desc, icon in VIEWS:
        fn = FNAMES.get(num, num + "_" + label) + ".html"
        cls = "a" if num == current_vid else ""
        nav.append(f"<a href=\"{fn}\" class=\"ni {cls}\" title=\"{desc}\"><span class=\"nii\">{icon}</span>{label}</a>")
    return "\n".join(nav)

# ---- Render extra content ----
def render_extra(text):
    if not text:
        return ""
    parts = ['<div class="ex">']
    in_t = False
    for ln in text.split("\n"):
        if ln.startswith("|") and ln.endswith("|"):
            cells = [c.strip() for c in ln.split("|")[1:-1]]
            if not in_t:
                in_t = True
                cols = "".join("<th>" + hlib.escape(c) + "</th>" for c in cells)
                parts.append("<table><thead><tr>" + cols + "</tr></thead><tbody>")
            elif all(c.startswith("-") for c in cells):
                continue
            else:
                parts.append("<tr>" + "".join("<td>" + hlib.escape(c).replace("\u2605", "\u2b50 ") + "</td>" for c in cells) + "</tr>")
        else:
            if in_t:
                parts.append("</tbody></table>"); in_t = False
            if ln.strip():
                parts.append("<p>" + hlib.escape(ln.strip()) + "</p>")
    if in_t:
        parts.append("</tbody></table>")
    parts.append("</div>")
    return "\n".join(parts)

# ---- Generate page functions ----
def gen_mermaid_gantt(vid, label, desc, diagram, extra):
    nav = gen_nav(vid)
    icon = [v[4] for v in VIEWS if v[0] == vid][0]
    tmpl = TEMPLATES["mermaid_gantt"]
    return tmpl.replace("__NAV__", nav).replace("__ICON__", icon).replace("__LABEL__", label).replace("__DESC__", desc).replace("__DIAGRAM__", diagram).replace("__EXTRA__", extra)

def gen_cytoscape(vid, label, desc, diagram, extra):
    nav = gen_nav(vid)
    icon = [v[4] for v in VIEWS if v[0] == vid][0]
    nodes, edges, subgraphs = parse_mermaid_graph(diagram)
    
    # Color mapping for groups
    group_colors = {
        # Character relationship graph (02) subgraph-level keys
        "辰夏·研究所": "#58a6ff",
        "辰夏·安界": "#79c0ff",
        "辰夏·军方": "#388bfd",
        "辰夏·明镜": "#a5d6ff",
        "边缘行者": "#bc8cff",
        "边缘行者阵营": "#bc8cff",
        "洛锡安魔法世界": "#3fb950",
        "赫尔曼": "#d29922",
        "赫尔曼联合指挥部": "#d29922",
        "国际其他": "#f0883e",
        "人类战力": "#f85149",
        "上古": "#8b949e",
        "辰夏阵营": "#58a6ff",
        "境外武装": "#f85149",
        "中立跨体系": "#f0883e",
        "核心层": "#58a6ff",
        "功能层": "#3fb950",
        "场景层": "#d29922",
        "反派/对抗": "#f85149",
        "国际": "#bc8cff",
        "中立/跨体系": "#f0883e",
    }
    group_colors_extra = {
        "弧段一 埋设": "#3fb950",
        "弧段二 埋设": "#d29922",
        "弧段三 埋设": "#bc8cff",
        "弧段四-五 回收": "#f85149",
        "上游源头": "#58a6ff",
        "辰夏分支": "#3fb950",
        "洛锡安分支": "#d29922",
        "联合指挥部分支": "#bc8cff",
        "下游交叉": "#f85149",
        "弧段一 发现基石": "#3fb950",
        "弧段二 局势扩大": "#58a6ff",
        "弧段三 峰会与湮灭": "#bc8cff",
        "弧段四 压制与并行": "#d29922",
        "弧段五 终局": "#f85149",
    }
    group_colors.update(group_colors_extra)
    default_color = "#8b949e"
    
    # Build cytoscape elements
    elements = {"nodes": [], "edges": []}
    main_ids = set()
    for n in nodes:
        lbl = n["label"].split("\n")[0]
        ld = n.get("id", "")
        if any(k in lbl or k in ld for k in ["★","李景宜","法尔肯","郑建国","沈渡","陆静澜","王秋","奥贝维勒","顾铭远"]):
            main_ids.add(ld)
    
    for n in nodes:
        g = n.get("group", "ungrouped")
        color = group_colors.get(g, default_color)
        nid = n["id"]
        w = "75px" if nid in main_ids else ("55px" if len(nodes) > 20 else "50px")
        elements["nodes"].append({
            "data": {
                "id": nid,
                "label": n["label"].split("\n")[0],
                "group": g,
                "color": color,
                "width": w,
                "fullLabel": n["label"]
            }
        })
    
    for e in edges:
        elements["edges"].append({
            "data": {
                "id": e["from"] + "_" + e["to"],
                "source": e["from"],
                "target": e["to"],
                "label": e["label"],
                "type": e.get("type", "solid")
            }
        })
    
    # Generate legend HTML
    used_groups = sorted(set(n.get("group", "ungrouped") for n in nodes))
    legend_html = "<div class=\"legend\">"
    for g in used_groups:
        color = group_colors.get(g, default_color)
        legend_html += f"<span class=\"legend-item\"><span class=\"legend-dot\" style=\"background:{color}\"></span>{g}</span>"
    legend_html += "</div>"
    
    # Generate JS
    elements_json = json.dumps(elements, ensure_ascii=False)
    group_colors_json = json.dumps(group_colors, ensure_ascii=False)
    
    js = f"""
(function() {{
    var cy = cytoscape({{
        container: document.getElementById("cy"),
        elements: {elements_json},
        style: [
            {{ selector: "node", style: {{ 
                "background-color": "data(color)",
                "label": "data(label)",
                "color": "#e6edf3",
                "font-size": "11px",
                "font-family": "-apple-system, BlinkMacSystemFont, \\"Segoe UI\\", \\"Microsoft YaHei\\", sans-serif",
                "text-valign": "center",
                "text-halign": "center",
                "width": "data(width)",
                "height": "data(width)",
                "border-width": "2px",
                "border-color": "#30363d",
                "border-opacity": 0.5
            }}}},
            {{ selector: "node:selected", style: {{ "border-color": "#58a6ff", "border-width": "3px" }} }},
            {{ selector: "node.highlighted", style: {{ "border-color": "#f0e68c", "border-width": "3px" }} }},
            {{ selector: "edge", style: {{
                "line-color": "#8b949e",
                "target-arrow-color": "#8b949e",
                "target-arrow-shape": "triangle",
                "curve-style": "bezier",
                "width": "1.5px",
                "arrow-scale": 0.8
            }}}},
            {{ selector: "edge[type = 'dashed']", style: {{ "line-style": "dashed", "width": "1px" }} }},
            {{ selector: "edge[label]", style: {{ "label": "data(label)", "font-size": "9px", "color": "#8b949e", "text-background-color": "#161b22", "text-background-opacity": 0.8, "text-background-padding": "2px" }} }}
        ],
        layout: {{ name: "cose", idealEdgeLength: 120, nodeRepulsion: 8000, gravity: 0.25, numIter: 1000, animate: false }},
        userZoomingEnabled: true,
        userPanningEnabled: true,
        boxSelectionEnabled: false
    }});
    
    window.cy = cy;
    // Auto-fit after layout
    setTimeout(function() {{ cy.fit(undefined, 50); }}, 100);
    
    // Click highlight with neighborhood + info
    cy.on("tap", "node", function(evt) {{
        var node = evt.target;
        cy.nodes().removeClass("highlighted");
        cy.edges().removeClass("highlighted");
        node.addClass("highlighted");
        node.neighborhood().nodes().addClass("highlighted");
        node.neighborhood().edges().addClass("highlighted");
        var lbl = node.data("label") || node.id();
        var grp = node.data("group") || "-";
        var nbr = node.neighborhood().nodes().length;
        document.getElementById("nodeInfo").innerHTML =
            "<b>" + lbl + "</b> <span style='color:var(--tx2)'>| " + grp + " | 邻接 " + nbr + " 节点</span>";
    }});

    // Hover edge emphasis
    cy.on("mouseover", "edge", function(evt) {{
        this.style({{ "width": 3, "line-color": "#f0e68c", "target-arrow-color": "#f0e68c" }});
    }});
    cy.on("mouseout", "edge", function(evt) {{
        this.style({{ "width": 1.5, "line-color": "#8b949e", "target-arrow-color": "#8b949e" }});
    }});

    // Click background to reset
    cy.on("tap", function(evt) {{
        if (evt.target === cy) {{
            cy.nodes().removeClass("highlighted");
            cy.edges().removeClass("highlighted");
            document.getElementById("nodeInfo").innerHTML = "<span style='color:var(--tx2)'>点击节点查看详情</span>";
        }}
    }});
}})();

function zoomIn() {{ if(!cy)return; cy.zoom(cy.zoom() * 1.3); cy.center(); }}
function zoomOut() {{ if(!cy)return; cy.zoom(cy.zoom() * 0.7); cy.center(); }}

function filterNodes(query) {{
    if (!cy) return;
    query = query.trim().toLowerCase();
    cy.nodes().forEach(function(n) {{
        var lbl = (n.data("label") || "").toLowerCase();
        var id = (n.id() || "").toLowerCase();
        var match = !query || lbl.indexOf(query) >= 0 || id.indexOf(query) >= 0;
        n.style("opacity", match ? 1 : 0.06);
        n.connectedEdges().style("opacity", match ? 1 : 0.03);
        n.style("border-color", match ? n.data("color") : (n.style("border-color") === "#f0e68c" ? "#f0e68c" : "#30363d"));
    }});
}}

function focusNode(query) {{
    if (!cy || !query) return;
    query = query.trim().toLowerCase();
    var best = null, bestScore = 0;
    cy.nodes().forEach(function(n) {{
        var lbl = (n.data("label") || "").toLowerCase();
        var id = (n.id() || "").toLowerCase();
        var score = 0;
        if (lbl === query || id === query) score = 3;
        else if (lbl.indexOf(query) >= 0 || id.indexOf(query) >= 0) score = 1;
        if (score > bestScore) {{ bestScore = score; best = n; }}
    }});
    if (best) {{
        filterNodes(query);
        cy.nodes().removeClass("highlighted");
        cy.edges().removeClass("highlighted");
        best.addClass("highlighted");
        best.neighborhood().nodes().addClass("highlighted");
        best.neighborhood().edges().addClass("highlighted");
        cy.animate({{ fit: {{ eles: best.neighborhood().add(best), padding: 80 }}, duration: 300 }});
        var lbl = best.data("label") || best.id();
        var grp = best.data("group") || "-";
        var nbr = best.neighborhood().nodes().length;
        document.getElementById("nodeInfo").innerHTML =
            "<b>" + lbl + "</b> <span style='color:var(--tx2)'>| " + grp + " | 邻接 " + nbr + " 节点</span>";
    }}
}}

function clearFilter() {{
    var inp = document.getElementById("searchInput");
    if (inp) {{ inp.value = ""; }}
    filterNodes("");
}}

var _egoActive = false;
function toggleEgo() {{
    if (!cy) return;
    _egoActive = !_egoActive;
    var btn = document.getElementById("egoBtn");
    if (btn) btn.classList.toggle("active", _egoActive);
    if (!_egoActive) {{
        cy.nodes().style("display", "element");
        cy.edges().style("display", "element");
        cy.fit(undefined, 50);
        return;
    }}
    var sel = cy.nodes(":selected");
    if (sel.length === 0) {{
        var info = document.getElementById("nodeInfo");
        if (info) info.innerHTML = "<span style='color:var(--tx2)">请先点击一个节点，再启用邻域模式</span>";
        _egoActive = false;
        if (btn) btn.classList.remove("active");
        return;
    }}
    var ego = sel[0];
    var hood = ego.neighborhood().add(ego);
    cy.nodes().not(hood).style("display", "none");
    cy.edges().not(hood.edges()).style("display", "none");
    cy.fit(hood, 80);
    var lbl = ego.data("label") || ego.id();
    document.getElementById("nodeInfo").innerHTML =
        "<b>" + lbl + "</b> <span style='color:var(--tx2)'>| 邻域模式</span>";
}}

function exportSVG() {{
    if (!cy) return;
    try {{
        var svgContent = cy.svg({{ full: true, scale: 2 }});
        var blob = new Blob([svgContent], {{ type: "image/svg+xml;charset=utf-8" }});
        var url = URL.createObjectURL(blob);
        var a = document.createElement("a");
        a.href = url;
        a.download = "graph.svg";
        a.click();
        URL.revokeObjectURL(url);
    }} catch(e) {{
        alert("导出需要 cytoscape-svg 扩展，请检查网络连接");
    }}
}}
"""
    
    tmpl = TEMPLATES["cytoscape"]
    return tmpl.replace("__NAV__", nav).replace("__ICON__", icon).replace("__LABEL__", label).replace("__DESC__", desc).replace("__DATA__", js).replace("__EXTRA__", legend_html + extra)


def gen_dagre(vid, label, desc, diagram, extra):
    nav = gen_nav(vid)
    icon = [v[4] for v in VIEWS if v[0] == vid][0]
    nodes, edges, subgraphs = parse_mermaid_graph(diagram)
    
    # Color by first subgraph or group
    group_colors = {
        "弧段一 埋设": "#3fb950",
        "弧段二 埋设": "#d29922",
        "弧段三 埋设": "#bc8cff",
        "弧段四-五 回收": "#f85149",
        "上游源头": "#58a6ff",
        "辰夏分支": "#3fb950",
        "洛锡安分支": "#d29922",
        "联合指挥部分支": "#bc8cff",
        "下游交叉": "#f85149",
    }
    group_colors_extra = {
        "弧段一 埋设": "#3fb950",
        "弧段二 埋设": "#d29922",
        "弧段三 埋设": "#bc8cff",
        "弧段四-五 回收": "#f85149",
        "上游源头": "#58a6ff",
        "辰夏分支": "#3fb950",
        "洛锡安分支": "#d29922",
        "联合指挥部分支": "#bc8cff",
        "下游交叉": "#f85149",
        "弧段一 发现基石": "#3fb950",
        "弧段二 局势扩大": "#58a6ff",
        "弧段三 峰会与湮灭": "#bc8cff",
        "弧段四 压制与并行": "#d29922",
        "弧段五 终局": "#f85149",
    }
    group_colors.update(group_colors_extra)
    default_color = "#8b949e"
    
    # Generate dagre-d3 data as JS
    g_nodes = []
    for n in nodes:
        g = n.get("group", "ungrouped")
        color = group_colors.get(g, default_color)
        g_nodes.append(f'g.setNode("{n["id"]}", {{label: "{n["label"].replace(chr(34), chr(39))}", style: "fill:{color};stroke:#30363d;stroke-width:1.5px;rx:4px;ry:4px", labelStyle: "fill:#e6edf3;font-size:12px;font-weight:500"}});')
    
    g_edges = []
    for e in edges:
        lbl = e["label"].replace(chr(34), chr(39))
        style = "stroke-dasharray: 5,5;" if e.get("type") == "dashed" else ""
        g_edges.append(f'g.setEdge("{e["from"]}", "{e["to"]}", {{label: "{lbl}", style: "{style}stroke:#8b949e;stroke-width:1.5px;fill:none", labelStyle: "fill:#8b949e;font-size:10px", arrowheadStyle: "fill:#8b949e"}});')
    
    # Build cluster data
    cluster_js = ""
    for sg_name in subgraphs:
        sg_nodes = [n["id"] for n in nodes if n.get("group") == sg_name]
        if sg_nodes:
            cluster_js += f'g.setNode("{sg_name}", {{label: "{sg_name}", style: "fill:#1c2333;stroke:#30363d;stroke-width:1.5px;rx:8px;ry:8px", labelStyle: "fill:#e6edf3;font-size:13px;font-weight:700" }});\n'
            for nid in sg_nodes:
                cluster_js += f'g.setParent("{nid}", "{sg_name}");\n'
    
    nodes_js = "\n    ".join(g_nodes)
    edges_js = "\n    ".join(g_edges)
    
    js = f"""
var render = new dagreD3.render();
var svg = d3.select("#graphSvg");
var svgGroup = svg.select("g");
var g = new dagreD3.graphlib.Graph({{compound: true}})
    .setGraph({{rankdir: "LR", nodesep: 60, ranksep: 80, marginx: 20, marginy: 20}})
    .setDefaultEdgeLabel(function() {{ return {{}}; }});

{nodes_js}
{edges_js}
{cluster_js}

render(svgGroup, g);
var svgEl = document.getElementById("graphSvg");
var bbox = svgGroup.node().getBBox();
svgEl.setAttribute("width", Math.max(bbox.width + 40, 800));
svgEl.setAttribute("height", Math.max(bbox.height + 40, 500));
svgEl.setAttribute("viewBox", [0, 0, bbox.width + 40, bbox.height + 40].join(" "));

window.dagreSvg = svg;
window.dagreSvgGroup = svgGroup;
window.dagreBbox = bbox;

function fitGraph() {{
    var b = window.dagreBbox;
    var svg = document.getElementById("graphSvg");
    svg.setAttribute("viewBox", [0, 0, b.width + 40, b.height + 40].join(" "));
}}
function zoomIn() {{
    var svg = document.getElementById("graphSvg");
    var vb = svg.getAttribute("viewBox").split(" ").map(Number);
    var w = (vb[2] - vb[0]) * 0.7;
    var h = (vb[3] - vb[1]) * 0.7;
    var cx = (vb[0] + vb[2]) / 2;
    var cy = (vb[1] + vb[3]) / 2;
    svg.setAttribute("viewBox", [cx - w/2, cy - h/2, w, h].join(" "));
}}
function zoomOut() {{
    var svg = document.getElementById("graphSvg");
    var vb = svg.getAttribute("viewBox").split(" ").map(Number);
    var w = (vb[2] - vb[0]) * 1.3;
    var h = (vb[3] - vb[1]) * 1.3;
    var cx = (vb[0] + vb[2]) / 2;
    var cy = (vb[1] + vb[3]) / 2;
    svg.setAttribute("viewBox", [cx - w/2, cy - h/2, w, h].join(" "));
}}
"""
    
    tmpl = TEMPLATES["dagre"]
    return tmpl.replace("__NAV__", nav).replace("__ICON__", icon).replace("__LABEL__", label).replace("__DESC__", desc).replace("__DATA__", js).replace("__EXTRA__", extra)

def gen_echarts(vid, label, desc, diagram, extra):
    nav = gen_nav(vid)
    icon = [v[4] for v in VIEWS if v[0] == vid][0]
    sections, tasks, milestones = parse_mermaid_gantt(diagram)
    
    # Build ECharts timeline option
    section_names = [s["name"] for s in sections]
    series = []
    
    section_colors = ["#58a6ff", "#3fb950", "#d29922", "#bc8cff", "#f85149", "#f0883e"]
    
    for si, sec_name in enumerate(section_names):
        sec_tasks = [t for t in tasks if t["section"] == sec_name]
        color = section_colors[si % len(section_colors)]
        tasks_data = []
        for t in sec_tasks:
            tasks_data.append({
                "name": t["name"],
                "value": [sec_name, t["date"], t["duration"]],
                "itemStyle": {"color": "#f85149" if t["crit"] else color}
            })
        series.append({
            "name": sec_name,
            "type": "bar",
            "stack": sec_name,
            "data": tasks_data,
            "itemStyle": {"color": color}
        })
    
    option = json.dumps({
        "tooltip": {"trigger": "item", "formatter": "{b}"},
        "legend": {"data": section_names, "textStyle": {"color": "#8b949e"}, "top": 0},
        "grid": {"left": "3%", "right": "4%", "bottom": "3%", "containLabel": True},
        "xAxis": {"type": "time", "axisLabel": {"color": "#8b949e", "fontSize": 11}, "splitLine": {"lineStyle": {"color": "#30363d"}}},
        "yAxis": {"type": "category", "data": section_names, "axisLabel": {"color": "#e6edf3", "fontSize": 12, "fontWeight": 600}, "splitLine": {"show": False}},
        "series": [{
            "type": "bar",
            "data": [],
            "markLine": {
                "symbol": "none",
                "data": [{"xAxis": "2025-04"}, {"xAxis": "2025-09"}, {"xAxis": "2026-09"}],
                "lineStyle": {"color": "#f85149", "width": 2, "type": "dashed"}
            }
        }]
    }, ensure_ascii=False)
    
    js = f"""
var chartDom = document.getElementById("chart");
var myChart = echarts.init(chartDom, "dark");
var option = {option};

// Convert timeline data to proper series
var dataset = {json.dumps(tasks, ensure_ascii=False)};

// Build proper data
var sections = {json.dumps(section_names, ensure_ascii=False)};
var colors = {json.dumps(section_colors[:len(section_names)], ensure_ascii=False)};

var seriesData = [];
sections.forEach(function(sec, idx) {{
    var secTasks = dataset.filter(function(t) {{ return t.section === sec; }});
    secTasks.forEach(function(t) {{
        var parts = t.date.split(/[-\\/]/);
        var dateStr = parts.length >= 2 ? parts[0] + "-" + parts[1].padStart(2, "0") : "2025-01";
        var value = t.duration.replace("w", "*7").replace("d", "*1");
        var days = 0;
        try {{ days = eval(value); }} catch(e) {{ days = 14; }}
        var startDate = new Date(dateStr);
        var endDate = new Date(startDate);
        endDate.setDate(endDate.getDate() + days);
        seriesData.push({{
            name: t.name,
            value: [sec, startDate.getTime(), endDate.getTime()],
            itemStyle: {{ color: t.crit ? "#f85149" : colors[idx] }}
        }});
    }});
}});

option = {{
    tooltip: {{
        trigger: "item",
        formatter: function(params) {{ return params.name + "<br/>" + params.value[0] + "<br/>" + new Date(params.value[1]).toISOString().slice(0,7); }}
    }},
    legend: {{ data: sections, textStyle: {{ color: "#8b949e" }}, top: 0 }},
    grid: {{ left: "12%", right: "4%", bottom: "6%", top: "10%", containLabel: true }},
    xAxis: {{
        type: "time",
        axisLabel: {{ color: "#8b949e", fontSize: 11 }},
        splitLine: {{ lineStyle: {{ color: "#30363d" }} }}
    }},
    yAxis: {{
        type: "category",
        data: sections,
        axisLabel: {{ color: "#e6edf3", fontSize: 12, fontWeight: 600 }},
        splitLine: {{ show: false }}
    }},
    series: [{{
        type: "custom",
        renderItem: function(params, api) {{
            var categoryIndex = api.value(0);
            var start = api.coord([api.value(1), categoryIndex]);
            var end = api.coord([api.value(2), categoryIndex]);
            var barHeight = 18;
            var rectWidth = end[0] - start[0];
            if (rectWidth < 2) rectWidth = 2;
            return {{
                type: "rect",
                shape: {{
                    x: start[0],
                    y: start[1] - barHeight/2,
                    width: rectWidth,
                    height: barHeight
                }},
                style: {{
                    fill: api.visual("color"),
                    stroke: "#30363d",
                    lineWidth: 0.5
                }}
            }};
        }},
        encode: {{ x: [1, 2], y: 0 }},
        data: seriesData
    }}]
}};

myChart.setOption(option);
window.addEventListener("resize", function() {{ myChart.resize(); }});
"""
    
    tmpl = TEMPLATES["echarts"]
    return tmpl.replace("__NAV__", nav).replace("__ICON__", icon).replace("__LABEL__", label).replace("__DESC__", desc).replace("__DATA__", js).replace("__EXTRA__", extra)

def gen_map(vid, label, desc, diagram, extra):
    """Generate SVG-based world map view."""
    nav = gen_nav(vid)
    icon = [v[4] for v in VIEWS if v[0] == vid][0]
    subgraphs = set()
    for line in diagram.split("\n"):
        m = re.search(r"subgraph\s+(.+)", line)
        if m:
            subgraphs.add(m.group(1).strip())
    
    legend_html = '<div class="legend">'
    color_map = {"辰夏": "#e06c75", "洛锡安": "#61afef", "加洛林": "#98c379",
                 "塞西尔": "#98c379", "赫尔曼": "#e5c07b", "境外活动区": "#c678dd"}
    for sg in sorted(subgraphs):
        c = color_map.get(sg.replace(" ",""), "#abb2bf")
        legend_html += '<span class="legend-item"><span class="legend-sq" style="background:%s"></span>%s</span>' % (c, sg)
    legend_html += "</div>"
    
    svg_tmpl = TEMPLATES.get("map", "")
    svg_body = gen_world_svg(subgraphs)
    return svg_tmpl.replace("__NAV__", nav).replace("__ICON__", icon).replace("__LABEL__", label).replace("__DESC__", desc).replace("__EXTRA__", legend_html + extra).replace("__SVG__", svg_body)


def gen_index():
    cards = []
    for num, label, ctype, desc, icon in VIEWS:
        fn = FNAMES.get(num, num + "_" + label) + ".html"
        tag_map = {"gantt": "甘特图", "graph": "交互图"}
        tag = tag_map.get(ctype, ctype)
        cards.append(f"<a class=\"card\" href=\"视图/{fn}\"><div class=\"ci\">{icon}</div><div class=\"cb\"><div class=\"ct\">{label}</div><div class=\"cd\">{desc}</div><span class=\"tag\">{tag}</span></div></a>")
    cards_html = "\n".join(cards)
    count = str(len(VIEWS))
    tmpl = TEMPLATES["index"]
    return tmpl.replace("__CARDS__", cards_html).replace("__COUNT__", count)


def load_diagram(fname):
    path = os.path.join(DATA_DIR, fname)
    if not os.path.exists(path):
        return None, ""
    c = open(path, encoding="utf-8").read()
    m = re.search(r"```mermaid\n(.+?)```", c, re.DOTALL)
    if not m:
        return None, ""
    return m.group(1).strip(), c[m.end():].strip()


if __name__ == "__main__":
    for num, label, ctype, desc, icon in VIEWS:
        fn_base = FNAMES.get(num, num + "_" + label)
        fn_md = fn_base + ".md"
        dia, rest = load_diagram(fn_md)
        if dia is None and num == "07":
            dia = "graph TB\nsubgraph 辰夏\nsubgraph 洛锡安\nsubgraph 加洛林\nsubgraph 塞西尔\nsubgraph 赫尔曼\nsubgraph 境外活动区"
        elif dia is None:
            print(f"  skip {fn_md} (no mermaid block)")
            continue
        
        extra = render_extra(rest)
        
        tmpl_type = TMPL_MAP.get(num, "mermaid_gantt")
        
        if tmpl_type == "skip":
            print(f"  skip {fn_base}.html (standalone)")
            continue
        elif tmpl_type == "mermaid_gantt":
            pg = gen_mermaid_gantt(num, label, desc, dia, extra)
        elif tmpl_type == "cytoscape":
            pg = gen_cytoscape(num, label, desc, dia, extra)
        elif tmpl_type == "dagre":
            pg = gen_dagre(num, label, desc, dia, extra)
        elif tmpl_type == "map":
            pg = gen_map(num, label, desc, dia, extra)
        elif tmpl_type == "echarts":
            pg = gen_echarts(num, label, desc, dia, extra)
        else:
            pg = gen_mermaid_gantt(num, label, desc, dia, extra)
        
        out = os.path.join(VIEWS_DIR, fn_base + ".html")
        open(out, "w", encoding="utf-8").write(pg)
        print(f"  OK  {fn_base}.html  ({len(pg)} bytes, {tmpl_type})")
    
    idx = gen_index()
    open(os.path.join(SRC, "index.html"), "w", encoding="utf-8").write(idx)
    print("  OK  index.html")
    print("DONE")



