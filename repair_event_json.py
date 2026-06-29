#!/usr/bin/env python3
"""
repair_event_json.py — make truncated `all_parameters` payloads parseable.

The export caps `all_parameters` at 450 chars, so long payloads (big arrays like
LTR-SLOT-*, YCT-TOKEN-STATUS) arrive as invalid JSON. The bytes past the cut are
GONE — this tool cannot recover them. What it does: salvage every COMPLETE field /
array element before the cut and re-close the structure so the row becomes valid
JSON again, flagged `_param_status: "repaired"` (vs "ok" / "unrecoverable").

Usage:
    python3 repair_event_json.py INPUT.json [OUTPUT.json]

Handles both export shapes:
  - {"data": {"rows": [[created_dt,user_id,event_name,all_parameters], ...],
              "cols": [{"name": ...}, ...]}}
  - [{"created_dt":..., "user_id":..., "event_name":..., "all_parameters":"..."} , ...]

Output: a JSON list of
  {created_dt, user_id, event_name, params:<obj|null>, _param_status, _truncated}
"""
import json
import sys


def repair_truncated(s):
    """Return (obj_or_None, status). status in {ok, repaired, unrecoverable}."""
    if s is None or s == "":
        return None, "ok"
    try:
        return json.loads(s), "ok"
    except Exception:
        pass

    # Walk the string with a JSON state machine. Record the furthest point we can
    # safely truncate to (just after a complete element) plus the open-container
    # stack at that point, so we can re-close it.
    stack = []          # expected closers, innermost last: e.g. ['}', ']']
    in_str = False
    esc = False
    best = None         # (truncate_index, stack_snapshot)

    for i, ch in enumerate(s):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            stack.append("}")
        elif ch == "[":
            stack.append("]")
        elif ch in "}]":
            if stack:
                stack.pop()
            best = (i + 1, stack.copy())      # truncate AFTER this closer
        elif ch == ",":
            best = (i, stack.copy())          # truncate BEFORE this comma

    if best is None:
        return None, "unrecoverable"          # cut inside the very first value

    idx, st = best
    frag = s[:idx].rstrip().rstrip(",").rstrip()
    frag = frag + "".join(reversed(st))       # close innermost-first
    try:
        return json.loads(frag), "repaired"
    except Exception:
        return None, "unrecoverable"


def load_rows(path):
    """Yield (created_dt, user_id, event_name, all_parameters) from either shape."""
    d = json.load(open(path))
    if isinstance(d, dict) and "data" in d:           # metabase {data:{rows,cols}}
        data = d["data"]
        cols = [c["name"] for c in data["cols"]]
        ix = {n: cols.index(n) for n in
              ("created_dt", "user_id", "event_name", "all_parameters")}
        for r in data["rows"]:
            yield (r[ix["created_dt"]], r[ix["user_id"]],
                   r[ix["event_name"]], r[ix["all_parameters"]])
    elif isinstance(d, list):                         # list of dicts
        for r in d:
            yield (r.get("created_dt"), r.get("user_id"),
                   r.get("event_name"), r.get("all_parameters"))
    else:
        raise SystemExit("Unrecognized JSON shape.")


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    inp = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else inp.rsplit(".", 1)[0] + ".repaired.json"

    counts = {"ok": 0, "repaired": 0, "unrecoverable": 0}
    by_event_bad = {}
    result = []
    for cdt, uid, ev, params in load_rows(inp):
        obj, status = repair_truncated(params)
        counts[status] += 1
        if status != "ok":
            by_event_bad[ev] = by_event_bad.get(ev, 0) + 1
        result.append({
            "created_dt": cdt, "user_id": uid, "event_name": ev,
            "params": obj,
            "_param_status": status,
            "_truncated": status != "ok",
        })

    json.dump(result, open(out, "w"), ensure_ascii=False)
    total = sum(counts.values())
    print(f"input : {inp}")
    print(f"output: {out}")
    print(f"rows  : {total}")
    print(f"  ok           : {counts['ok']}")
    print(f"  repaired     : {counts['repaired']}  (partial — trailing element lost)")
    print(f"  unrecoverable: {counts['unrecoverable']}")
    if by_event_bad:
        print("truncated rows by event:")
        for ev, n in sorted(by_event_bad.items(), key=lambda kv: -kv[1]):
            print(f"  {n:4}  {ev}")


if __name__ == "__main__":
    main()
