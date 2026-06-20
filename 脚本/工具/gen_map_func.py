# -*- coding: utf-8 -*-
"""gen_map_func.py — world map SVG generator using Natural Earth data"""

import json, os

_MAPDATA_DIR = os.path.join(os.path.dirname(__file__), "mapdata")

_COLORS = {
    chr(36784)+chr(22799): "#e06c75",
    chr(27901)+chr(37428)+chr(23433): "#61afef",
    chr(21152)+chr(27901)+chr(26519): "#98c379",
    chr(22622)+chr(35199)+chr(23572): "#d19a66",
    chr(36154)+chr(23572)+chr(26364): "#e5c07b",
    chr(20013)+chr(31435): "#8b949e",
}

def _load_paths():
    fp = os.path.join(_MAPDATA_DIR, "world_paths.json")
    if os.path.exists(fp):
        with open(fp, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"continentPaths": {}, "countryPaths": {}, "cities": []}

def gen_world_svg(subgraphs):
    data = _load_paths()
    cp = data.get("continentPaths", {})
    ip = data.get("countryPaths", {})
    cities = data.get("cities", [])

    has = lambda s: s in subgraphs or any(s in sg for sg in subgraphs)

    lines = []
    lines.append('<svg viewBox="0 0 1000 600" xmlns="http://www.w3.org/2000/svg">')
    lines.append('  <rect x="0" y="0" width="1000" height="600" fill="#0d1b2a"/>')

    # Grid lines
    for x in range(0, 1001, 200):
        lines.append(f'  <line x1="{x}" y1="0" x2="{x}" y2="600" stroke="#1a2a3a" stroke-width="0.5"/>')
    for y in range(0, 601, 150):
        lines.append(f'  <line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="#1a2a3a" stroke-width="0.5"/>')

    # Continent paths
    for cont_name, cont_path in cp.items():
        if cont_path:
            lines.append(f'  <path d="{cont_path}" fill="#1e2d3d" fill-opacity="0.5" stroke="#30363d" stroke-width="0.5"/>')

    # Continent labels
    cont_labels = {
        chr(35834)+chr(29926)+chr(22622)+chr(27901)+chr(24030): (180, 100),
        chr(40614)+chr(37324)+chr(36798)+chr(27901)+chr(24030): (360, 340),
        chr(33775)+chr(29702)+chr(23572)+chr(20122)+chr(27901)+chr(24030): (480, 50),
        chr(36829)+chr(36154)+chr(29305)+chr(27901)+chr(24030): (520, 330),
        chr(34030)+chr(27901)+chr(24030): (880, 55),
        chr(22612)+chr(26031)+chr(25933)+chr(23572)+chr(20122)+chr(27901)+chr(24030): (870, 420),
        chr(21335)+chr(23506)+chr(27901)+chr(24030): (500, 580),
    }
    for cl, (cx, cy) in cont_labels.items():
        lines.append(f'  <text x="{cx}" y="{cy}" text-anchor="middle" fill="#30363d" font-size="9" font-weight="600">{cl}</text>')

    # Country paths with colors
    country_data = [
        ("辰夏", "#e06c75", 0.20, 1.5),
        ("洛锡安", "#61afef", 0.25, 2),
        ("加洛林", "#98c379", 0.20, 1.5),
        ("塞西尔", "#d19a66", 0.20, 1.5),
        ("赫尔曼", "#e5c07b", 0.20, 1.5),
    ]
    for cname, color, fill_op, sw in country_data:
        if not has(cname):
            continue
        path_data = ip.get(cname, "")
        if not path_data:
            continue
        lines.append(f'  <path class="region" data-region="{cname}" data-name="{cname}"')
        lines.append(f'        d="{path_data}"')
        lines.append(f'        fill="{color}" fill-opacity="{fill_op}" stroke="{color}" stroke-width="{sw}"/>')
        region_cities = [c for c in cities if c.get("group") == cname]
        if region_cities:
            avg_x = int(sum(c["x"] for c in region_cities) / len(region_cities))
            avg_y = int(sum(c["y"] for c in region_cities) / len(region_cities)) - 25
            lines.append(f'  <text x="{avg_x}" y="{avg_y}" class="region-label" fill="{color}" font-size="11" font-weight="600" text-anchor="middle">{cname}</text>')

    # Background context countries (faded)
    for cname, path_data in ip.items():
        if cname in ("辰夏","洛锡安","加洛林","塞西尔","赫尔曼"):
            continue
        if path_data:
            lines.append(f'  <path d="{path_data}" fill="#1e3d5d" fill-opacity="0.08" stroke="#2a4a6a" stroke-width="0.3"/>')

    # Edgewalker zone overlay
    if has("境外活动区") or any("边缘" in sg for sg in subgraphs):
        lines.append('  <path d="M560,170 L720,180 L750,210 L740,280 L670,310 L580,305 L530,270 L530,220 Z"')
        lines.append('        fill="#c678dd" fill-opacity="0.08" stroke="#c678dd" stroke-width="1" stroke-dasharray="6,4"/>')
        lines.append('  <text x="635" y="245" class="region-label-sm" fill="#c678dd" font-size="8" text-anchor="middle">边缘行者活动区</text>')

    # City dots
    for ci in cities:
        name = ci["name"]
        cx, cy = ci["x"], ci["y"]
        grp = ci.get("group", "")
        dot_color = _COLORS.get(grp, "#f0e68c")
        desc = ci.get("desc", "")
        lines.append(f'  <circle class="city-dot" data-name="{name}" data-desc="{desc}" cx="{cx}" cy="{cy}" r="4" fill="{dot_color}"/>')
        lines.append(f'  <text x="{cx + 7}" y="{cy + 2}" class="city-label" fill="{dot_color}" font-size="8">{name}</text>')

    # Route: 李景宜越境
    if has("辰夏") and has("赫尔曼"):
        lines.append('  <line x1="714" y1="190" x2="633" y2="203" stroke="#c678dd" stroke-width="1.5" stroke-dasharray="4,3" opacity="0.7"/>')
        lines.append('  <polygon points="633,203 638,200 638,206" fill="#c678dd" opacity="0.7"/>')
        lines.append('  <text x="645" y="198" class="region-label-sm" fill="#c678dd" font-size="7">李景宜越境路线</text>')

    # 归零行动 coverage
    if has("赫尔曼"):
        lines.append('  <circle cx="633" cy="203" r="35" fill="none" stroke="#f85149" stroke-width="1" stroke-dasharray="3,3" opacity="0.4"/>')
        lines.append('  <text x="633" y="232" class="region-label-sm" fill="#f85149" font-size="7" text-anchor="middle">归零行动覆盖</text>')

    # Legend
    lines.append('  <g transform="translate(10, 560)">')
    lines.append('    <rect x="0" y="0" width="980" height="35" fill="#161b22" fill-opacity="0.8" rx="4"/>')
    legend_items = [
        ("#e06c75", "辰夏"), ("#61afef", "洛锡安"),
        ("#98c379", "加洛林"), ("#d19a66", "塞西尔"),
        ("#e5c07b", "赫尔曼"), ("#c678dd", "边缘行者活动区"),
        ("#f85149", "归零行动"),
    ]
    lx = 15
    for lcolor, llabel in legend_items:
        lines.append(f'    <rect x="{lx}" y="8" width="10" height="10" fill="{lcolor}" opacity="0.6" rx="2"/>')
        lines.append(f'    <text x="{lx + 14}" y="16" fill="#8b949e" font-size="9">{llabel}</text>')
        lx += 108
    lines.append('    <text x="750" y="16" fill="#30363d" font-size="8">大陆轮廓 · 示意性质</text>')
    lines.append('  </g>')
    lines.append('  <text x="10" y="25" class="region-label-sm" fill="#30363d" font-size="11" font-weight="600">奥贝维勒 世界地图</text>')
    lines.append('</svg>')
    return "\n".join(lines)
