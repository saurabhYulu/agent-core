#!/usr/bin/env python3
"""Parse analysis_use_case_catalog.md into structured use-cases and render an
interactive (search + tier/level/domain filter) dark+neon artifact."""
import re, html, json

SRC = "../docs/analysis_use_case_catalog.md"
lines = open(SRC).read().splitlines()

def esc(x): return html.escape(str(x))

records = []
domain = None
in_cross = False
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("# CROSS-CUTTING"):
        in_cross = True
    m = re.match(r"^##\s+(.+)", ln)
    if m and not ln.startswith("## How") and not ln.startswith("## ⚠") \
       and not ln.startswith("## Data-quality") and not ln.startswith("## Tier") \
       and not ln.startswith("## ✅"):
        d = m.group(1).strip()
        d = re.sub(r"^\d+\.\s*", "", d)        # strip "1. "
        d = re.sub(r"^C-[A-Z]\.\s*", "", d)    # strip "C-A. "
        domain = d
    # markdown table rows
    if ln.startswith("|") and "Use-case" not in ln and "---" not in ln and domain:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) == 5:
            name, ans, events, tier, level = cells
            records.append(dict(domain=domain, name=name.strip("*` "), q=ans,
                                events=events, tier=tier.lower(), level=level.lower()))
    # cross-cutting bullets: - **Name** — desc. *level* (· optional +JSON)
    if in_cross and ln.strip().startswith("- **") and domain:
        b = ln.strip()[2:]
        nm = re.match(r"\*\*(.+?)\*\*", b)
        name = nm.group(1) if nm else b[:40]
        rest = b[nm.end():] if nm else b
        lvl = ""
        lm = re.search(r"\*([^*]+)\*\s*$", rest)
        if lm: lvl = lm.group(1).strip(); rest = rest[:lm.start()]
        tier = "needs-json" if ("+json" in rest.lower() or "needs-json" in rest.lower()) else "name-only"
        desc = rest.lstrip(" —-·").strip().rstrip("·").strip()
        records.append(dict(domain=domain, name=name, q=desc, events="", tier=tier, level=lvl.lower()))
    i += 1

# normalize tier/level into flags
def tierflag(t):
    return "needs-json" if ("+json" in t or "needs-json" in t) else "name-only"
def levels(l):
    out=set()
    if "rider" in l: out.add("rider")
    if "ops" in l or "operation" in l: out.add("ops")
    if "biz" in l or "business" in l: out.add("biz")
    if "meta" in l: out.add("ops")
    return out or {"ops"}

for r in records:
    r["tflag"] = tierflag(r["tier"])
    r["lflags"] = sorted(levels(r["level"]))

domains = []
for r in records:
    if r["domain"] not in domains: domains.append(r["domain"])

n_total=len(records)
n_name=sum(1 for r in records if r["tflag"]=="name-only")
n_json=n_total-n_name

CSS="""
:root{--ground:#06090B;--panel:#0C1311;--panel2:#0E1815;--line:#16221E;--line2:#1F302A;
--body:#9FB4AC;--high:#D7E5DF;--dim:#6B807A;--neon:#39FF8B;--soft:#7CFFC4;--fill:#12231B;
--amber:#FFB454;--cyan:#54D8FF;--mono:ui-monospace,"SF Mono","Cascadia Code",Menlo,Consolas,monospace;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--body);font-family:var(--sans);font-size:15px;line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
h1{color:var(--high);font-size:clamp(1.8rem,4vw,2.6rem);letter-spacing:-.02em;margin:0;text-wrap:balance}
.eyebrow{font-family:var(--mono);font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;color:var(--neon)}
.mono{font-family:var(--mono)} .dim{color:var(--dim)}
header{padding:72px 0 22px;border-bottom:1px solid var(--line)}
header p{max-width:64ch;margin:14px 0 0}
.kpis{display:flex;gap:26px;margin-top:24px;flex-wrap:wrap}
.kpi .v{font-family:var(--mono);font-size:1.7rem;color:var(--neon);font-variant-numeric:tabular-nums}
.kpi .v.alt{color:var(--cyan)} .kpi .k{font-size:.74rem;color:var(--dim)}
.toolbar{position:sticky;top:0;z-index:5;background:rgba(6,9,11,.93);backdrop-filter:blur(8px);
border-bottom:1px solid var(--line);padding:14px 0}
.toolbar .wrap{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
#q{flex:1;min-width:200px;background:var(--panel);border:1px solid var(--line2);color:var(--high);
font-family:var(--mono);font-size:.88rem;padding:10px 13px;border-radius:10px;outline:none}
#q:focus{border-color:var(--neon);box-shadow:0 0 0 3px rgba(57,255,139,.12)}
.chips{display:flex;gap:7px;flex-wrap:wrap}
.chip{font-family:var(--mono);font-size:.72rem;padding:7px 12px;border-radius:100px;cursor:pointer;
border:1px solid var(--line2);background:var(--panel);color:var(--dim);user-select:none;transition:.2s}
.chip:hover{color:var(--high)}
.chip[aria-pressed=true]{color:var(--ground);background:var(--neon);border-color:var(--neon);font-weight:600}
.chip.json[aria-pressed=true]{background:var(--cyan);border-color:var(--cyan)}
.count{font-family:var(--mono);font-size:.78rem;color:var(--dim);margin-left:auto;white-space:nowrap}
.dom{margin:34px 0 0}
.dom h2{font-size:1.12rem;color:var(--high);display:flex;gap:10px;align-items:center;
padding-bottom:9px;border-bottom:1px solid var(--line2);margin:0 0 14px}
.dom h2 .n{font-family:var(--mono);font-size:.72rem;color:var(--neon);background:var(--fill);
border:1px solid var(--line2);padding:2px 9px;border-radius:100px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:12px}
.uc{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:15px 16px;transition:.25s}
.uc:hover{border-color:var(--line2);transform:translateY(-2px)}
.uc h3{font-size:.98rem;color:var(--high);margin:0 0 6px;letter-spacing:-.01em}
.uc p{font-size:.85rem;margin:0 0 10px;color:var(--body)}
.uc .ev{font-family:var(--mono);font-size:.72rem;color:var(--soft);word-break:break-word;display:block;margin-bottom:10px}
.tags{display:flex;gap:6px;flex-wrap:wrap}
.t{font-family:var(--mono);font-size:.66rem;padding:3px 8px;border-radius:6px;border:1px solid var(--line2)}
.t.name{color:var(--neon)} .t.json{color:var(--cyan)} .t.lvl{color:var(--dim)}
.hidden{display:none!important}
mark{background:rgba(57,255,139,.22);color:var(--soft);border-radius:3px}
footer{border-top:1px solid var(--line);margin-top:48px;padding:34px 0 64px;color:var(--dim);font-size:.82rem}
@media(max-width:600px){.count{margin-left:0}}
"""

P=[]
P.append('<title>Use-Case Catalog — Yulu Event Analysis</title>')
P.append(f'<style>{CSS}</style>')
P.append('<header><div class="wrap"><span class="eyebrow">Requirements Analysis · 03</span>'
  '<h1>Use-Case Catalog</h1>'
  '<p>Every analysis the event data makes possible — searchable and filterable by data tier and audience. '
  '<span class="mono" style="color:var(--neon)">name-only</span> works today from event names + timestamps; '
  '<span class="mono" style="color:var(--cyan)">needs-JSON</span> uses the (confirmed) properties payload.</p>'
  f'<div class="kpis"><div class="kpi"><div class="v">{n_total}</div><div class="k">analyses cataloged</div></div>'
  f'<div class="kpi"><div class="v">{n_name}</div><div class="k">buildable now (name-only)</div></div>'
  f'<div class="kpi"><div class="v alt">{n_json}</div><div class="k">richer with JSON</div></div>'
  f'<div class="kpi"><div class="v">{len(domains)}</div><div class="k">domains</div></div></div>'
  '</div></header>')
P.append('<div class="toolbar"><div class="wrap">'
  '<input id="q" type="search" placeholder="search analyses, events, questions…">'
  '<div class="chips" id="tier">'
  '<span class="chip" data-tier="name-only" aria-pressed="false">name-only</span>'
  '<span class="chip json" data-tier="needs-json" aria-pressed="false">needs-JSON</span></div>'
  '<div class="chips" id="lvl">'
  '<span class="chip" data-lvl="rider" aria-pressed="false">rider</span>'
  '<span class="chip" data-lvl="ops" aria-pressed="false">ops</span>'
  '<span class="chip" data-lvl="biz" aria-pressed="false">business</span></div>'
  '<span class="count" id="count"></span></div></div>')

P.append('<div class="wrap">')
for d in domains:
    recs=[r for r in records if r["domain"]==d]
    P.append(f'<div class="dom" data-dom="{esc(d.lower())}"><h2>{esc(d)} <span class="n">{len(recs)}</span></h2><div class="grid">')
    for r in recs:
        ev=f'<span class="ev">{esc(r["events"])}</span>' if r["events"] else ""
        ltags="".join(f'<span class="t lvl">{esc(l)}</span>' for l in r["lflags"])
        tcls="name" if r["tflag"]=="name-only" else "json"
        blob=esc((r["name"]+" "+r["q"]+" "+r["events"]+" "+d).lower())
        P.append(f'<div class="uc" data-s="{blob}" data-tier="{r["tflag"]}" data-lvl="{esc(" ".join(r["lflags"]))}">'
          f'<h3>{esc(r["name"])}</h3><p>{esc(r["q"])}</p>{ev}'
          f'<div class="tags"><span class="t {tcls}">{esc(r["tflag"])}</span>{ltags}</div></div>')
    P.append('</div></div>')
P.append('</div>')

P.append('<footer><div class="wrap">Parsed from <span class="mono" style="color:var(--soft)">'
  'analysis_use_case_catalog.md</span> by <span class="mono" style="color:var(--soft)">build_usecases.py</span>. '
  'Companions: 01 Project &amp; Architecture · 02 Parameter Data Dictionary.</div></footer>')

P.append("""<script>
var q=document.getElementById('q'),count=document.getElementById('count');
var cards=[].slice.call(document.querySelectorAll('.uc'));
var doms=[].slice.call(document.querySelectorAll('.dom'));
var tier=null, lvls=new Set();
function bind(group,cb){document.querySelectorAll('#'+group+' .chip').forEach(function(c){
  c.addEventListener('click',function(){cb(c);run();});});}
bind('tier',function(c){var v=c.dataset.tier;var on=c.getAttribute('aria-pressed')==='true';
  document.querySelectorAll('#tier .chip').forEach(function(x){x.setAttribute('aria-pressed','false');});
  tier=on?null:v; c.setAttribute('aria-pressed',(!on).toString());});
bind('lvl',function(c){var v=c.dataset.lvl;var on=c.getAttribute('aria-pressed')==='true';
  c.setAttribute('aria-pressed',(!on).toString()); if(on)lvls.delete(v);else lvls.add(v);});
function run(){
  var t=(q.value||'').toLowerCase().trim(),shown=0;
  cards.forEach(function(c){
    var ok=(!t||c.dataset.s.indexOf(t)>=0)
      &&(!tier||c.dataset.tier===tier)
      &&(lvls.size===0||[].some.call(lvls,function(l){return c.dataset.lvl.indexOf(l)>=0;}));
    c.classList.toggle('hidden',!ok); if(ok){shown++;hl(c,t);}
  });
  doms.forEach(function(d){var any=d.querySelectorAll('.uc:not(.hidden)').length;d.classList.toggle('hidden',!any);});
  count.textContent=shown+' / '+cards.length;
}
function hl(c,t){var h=c.querySelector('h3');var raw=h.getAttribute('data-raw')||h.textContent;h.setAttribute('data-raw',raw);
  if(!t){h.textContent=raw;return;}var i=raw.toLowerCase().indexOf(t);
  h.innerHTML=i<0?raw:raw.slice(0,i)+'<mark>'+raw.slice(i,i+t.length)+'</mark>'+raw.slice(i+t.length);}
q.addEventListener('input',run);run();
</script>""")

open("03_use_case_catalog.html","w").write("\n".join(P))
print("wrote 03_use_case_catalog.html | use-cases:",n_total,"| name-only:",n_name,"| needs-json:",n_json,"| domains:",len(domains))
