# -*- coding: utf-8 -*-
"""gen_map_func.py — world map SVG generator using Natural Earth data"""

import json, os

_MAPDATA_DIR = os.path.join(os.path.dirname(__file__), "mapdata")

_COLORS = {
    chr(36784)+chr(22799): "#e06c75", chr(27901)+chr(37428)+chr(23433): "#61afef",
    chr(21152)+chr(27901)+chr(26519): "#98c379", chr(22622)+chr(35199)+chr(23572): "#d19a66",
    chr(36154)+chr(23572)+chr(26364): "#e5c07b",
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
    lines.append("<svg viewBox=\"0 0 1000 600\" xmlns=\"http://www.w3.org/2000/svg\">")
    lines.append("  <rect x=\"0\" y=\"0\" width=\"1000\" height=\"600\" fill=\"#0d1b2a\"/>")

    for x in range(0, 1001, 200):
        lines.append(f"  <line x1=\"{x}\" y1=\"0\" x2=\"{x}\" y2=\"600\" stroke=\"#1a2a3a\" stroke-width=\"0.5\"/>")
    for y in range(0, 601, 150):
        lines.append(f"  <line x1=\"0\" y1=\"{y}\" x2=\"1000\" y2=\"{y}\" stroke=\"#1a2a3a\" stroke-width=\"0.5\"/>")

    for cont_name, cont_path in cp.items():
        if cont_path:
            lines.append(f"  <path d=\"{cont_path}\" fill=\"#1e2d3d\" fill-opacity=\"0.5\" stroke=\"#30363d\" stroke-width=\"0.5\"/>")

    cont_labels = {
        "诺瓦塞洲": (180, 100), "麦里达洲": (360, 340),
        "莱瑟尼亚洲": (480, 50), "迈赫特洲": (520, 330),
        "蔚洲": (880, 55), "塔斯曼尼亚洲": (870, 420), "南寒洲": (500, 580),
    }
    for cl, (cx, cy) in cont_labels.items():
        lines.append(f"  <text x=\"{cx}\" y=\"{cy}\" text-anchor=\"middle\" fill=\"#30363d\" font-size=\"9\" font-weight=\"600\">{cl}</text>")

    country_data = [
        ("辰夏", "#e06c75", 0.20, 1.5), ("洛锡安", "#61afef", 0.25, 2),
        ("加洛林", "#98c379", 0.20, 1.5), ("塞西尔", "#d19a66", 0.20, 1.5),
        ("赫尔曼", "#e5c07b", 0.20, 1.5),
    ]
    for cname, color, fill_op, sw in country_data:
        if not has(cname):
            continue
        path_data = ip.get(cname, "")
        if not path_data:
            continue
        lines.append(f"  <path class=\"region\" data-region=\"{cname}\" data-name=\"{cname}\"")
        lines.append(f"        d=\"{path_data}\"")
        lines.append(f"        fill=\"{color}\" fill-opacity=\"{fill_op}\" stroke=\"{color}\" stroke-width=\"{sw}\"/>")
        region_cities = [c for c in cities if c.get("group") == cname]
        if region_cities:
            avg_x = int(sum(c["x"] for c in region_cities) / len(region_cities))
            avg_y = int(sum(c["y"] for c in region_cities) / len(region_cities)) - 25
            lines.append(f"  <text x=\"{avg_x}\" y=\"{avg_y}\" class=\"region-label\" fill=\"{color}\" font-size=\"11\" font-weight=\"600\" text-anchor=\"middle\">{cname}</text>")

    if has("境外活动区") or any("边缘" in sg for sg in subgraphs):
        lines.append("  <path d=\"M560,170 L720,180 L750,210 L740,280 L670,310 L580,305 L530,270 L530,220 Z\"")
        lines.append("        fill=\"#c678dd\" fill-opacity=\"0.08\" stroke=\"#c678dd\" stroke-width=\"1\" stroke-dasharray=\"6,4\"/>")
        lines.append("  <text x=\"635\" y=\"245\" class=\"region-label-sm\" fill=\"#c678dd\" font-size=\"8\" text-anchor=\"middle\">边缘行者活动区</text>")

    descs = {
        "沙勒姆 (首都)": "赫尔曼最大港口城市，建国首都，归零行动执行地",
        "珠峰大本营": "奥贝维勒本体封印位置，终局共存仪式地点",
        "纽萨顿学院": "洛锡安最高学术机构，混血种教育中心",
        "格拉斯顿家族庄园": "四百年档案记录者，王秋抚养地",
        "东部沿海": "辰夏主要经济与人口中心",
        "中部平原": "行政区与研究所所在地，沈渡实验室",
        "西部高原": "辰夏与赫尔曼接壤的边境地带",
        "白崖沟": "辰夏与赫尔曼交界，主角越境路线起点",
        "废弃变电房": "王秋躲藏点与首次间接接触点",
        "红土坪仓库": "矫正学校名下仓库，王秋被发现地",
        "矫正中心": "王秋逃出的拘禁场所",
        "加洛林本部": "加洛林情报局所在地",
        "塞西尔特勤组": "塞西尔特种作战力量驻地",
        "克劳福德研究所": "塞西尔混血种研究核心机构",
        "赫尔曼北部聚居区": "边缘行者密集聚居区",
        "国际联合体总部": "国际外交与调解平台",
        "卡萨": "率先承认赫尔曼建交的三个国家之一",
    }
    for ci in cities:
        name = ci["name"]
        cx, cy = ci["x"], ci["y"]
        grp = ci.get("group", "")
        dot_color = _COLORS.get(grp, "#f0e68c")
        desc = descs.get(name, "")
        lines.append(f"  <circle class=\"city-dot\" data-name=\"{name}\" data-desc=\"{desc}\" cx=\"{cx}\" cy=\"{cy}\" r=\"4\" fill=\"{dot_color}\"/>")
        lines.append(f"  <text x=\"{cx + 7}\" y=\"{cy + 2}\" class=\"city-label\" fill=\"{dot_color}\" font-size=\"8\">{name}</text>")

    if has("辰夏") and has("赫尔曼"):
        lines.append("  <line x1=\"700\" y1=\"200\" x2=\"640\" y2=\"212\" stroke=\"#c678dd\" stroke-width=\"1.5\" stroke-dasharray=\"4,3\" opacity=\"0.7\"/>")
        lines.append("  <polygon points=\"640,212 645,209 645,215\" fill=\"#c678dd\" opacity=\"0.7\"/>")
        lines.append("  <text x=\"645\" y=\"206\" class=\"region-label-sm\" fill=\"#c678dd\" font-size=\"7\">李景宜越境路线</text>")

    if has("赫尔曼"):
        lines.append("  <circle cx=\"643\" cy=\"211\" r=\"30\" fill=\"none\" stroke=\"#f85149\" stroke-width=\"1\" stroke-dasharray=\"3,3\" opacity=\"0.4\"/>")
        lines.append("  <text x=\"643\" y=\"235\" class=\"region-label-sm\" fill=\"#f85149\" font-size=\"7\" text-anchor=\"middle\">归零行动覆盖</text>")

    lines.append("  <g transform=\"translate(10, 560)\">")
    lines.append("    <rect x=\"0\" y=\"0\" width=\"980\" height=\"35\" fill=\"#161b22\" fill-opacity=\"0.8\" rx=\"4\"/>")
    legend_items = [
        ("#e06c75", "辰夏"), ("#61afef", "洛锡安"),
        ("#98c379", "加洛林"), ("#d19a66", "塞西尔"),
        ("#e5c07b", "赫尔曼"), ("#c678dd", "边缘行者活动区"),
        ("#f85149", "归零行动"),
    ]
    lx = 15
    for lcolor, llabel in legend_items:
        lines.append(f"    <rect x=\"{lx}\" y=\"8\" width=\"10\" height=\"10\" fill=\"{lcolor}\" opacity=\"0.6\" rx=\"2\"/>")
        lines.append(f"    <text x=\"{lx + 14}\" y=\"16\" fill=\"#8b949e\" font-size=\"9\">{llabel}</text>")
        lx += 90 + len(llabel) * 6
    lines.append("    <text x=\"750\" y=\"16\" fill=\"#30363d\" font-size=\"8\">大陆轮廓 \u00b7 示意性质</text>")
    lines.append("  </g>")
    lines.append("  <text x=\"10\" y=\"25\" class=\"region-label-sm\" fill=\"#30363d\" font-size=\"11\" font-weight=\"600\">奥贝维勒 世界地图</text>")
    lines.append("</svg>")
    return "\n".join(lines)
