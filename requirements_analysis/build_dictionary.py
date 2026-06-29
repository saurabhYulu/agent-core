#!/usr/bin/env python3
"""Generate 02_parameter_data_dictionary.html (dark+neon reference) from parameter_analysis.json."""
import json, html

A = json.load(open("parameter_analysis.json"))
events, telem = A["events"], A["telemetry"]

def esc(x): return html.escape(str(x))

def domain(e):
    p=(("Battery Swap / Hardware",("SS-BATTERY","DIY-","BATTERY-SWAP","BATTERY-COUNT","BATTERY-TOKEN","CONSUMPTION-SWAP","SWAP-POWER","SPC-","YUMA","COMMANDER","LBSA","RSA")),
       ("Tokens / Recharge / Slots",("YCT-","YC-","TOKEN-","LTR-SLOT","LTR-FREE","LTR-SURGE","LTR-PENALTY")),
       ("Rides / Lifecycle / Lock",("RJS-","RESUME-R","PAUSE-R","SR_","ER_","ERD_","OR_","OR-","SERVER-","ENDRIDE","BIKE-LOC","OOZ-","NB-")),
       ("Rentals / Plans",("RTL","RENTAL","LTR-","LM-","LEASE","GM-","SAVER","BULK")),
       ("YuMove / Partner",("SB-YMAX","PRT-","WYNN","YUMOVE","YM-","ZOMATO")))
    for name,pre in p:
        if e.startswith(pre): return name
    return "Other"

doms={}
for ev in sorted(events): doms.setdefault(domain(ev),[]).append(ev)

def rng(s):
    if "min" in s:
        return f'{s["min"]} … {s["max"]}<span class="med"> · med {s["median"]}</span>'
    return '<span class="dim">—</span>'

CSS = """
:root{--ground:#06090B;--panel:#0C1311;--panel2:#0E1815;--line:#16221E;--line2:#1F302A;
--body:#9FB4AC;--high:#D7E5DF;--dim:#6B807A;--neon:#39FF8B;--soft:#7CFFC4;--fill:#12231B;
--amber:#FFB454;--red:#FF5C6C;--cyan:#54D8FF;
--mono:ui-monospace,"SF Mono","Cascadia Code",Menlo,Consolas,monospace;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--body);font-family:var(--sans);font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
h1{color:var(--high);font-size:clamp(1.8rem,4vw,2.6rem);letter-spacing:-.02em;margin:0;text-wrap:balance}
h2{color:var(--high);font-size:1.25rem;margin:0;letter-spacing:-.01em}
.eyebrow{font-family:var(--mono);font-size:.72rem;letter-spacing:.3em;text-transform:uppercase;color:var(--neon)}
.dim{color:var(--dim)} .med{color:var(--dim)} .mono{font-family:var(--mono)}
header{padding:72px 0 28px;border-bottom:1px solid var(--line)}
header p{max-width:64ch;margin:16px 0 0}
.toolbar{position:sticky;top:0;z-index:5;background:rgba(6,9,11,.92);backdrop-filter:blur(8px);
border-bottom:1px solid var(--line);padding:14px 0;margin-bottom:8px}
.toolbar .wrap{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
#q{flex:1;min-width:220px;background:var(--panel);border:1px solid var(--line2);color:var(--high);
font-family:var(--mono);font-size:.9rem;padding:11px 14px;border-radius:10px;outline:none}
#q:focus{border-color:var(--neon);box-shadow:0 0 0 3px rgba(57,255,139,.12)}
#q::placeholder{color:var(--dim)}
.count{font-family:var(--mono);font-size:.78rem;color:var(--dim);white-space:nowrap}
.tele{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:28px 0}
.tcard{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px}
.tcard .f{font-family:var(--mono);color:var(--soft);font-size:.86rem}
.tcard .m{font-size:.88rem;margin:6px 0}
.tcard .r{font-family:var(--mono);font-size:.8rem;color:var(--neon);font-variant-numeric:tabular-nums}
.tcard .e{font-size:.76rem;color:var(--dim);margin-top:4px}
.domain{margin:40px 0 0}
.domain>h2{display:flex;align-items:center;gap:12px;padding-bottom:10px;border-bottom:1px solid var(--line2)}
.domain>h2 .n{font-family:var(--mono);font-size:.78rem;color:var(--neon);background:var(--fill);
border:1px solid var(--line2);padding:2px 9px;border-radius:100px}
details{background:var(--panel);border:1px solid var(--line);border-radius:12px;margin-top:12px;overflow:hidden}
details[open]{border-color:var(--line2)}
summary{cursor:pointer;list-style:none;padding:15px 18px;display:flex;justify-content:space-between;
align-items:center;gap:12px;font-family:var(--mono);font-size:.92rem;color:var(--high)}
summary::-webkit-details-marker{display:none}
summary:hover{background:var(--panel2)}
summary .meta{font-size:.74rem;color:var(--dim)}
.tblwrap{overflow-x:auto;border-top:1px solid var(--line)}
table{width:100%;border-collapse:collapse;font-size:.8rem;min-width:680px}
th{font-family:var(--mono);font-weight:500;text-align:left;color:var(--dim);font-size:.7rem;
letter-spacing:.06em;text-transform:uppercase;padding:10px 14px;border-bottom:1px solid var(--line2)}
td{padding:9px 14px;border-bottom:1px solid var(--line);vertical-align:top;font-variant-numeric:tabular-nums}
tr:last-child td{border-bottom:none}
td.p{font-family:var(--mono);color:var(--soft);white-space:nowrap}
td.t{font-family:var(--mono);color:var(--body);font-size:.74rem}
td.s{color:var(--dim);font-family:var(--mono);font-size:.72rem}
.pct{display:inline-block;min-width:34px;font-family:var(--mono);color:var(--neon)}
.hidden{display:none!important}
footer{border-top:1px solid var(--line);margin-top:56px;padding:36px 0 64px;color:var(--dim);font-size:.82rem}
mark{background:rgba(57,255,139,.22);color:var(--soft);border-radius:3px}
"""

parts=[]
parts.append('<title>Parameter Data Dictionary — Yulu Events</title>')
parts.append(f'<style>{CSS}</style>')
parts.append('<header><div class="wrap">'
  '<span class="eyebrow">Requirements Analysis · 02</span>'
  '<h1>Event Parameter Data Dictionary</h1>'
  f'<p>Every parameter found inside the event-properties JSON, with its type, how often it appears, '
  f'how many distinct values it takes, and its real numeric range. Derived from the repaired '
  f'{sum(e["rows"] for e in events.values())}-row sample · {len(events)} events · '
  f'{len(A["global_params"])} distinct parameters. Use the search to find any field.</p>'
  '</div></header>')

# toolbar
parts.append('<div class="toolbar"><div class="wrap">'
  '<input id="q" type="search" placeholder="search parameter, event, or type…  e.g. soc, odo, latitude, fail">'
  '<span class="count" id="count"></span></div></div>')

# telemetry block
parts.append('<div class="wrap"><div class="eyebrow" style="margin-top:24px">Decoded telemetry signals</div>'
  '<div class="tele">')
for f,e in telem.items():
    r = (f'{e.get("min")} … {e.get("max")} · med {e.get("median")}' if "min" in e else f'{e["present_rows"]} rows')
    parts.append(f'<div class="tcard" data-s="{esc(f.lower())} telemetry">'
      f'<div class="f">{esc(f)}</div><div class="m">{esc(e["meaning"])}</div>'
      f'<div class="r">{esc(r)}</div><div class="e">{esc(e["expected"])}</div></div>')
parts.append('</div></div>')

# per-domain accordions
parts.append('<div class="wrap">')
for dom in ["Rides / Lifecycle / Lock","Battery Swap / Hardware","Tokens / Recharge / Slots",
            "Rentals / Plans","YuMove / Partner","Other"]:
    evs=doms.get(dom)
    if not evs: continue
    parts.append(f'<div class="domain"><h2>{esc(dom)} <span class="n">{len(evs)}</span></h2>')
    for ev in evs:
        d=events[ev]; ps=d["params"]
        parts.append(f'<details data-s="{esc(ev.lower())} {esc(" ".join(ps).lower())}">'
          f'<summary><span>{esc(ev)}</span>'
          f'<span class="meta">{d["rows"]} rows · {len(ps)} params</span></summary>'
          '<div class="tblwrap"><table><thead><tr>'
          '<th>parameter</th><th>type</th><th>%</th><th>distinct</th><th>range (min · median · max)</th><th>samples</th>'
          '</tr></thead><tbody>')
        for path,s in ps.items():
            samp=esc(", ".join(s["samples"][:3]))
            parts.append(f'<tr data-s="{esc(path.lower())} {esc(s["type"])}">'
              f'<td class="p">{esc(path)}</td><td class="t">{esc(s["type"])}</td>'
              f'<td><span class="pct">{s["pct"]}%</span></td>'
              f'<td class="mono">{s["distinct"]}</td>'
              f'<td class="mono">{rng(s)}</td>'
              f'<td class="s">{samp}</td></tr>')
        parts.append('</tbody></table></div></details>')
    parts.append('</div>')
parts.append('</div>')

parts.append('<footer><div class="wrap">Generated by <span class="mono" style="color:var(--soft)">'
  'build_dictionary.py</span> from <span class="mono" style="color:var(--soft)">parameter_analysis.json</span>. '
  'Ranges reflect the sampled rows only; rarer fields/events need a wider pull. '
  'Companion: <span class="mono" style="color:var(--soft)">01_project_and_architecture</span>.</div></footer>')

# search script
parts.append("""<script>
var q=document.getElementById('q'),count=document.getElementById('count');
var rows=[].slice.call(document.querySelectorAll('tr[data-s]'));
var dets=[].slice.call(document.querySelectorAll('details[data-s]'));
var tcards=[].slice.call(document.querySelectorAll('.tcard[data-s]'));
function norm(s){return (s||'').toLowerCase();}
function run(){
  var t=norm(q.value).trim();
  var shownRows=0;
  if(!t){
    rows.forEach(function(r){r.classList.remove('hidden');unmark(r);});
    dets.forEach(function(d){d.classList.remove('hidden');d.open=false;});
    tcards.forEach(function(c){c.classList.remove('hidden');});
    count.textContent=rows.length+' parameters';
    return;
  }
  tcards.forEach(function(c){c.classList.toggle('hidden', c.dataset.s.indexOf(t)<0);});
  dets.forEach(function(d){
    var any=false;
    d.querySelectorAll('tr[data-s]').forEach(function(r){
      var hit=r.dataset.s.indexOf(t)>=0 || d.dataset.s.indexOf(t)>=0;
      r.classList.toggle('hidden',!hit); if(hit){any=true;shownRows++;hl(r,t);} else unmark(r);
    });
    d.classList.toggle('hidden',!any); d.open=any;
  });
  count.textContent=shownRows+' match'+(shownRows===1?'':'es');
}
function hl(r,t){ r.querySelectorAll('td.p,td.t').forEach(function(td){
  var raw=td.getAttribute('data-raw')||td.textContent; td.setAttribute('data-raw',raw);
  var i=raw.toLowerCase().indexOf(t);
  td.innerHTML= i<0?raw: raw.slice(0,i)+'<mark>'+raw.slice(i,i+t.length)+'</mark>'+raw.slice(i+t.length);
});}
function unmark(r){ r.querySelectorAll('td.p,td.t').forEach(function(td){
  var raw=td.getAttribute('data-raw'); if(raw){td.textContent=raw;} });}
q.addEventListener('input',run); run();
</script>""")

open("02_parameter_data_dictionary.html","w").write("\n".join(parts))
print("wrote 02_parameter_data_dictionary.html  | events:",len(events),
      "| telemetry fields:",len(telem),"| params:",len(A["global_params"]))
