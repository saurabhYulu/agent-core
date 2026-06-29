# Rider 360° Journey — Agentic Analysis Harness

*An AI system that reads a rider's last 3 days of app activity, figures out what
really happened, and remembers it.*

**Date:** 2026-06-24
**Status:** Proposal (for review)
**Audience:** Management / decision-makers

---

## 1. In one line

Type a rider's ID, and an AI "harness" investigates everything they did in the app
over the last 3 days — rides, battery swaps/recharges, KYC, plans, payments, and
problems — and produces a clear day-by-day story, charts, and an Excel report. It also
**learns and remembers** each rider's behaviour so it gets smarter every time.

---

## 2. The problem we're solving today

When someone needs to understand what happened to a rider — a support agent on a
complaint, an analyst studying drop-offs, an engineer chasing a bug — they must dig
through **tens of thousands of raw events** by hand.

An active rider generates **30,000 to 48,000 events in just 3 days**. They're
technical, cryptically named, and come from the iOS and Android apps. Reading them is
slow, expert-only, and easy to get wrong. Answering a simple question like *"Did the
swap succeed, and how long did it take?"* can take an expert a long time — and most
people can't do it at all.

---

## 3. What this project does

It's **not just a summary tool — it's an investigator.**

A normal report only repeats what the events literally say. The events are incomplete
(they come from phones, which crash and lose signal), so the literal story is often
wrong. Our system uses **AI agents that reason about what *really* happened.**

> **Example:** The "swap succeeded" event is missing. A dumb report says *"swap
> failed."* Our agent notices the rider rode away afterwards and the battery count
> changed, and concludes *"the swap almost certainly succeeded — the success message
> just didn't reach us."* That is the difference between repeating events and
> understanding them.

---

## 4. What it figures out over 3 days (the depth)

Beyond "what happened," looking across **3 days** reveals **patterns and situations**:

**Daily rhythm**
- When the rider is active (morning/evening commuter vs casual), how this changes day
  to day, and whether they're becoming more or less engaged.

**Rides**
- How many rides, how long, where they pause/stop, what kind of rider they are.

**Recharge / battery-swap patterns**
- How often and when they swap, self-service vs station-assisted, how many rides
  between swaps, whether swap success is **getting worse over the 3 days**, and how
  often they spend to keep going (buying km, plans, surge charges).

**Problems & situations**
- Repeated failures (a real pattern, not a one-off), frustration arcs (a failure
  followed by contacting support), being stranded at a bike (lock/unlock failures),
  penalties and out-of-zone violations, and billing inconsistencies — exactly the
  things behind "why was I charged wrong" complaints.

**Behaviour profile**
- A short signature of the rider, e.g. *"Daily commuter, swaps ~2×/day around 9am and
  7pm, prefers self-swap, hit 3 swap failures at the same station on day 2, one
  out-of-zone penalty, no support contact."* This is what we remember.

---

## 5. How it works (the simple version)

Think of it as a small **investigation team** that runs whenever you search a rider.

1. **Search** — You type a rider's ID and press Go.
2. **Collect** — The system pulls all of that rider's events from the last 3 days.
3. **Organise** — Plain code first collapses the ~30,000 events into a tidy timeline of
   "stories" (this clump = a swap, this = a ride), with success/failure and timing
   worked out. *The AI never reads the raw 30,000 events — only this tidy timeline.
   That keeps it fast and affordable.*
4. **Investigate** — AI agent(s) study the timeline, reason about what really happened,
   detect patterns and problems, and compare today to what we remember about this
   rider.
5. **Show the work** — The system writes a plain-English day-by-day report, draws
   charts (swap success over time, ride/recharge rhythm), and exports an Excel file.
6. **Remember** — It updates its memory with what it learned about this rider (and
   spots problems shared across many riders).

---

## 6. The memory — why it gets smarter over time

The system has **two kinds of memory**, just like a good investigator:

1. **Working memory (short-term)** — used only during one investigation. Holds the
   rider's timeline, the agent's findings, and its working theories. Cleared when done.

2. **Long-term memory (carried forward)** — survives between look-ups and has two
   layers:
   - **Per-rider:** that rider's normal behaviour and recharge pattern, so next time
     the system can say *"this rider usually swaps every morning — today they didn't,
     that's unusual."*
   - **Across riders (later phase):** shared patterns, e.g. *"this station has been
     failing for many riders this week."*

The long-term memory is the real advantage: **the more it's used, the smarter and
faster it gets.** (The across-riders layer mixes data from many people, so it will be
designed with extra privacy care and added as a later phase.)

---

## 7. What we build it on (the foundation)

We use Amazon's managed AI building blocks, so we are not inventing infrastructure:

| Piece | What it is | Why we use it |
|---|---|---|
| **AWS Bedrock (Converse API)** | Amazon's managed AI service | One reliable way for our agents to use top AI models |
| **Anthropic Claude / Amazon Nova** | The AI models | Claude for the hard reasoning; Nova for cheap, high-volume passes |
| **Strands Agents** | An agent framework | Runs the investigation loop and (later) the team of specialist agents |
| **Bedrock AgentCore** | Managed agent runtime + memory | Gives each investigation a place to run, processing time, and the two memories |
| **AgentCore Code Interpreter** | A safe sandbox to run code | Produces the charts, statistics, and Excel exports |

Everything runs inside AWS, on managed services — lower build effort, easier to operate
and secure.

---

## 8. What we will achieve

- **Faster answers for support** — seconds instead of long expert digging.
- **Find and fix problem spots** — failed swaps, KYC drop-offs, payment errors, and
  bad stations become visible at a glance.
- **Understand behaviour, not just events** — recharge patterns, rider type, and
  frustration arcs, with the real situation inferred (not just literally reported).
- **Anyone can use it** — no SQL, no engineers, no special knowledge.
- **Gets smarter over time** — memory means better, faster answers the more it's used.

---

## 9. Scope & phases (deliberately staged)

**Phase 1 — Prove the loop**
- One rider at a time, last 3 days.
- A **single** AI agent with tools on Bedrock + AgentCore.
- **Per-rider** long-term memory.
- Plain-English report + charts + Excel.

**Phase 2 — Deepen**
- Split the single agent into a **team of specialists** (Rides / Recharge / KYC /
  Problems / Behaviour) for deeper, more thorough analysis.

**Phase 3 — Broaden**
- Add the **across-riders** memory layer to spot company-wide patterns (problem
  stations, common drop-offs), with privacy safeguards.

**Out of scope for now:** live real-time monitoring/alerts, and time ranges longer
than 3 days.

---

## 10. An honesty note about the data

Events come from the **rider's phone (iOS / Android)**. If the app crashes, loses
internet, or is force-closed, some events go missing or arrive late. The system is
built to handle this: instead of jumping to conclusions, the agents **reason about
gaps** and clearly mark when something is inferred rather than directly observed. Where
possible they trust **server-confirmed events** for "did it really happen," and use
**app events** for "what the rider saw and did."

---

## 11. Things we need to confirm before we start

1. ~~**Extra event details.**~~ **✅ CONFIRMED.** Each event carries a rich data payload
   (`all_parameters`). A 2,000-row sample shows it contains station ID, bike ID, exact
   GPS location, billing amount, odometer/distance, battery energy & state-of-charge,
   which battery was swapped, and reliable join IDs. So we can say not just *"a swap
   failed"* but *"...at station 356, bike 5116054, ₹0 charged."* (Minor: ~5% of rows have
   over-long payloads truncated in the export — a quick fix on the export query.)
2. **Hash look-up.** If users search by a "hash" instead of a rider ID, where do we
   translate one into the other?
3. **Data access.** The approved way for the system to pull a rider's events.
4. **AWS setup.** Access to Bedrock (Claude/Nova), AgentCore, and a storage bucket in
   our account.

---

## 12. Suggested next steps

1. Confirm the four open items above.
2. Approve this overview.
3. Build **Phase 1** (single agent, per-rider memory, report + charts + Excel).
4. Review with a few real rider examples, then proceed to Phase 2 (specialist team).

---

*Prepared as a starting point for discussion. The aim: turn any rider's recent journey
from an unreadable pile of events into an understanding of what really happened — for
anyone, in seconds.*
