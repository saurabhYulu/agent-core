#!/usr/bin/env python3
"""
extract_parameters.py — deep value analysis of every event parameter.

Reads the repaired event-properties file and, for every (event, parameter) pair,
computes how its value behaves: type, how often present, distinct count, numeric
range (min/median/max), and a few sample values. This is the "what is the threshold /
how does the value change" view the documentation needs — done in code, not by eye.

It also produces a TELEMETRY interpretation block for the physical-signal fields
(MCU odometer, battery energy, BMS state-of-charge/energy, remaining range, speed,
temperature) using Yulu domain facts: governed speed is ~25 km/h (high-range variants
differ), so any speed-like field should sit at/below that.

Output:
  parameter_analysis.json   — full machine-readable stats (per event + global)
  prints a compact human summary to stdout
Usage:
  python3 extract_parameters.py [INPUT.json] [OUTPUT.json]
"""
import json, sys, statistics, collections, re

INP = sys.argv[1] if len(sys.argv) > 1 else "../docs/event_properties_repaired.json"
OUT = sys.argv[2] if len(sys.argv) > 2 else "parameter_analysis.json"

rows = json.load(open(INP))

# ---------- helpers ----------
def num(v):
    """Coerce numeric-looking values (incl. strings like '44', '0.00') to float."""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        s = v.strip()
        if re.fullmatch(r"-?\d+(\.\d+)?", s):
            try:
                return float(s)
            except ValueError:
                return None
    return None

def jtype(v):
    if isinstance(v, bool): return "bool"
    if isinstance(v, int): return "int"
    if isinstance(v, float): return "float"
    if isinstance(v, str): return "string"
    if v is None: return "null"
    if isinstance(v, list): return "array"
    if isinstance(v, dict): return "object"
    return type(v).__name__

def flatten(obj, prefix=""):
    """yield (path, value) for scalars; recurse dicts and first array element."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = prefix + k
            if isinstance(v, dict):
                out += flatten(v, p + ".")
            elif isinstance(v, list):
                out.append((p + "[]#", len(v)))           # record array length
                if v and isinstance(v[0], dict):
                    out += flatten(v[0], p + "[].")
                elif v:
                    out.append((p + "[]", v[0]))
            else:
                out.append((p, v))
    return out

# ---------- collect ----------
# per (event, path): list of values
ev_param = collections.defaultdict(lambda: collections.defaultdict(list))
ev_count = collections.Counter()
glob_param = collections.defaultdict(list)        # path -> values across all events

for r in rows:
    ev = r["event_name"]
    ev_count[ev] += 1
    p = r.get("params")
    if not isinstance(p, dict):
        continue
    for path, val in flatten(p):
        ev_param[ev][path].append(val)
        glob_param[path].append(val)

def summarize(values, present_of):
    types = collections.Counter(jtype(v) for v in values)
    nums = [num(v) for v in values]
    nums = [x for x in nums if x is not None]
    distinct = {json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
                for v in values}
    samp = []
    for v in values:
        s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
        if s not in samp:
            samp.append(s)
        if len(samp) >= 6:
            break
    out = {
        "present": len(values),
        "pct": round(100 * len(values) / present_of) if present_of else 0,
        "type": "/".join(t for t, _ in types.most_common(2)),
        "distinct": len(distinct),
        "samples": [s[:60] for s in samp],
    }
    if nums:
        out["min"] = round(min(nums), 4)
        out["max"] = round(max(nums), 4)
        out["median"] = round(statistics.median(nums), 4)
    return out

# ---------- build output ----------
result = {"events": {}, "global_params": {}, "telemetry": {}}

for ev in sorted(ev_param):
    pres = ev_count[ev]
    result["events"][ev] = {
        "rows": pres,
        "params": {path: summarize(vals, pres)
                   for path, vals in sorted(ev_param[ev].items())},
    }

for path, vals in sorted(glob_param.items()):
    result["global_params"][path] = summarize(vals, len(vals))

# ---------- telemetry interpretation ----------
# Map known physical fields -> (human meaning, expected unit/range, domain note)
TELEMETRY = {
    "mcu_odo_reading_current":      ("Lifetime odometer from the Motor Control Unit", "raw MCU units (≈ metres ×10); large & monotonic per bike"),
    "bike_odo_reading_before_mcu_swap": ("Odometer snapshot before a battery swap", "same unit as mcu_odo_reading_current"),
    "mcu_odo_reading_at_swap":      ("Odometer at the moment of swap", "same unit as odometer"),
    "odo_current_flow":             ("Odometer used by the current billing flow", "odometer unit"),
    "odo_new_table":                ("Odometer recorded to the new ledger table", "odometer unit"),
    "bike_remaining_mileage":       ("Estimated remaining range", "metres (e.g. 11300 = 11.3 km, 53700 = 53.7 km)"),
    "battery_available_energy":     ("Battery energy available, normalised", "fraction 0.0–1.0 (×100 = %)"),
    "battery_available_energy_0":   ("Per-pack available energy (pack 0)", "fraction 0.0–1.0"),
    "combined_battery_available_energy": ("Total available energy across packs", "fraction 0.0–1.0"),
    "bms_soc":                      ("Battery State of Charge from the BMS", "percent 0–100"),
    "bms_soe":                      ("Battery State of Energy from the BMS", "percent 0–100"),
    "old_soc":                      ("State of charge of the removed (old) battery", "percent 0–100"),
    "jd_units_to_deduct":           ("Billable units deducted for the journey/action", "currency/credit units; 0.00 = nothing charged"),
    "ping_duration":               ("Time the eligibility/handshake ping took", "seconds"),
    "speed":                        ("Vehicle speed", "km/h — GOVERNED ≤ ~25 km/h (high-range variants differ)"),
    "temperature":                 ("Battery / controller temperature", "°C"),
    "temp":                        ("Temperature reading", "°C"),
    "latitude":                    ("GPS latitude of the event", "decimal degrees (Mumbai ≈ 18.9–19.3)"),
    "longitude":                   ("GPS longitude of the event", "decimal degrees (Mumbai ≈ 72.8–73.0)"),
}
# find any matching field anywhere (by leaf name) and attach observed range
def leaf(path): return path.split(".")[-1].replace("[]", "")
observed = collections.defaultdict(list)
for path, vals in glob_param.items():
    observed[leaf(path)].extend(vals)

for field, (meaning, unit) in TELEMETRY.items():
    vals = observed.get(field)
    if not vals:
        continue
    nums = [num(v) for v in vals]; nums = [x for x in nums if x is not None]
    entry = {"meaning": meaning, "expected": unit, "present_rows": len(vals)}
    if nums:
        entry.update(min=round(min(nums), 4), max=round(max(nums), 4),
                     median=round(statistics.median(nums), 4))
    result["telemetry"][field] = entry

json.dump(result, open(OUT, "w"), ensure_ascii=False, indent=1)

# ---------- stdout summary ----------
print(f"rows={len(rows)}  events={len(result['events'])}  "
      f"distinct_param_paths={len(result['global_params'])}")
print(f"-> wrote {OUT}")
print("\nTELEMETRY fields observed (with real ranges from data):")
for f, e in result["telemetry"].items():
    rng = (f"  range[{e.get('min')}..{e.get('max')}] med={e.get('median')}"
           if "min" in e else "")
    print(f"  {f:32} {e['present_rows']:5} rows{rng}")
print("\nTop 12 most-common parameters (across all events):")
for path, s in sorted(result["global_params"].items(),
                      key=lambda kv: -kv[1]["present"])[:12]:
    print(f"  {s['present']:5}  {path:42} {s['type']:12} distinct={s['distinct']}")
