const app = {
    data: {}, vd: {}, cv: null,

    views: [
        {id:"arc", label:"弧段结构", ico:"\u25a3", desc:"5弧段52章的时间跨度和高潮分布"},
        {id:"relations", label:"角色关系", ico:"\u25c9", desc:"35个角色的阵营归属与联系拓扑"},
        {id:"timeline", label:"时间线", ico:"\u25b6", desc:"文历2025春至2026冬的事件链"},
        {id:"foreshadow", label:"伏笔追踪", ico:"\u25c7", desc:"11条伏笔的埋设与回收追踪"},
        {id:"tech", label:"技术溯源", ico:"\u2699", desc:"压制器技术的源头与分叉"},
        {id:"factions", label:"势力与机构", ico:"\u2694", desc:"6大派系与4大武装力量"},
        {id:"map", label:"世界地图", ico:"\u25b2", desc:"世界观地理、势力范围与关键路线"},
        {id:"plot", label:"剧情流向", ico:"\u25b6", desc:"52章叙事因果链全景"},
    ],

    async init() {
        await this.loadData();
        this.renderSidebar();
        this.route();
        window.addEventListener("hashchange", () => this.route());
    },

    async loadData() {
        const files = ["canonical","arc","relations","timeline","foreshadow","tech","factions","plot"];
        for (const f of files) {
            try {
                const r = await fetch("data/" + f + ".json");
                const d = await r.json();
                if (f === "canonical") this.data = d;
                else this.vd[f] = d;
            } catch(e) { console.warn(f, e); }
        }
    },

    renderSidebar() {
        const sb = document.getElementById("sidebar");
        if (!sb) return;
        const active = this.cv || "arc";
        let html = '<div class="grp">视图</div>';
        for (const v of this.views) {
            html += '<button class="nv' + (v.id === active ? " a" : "") + '" onclick="app.nav(\'' + v.id + '\')">';
            html += '<span class="ico">' + v.ico + '</span>' + v.label + '</button>';
        }
        sb.innerHTML = html;
    },

    nav(id) { this.cv = id; this.route(); window.location.hash = id; },

    route() {
        const v = this.views.find(x => x.id === (this.cv || "arc"));
        if (!v) return;
        this.cv = v.id;
        const t = document.getElementById("viewTitle");
        t.innerHTML = v.label + ' <span class="vd">' + v.desc + "</span>";
        this.renderSidebar();
        const c = document.getElementById("viewContainer");
        c.innerHTML = "";
        this[v.id === "map" ? "renderMap" :
            v.id === "plot" ? "renderPlot" :
            v.id === "arc" ? "renderArc" :
            v.id === "relations" ? "renderRelations" :
            v.id === "timeline" ? "renderTimeline" :
            v.id === "foreshadow" ? "renderForeshadow" :
            v.id === "tech" ? "renderTech" :
            "renderFactions"](c);
    },

    renderArc(c) {
        c.innerHTML = '<div id="chart"></div>';
        const data = this.vd.arc;
        if (!data || !data.arcs) return;
        const chart = echarts.init(document.getElementById("chart"), "dark");
        const colors = ["#3fb950","#58a6ff","#bc8cff","#d29922","#f85149"];
        const seriesData = [];
        data.arcs.forEach((arc, ai) => {
            if (!arc.chapters) return;
            arc.chapters.forEach(ch => {
                const start = new Date("2025-04-01");
                start.setDate(start.getDate() + (ch.number - 1) * 5);
                const end = new Date(start);
                end.setDate(end.getDate() + 3);
                seriesData.push({
                    name: "Ch" + String(ch.number).padStart(3,"0") + " " + ch.title,
                    value: [arc.name, start.getTime(), end.getTime()],
                    itemStyle: { color: ch.weight === "★★★" ? "#f85149" : colors[ai % colors.length] }
                });
            });
        });
        chart.setOption({
            tooltip: { trigger: "item", formatter: p => "<b>" + p.name + "</b>" },
            legend: { data: data.arcs.map(a => a.name), textStyle: {color:"#8b949e"}, top:0 },
            grid: { left: "16%", right: "4%", bottom: "8%", top: "12%" },
            xAxis: { type: "time", axisLabel: {color:"#8b949e",fontSize:11}, splitLine: {lineStyle:{color:"#30363d"}} },
            yAxis: { type: "category", data: data.arcs.map(a => a.name), axisLabel: {color:"#e6edf3",fontSize:12,fontWeight:600} },
            series: [{
                type: "custom", renderItem: function(p, api) {
                    const idx = api.value(0);
                    const start = api.coord([api.value(1), idx]);
                    const end = api.coord([api.value(2), idx]);
                    return { type: "rect", shape: { x: start[0], y: start[1] - 10, width: Math.max(end[0]-start[0],2), height: 20 }, style: { fill: api.visual("color"), stroke: "#30363d", lineWidth: 0.5 } };
                }, encode: { x: [1,2], y: 0 }, data: seriesData
            }]
        });
        window.addEventListener("resize", () => chart.resize());
    },

    renderRelations(c) {
        const data = this.vd.relations;
        c.innerHTML = '<div class="tb"><input id="relSearch" placeholder="搜索角色..." oninput="app.filterRel()"><button onclick="app.resetRel()">重置</button></div><div id="cy"></div><div class="info" id="relInfo">点击节点查看详情</div>';
        if (!data) return;
        const lc = {"核心层":"#f85149","功能层":"#d29922","场景层":"#58a6ff"};
        const nodes = data.characters.map(c => ({data: {id:c.id,label:c.name,faction:c.faction||"",layer:c.layer||"",color:lc[c.layer]||"#8b949e",desc:c.pos||""}}));
        const edges = [];
        for (const c of data.characters) {
            for (const r of (c.relationships||[])) {
                if (r.target) edges.push({data:{id:c.id+"_"+r.target,source:c.id,target:r.target,label:r.type||""}});
            }
        }
        const cy = cytoscape({
            container: document.getElementById("cy"),
            elements: {nodes, edges},
            style: [
                {selector:"node", style:{"background-color":"data(color)","label":"data(label)","color":"#e6edf3","font-size":"11px","text-valign":"center","text-halign":"center","width":"55px","height":"55px","border-width":"2px","border-color":"#30363d"}},
                {selector:"node.core", style:{"width":"70px","height":"70px","font-size":"12px"}},
                {selector:"edge", style:{"line-color":"#8b949e","target-arrow-color":"#8b949e","target-arrow-shape":"triangle","curve-style":"bezier","width":"1.2px","arrow-scale":0.7}},
                {selector:"edge[label]", style:{"label":"data(label)","font-size":"8px","color":"#8b949e","text-background-color":"#161b22","text-background-opacity":0.8,"text-background-padding":"2px"}},
                {selector:"node.highlighted", style:{"border-color":"#f0e68c","border-width":"3px"}},
            ],
            layout: {name:"cose", idealEdgeLength:130, nodeRepulsion:10000, gravity:0.3, numIter:800},
        });
        cy.nodes().filter(n => n.data("layer")==="核心层").addClass("core");
        cy.on("tap","node", function(e) {
            const n = e.target;
            cy.nodes().removeClass("highlighted"); cy.edges().removeClass("highlighted");
            n.addClass("highlighted"); n.neighborhood().nodes().addClass("highlighted"); n.neighborhood().edges().addClass("highlighted");
            document.getElementById("relInfo").innerHTML = "<b>"+n.data("label")+"</b> | "+n.data("faction")+" | "+n.data("layer") + (n.data("desc") ? "<br><span style='color:var(--tx2)'>"+n.data("desc")+"</span>" : "");
        });
        cy.on("tap", function(e) {
            if (e.target === cy) { cy.nodes().removeClass("highlighted"); cy.edges().removeClass("highlighted"); document.getElementById("relInfo").innerHTML = "点击节点查看详情"; }
        });
        window.ac = cy;
    },

    filterRel() {
        const q = document.getElementById("relSearch")?.value?.toLowerCase() || "";
        if (!window.ac) return;
        window.ac.nodes().forEach(n => { const m = !q || (n.data("label")||"").toLowerCase().includes(q); n.style("opacity", m?1:0.05); n.connectedEdges().forEach(e => e.style("opacity", m?1:0.02)); });
    },
    resetRel() {
        const inp = document.getElementById("relSearch"); if (inp) inp.value = "";
        if (window.ac) { window.ac.nodes().style("opacity",1); window.ac.edges().style("opacity",1); window.ac.nodes().removeClass("highlighted"); window.ac.edges().removeClass("highlighted"); }
    },

    renderTimeline(c) {
        const data = this.vd.timeline;
        c.innerHTML = '<div id="chart"></div><table><thead><tr><th>事件</th><th>章节</th><th>弧段</th></tr></thead><tbody></tbody></table>';
        if (!data || !data.events) return;
        const events = data.events;
        const chart = echarts.init(document.getElementById("chart"), "dark");
        chart.setOption({
            tooltip: {trigger:"axis", formatter: p => p[0]?.name || ""},
            xAxis: {type:"category", data: events.map(e => e.ch || ""), axisLabel:{rotate:45, color:"#8b949e", fontSize:10}},
            yAxis: {type:"value", show: false},
            series: [{type:"bar", data: events.map((_,i) => i+1), itemStyle:{color:"#3b82f6"}, barWidth: 8}],
            grid: {left:"2%", right:"2%", bottom:"20%", top:"2%"},
        });
        let tbody = "";
        for (const ev of events) {
            tbody += "<tr><td>" + (ev.description || ev.title || "") + "</td><td>" + (ev.ch || "") + "</td><td>" + (ev.arc || "") + "</td></tr>";
        }
        document.querySelector("#timelineTable") || document.querySelector("tbody") ? document.querySelector("table tbody").innerHTML = tbody : c.querySelector("table tbody").innerHTML = tbody;
    },

    renderForeshadow(c) {
        const data = this.vd.foreshadow;
        c.innerHTML = '<div class="lg"><span class="lg-it"><span class="lg-dt" style="background:#d29922"></span>已埋</span><span class="lg-it"><span class="lg-dt" style="background:#3fb950"></span>已回收</span><span class="lg-it"><span class="lg-dt" style="background:#f85149"></span>待回收</span></div><div id="cy"></div><table><thead><tr><th>编号</th><th>内容</th><th>类型</th><th>状态</th></tr></thead><tbody></tbody></table>';
        if (!data) return;
        const items = data.items || [];
        let tbody = "";
        for (const item of items) {
            const sc = item.status === "已回收" ? "sr" : item.status === "待回收" ? "sp" : "sb";
            tbody += "<tr><td>" + item.id + "</td><td>" + item.content + "</td><td>" + item.type + "</td><td class='"+sc+"'>"+item.status+"</td></tr>";
        }
        c.querySelector("table tbody").innerHTML = tbody;
        // Cytoscape for foreshadow links
        if (data.links && data.links.length) {
            const nds = [];
            const egs = [];
            const seen = new Set();
            for (const l of data.links) {
                if (!seen.has(l.source)) { nds.push({data:{id:l.source,label:l.source}}); seen.add(l.source); }
                if (!seen.has(l.target)) { nds.push({data:{id:l.target,label:l.target}}); seen.add(l.target); }
                egs.push({data:{id:l.id,source:l.source,target:l.target,label:l.id}});
            }
            const cy = cytoscape({
                container: document.getElementById("cy"),
                elements: {nodes:nds, edges:egs},
                style: [
                    {selector:"node", style:{"background-color":"#58a6ff","label":"data(label)","color":"#e6edf3","font-size":"10px","text-valign":"bottom","text-halign":"center","width":"30px","height":"30px"}},
                    {selector:"edge", style:{"line-color":"#8b949e","target-arrow-color":"#8b949e","target-arrow-shape":"triangle","curve-style":"bezier","width":"1px","arrow-scale":0.6}},
                    {selector:"edge[label]", style:{"label":"data(label)","font-size":"8px","color":"#8b949e","text-background-color":"#161b22","text-background-opacity":0.8,"text-background-padding":"2px"}},
                ],
                layout: {name:"breadthfirst", directed:true, spacingFactor:1.5},
            });
        }
    },

    renderTech(c) {
        const data = this.vd.tech;
        c.innerHTML = '<div class="cg"></div>';
        if (!data || !data.technologies) return;
        let html = "";
        for (const t of data.technologies) {
            html += '<div class="cd"><h3>' + t.name + '</h3><p>' + (t.description || t.origin || "") + '</p>';
            if (t.branches) {
                html += '<div style="margin-top:8px">';
                for (const b of t.branches) {
                    html += '<span class="tag">' + b.name + ": " + (b.desc || "") + '</span> ';
                }
                html += "</div>";
            }
            html += "</div>";
        }
        if (data.technologies.length === 0) html = "<p style='color:var(--tx2)'>暂无技术树数据</p>";
        c.querySelector(".cg").innerHTML = html;
    },

    renderFactions(c) {
        const data = this.vd.factions;
        const cd = this.data;
        c.innerHTML = '<div class="cg"></div>';
        let html = "";
        // Factions
        if (data && data.factions) {
            for (const f of data.factions) {
                html += '<div class="cd"><h3>' + f.name + '</h3><p>' + (f.desc || "") + '</p>';
                if (f.leader) html += '<div class="ld">领袖: ' + f.leader + "</div>";
                html += '<span class="tag">' + f.type + "</span></div>";
            }
        }
        // Armed forces
        if (cd && cd.armed_forces) {
            for (const f of cd.armed_forces) {
                html += '<div class="cd"><h3>' + f.name + '</h3><p>' + (f.desc || "") + '</p>';
                if (f.strength) html += '<div class="ld">兵力: ' + f.strength + "</div>";
                html += '<span class="tag">武装力量</span></div>';
            }
        }
        // Institutions
        if (cd && cd.institutions) {
            for (const f of cd.institutions) {
                html += '<div class="cd"><h3>' + f.name + '</h3><p>' + (f.desc || "") + '</p>';
                html += '<span class="tag">' + f.type + "</span></div>";
            }
        }
        c.querySelector(".cg").innerHTML = html;
    },

    renderMap(c) {
        c.innerHTML = '<div id="mapSvg" style="background:var(--bg2);border:1px solid var(--bd);border-radius:6px;overflow:hidden;padding:10px"></div><div class="info">世界地图示意：虚构简化版，不反映真实地理。点击区域可查看势力分布。</div>';
        // Load schematic map SVG
        fetch("map/index.html")
            .then(r => r.text())
            .then(html => {
                const m = html.match(/<svg[^>]*>[\s\S]*?<\/svg>/);
                if (m) {
                    document.getElementById("mapSvg").innerHTML = m[0];
                }
            })
            .catch(() => {
                // Fallback: inline the schematic map
                this.renderSchematicMap();
            });
    },

    renderSchematicMap() {
        // Inline fallback schematic map
        const c = document.getElementById("mapSvg");
        if (!c) return;
        c.innerHTML = '<svg viewBox="0 0 960 540" style="width:100%;height:100%;background:#0a0e17"><style>.r{fill:none;stroke:#30363d;stroke-width:.5}.c{fill:#1e293b;stroke:#334155}.f{fill:none;stroke:#475569;stroke-width:.5}.l{fill:#64748b;font-size:10px;font-family:sans-serif}.h{fill:#e2e8f0;font-size:12px;font-weight:700;font-family:sans-serif}.p{fill:none;stroke-width:2}.dot{fill:#e2e8f0}</style>' +
            '<rect width="960" height="540" fill="#0a0e17"/>' +
            // Grid
            (function(){let g="";for(let i=0;i<24;i++){let x=i*40;g+='<line x1="'+x+'" y1="0" x2="'+x+'" y2="540" class="r"/>'}for(let i=0;i<14;i++){let y=i*40;g+='<line x1="0" y1="'+y+'" x2="960" y2="'+y+'" class="r"/>'}return g})() +
            // Continents (simplified schematic shapes)
            // West continent - 洛锡安/高卢 region (Europe)
            '<path d="M200,180 Q220,160 260,165 Q290,170 300,190 Q310,210 290,230 Q270,240 250,235 Q230,230 220,210 Z" fill="#1a2332" stroke="#3b82f6" stroke-width="1.5"/>' +
            // Central continent - 赫尔曼/加洛林 region (Central/Eastern Europe)
            '<path d="M300,150 Q340,130 380,140 Q410,150 420,180 Q430,210 400,240 Q370,250 340,240 Q310,230 300,200 Z" fill="#1a2332" stroke="#60a5fa" stroke-width="1.5"/>' +
            // East continent - 辰夏 region (Asia)
            '<path d="M480,130 Q520,110 570,120 Q610,130 630,160 Q640,190 620,220 Q600,240 560,240 Q520,230 490,200 Q480,170 480,130 Z" fill="#1a2332" stroke="#f59e0b" stroke-width="1.5"/>' +
            // South continent - 塞西尔 region (Middle East/Africa)
            '<path d="M350,280 Q380,270 420,280 Q450,290 460,320 Q470,350 440,380 Q400,390 370,370 Q340,340 340,310 Z" fill="#1a2332" stroke="#f97316" stroke-width="1.5"/>' +
            // West far continent - 纽萨顿 (Americas)
            '<path d="M50,140 Q80,120 120,130 Q150,140 160,180 Q170,220 150,260 Q120,280 90,260 Q60,240 50,200 Z" fill="#1a2332" stroke="#22c55e" stroke-width="1.5"/>' +
            // Labels
            '<text x="120" y="160" class="h">纽萨顿</text>' +
            '<text x="220" y="150" class="h">洛锡安</text>' +
            '<text x="330" y="130" class="h">加洛林</text>' +
            '<text x="540" y="150" class="h">辰夏</text>' +
            '<text x="370" y="310" class="h">塞西尔</text>' +
            '<text x="250" y="200" class="h" style="font-size:9px">高卢</text>' +
            '<text x="320" y="200" class="h" style="font-size:9px">赫尔曼</text>' +
            // Cities
            '<circle cx="310" cy="185" r="4" class="dot" fill="#f97316"/> <text x="315" y="180" class="l">沙勒姆</text>' +
            '<circle cx="340" cy="210" r="3" class="dot"/> <text x="345" y="215" class="l">白崖沟</text>' +
            '<circle cx="560" cy="190" r="3" class="dot"/> <text x="565" y="195" class="l">变电房</text>' +
            '<circle cx="220" cy="230" r="3" class="dot"/> <text x="225" y="235" class="l">珠峰大本营</text>' +
            // Routes
            '<path d="M310,190 Q325,195 340,210" class="p" stroke="#f97316" stroke-dasharray="4,3"/>' +
            '<path d="M310,190 Q350,220 400,250 Q430,260 460,250 Q490,240 500,210" class="p" stroke="#f59e0b" stroke-dasharray="4,3" stroke-opacity=".5"/>' +
            // Legend
            '<rect x="10" y="500" width="960" height="30" fill="none"/>' +
            '<circle cx="20" cy="515" r="3" fill="#f97316"/> <text x="28" y="518" class="l">城市</text>' +
            '<line x1="80" y1="515" x2="110" y2="515" class="p" stroke="#f97316" stroke-dasharray="4,3"/> <text x="115" y="518" class="l">路线</text>' +
            '</svg>';
    },

    renderPlot(c) {
        const data = this.vd.plot;
        c.innerHTML = '<div class="tb"><button onclick="app.plotZ(1.3)">放大</button><button onclick="app.plotZ(0.7)">缩小</button><button onclick="app.plotFit()">适应</button></div><div id="cy"></div><div class="info" id="plotInfo">每章为一个节点，连线表示因果链</div>';
        if (!data) return;
        const ac = {"弧段一 猎杀工具":"#3fb950","弧段二 裂痕":"#58a6ff","弧段三 风暴":"#bc8cff","弧段四 余烬":"#d29922","弧段五 终局":"#f85149"};
        const ded = "#8b949e";
        const nodes = data.nodes.map(n => ({data:{id:n.id,label:n.label,arc:n.arc,weight:n.weight,color:ac[n.arc]||ded}}));
        const edges = data.edges.map(e => ({data:{id:e.source+"_"+e.target,source:e.source,target:e.target,label:e.label,isTrans:e.label==="transition"}}));
        const cy = cytoscape({
            container: document.getElementById("cy"),
            elements: {nodes, edges},
            style: [
                {selector:"node", style:{"background-color":"data(color)","label":"data(label)","color":"#e6edf3","font-size":"9px","text-valign":"center","text-halign":"center","width":"95px","height":"36px","shape":"roundrectangle","border-width":"2px","border-color":"#30363d","padding":"4px"}},
                {selector:"node[weight = '★★★']", style:{"border-color":"#f85149","border-width":"3px","width":"110px","height":"42px"}},
                {selector:"edge", style:{"line-color":"#8b949e","target-arrow-color":"#8b949e","target-arrow-shape":"triangle","curve-style":"bezier","width":"1.5px","arrow-scale":0.7}},
                {selector:"edge[isTrans = 'true']", style:{"line-color":"#f0e68c","width":"2px","line-style":"dashed"}},
                {selector:"edge[label]", style:{"label":"data(label)","font-size":"8px","color":"#8b949e","text-background-color":"#161b22","text-background-opacity":0.8,"text-background-padding":"2px"}},
            ],
            layout: {name:"breadthfirst", directed:true, spacingFactor:1.0, maximalAdjustments:100, avoidOverlap:true},
        });
        cy.on("tap","node", function(e) {
            const n = e.target;
            cy.nodes().removeClass("highlighted"); cy.edges().removeClass("highlighted");
            n.addClass("highlighted"); n.neighborhood().nodes().addClass("highlighted"); n.neighborhood().edges().addClass("highlighted");
            document.getElementById("plotInfo").innerHTML = "<b>"+n.data("label")+"</b> | "+n.data("arc")+" | "+n.data("weight");
        });
        cy.on("tap", function(e) {
            if (e.target === cy) { cy.nodes().removeClass("highlighted"); cy.edges().removeClass("highlighted"); document.getElementById("plotInfo").innerHTML = "每章为一个节点，连线表示因果链"; }
        });
        window.pc = cy;
        setTimeout(() => { try { cy.fit(undefined, 40); } catch(e) {} }, 200);
    },
    plotZ(f) { if (window.pc) try { window.pc.zoom(window.pc.zoom() * f); window.pc.center(); } catch(e) {} },
    plotFit() { if (window.pc) try { window.pc.fit(undefined, 40); } catch(e) {} },
};

document.addEventListener("DOMContentLoaded", () => app.init());
