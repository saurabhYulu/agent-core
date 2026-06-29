# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is **not a software project** — there is no build, lint, or test step. It is a
data-analysis / documentation workspace for understanding the analytics events emitted by
the **Yulu** mobile app (Indian EV micro-mobility: quick rides, rentals, battery swap,
YuMove delivery-partner platform, YuCharge tokens, payments, KYC/onboarding).

The work product is the Markdown/JSON files under `docs/`, which catalog and interpret
the `event_name` values found in the analytics event-log tables. The whole repo is the
output of running SQL queries against those tables and writing up the results.

## Data source

- **Table(s):** `yulu_log.event_logs` (~649M rows) — also referred to as `server_event_logs`
  in the more recent query files. Treat these as the same logical event-log table.
- **Critical schema gotcha:** `created_dt` is a **Unix epoch integer**, not a datetime.
  Filter it with `UNIX_TIMESTAMP(...)`, not direct date comparison. See `docs/events.md`.
- Key columns used: `event_name`, `user_id`, `created_dt`.
- `user_id = 2` is a system/non-human account that dwarfs all real users in event counts
  (visible in `docs/last_3_days_top_users_by_count.md`) — exclude or flag it in user-level analysis.

## How to run queries

There is no DB client checked in. Queries are executed externally and their JSON/`rows`
output pasted back into the relevant `docs/*.md` file alongside the SQL that produced it.
The convention in `.claude/settings.local.json` shows `Bash(curl *)` and `python3` are the
tools used to hit the query endpoint and post-process results. When adding analysis, follow
the existing file pattern: a `## Query` section with the raw SQL, then a `## Results` section
with the returned rows (or a pointer to a sibling `.json` file).

## File conventions

- Each `docs/*.md` file documents **one query** and is largely self-describing in its header.
- `docs/events.md` — the canonical reference: every distinct `event_name` seen in the last
  2 days, grouped by feature area, with **inferred** purposes and a naming-convention key
  (e.g. `SR`=Start Ride, `ER`/`END-RIDE`=End Ride, `BLE`/`BEACON`=Bluetooth unlock,
  `YUMA`/`BATTERY_SWAP`=swap-station hardware, `YM`/`YUMOVE`=delivery platform).
- `docs/dev_events.md` — maps the 448 developer-supplied event-name constants to
  `events.md`, flagging whether each fired in the snapshot window (✅ logged / ⚠️ variant / ❌ not seen).

## Important interpretation caveats (carry these into any analysis)

- **Purposes are inferred from naming, not from app source code.** Always hedge accordingly
  and treat them as best-effort, to be cross-checked against actual app behaviour.
- **"Not in snapshot" ≠ "does not exist."** `events.md` only covers events that fired within
  a short window (2 days); rare/conditional flows simply did not occur then.
- Watch for near-duplicate / misspelled event names (e.g. `SPLASH-SCREEEN_OPEN`,
  `YULU-MONEY-HOMESCREEN` vs `YULU-MONEY-HOME-SCREEN`) — they are real and tracked as variants.
