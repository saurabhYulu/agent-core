#!/usr/bin/env python3
"""Build ONE merged single-page app (requirements_analysis.html) from all sources:
Overview · Architecture · Journey (redesigned) · Parameters · Use-Cases · Brief."""
import json, re, html

# ---------- load data ----------
PA = json.load(open("parameter_analysis.json"))
events = {k: {"rows": v["rows"], "params": v["params"]} for k, v in PA["events"].items()}
telem = PA["telemetry"]

# parse use-case catalog
lines = open("../docs/analysis_use_case_catalog.md").read().splitlines()
ucs = []; domain=None; in_cross=False
for ln in lines:
    if ln.startswith("# CROSS-CUTTING"): in_cross=True
    m=re.match(r"^##\s+(.+)", ln)
    if m and not any(ln.startswith(p) for p in ("## How","## ⚠","## Data-quality","## Tier","## ✅")):
        d=re.sub(r"^\d+\.\s*","",m.group(1).strip()); d=re.sub(r"^C-[A-Z]\.\s*","",d); domain=d
    if ln.startswith("|") and "Use-case" not in ln and "---" not in ln and domain:
        c=[x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c)==5:
            tier="needs-json" if ("+json" in c[3].lower() or "needs-json" in c[3].lower()) else "name-only"
            lv=[]; L=c[4].lower()
            if "rider" in L: lv.append("rider")
            if "ops" in L or "operation" in L or "meta" in L: lv.append("ops")
            if "biz" in L or "business" in L: lv.append("biz")
            ucs.append({"d":domain,"n":c[0].strip("*` "),"q":c[1],"e":c[2],"t":tier,"l":lv or ["ops"]})
    if in_cross and ln.strip().startswith("- **") and domain:
        b=ln.strip()[2:]; nm=re.match(r"\*\*(.+?)\*\*",b)
        name=nm.group(1) if nm else b[:40]; rest=b[nm.end():] if nm else b
        lv=[]; lm=re.search(r"\*([^*]+)\*\s*$",rest)
        if lm:
            L=lm.group(1).lower(); rest=rest[:lm.start()]
            if "rider" in L: lv.append("rider")
            if "ops" in L: lv.append("ops")
            if "biz" in L: lv.append("biz")
        tier="needs-json" if "+json" in rest.lower() or "needs-json" in rest.lower() else "name-only"
        ucs.append({"d":domain,"n":name,"q":rest.lstrip(" —-·").strip().rstrip("·").strip(),"e":"","t":tier,"l":lv or ["ops"]})

n_uc=len(ucs); n_name=sum(1 for u in ucs if u["t"]=="name-only")

DATA = json.dumps({"events":events,"telem":telem,"ucs":ucs}, ensure_ascii=False, separators=(",",":"))

# ---------- template ----------
HEAD = r"""<title>Rider 360° — Telemetry Intelligence · Requirements Analysis</title>
<style>
:root{--ground:#06090B;--panel:#0C1311;--panel2:#0E1815;--line:#16221E;--line2:#1F302A;
--body:#9FB4AC;--high:#D7E5DF;--dim:#6B807A;--neon:#39FF8B;--soft:#7CFFC4;--fill:#12231B;
--cyan:#54D8FF;--amber:#FFB454;--red:#FF5C6C;--violet:#9D8CFF;
--mono:ui-monospace,"SF Mono","Cascadia Code",Menlo,Consolas,monospace;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;--maxw:1080px;}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--body);font-family:var(--sans);font-size:15.5px;line-height:1.62;-webkit-font-smoothing:antialiased;overflow-x:hidden}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 24px}
h1{color:var(--high);font-size:clamp(2rem,5vw,3.3rem);letter-spacing:-.03em;margin:0;line-height:1.03;text-wrap:balance}
h1 .g{color:var(--neon);text-shadow:0 0 30px rgba(57,255,139,.45)}
h2{color:var(--high);font-size:clamp(1.4rem,3vw,2.1rem);margin:0;letter-spacing:-.01em;text-wrap:balance}
h3{color:var(--high);font-size:1.04rem;margin:0}
p{margin:0}
.eyebrow{font-family:var(--mono);font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;color:var(--neon)}
.lead{font-size:clamp(1rem,1.6vw,1.18rem);color:var(--high);max-width:62ch}
.small{font-size:.82rem;color:var(--dim);line-height:1.55}.mono{font-family:var(--mono)}
.num{font-variant-numeric:tabular-nums}
code{font-family:var(--mono);font-size:.84em;color:var(--soft);background:var(--fill);padding:.08em .38em;border-radius:4px;border:1px solid var(--line2)}

/* nav */
nav{position:sticky;top:0;z-index:40;background:rgba(6,9,11,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;align-items:center;gap:6px;height:58px;overflow-x:auto}
nav .brand{font-family:var(--mono);font-size:.78rem;color:var(--neon);letter-spacing:.1em;margin-right:14px;white-space:nowrap}
nav .brand b{color:var(--high)}
nav button{flex:0 0 auto;background:none;border:none;color:var(--dim);font-family:var(--mono);font-size:.78rem;
padding:8px 12px;border-radius:8px;cursor:pointer;letter-spacing:.04em;transition:.2s;white-space:nowrap}
nav button:hover{color:var(--high)}
nav button[aria-current=true]{color:var(--ground);background:var(--neon);font-weight:600}
nav button:focus-visible{outline:2px solid var(--neon);outline-offset:2px}

.tab{display:none;animation:fade .4s ease}
.tab.active{display:block}
@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
section{padding:clamp(48px,7vw,86px) 0;border-top:1px solid var(--line)}
section:first-child{border-top:none}
.sec-head{display:grid;gap:12px;margin-bottom:36px;max-width:64ch}

/* hero */
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:24px;align-items:center;padding:70px 0 20px;min-height:78vh}
.tag{display:inline-flex;align-items:center;gap:9px;font-family:var(--mono);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--neon);border:1px solid var(--line2);background:rgba(18,35,27,.45);padding:7px 13px;border-radius:100px;width:max-content}
.blink{width:7px;height:7px;border-radius:50%;background:var(--neon);box-shadow:0 0 10px var(--neon);animation:bl 1.6s infinite}
@keyframes bl{0%,100%{opacity:1}50%{opacity:.25}}
.hero h1{margin:22px 0 0}.hero p{max-width:46ch;margin:18px 0 0;color:var(--high);font-size:1.05rem}
.stage{position:relative;width:100%;aspect-ratio:1/1;max-width:500px;margin:0 auto}.stage svg{width:100%;height:100%;display:block}
.kpis{display:flex;gap:26px;flex-wrap:wrap;margin:28px 0 0}
.kpi .v{font-family:var(--mono);font-size:1.55rem;color:var(--neon);font-variant-numeric:tabular-nums;line-height:1}
.kpi .v.c{color:var(--cyan)}.kpi .k{font-size:.72rem;color:var(--dim);margin-top:6px}

/* cards/grids */
.grid{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px;transition:.3s}
.card:hover{border-color:var(--line2);transform:translateY(-3px);box-shadow:0 14px 40px rgba(0,0,0,.4)}
.card .ic{width:32px;height:32px;margin-bottom:14px}.card h3{margin-bottom:8px}.card p{font-size:.9rem}
.chip{display:inline-block;font-family:var(--mono);font-size:.66rem;letter-spacing:.05em;padding:3px 9px;border-radius:6px;border:1px solid var(--line2);color:var(--soft);background:var(--fill);margin-top:12px}

/* diagram */
.diagram{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px;overflow-x:auto}
.diagram svg{display:block;min-width:760px;width:100%;height:auto}
.flow{stroke:var(--line2);stroke-width:1.4;fill:none}
.node rect{fill:var(--panel2);stroke:var(--line2);stroke-width:1.2}
.node.accent rect{stroke:var(--neon);filter:drop-shadow(0 0 7px rgba(57,255,139,.4))}
.node text{fill:var(--high);font-family:var(--mono);font-size:12.5px}.node .sub{fill:var(--dim);font-size:10.5px}
.packet{fill:var(--neon);filter:drop-shadow(0 0 5px var(--neon))}

/* memory / signals / rewards / chat */
.mem{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.mem .tag2{font-family:var(--mono);font-size:.7rem;color:var(--neon);letter-spacing:.14em;text-transform:uppercase}
.signal{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:16px;padding:15px 18px;background:var(--panel);border:1px solid var(--line);border-radius:12px}
.signal .arrow{color:var(--neon);font-family:var(--mono)}.signal b{color:var(--high)}
.signal .kw{color:var(--neon);font-family:var(--mono);font-size:.84rem}
.pill{display:inline-flex;gap:7px;align-items:center;font-family:var(--mono);font-size:.68rem;padding:4px 10px;border-radius:100px;border:1px solid var(--line2);background:var(--fill)}
.pill.ok{color:var(--neon)}.pill.warn{color:var(--amber)}.pill.crit{color:var(--red)}
.chat{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;max-width:640px}
.chat .top{display:flex;align-items:center;gap:8px;padding:13px 18px;background:var(--panel2);border-bottom:1px solid var(--line)}
.chat .dot{width:9px;height:9px;border-radius:50%}.chat .body{padding:20px;display:flex;flex-direction:column;gap:14px}
.bubble{max-width:82%;padding:12px 15px;border-radius:14px;font-size:.92rem;line-height:1.55}
.bubble.u{align-self:flex-end;background:var(--fill);border:1px solid var(--line2);color:var(--high);border-bottom-right-radius:4px}
.bubble.a{align-self:flex-start;background:var(--panel2);border:1px solid var(--line);border-bottom-left-radius:4px}
.bubble.a b{color:var(--neon)}.bubble .meta{font-family:var(--mono);font-size:.7rem;color:var(--dim);margin-top:8px}

/* gauges + meters */
.gauges{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.gauge{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px;text-align:center}
.gauge svg{width:130px;height:130px}.gauge .label{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--dim);margin-top:8px}
.track{stroke:var(--line2);fill:none}.arc{fill:none;stroke-linecap:round;transition:stroke-dashoffset 1.3s cubic-bezier(.2,.7,.2,1)}
.meter{display:grid;gap:8px;margin:13px 0}.meter .t{display:flex;justify-content:space-between;align-items:baseline;font-size:.86rem}
.meter .t b{font-family:var(--mono);color:var(--high)}
.bar{height:8px;background:var(--fill);border-radius:6px;overflow:hidden;border:1px solid var(--line)}
.bar i{display:block;height:100%;width:0;border-radius:6px;transition:width 1.2s cubic-bezier(.2,.7,.2,1)}

/* JOURNEY (redesigned vertical timeline) */
.reducer{display:flex;align-items:center;gap:22px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px 22px;flex-wrap:wrap}
.reducer .big{font-family:var(--mono);font-size:1.8rem;color:var(--neon);font-variant-numeric:tabular-nums}
.reducer .arr{flex:1;min-width:120px;height:36px;position:relative;overflow:hidden;border-radius:8px;background:var(--fill);border:1px solid var(--line)}
.reducer .arr i{position:absolute;top:50%;width:5px;height:5px;border-radius:50%;background:var(--neon);transform:translateY(-50%);opacity:0}
.daywrap{margin-top:8px}
.dayhdr{font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--dim);margin:26px 0 12px;display:flex;align-items:center;gap:12px}
.dayhdr::after{content:"";flex:1;height:1px;background:var(--line2)}
.feed{display:grid;gap:0;position:relative}
.evt{display:grid;grid-template-columns:54px 1fr;gap:0;position:relative}
.evt .rail{display:flex;flex-direction:column;align-items:center}
.evt .knob{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:var(--panel2);border:1.5px solid var(--line2);z-index:1;flex:0 0 auto}
.evt .knob svg{width:17px;height:17px}
.evt .line{width:2px;flex:1;background:var(--line2);min-height:14px}
.evt:last-child .line{display:none}
.evt .body{padding:0 0 22px 16px}
.scard{background:var(--panel);border:1px solid var(--line);border-radius:12px;border-left:3px solid var(--line2);
overflow:hidden;transition:.25s}
.scard:hover{border-color:var(--line2)}
.scard .sum{display:flex;align-items:center;gap:12px;padding:13px 16px;cursor:pointer;flex-wrap:wrap}
.scard .sum h3{font-size:.98rem}
.scard .sum .when{font-family:var(--mono);font-size:.74rem;color:var(--dim)}
.scard .sum .right{margin-left:auto;display:flex;gap:8px;align-items:center}
.badge{font-family:var(--mono);font-size:.68rem;padding:3px 10px;border-radius:100px;border:1px solid}
.badge.ok{color:var(--neon);border-color:rgba(57,255,139,.4);background:rgba(57,255,139,.07)}
.badge.fail{color:var(--red);border-color:rgba(255,92,108,.4);background:rgba(255,92,108,.07)}
.badge.warn{color:var(--amber);border-color:rgba(255,180,84,.4);background:rgba(255,180,84,.07)}
.scard .det{max-height:0;overflow:hidden;transition:max-height .4s ease}
.scard.open .det{max-height:340px}
.scard .det .inner{padding:4px 16px 18px;border-top:1px solid var(--line)}
.metarow{display:flex;gap:22px;flex-wrap:wrap;margin:12px 0;font-family:var(--mono);font-size:.78rem}
.metarow .k{color:var(--dim);font-size:.68rem;display:block}.metarow .v{color:var(--high)}
.steps{display:flex;flex-wrap:wrap;align-items:flex-start;margin-top:6px}
.step{display:flex;align-items:center}
.step .nd{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:74px}
.step .d{width:13px;height:13px;border-radius:50%;background:var(--line2);border:2px solid var(--line2);transition:.4s}
.step.on .d{background:var(--neon);border-color:var(--neon);box-shadow:0 0 10px var(--neon)}
.step.bad .d{background:var(--red);border-color:var(--red);box-shadow:0 0 10px var(--red)}
.step .l{font-family:var(--mono);font-size:.62rem;color:var(--dim);text-align:center;max-width:74px;line-height:1.25}
.step.on .l{color:var(--soft)}.step.bad .l{color:var(--red)}
.step .c{width:26px;height:2px;background:var(--line2);margin-bottom:20px;transition:.4s}.step.on .c{background:var(--neon)}
.note{margin-top:14px;font-size:.85rem;border-left:2px solid var(--neon);padding-left:13px;color:var(--body)}
.note b{color:var(--high)}

/* toolbar (params + usecases) */
.toolbar{position:sticky;top:58px;z-index:20;background:rgba(6,9,11,.92);backdrop-filter:blur(8px);padding:14px 0;border-bottom:1px solid var(--line);margin-bottom:8px}
.toolbar .wrap{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
input[type=search]{flex:1;min-width:200px;background:var(--panel);border:1px solid var(--line2);color:var(--high);font-family:var(--mono);font-size:.88rem;padding:10px 13px;border-radius:10px;outline:none}
input[type=search]:focus{border-color:var(--neon);box-shadow:0 0 0 3px rgba(57,255,139,.12)}
.chips{display:flex;gap:7px;flex-wrap:wrap}
.fchip{font-family:var(--mono);font-size:.72rem;padding:7px 12px;border-radius:100px;cursor:pointer;border:1px solid var(--line2);background:var(--panel);color:var(--dim);user-select:none;transition:.2s}
.fchip:hover{color:var(--high)}.fchip[aria-pressed=true]{color:var(--ground);background:var(--neon);border-color:var(--neon);font-weight:600}
.fchip.cy[aria-pressed=true]{background:var(--cyan);border-color:var(--cyan)}
.count{font-family:var(--mono);font-size:.78rem;color:var(--dim);margin-left:auto;white-space:nowrap}
.tele{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:8px 0 24px}
.tcard{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:15px}
.tcard .f{font-family:var(--mono);color:var(--soft);font-size:.84rem}.tcard .m{font-size:.86rem;margin:6px 0}
.tcard .r{font-family:var(--mono);font-size:.78rem;color:var(--neon)}.tcard .e{font-size:.74rem;color:var(--dim);margin-top:4px}
details{background:var(--panel);border:1px solid var(--line);border-radius:12px;margin-top:10px;overflow:hidden}
summary{cursor:pointer;list-style:none;padding:14px 16px;display:flex;justify-content:space-between;gap:12px;font-family:var(--mono);font-size:.9rem;color:var(--high)}
summary::-webkit-details-marker{display:none}summary:hover{background:var(--panel2)}summary .m{font-size:.72rem;color:var(--dim)}
.tblwrap{overflow-x:auto;border-top:1px solid var(--line)}
table{width:100%;border-collapse:collapse;font-size:.79rem;min-width:660px}
th{font-family:var(--mono);font-weight:500;text-align:left;color:var(--dim);font-size:.68rem;letter-spacing:.05em;text-transform:uppercase;padding:9px 13px;border-bottom:1px solid var(--line2)}
td{padding:8px 13px;border-bottom:1px solid var(--line);vertical-align:top;font-variant-numeric:tabular-nums}
td.p{font-family:var(--mono);color:var(--soft);white-space:nowrap}td.t{font-family:var(--mono);font-size:.72rem}td.s{color:var(--dim);font-family:var(--mono);font-size:.7rem}
.pct{font-family:var(--mono);color:var(--neon)}
.ucgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.uc{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 15px}
.uc h3{font-size:.95rem;margin-bottom:6px}.uc p{font-size:.84rem;margin-bottom:9px}
.uc .ev{font-family:var(--mono);font-size:.7rem;color:var(--soft);word-break:break-word;display:block;margin-bottom:9px}
.uc .tags{display:flex;gap:6px;flex-wrap:wrap}.uc .tg{font-family:var(--mono);font-size:.64rem;padding:3px 8px;border-radius:6px;border:1px solid var(--line2)}
.tg.name{color:var(--neon)}.tg.json{color:var(--cyan)}.tg.lvl{color:var(--dim)}
.domhdr{font-family:var(--mono);font-size:.78rem;color:var(--high);margin:26px 0 12px;display:flex;gap:10px;align-items:center;border-bottom:1px solid var(--line2);padding-bottom:8px}
.domhdr .n{color:var(--neon);background:var(--fill);border:1px solid var(--line2);padding:2px 9px;border-radius:100px;font-size:.7rem}
.hidden{display:none!important}
.ticks{list-style:none;padding:0;margin:0;display:grid;gap:11px}
.ticks li{display:grid;grid-template-columns:auto 1fr;gap:11px;font-size:.92rem;align-items:start}
.ticks li::before{content:"\203A";color:var(--neon);font-family:var(--mono);font-weight:700}
.row{display:grid;grid-template-columns:150px 1fr;gap:22px;align-items:start;padding:24px 0;border-top:1px solid var(--line)}
.row .lbl{font-family:var(--mono);font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);padding-top:3px}
.phase{display:grid;grid-template-columns:auto 1fr;gap:14px;padding:12px 0;border-bottom:1px solid var(--line)}.phase:last-child{border-bottom:none}
.phase .p{font-family:var(--mono);color:var(--neon);font-size:.78rem;white-space:nowrap}.phase b{color:var(--high)}
footer{border-top:1px solid var(--line);padding:40px 0 70px;color:var(--dim);font-size:.82rem}
mark{background:rgba(57,255,139,.22);color:var(--soft);border-radius:3px}
@media(max-width:820px){.hero{grid-template-columns:1fr;min-height:0}.stage{order:-1;max-width:360px}.mem,.gauges,.g2,.g3{grid-template-columns:1fr}.row{grid-template-columns:1fr;gap:8px}.signal{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
"""

# ---------- body sections (Python f-strings kept minimal; data-heavy tabs render via JS) ----------
NAV = """<nav><div class="wrap">
<span class="brand"><b>RIDER 360°</b> · req-analysis</span>
<button data-tab="overview" aria-current="true">Overview</button>
<button data-tab="arch">Architecture</button>
<button data-tab="journey">Journey</button>
<button data-tab="params">Parameters</button>
<button data-tab="cases">Use&nbsp;Cases</button>
<button data-tab="brief">Brief</button>
</div></nav>"""

# (overview/arch/journey/brief markup is static; params/cases bodies are JS-rendered)
def f_overview():
    return r"""
<div class="tab active" id="tab-overview"><div class="wrap">
 <section class="hero">
  <div>
   <span class="tag"><span class="blink"></span> Requirements Analysis · Yulu Server Event Logs</span>
   <h1>Rider 360° — <span class="g">Telemetry Intelligence</span></h1>
   <p>One agentic system that reads a rider's last three days of events, reconstructs what really happened, and predicts what they need next.</p>
   <div class="kpis">
    <div class="kpi"><div class="v">649M</div><div class="k">events analyzed</div></div>
    <div class="kpi"><div class="v">196</div><div class="k">parameters decoded</div></div>
    <div class="kpi"><div class="v">__NUC__</div><div class="k">analyses cataloged</div></div>
    <div class="kpi"><div class="v c">__NNAME__</div><div class="k">buildable today</div></div>
   </div>
  </div>
  <div class="stage" id="stage"></div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">What it does</span><h2>Investigate, predict, explain</h2></div>
  <div class="grid g3">
   <div class="card"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#39FF8B" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg><h3>Investigate, not report</h3><p>Phone events drop and arrive late. The agents reason about gaps — "no swap-success event, but the rider rode off and the battery changed → it worked."</p><span class="chip">reasoned truth</span></div>
   <div class="card"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#39FF8B" stroke-width="1.6"><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/><circle cx="12" cy="12" r="3.2"/></svg><h3>Predict the need</h3><p>From the journey plus memory, it pre-computes the rider's likely next need — so support already knows the topic before they ask.</p><span class="chip">predictive intent</span></div>
   <div class="card"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#39FF8B" stroke-width="1.6"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><h3>Explain in plain words</h3><p>A chat sits on the verified timeline — anyone asks in plain English and gets answers that cite the events behind them.</p><span class="chip">conversational</span></div>
  </div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">Already proven in the data</span><h2>Signals worth acting on now</h2><p class="small">From the real 3-day volumes. First item needs one verification before being quoted.</p></div>
  <div class="card">
   <div class="meter"><div class="t"><span>End-ride server-lock failures <span class="pill crit">verify</span></span><b>~39%</b></div><div class="bar"><i data-w="39" style="background:linear-gradient(90deg,#FF5C6C,#FFB454)"></i></div></div>
   <div class="meter"><div class="t"><span>Battery-swap success (assisted)</span><b>~69%</b></div><div class="bar"><i data-w="69" style="background:linear-gradient(90deg,#39FF8B,#7CFFC4)"></i></div></div>
   <div class="meter"><div class="t"><span>DIY self-swap success</span><b>~57%</b></div><div class="bar"><i data-w="57" style="background:linear-gradient(90deg,#54D8FF,#39FF8B)"></i></div></div>
   <div class="meter"><div class="t"><span>Rows that are polling heartbeats (cost)</span><b>~40%</b></div><div class="bar"><i data-w="40" style="background:linear-gradient(90deg,#FFB454,#FF5C6C)"></i></div></div>
   <p class="small" style="margin-top:12px">Also: a hidden bot account <code>user_id 1510448</code> (~2.9M events) to exclude with <code>user_id 2</code>; 635k zero-distance end-rides; built-in integrity canaries in paired event counts.</p>
  </div>
 </section>
</div></div>""".replace("__NUC__",str(n_uc)).replace("__NNAME__",str(n_name))

def f_arch():
    return r"""
<div class="tab" id="tab-arch"><div class="wrap">
 <section>
  <div class="sec-head"><span class="eyebrow">How it works</span><h2>Raw events to understanding</h2><p class="lead">Deterministic code is the source of truth; the LLM only narrates what the engine already decided. If the model is down, the facts still stand.</p></div>
  <div class="diagram">
   <svg viewBox="0 0 960 300" role="img" aria-label="Data flow diagram">
    <defs><linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="#39FF8B" stop-opacity="0"/><stop offset=".5" stop-color="#39FF8B"/><stop offset="1" stop-color="#39FF8B" stop-opacity="0"/></linearGradient></defs>
    <path id="q1" class="flow" d="M150 70 H250"/><path id="q2" class="flow" d="M400 70 H500"/><path id="q3" class="flow" d="M650 70 V140"/><path id="q4" class="flow" d="M650 190 H760"/>
    <g class="node"><rect x="20" y="45" width="130" height="50" rx="9"/><text x="34" y="68">Fetch events</text><text x="34" y="85" class="sub">3 days · by user</text></g>
    <g class="node"><rect x="250" y="45" width="150" height="50" rx="9"/><text x="264" y="68">Flow engine</text><text x="264" y="85" class="sub">30k → timeline</text></g>
    <g class="node accent"><rect x="500" y="45" width="150" height="50" rx="9"/><text x="514" y="68">Agent harness</text><text x="514" y="85" class="sub">Strands · Bedrock</text></g>
    <g class="node"><rect x="760" y="45" width="170" height="50" rx="9"/><text x="774" y="68">Rider 360° report</text><text x="774" y="85" class="sub">story · charts · Excel</text></g>
    <g class="node"><rect x="500" y="140" width="150" height="46" rx="9"/><text x="514" y="161">Working memory</text><text x="514" y="177" class="sub">this run only</text></g>
    <g class="node accent"><rect x="500" y="214" width="160" height="50" rx="9"/><text x="514" y="237">Long-term memory</text><text x="514" y="254" class="sub">per-rider + fleet</text></g>
    <circle class="packet" r="3.5"><animateMotion dur="2.2s" repeatCount="indefinite"><mpath href="#q1"/></animateMotion></circle>
    <circle class="packet" r="3.5"><animateMotion dur="2.2s" begin=".5s" repeatCount="indefinite"><mpath href="#q2"/></animateMotion></circle>
    <circle class="packet" r="3.5"><animateMotion dur="1.6s" begin=".9s" repeatCount="indefinite"><mpath href="#q3"/></animateMotion></circle>
    <circle class="packet" r="3.5"><animateMotion dur="1.8s" begin="1.2s" repeatCount="indefinite"><mpath href="#q4"/></animateMotion></circle>
   </svg>
  </div>
  <p class="small" style="margin-top:12px">The AI never reads the 30,000 raw events — a deterministic reducer collapses them first. Nova for cheap bulk passes, Claude for the hard reasoning.</p>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">The two memories</span><h2>Why it remembers</h2></div>
  <div class="mem">
   <div class="card"><span class="tag2">Short-term · working</span><h3 style="margin-top:9px">Lives for one run</h3><p>Holds the timeline, findings and theories during a single lookup, then clears.</p></div>
   <div class="card"><span class="tag2">Long-term · carried forward</span><h3 style="margin-top:9px">Survives across lookups</h3><p>A <b style="color:var(--high)">per-rider</b> profile ("usually swaps at 9am — today they didn't") and a <b style="color:var(--high)">fleet</b> layer ("station 356 fails for many").</p></div>
  </div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">Predictive intent</span><h2>Knowing the need before they ask</h2></div>
  <div class="grid" style="gap:12px">
   <div class="signal"><div><b>Remaining range 4.2 km</b> & leaving zone</div><div class="arrow">→</div><div>swap soon · surface nearest station <span class="kw">"swap"</span></div></div>
   <div class="signal"><div><b>2 failed unlocks</b>, no ride started</div><div class="arrow">→</div><div>about to contact support <span class="kw">"can't unlock"</span></div></div>
   <div class="signal"><div><b>Plan ends in 2 days</b> + daily rides</div><div class="arrow">→</div><div>renewal intent · time a nudge <span class="kw">"renew plan"</span></div></div>
  </div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">Rewards engine</span><h2>Reward what helps everyone</h2></div>
  <div class="grid g3">
   <div class="card"><span class="pill ok">cost saver</span><h3 style="margin-top:12px">Self-swap streak</h3><p>DIY swappers cost ops less — reward the streak.</p><p class="small" style="margin-top:8px"><code>DIY-SELF-SWAP</code></p></div>
   <div class="card"><span class="pill ok">good citizen</span><h3 style="margin-top:12px">In-zone parking</h3><p>Reward clean parking; coach repeat out-of-zone enders.</p><p class="small" style="margin-top:8px"><code>BIKE-LOC-AT-RIDE-END</code></p></div>
   <div class="card"><span class="pill warn">win-back</span><h3 style="margin-top:12px">Comeback offer</h3><p>Widening ride gap → timed win-back before churn.</p><p class="small" style="margin-top:8px"><code>LTR-FREE-SWAP-GRANTED</code></p></div>
  </div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">Conversational layer</span><h2>Ask the rider's data anything</h2></div>
  <div class="chat">
   <div class="top"><span class="dot" style="background:#FF5C6C"></span><span class="dot" style="background:#FFB454"></span><span class="dot" style="background:#39FF8B"></span><span class="mono" style="font-size:.74rem;color:var(--dim);margin-left:8px">rider 9764912 · last 3 days</span></div>
   <div class="body">
    <div class="bubble u">Did this rider's swap fail yesterday, and were they charged?</div>
    <div class="bubble a">Yes — one failed at <b>seat-close</b> at <b>15:42</b> (station 356), then succeeded on retry 3 min later. <b>₹0 charged</b>.<div class="meta">SS-BATTERY-SWAP-FAILURE → SUCCESS · jd_units_to_deduct = 0.00</div></div>
    <div class="bubble u">Anything to pre-empt before they call?</div>
    <div class="bubble a">They're at <b>4.2 km range</b>, drifting from their zone — likely a <b>swap query</b>. Surface the nearest station.<div class="meta">predicted intent · bike_remaining_mileage = 4200 m</div></div>
   </div>
  </div>
 </section>
 <section>
  <div class="sec-head"><span class="eyebrow">Reading the vehicle</span><h2>What the telemetry means</h2><p class="lead">Bikes are governed to ~25 km/h with high-range variants. Live ranges from the sampled data.</p></div>
  <div class="gauges">
   <div class="gauge"><svg viewBox="0 0 120 120"><circle class="track" cx="60" cy="60" r="48" stroke-width="9"/><circle class="arc garc" cx="60" cy="60" r="48" stroke="#39FF8B" stroke-width="9" transform="rotate(-90 60 60)" data-pct="95"/><text x="60" y="58" text-anchor="middle" dominant-baseline="middle" fill="#D7E5DF" font-family="var(--mono)" font-size="22">95%</text><text x="60" y="78" text-anchor="middle" fill="#6B807A" font-size="9" font-family="var(--mono)">median SoC</text></svg><div class="label">bms_soc</div><p class="small">State of charge · 5–100%. Removed packs (<code>old_soc</code>) median ~31%.</p></div>
   <div class="gauge"><svg viewBox="0 0 120 120"><circle class="track" cx="60" cy="60" r="48" stroke-width="9"/><circle class="arc garc" cx="60" cy="60" r="48" stroke="#54D8FF" stroke-width="9" transform="rotate(-90 60 60)" data-pct="59"/><text x="60" y="58" text-anchor="middle" dominant-baseline="middle" fill="#54D8FF" font-family="var(--mono)" font-size="20">0.59</text><text x="60" y="78" text-anchor="middle" fill="#6B807A" font-size="9" font-family="var(--mono)">median energy</text></svg><div class="label">battery_available_energy</div><p class="small">Normalised 0.0–0.98 (×100 = %).</p></div>
   <div class="gauge"><svg viewBox="0 0 120 120"><circle class="track" cx="60" cy="60" r="48" stroke-width="9"/><circle class="arc garc" cx="60" cy="60" r="48" stroke="#FFB454" stroke-width="9" transform="rotate(-90 60 60)" data-pct="31"/><text x="60" y="58" text-anchor="middle" dominant-baseline="middle" fill="#FFB454" font-family="var(--mono)" font-size="20">17.6</text><text x="60" y="78" text-anchor="middle" fill="#6B807A" font-size="9" font-family="var(--mono)">km median</text></svg><div class="label">bike_remaining_mileage</div><p class="small">Range in metres · 0–57.5 km. Fits ~25 km/h high-range bikes.</p></div>
  </div>
 </section>
</div></div>"""

def f_journey():
    return r"""
<div class="tab" id="tab-journey"><div class="wrap">
 <section>
  <div class="sec-head"><span class="eyebrow">Journey reconstruction</span><h2>From 30,000 events to one readable day</h2><p class="lead">The flow engine collapses the raw stream into a handful of sessions. Tap any session to replay the events behind it.</p></div>
  <div class="reducer">
   <span class="big">~30,000</span>
   <span class="small">raw events</span>
   <div class="arr" id="arr"></div>
   <span class="big">12</span>
   <span class="small">sessions</span>
  </div>
  <div class="daywrap" id="journey"></div>
  <div class="card" style="margin-top:22px;display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center">
   <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#39FF8B" stroke-width="1.5"><circle cx="12" cy="12" r="3.2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>
   <div><h3 style="font-size:1rem">Predicted next need</h3><p style="margin-top:5px">End of day 3: range <b style="color:var(--high)" class="mono">4.2 km</b>, drifting from the usual zone → the rider most likely wants a <span class="mono" style="color:var(--neon)">battery / swap</span>. Surface the nearest working station before they ask.</p></div>
  </div>
 </section>
</div></div>"""

def f_params():
    return r"""
<div class="tab" id="tab-params">
 <div class="toolbar"><div class="wrap"><input id="pq" type="search" placeholder="search parameter, event, type…  e.g. soc, odo, latitude"><span class="count" id="pcount"></span></div></div>
 <div class="wrap"><section style="border-top:none;padding-top:24px">
  <div class="sec-head"><span class="eyebrow">Parameter data dictionary</span><h2>Every event parameter, decoded</h2></div>
  <div class="eyebrow" style="margin-bottom:8px">Decoded telemetry signals</div>
  <div class="tele" id="tele"></div>
  <div id="pbody"></div>
 </section></div>
</div>"""

def f_cases():
    return r"""
<div class="tab" id="tab-cases">
 <div class="toolbar"><div class="wrap">
  <input id="uq" type="search" placeholder="search analyses, events, questions…">
  <div class="chips" id="utier"><span class="fchip" data-tier="name-only" aria-pressed="false">name-only</span><span class="fchip cy" data-tier="needs-json" aria-pressed="false">needs-JSON</span></div>
  <div class="chips" id="ulvl"><span class="fchip" data-lvl="rider" aria-pressed="false">rider</span><span class="fchip" data-lvl="ops" aria-pressed="false">ops</span><span class="fchip" data-lvl="biz" aria-pressed="false">business</span></div>
  <span class="count" id="ucount"></span></div></div>
 <div class="wrap"><section style="border-top:none;padding-top:24px">
  <div class="sec-head"><span class="eyebrow">Use-case catalog</span><h2>Every analysis the data enables</h2></div>
  <div id="ubody"></div>
 </section></div>
</div>"""

def f_brief():
    return r"""
<div class="tab" id="tab-brief"><div class="wrap">
 <section style="border-top:none">
  <div class="sec-head"><span class="eyebrow">Executive brief</span><h1 style="font-size:clamp(1.8rem,4vw,2.8rem)">One rider. Three days. <span class="g">Understood in seconds.</span></h1></div>
  <div class="row"><div class="lbl">The problem</div><div><p>Understanding one rider today means an expert digging through <b class="mono" style="color:var(--neon)">30,000–48,000</b> cryptic events per 3 days — slow, expert-only, error-prone. So most questions about riders go unanswered.</p></div></div>
  <div class="row"><div class="lbl">The solution</div><div><p>Type a rider ID → agents rebuild every journey, reason about what really happened, write a plain-English story with charts, and remember each rider — getting sharper every lookup.</p></div></div>
  <div class="row"><div class="lbl">Already proven</div><div><ul class="ticks">
   <li><b style="color:var(--high)">~39% of end-ride lock commands fail</b> — unsecured bikes & open billing (pending one check).</li>
   <li><b style="color:var(--high)">11M+ swap failures</b> in 3 days; success ≈ 69%, DIY ≈ 57%.</li>
   <li><b style="color:var(--high)">A hidden bot account</b> (2.9M events) skewing every metric — now flagged.</li>
   <li><b style="color:var(--high)">~40% of rows are polling noise</b> — a direct storage & query saving.</li>
   <li><b style="color:var(--high)">__NUC__ analyses</b> cataloged; <b style="color:var(--neon)">__NNAME__ buildable today</b>.</li>
  </ul></div></div>
  <div class="row"><div class="lbl">Runs on</div><div><div class="chips" style="pointer-events:none"><span class="pill">Bedrock · Converse</span><span class="pill">Claude + Nova</span><span class="pill">Strands Agents</span><span class="pill">AgentCore</span><span class="pill">Code Interpreter</span></div></div></div>
  <div class="row"><div class="lbl">Phased plan</div><div>
   <div class="phase"><div class="p">PHASE 1</div><div><b>Prove the loop.</b> One rider, single agent, per-rider memory, report + charts + Excel.</div></div>
   <div class="phase"><div class="p">PHASE 2</div><div><b>Deepen.</b> A team of specialist agents — rides, recharge, KYC, problems, behaviour.</div></div>
   <div class="phase"><div class="p">PHASE 3</div><div><b>Broaden.</b> Fleet-wide memory for company patterns, with privacy safeguards.</div></div>
  </div></div>
  <div class="row"><div class="lbl">The ask</div><div><ul class="ticks">
   <li>Approve <b style="color:var(--high)">Phase 1</b> as a fast-to-value lighthouse.</li>
   <li>Grant access to <b class="mono">Bedrock</b>, <b class="mono">AgentCore</b>, and an S3 bucket.</li>
   <li>Confirm the <code>user_hash → user_id</code> lookup and the data-pull path.</li>
  </ul></div></div>
 </section>
</div></div>""".replace("__NUC__",str(n_uc)).replace("__NNAME__",str(n_name))

SCRIPT = r"""
<footer><div class="wrap">Rider 360° · requirements analysis · one merged document. Dark HUD identity · neon-green on near-black. All figures from the analyzed event sample.</div></footer>
<script id="DATA" type="application/json">__DATA__</script>
<script>
(function(){
var D=JSON.parse(document.getElementById('DATA').textContent);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var SVGNS="http://www.w3.org/2000/svg";
var done={};

/* ---- tabs ---- */
var btns=[].slice.call(document.querySelectorAll('nav button'));
function show(id){
  document.querySelectorAll('.tab').forEach(function(t){t.classList.toggle('active',t.id==='tab-'+id);});
  btns.forEach(function(b){b.setAttribute('aria-current',(b.dataset.tab===id).toString());});
  window.scrollTo({top:0,behavior:'instant'in window?'instant':'auto'});
  if(id==='arch')animArch(); if(id==='params')renderParams(); if(id==='cases')renderCases(); if(id==='journey')renderJourney(); if(id==='overview')animMeters();
}
btns.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.tab);});});

/* ---- hero SVG core ---- */
(function heroCore(){
  var st=document.getElementById('stage'); if(!st)return;
  var svg=document.createElementNS(SVGNS,'svg'); svg.setAttribute('viewBox','0 0 600 600');
  svg.innerHTML=''+
  '<defs><radialGradient id="glow"><stop offset="0" stop-color="#39FF8B" stop-opacity=".5"/><stop offset="55%" stop-color="#39FF8B" stop-opacity=".07"/><stop offset="100%" stop-color="#39FF8B" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="coreg"><stop offset="0" stop-color="#CFFFE8"/><stop offset="45%" stop-color="#39FF8B"/><stop offset="100%" stop-color="#0B3322"/></radialGradient>'+
  '<linearGradient id="sweep"><stop offset="0" stop-color="#39FF8B" stop-opacity="0"/><stop offset="1" stop-color="#39FF8B" stop-opacity=".32"/></linearGradient>'+
  '<linearGradient id="stream" x1="0" x2="1"><stop offset="0" stop-color="#54D8FF" stop-opacity="0"/><stop offset="1" stop-color="#54D8FF"/></linearGradient></defs>'+
  '<circle cx="300" cy="300" r="255" fill="url(#glow)">'+(reduce?'':'<animate attributeName="r" values="240;275;240" dur="5s" repeatCount="indefinite"/>')+'</circle>'+
  '<g fill="none" stroke="#1F302A"><circle cx="300" cy="300" r="90" stroke-dasharray="2 7"/><circle cx="300" cy="300" r="150" stroke-dasharray="2 9"/><circle cx="300" cy="300" r="210" stroke-dasharray="2 11"/></g>'+
  '<g><path d="M300 300 L300 70 A230 230 0 0 1 462 138 Z" fill="url(#sweep)" opacity=".5"/>'+(reduce?'':'<animateTransform attributeName="transform" type="rotate" from="0 300 300" to="360 300 300" dur="6s" repeatCount="indefinite"/>')+'</g>'+
  '<g><circle cx="300" cy="300" r="120" fill="none" stroke="#39FF8B" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="40 18"/>'+(reduce?'':'<animateTransform attributeName="transform" type="rotate" from="0 300 300" to="360 300 300" dur="14s" repeatCount="indefinite"/>')+'</g>'+
  '<g><circle cx="300" cy="300" r="178" fill="none" stroke="#54D8FF" stroke-opacity=".38" stroke-width="1.3" stroke-dasharray="3 14"/>'+(reduce?'':'<animateTransform attributeName="transform" type="rotate" from="360 300 300" to="0 300 300" dur="22s" repeatCount="indefinite"/>')+'</g>'+
  '<g fill="none" stroke="url(#stream)" stroke-width="1.4" stroke-opacity=".5"><path id="s1" d="M300 90 C320 180 300 230 300 300"/><path id="s2" d="M510 300 C410 300 360 300 300 300"/><path id="s3" d="M300 510 C280 420 300 360 300 300"/><path id="s4" d="M90 300 C190 300 250 300 300 300"/></g>'+
  '<g id="hp"></g>'+
  '<circle cx="300" cy="300" r="46" fill="url(#coreg)">'+(reduce?'':'<animate attributeName="r" values="42;50;42" dur="2.6s" repeatCount="indefinite"/>')+'</circle>'+
  '<circle cx="300" cy="300" r="46" fill="none" stroke="#CFFFE8" stroke-width="1.5" stroke-opacity=".7">'+(reduce?'':'<animate attributeName="r" values="46;78" dur="2.6s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".7;0" dur="2.6s" repeatCount="indefinite"/>')+'</circle>'+
  '<text x="300" y="296" text-anchor="middle" fill="#06241A" font-family="var(--mono)" font-size="15" font-weight="700">360</text>'+
  '<text x="300" y="314" text-anchor="middle" fill="#0B3322" font-family="var(--mono)" font-size="8.5" letter-spacing="1">RIDER</text>';
  st.appendChild(svg);
  if(reduce)return;
  var hp=svg.querySelector('#hp');
  ['s1','s2','s3','s4'].forEach(function(pid,pi){for(var k=0;k<2;k++){
    var c=document.createElementNS(SVGNS,'circle');c.setAttribute('r',2.4);c.setAttribute('fill',pi%2?'#54D8FF':'#39FF8B');
    var am=document.createElementNS(SVGNS,'animateMotion');am.setAttribute('dur',(2.4+pi*0.2)+'s');am.setAttribute('repeatCount','indefinite');am.setAttribute('begin',(k*1.0+pi*0.2)+'s');
    var mp=document.createElementNS(SVGNS,'mpath');mp.setAttribute('href','#'+pid);am.appendChild(mp);
    var fd=document.createElementNS(SVGNS,'animate');fd.setAttribute('attributeName','opacity');fd.setAttribute('values','0;1;1;0');fd.setAttribute('dur',(2.4+pi*0.2)+'s');fd.setAttribute('repeatCount','indefinite');fd.setAttribute('begin',(k*1.0+pi*0.2)+'s');
    c.appendChild(am);c.appendChild(fd);hp.appendChild(c);
  }});
})();

/* ---- meters + gauges ---- */
function animMeters(){document.querySelectorAll('#tab-overview .bar i').forEach(function(b){b.style.width=b.dataset.w+'%';});}
function animArch(){if(done.arch)return;done.arch=1;var R=48,C=2*Math.PI*R;
  document.querySelectorAll('#tab-arch .garc').forEach(function(a){a.style.strokeDasharray=C;a.style.strokeDashoffset=C;
    requestAnimationFrame(function(){a.style.strokeDashoffset=C*(1-(+a.dataset.pct)/100);});});}
animMeters();

/* ---- reducer micro-anim ---- */
(function(){var arr=document.getElementById('arr');if(!arr||reduce)return;
  for(var i=0;i<8;i++){var d=document.createElement('i');arr.appendChild(d);
    d.animate([{left:'-6px',opacity:0},{left:'30%',opacity:1},{left:'calc(100% + 6px)',opacity:0}],
      {duration:1600,delay:i*200,iterations:Infinity,easing:'linear'});}})();

/* ---- JOURNEY (redesigned vertical timeline) ---- */
var ICON={ride:'<path d="M5 17a2 2 0 1 0 0-4 2 2 0 0 0 0 4Zm14 0a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM7 15h7l3-5h-2l-2 3H9l-1-3H5"/>',
 swap:'<path d="M17 3v4h-4M7 21v-4h4M7 7a5 5 0 0 1 9-2M17 17a5 5 0 0 1-9 2"/>',
 kyc:'<path d="M9 7a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm-5 13a5 5 0 0 1 10 0M16 8h5M16 12h3"/>',
 plan:'<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>',
 problem:'<path d="M12 3 2 20h20L12 3Z"/><path d="M12 10v4M12 17v.5"/>'};
var COL={ride:'#54D8FF',swap:'#39FF8B',kyc:'#9D8CFF',plan:'#7CFFC4',problem:'#FF5C6C'};
var JRN=[
 {day:"Day 1 · Mon",rows:[
  {t:"ride",time:"08:12",o:"ok",title:"Quick ride",dur:"18 min",ev:842,steps:["UNLOCK","BLE CONNECT","RIDE START","RIDE END","LOCK"],note:"Clean ride — unlocked over BLE, ended in zone, locked first try."},
  {t:"swap",time:"08:30",o:"ok",title:"DIY self-swap · stn 356",dur:"3m 12s",ev:88,steps:["REQ CREATED","BEACON","SEAT OPEN","BATTERY IN","SEAT CLOSE","SUCCESS"],note:"Old pack SoC 28%, new pack 98%. ₹0 charged."},
  {t:"ride",time:"18:40",o:"ok",title:"Evening ride",dur:"22 min",ev:1010,steps:["UNLOCK","BLE CONNECT","RIDE START","RIDE END","LOCK"],note:"Commute pattern — second ride ~7pm."},
  {t:"swap",time:"19:05",o:"fail",title:"Assisted swap · retry",dur:"6 min",ev:120,failAt:3,steps:["REQ CREATED","BEACON","SEAT OPEN","SEAT CLOSE","SUCCESS"],note:"First attempt FAILED at seat-close, succeeded on retry 3 min later. Station 356 flagged to ops."}
 ]},
 {day:"Day 2 · Tue",rows:[
  {t:"kyc",time:"09:00",o:"ok",title:"KYC verification",dur:"~12 min",ev:34,steps:["STATUS","ID UPLOAD","SUBMIT","AUTO-VERIFIED"],note:"Auto-verified on first submit — no manual review."},
  {t:"plan",time:"09:15",o:"ok",title:"GM plan purchase",dur:"< 5 min",ev:46,steps:["SELECT PLAN","DURATION","PAY NOW","SUCCESS"],note:"GoMile monthly plan; payment succeeded first try."},
  {t:"ride",time:"13:20",o:"warn",title:"Ride · ended out-of-zone",dur:"26 min",ev:1180,failAt:3,steps:["UNLOCK","RIDE START","RIDE END","OUT-OF-ZONE","FORCE LOCK"],note:"Ended outside a valid zone → penalty path; force-locked by server."},
  {t:"problem",time:"13:50",o:"fail",title:"Unlock failures → support",dur:"8 min",ev:96,failAt:1,steps:["UNLOCK TAP","SERVER UNLOCK","FAILED x2","OPEN SUPPORT"],note:"Two server-unlock failures, no ride, then opened support. Classic frustration arc."}
 ]},
 {day:"Day 3 · Wed",rows:[
  {t:"ride",time:"08:05",o:"ok",title:"Morning ride",dur:"16 min",ev:790,steps:["UNLOCK","BLE CONNECT","RIDE START","RIDE END","LOCK"],note:"Back to normal commute rhythm."},
  {t:"swap",time:"08:25",o:"ok",title:"DIY self-swap",dur:"2m 50s",ev:80,steps:["REQ CREATED","BEACON","SEAT OPEN","BATTERY IN","SEAT CLOSE","SUCCESS"],note:"Fast clean self-swap — rider now prefers DIY (reward candidate)."},
  {t:"problem",time:"18:00",o:"warn",title:"Low-battery alert",dur:"shown",ev:22,steps:["LOW-BATT POPUP","NAVIGATE TO SWAP"],note:"Range dropped to 4.2 km. Rider tapped navigate — predicts a swap need."}
 ]}
];
function renderJourney(){if(done.journey)return;done.journey=1;
  var host=document.getElementById('journey');var hb="";
  JRN.forEach(function(day){hb+='<div class="dayhdr">'+day.day+'</div><div class="feed">';
    day.rows.forEach(function(r){
      var bcl=r.o==='ok'?'ok':(r.o==='fail'?'fail':'warn');
      var btx=r.o==='ok'?'success':(r.o==='fail'?'failure':'attention');
      hb+='<div class="evt"><div class="rail"><div class="knob" style="border-color:'+COL[r.t]+'"><svg viewBox="0 0 24 24" fill="none" stroke="'+COL[r.t]+'" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'+ICON[r.t]+'</svg></div><div class="line"></div></div>'+
        '<div class="body"><div class="scard" style="border-left-color:'+COL[r.t]+'">'+
        '<div class="sum"><h3>'+r.title+'</h3><span class="when">'+r.time+'</span><span class="right"><span class="small mono">'+r.ev+' ev</span><span class="badge '+bcl+'">'+btx+'</span></span></div>'+
        '<div class="det"><div class="inner"><div class="metarow"><div><span class="k">duration</span><span class="v">'+r.dur+'</span></div><div><span class="k">raw events</span><span class="v">'+r.ev+'</span></div></div>'+
        '<div class="steps">'+r.steps.map(function(s,i){return (i>0?'<div class="step"><div class="c"></div>':'<div class="step">')+'<div class="nd"><div class="d"></div><div class="l">'+s+'</div></div></div>';}).join('')+'</div>'+
        '<div class="note">'+r.note+'</div></div></div></div></div></div>';
    });
    hb+='</div>';
  });
  host.innerHTML=hb;
  // wire expand + step animation
  [].forEach.call(host.querySelectorAll('.scard'),function(card,idx){
    var r=flat[idx];
    card.querySelector('.sum').addEventListener('click',function(){
      var open=card.classList.toggle('open');
      if(open)lightSteps(card,r);
    });
  });
  // open first
  var first=host.querySelector('.scard'); if(first){first.classList.add('open');lightSteps(first,flat[0]);}
}
var flat=[];JRN.forEach(function(d){d.rows.forEach(function(r){flat.push(r);});});
function lightSteps(card,r){var steps=card.querySelectorAll('.step');
  steps.forEach(function(s){s.classList.remove('on','bad');});
  steps.forEach(function(s,i){var bad=(r.failAt===i);
    setTimeout(function(){s.classList.add(bad?'bad':'on');},reduce?0:(160*i+120));});}

/* ---- PARAMETERS ---- */
function esc(s){return (s+'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function domainOf(e){
  var P=[['Battery Swap / Hardware',['SS-BATTERY','DIY-','BATTERY-SWAP','BATTERY-COUNT','BATTERY-TOKEN','CONSUMPTION-SWAP','SWAP-POWER','SPC-','YUMA','COMMANDER','LBSA','RSA']],
   ['Tokens / Recharge / Slots',['YCT-','YC-','TOKEN-','LTR-SLOT','LTR-FREE','LTR-SURGE','LTR-PENALTY']],
   ['Rides / Lifecycle / Lock',['RJS-','RESUME-R','PAUSE-R','SR_','ER_','ERD_','OR_','OR-','SERVER-','ENDRIDE','BIKE-LOC','OOZ-','NB-']],
   ['Rentals / Plans',['RTL','RENTAL','LTR-','LM-','LEASE','GM-','SAVER','BULK']],
   ['YuMove / Partner',['SB-YMAX','PRT-','WYNN','YUMOVE','YM-','ZOMATO']]];
  for(var i=0;i<P.length;i++){for(var j=0;j<P[i][1].length;j++){if(e.indexOf(P[i][1][j])===0)return P[i][0];}}return 'Other';}
function renderParams(){if(done.params)return;done.params=1;
  var tele=document.getElementById('tele');var th='';
  Object.keys(D.telem).forEach(function(f){var e=D.telem[f];
    var r=('min'in e)?(e.min+' … '+e.max+' · med '+e.median):(e.present_rows+' rows');
    th+='<div class="tcard"><div class="f">'+esc(f)+'</div><div class="m">'+esc(e.meaning)+'</div><div class="r">'+esc(r)+'</div><div class="e">'+esc(e.expected)+'</div></div>';});
  tele.innerHTML=th;
  var doms={};Object.keys(D.events).forEach(function(ev){var d=domainOf(ev);(doms[d]=doms[d]||[]).push(ev);});
  var order=['Rides / Lifecycle / Lock','Battery Swap / Hardware','Tokens / Recharge / Slots','Rentals / Plans','YuMove / Partner','Other'];
  var body='';order.forEach(function(d){if(!doms[d])return;
    body+='<div class="domhdr">'+esc(d)+' <span class="n">'+doms[d].length+'</span></div>';
    doms[d].sort().forEach(function(ev){var o=D.events[ev],ps=o.params,keys=Object.keys(ps);
      body+='<details data-s="'+esc((ev+' '+keys.join(' ')).toLowerCase())+'"><summary><span>'+esc(ev)+'</span><span class="m">'+o.rows+' rows · '+keys.length+' params</span></summary><div class="tblwrap"><table><thead><tr><th>parameter</th><th>type</th><th>%</th><th>distinct</th><th>range</th><th>samples</th></tr></thead><tbody>';
      keys.forEach(function(k){var s=ps[k];var rng=('min'in s)?(s.min+' … '+s.max+' <span class="dim">· med '+s.median+'</span>'):'<span class="dim">—</span>';
        body+='<tr data-s="'+esc((k+' '+s.type).toLowerCase())+'"><td class="p">'+esc(k)+'</td><td class="t">'+esc(s.type)+'</td><td><span class="pct">'+s.pct+'%</span></td><td class="mono">'+s.distinct+'</td><td class="mono">'+rng+'</td><td class="s">'+esc((s.samples||[]).slice(0,3).join(', '))+'</td></tr>';});
      body+='</tbody></table></div></details>';});});
  document.getElementById('pbody').innerHTML=body;
  var pq=document.getElementById('pq'),pc=document.getElementById('pcount');
  var rows=[].slice.call(document.querySelectorAll('#pbody tr[data-s]'));
  var dets=[].slice.call(document.querySelectorAll('#pbody details'));
  function prun(){var t=(pq.value||'').toLowerCase().trim();
    if(!t){rows.forEach(function(r){r.classList.remove('hidden');});dets.forEach(function(d){d.classList.remove('hidden');d.open=false;});pc.textContent=rows.length+' parameters';return;}
    var n=0;dets.forEach(function(d){var any=false;d.querySelectorAll('tr[data-s]').forEach(function(r){var hit=r.dataset.s.indexOf(t)>=0||d.dataset.s.indexOf(t)>=0;r.classList.toggle('hidden',!hit);if(hit){any=true;n++;}});d.classList.toggle('hidden',!any);d.open=any;});pc.textContent=n+' matches';}
  pq.addEventListener('input',prun);prun();
}

/* ---- USE CASES ---- */
function renderCases(){if(done.cases)return;done.cases=1;
  var doms=[];D.ucs.forEach(function(u){if(doms.indexOf(u.d)<0)doms.push(u.d);});
  var body='';doms.forEach(function(d){var rs=D.ucs.filter(function(u){return u.d===d;});
    body+='<div class="domhdr">'+esc(d)+' <span class="n">'+rs.length+'</span></div><div class="ucgrid">';
    rs.forEach(function(u){var tcls=u.t==='name-only'?'name':'json';
      var lt=u.l.map(function(x){return '<span class="tg lvl">'+esc(x)+'</span>';}).join('');
      body+='<div class="uc" data-s="'+esc((u.n+' '+u.q+' '+u.e+' '+u.d).toLowerCase())+'" data-tier="'+u.t+'" data-lvl="'+esc(u.l.join(' '))+'"><h3>'+esc(u.n)+'</h3><p>'+esc(u.q)+'</p>'+(u.e?'<span class="ev">'+esc(u.e)+'</span>':'')+'<div class="tags"><span class="tg '+tcls+'">'+esc(u.t)+'</span>'+lt+'</div></div>';});
    body+='</div>';});
  document.getElementById('ubody').innerHTML=body;
  var uq=document.getElementById('uq'),uc=document.getElementById('ucount');
  var cards=[].slice.call(document.querySelectorAll('#ubody .uc'));
  var grids=[].slice.call(document.querySelectorAll('#ubody .ucgrid'));
  var hdrs=[].slice.call(document.querySelectorAll('#ubody .domhdr'));
  var tier=null,lvls=new Set();
  document.querySelectorAll('#utier .fchip').forEach(function(c){c.addEventListener('click',function(){
    var on=c.getAttribute('aria-pressed')==='true';document.querySelectorAll('#utier .fchip').forEach(function(x){x.setAttribute('aria-pressed','false');});
    tier=on?null:c.dataset.tier;c.setAttribute('aria-pressed',(!on).toString());urun();});});
  document.querySelectorAll('#ulvl .fchip').forEach(function(c){c.addEventListener('click',function(){
    var on=c.getAttribute('aria-pressed')==='true';c.setAttribute('aria-pressed',(!on).toString());if(on)lvls.delete(c.dataset.lvl);else lvls.add(c.dataset.lvl);urun();});});
  function urun(){var t=(uq.value||'').toLowerCase().trim(),n=0;
    cards.forEach(function(c){var ok=(!t||c.dataset.s.indexOf(t)>=0)&&(!tier||c.dataset.tier===tier)&&(lvls.size===0||[].some.call(lvls,function(l){return c.dataset.lvl.indexOf(l)>=0;}));c.classList.toggle('hidden',!ok);if(ok)n++;});
    grids.forEach(function(g,i){var any=g.querySelectorAll('.uc:not(.hidden)').length;g.classList.toggle('hidden',!any);hdrs[i].classList.toggle('hidden',!any);});
    uc.textContent=n+' / '+cards.length;}
  uq.addEventListener('input',urun);urun();
}
})();
</script>
""".replace("__DATA__", DATA.replace("</", "<\\/"))

HTML = HEAD + NAV + f_overview() + f_arch() + f_journey() + f_params() + f_cases() + f_brief() + SCRIPT
open("requirements_analysis.html","w").write(HTML)
print("wrote requirements_analysis.html | size(KB)=%d | events=%d | params-events=%d | use-cases=%d (name-only %d)"
      % (len(HTML)//1024, len(events), len(events), n_uc, n_name))
