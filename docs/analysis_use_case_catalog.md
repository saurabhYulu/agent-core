# Yulu Event Analysis — Master Use-Case Catalog

*Everything we can learn from the event logs, organized by domain. Built by mining
`events.md`, `dev_events.md`, and the 3-day / 30-day count files.*

**Date:** 2026-06-24
**Source events:** ~938 distinct client + server event names; 649M-row `event_logs` table.

---

## How to read this catalog

- **Tier — what data is needed:**
  - **name-only** = derivable *today* from `event_name` + `created_dt` (epoch) + per-`user_id` ordering. (Outcomes, funnels, durations, retries, sequences, rates.)
  - **needs-JSON** = requires the event-properties payload (amounts ₹, km/distance, station/bike IDs, error codes, plan/coupon IDs, ratings, language, lat/long).
- **Level — who it serves:** rider (one-user 360 view) · ops (fleet/hardware/reliability) · biz (growth/revenue/retention).

> **Two facts shape everything below.** (1) The richest signals are the *server-side*
> events (`RJS-*`, `YCT-*`, `SS-BATTERY-SWAP-*`, `SERVER-*`, `OOZ-*`) that appear only in
> the count files, not in `events.md`. (2) The vast majority of analyses are **name-only**
> — JSON mostly adds *values* (how much, which one, why) to stories we can already tell.

---

## ⚠️ Executive summary — headline findings the data already shows

These came straight out of the real 3-day volumes and are worth surfacing immediately:

1. **Unlock reliability looks alarming — verify first.** `SERVER-UNLOCK-COMMAND-SENT`
   3.04M vs `-SUCCESS` only 146k and `-FAILED` 2.89M. Either a major unlock crisis **or**
   success is logged under a different event. *Resolve this before quoting any unlock rate.*
2. **End-ride lock fails ~39%** — `SERVER-ENDRIDE-LOCK-COMMAND-FAILED` 1.78M vs `-SUCCESS`
   2.73M. Failed locks = unsecured bikes + open billing. A real reliability + security risk.
3. **Battery-swap failure load is huge** — 7.6M assisted (`SS-BATTERY-SWAP-FAILURE`) + 3.5M
   DIY failures. Swap success ≈ 69%, DIY ≈ 57%.
4. **Out-of-zone force-locks fail more than they succeed** (`OOZ-…-FAILED` 11.8k vs `-SUCCESS`
   2.1k) — stranded out-of-zone bikes are hard to force-lock.
5. **635k "no-kms-to-deduct" end-rides** — accidental unlocks / zero-distance rides / abuse.
6. **A second hidden bot** — `user_id=1510448` (2.9M events ≈ 60× the top real user), on top
   of the known `user_id=2`. Both must be excluded from all rider analytics.
7. **~40%+ of all rows are polling heartbeats** — `YCT-TOKEN-STATUS` 50M, `BATTERY-COUNT-INFO`
   24M, `RJS-PAUSE/RESUME` ~38M each. Explains the 649M table; matters for cost/sampling and
   means pause counts are *not* rider behavior without JSON confirmation.
8. **Built-in integrity canaries** — `YUMA-WEBHOOK-DATA-BCS-DATA` = `-BBCS-CACHE-DATA` (exactly
   13,168,973); `LTR-SLOT-AVAILABILITY-CHECK` = `-RESOLVED-COUNTS` (285,127); `RJS-START-JOURNEY`
   vs `-END-JOURNEY` differ by only 130. Drift in any pair = a pipeline break.

---

## Data-quality prerequisites (do these before trusting any number)

| # | Guard | Why |
|---|---|---|
| DQ1 | **Exclude `user_id=2` and `user_id=1510448`** | System/bot accounts dwarf real users. |
| DQ2 | **Union spelling/case variants** | e.g. `SPLASH-SCREEEN_OPEN`, `YULU-MONEY-HOMESCREEN` vs `-HOME-SCREEN`, `MENU-HOME-SCREEN` vs `-HOMESCREEN`, kebab-vs-underscore twins (`YM-HS_PAY_SD_CTA_BTN`/`YM-HS_PAY-SD_CTA-BTN`), and the **en-dash** `RTL–TRAFFIC-WARNING-DIALOG`. Un-merged variants silently undercount. |
| DQ3 | **Resolve the command-sent vs success gap** | Decide whether unlock/lock "success" is logged elsewhere before reporting reliability. |
| DQ4 | **Separate heartbeats from actions** | Exclude polling events (`YCT-TOKEN-STATUS`, `BATTERY-COUNT-INFO`, likely `RJS-PAUSE/RESUME`) from behavior metrics. |
| DQ5 | **"Not in snapshot" ≠ "doesn't exist"** | Many client UI events are low-volume and just didn't fire in the 2–3 day window; widen the lookback before calling instrumentation dead. |

---

# DOMAIN CATALOG

## 1. Battery Swap & Station Hardware

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Overall swap success rate | % swaps succeed vs fail | `SS-BATTERY-SWAP-SUCCESS`/`-FAILURE` | name-only | ops |
| DIY self-swap success rate | reliability of unassisted swap | `DIY-BATTERY-SWAP-SUCCESS`/`-FAILURE`, `DIY-SELF-SWAP(-FAILURE)` | name-only | ops |
| DIY vs assisted mix & reliability | which path, which fails more | `DIY-*` vs `SS-*`, `RENTALS-DT_SWAP-BATTERY_CTA-BTN` | name-only | biz |
| Swap-request funnel | created→cancelled→failed | `BATTERY-SWAP-API-SWAP-REQUEST-CREATED/-CANCELLED/-FAILED`, `YC-CANCEL-SWAP-REQUEST` | name-only | ops |
| Auto-handshake reliability | does DIY handshake work | `DIY-AUTO-HANDSHAKE` → failure | name-only | ops |
| BLE command failure by type | power/seat open/close fails | `BATTERY-SWAP-BLE-{POWER-ON,POWER-OFF,SEAT-OPEN,SEAT-CLOSE}-FAILED` + `-STARTED/-SUCCESS` | name-only | ops |
| Per-command latency | STARTED→SUCCESS time per command | same as above (epoch deltas) | name-only | ops |
| Beacon-scan discovery funnel | where station discovery drops | `BATTERY-SWAP-BEACON-{NOT-ENABLED,SCAN-INITIATED,STARTED,FINISHED,SUCCESS,FAILED}` | name-only | ops |
| Bluetooth-off blocker | swaps blocked by BT off | `BATTERY-SWAP-BLE-BLUETOOTH-IS-OFF/-DISABLED` | name-only | rider |
| YUMA SDK error taxonomy | connectivity vs availability vs sync | `YUMA_SDK_*-ERROR-{CONNECTION-FAILED,DISCONNECTED,NETWORK-ERROR,SUBMIT-FAILED,SWAP-UNAVAILABLE,SYSTEM-SYNC-FAILED}` | name-only / +JSON | ops |
| Station-not-discoverable | no peripheral found | `BATTERY_SWAP-YUMA_SDK_NO_PERIFERAL_FOUND` | name-only | ops |
| Seat process API gating | server refuses open/close | `BATTERY-SWAP-API-CAN-{CLOSE-SEAT,OPEN-QR}-…-FAILED/-SUCCESS` | name-only | ops |
| QR-step failure/cancel | stalls at scan-station | `BATTERY-SWAP-QR-CODE-SCAN-CANCELLED`, `…-CAN-OPEN-QR…-FAILED` | name-only | rider |
| Token-close failure | swaps left "open" | `BATTERY-SWAP-API-CLOSE-TOKEN-FAILED`, `YCT-CLOSE-TOKEN` | name-only | ops |
| Next-step API failures | server strands flow | `BATTERY-SWAP-API-GET-NEXT-API-FAILED`, `-PROCESS-DATA-NOT-AVAILABLE`, `-BUTTON-ACTION-NOT-AVAILABLE` | name-only | ops |
| Unknown-error bucket | logging blind spots | `BATTERY-SWAP-FLOW-UNKNOWN-ERROR`, `YUMA-SDK-UNKNOWN-RESPONSE` | name-only | ops |
| App↔station sync mismatch | state disagreement / count mismatch | `…-SYNC-DIFFERENCE(-BATTERY-COUNT-MISMATCHED)`, `…-SYSTEM-SYNC-FAILED-EXCHANGE` | name-only / +JSON | ops |
| Door-state anomalies | already-open / stuck doors | `…-DB-DOOR-ALREADY-OPEN/-ALREADY-NOT-OPEN/-DB-DOOR-CHECK` | name-only | ops |
| Power-capture & charge delta | energy in/out per swap | `BATTERY-COUNT-INFO`, `CONSUMPTION-SWAP-POWER-CAPTURE`, `SWAP-POWER-CAPTURE` | +JSON | biz |
| Power-capture skip anomaly | metering blind spots | `SPC-SKIP-POWER-CAPTURE` vs capture events | name-only | ops |
| Mid-swap BLE disconnect | battery half-swapped | `BATTERY-SWAP-DIY-DISCONNECTION-CASE-ON-EXCHANGE-BATTERY` | name-only | ops |
| SDK init reliability/latency | handshake speed | `…-YUMA-SDK-INIT-CALLED/-INIT-SUCCESS`, `BATTERY-SWAP-AFTER-YUMA-SDK-INIT` | name-only | ops |
| Webhook completeness | telemetry flowing & paired | `YUMA-WEBHOOK-DATA-BCS-DATA` vs `-BBCS-CACHE-DATA` | name-only / +JSON | ops |
| Commander status | station controller health | `COMMANDER-BATTERY-SWAP-STATUS` | +JSON | ops |
| **Worst-station ranking** | which stations fail most | all swap/BLE/sync failures joined on station_id | +JSON | ops |
| End-to-end swap duration | request→complete time | `BATTERY-SWAP-FLOW-INITIAL-REQUEST`→`-FLOW-COMPLETE`/`-CLOSE-TOKEN-SUCCESS` | name-only | ops |
| Swap-screen abandonment | opened, never completed | `-SCREEN-CREATED` w/o `-FLOW-COMPLETE`, `-BACK-BUTTON-CLICKED` | name-only | rider |
| In-session retry/struggle | retries before success | repeated `*-STARTED` per user/window | name-only | rider |
| Seat-open timer cancels | user not ready | `BATTERY-SWAP-OPEN-SEAT-TIMER-CANCELLED` | name-only | rider |
| Help reliance during swap | which step confuses | `BATTERY_SWAP_HELP_BUTTON_CLICKED` (+variant) vs last step | name-only | rider |
| Intro-popup efficacy | does education cut failures | `BATTERY-SWAP-INTRO-POPUP`→`…GOT-IT` | name-only | rider |
| Lease-data-block | swap denied (missing lease data) | `BATTERY-SWAP-LEASE-DATA-NOT-AVAILABLE` | name-only | ops |
| No-battery encounters | station empty | `YUMA_SDK_*-ERROR-SWAP-UNAVAILABLE` | name-only / +JSON | ops |
| Feedback funnel & loss | submitted vs dismissed vs lost | `BATTERY_SWAP_RATING`, `…-FEEDBACK-SUBMIT/-DISMISS`, `-API-FEEDBACK-SUCCESS/-FAILED` | name-only / +JSON | rider |
| Low-rating-after-failure | reliability→CSAT link | `BATTERY_SWAP_RATING` after failure/long duration | +JSON | biz |

## 2. Recharge / YuCharge Tokens & Reservations

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Token status load/anomaly | baseline polling volume | `YCT-TOKEN-STATUS` (50M) | name-only | ops |
| Create→close lifecycle balance | open-token leak | `YCT-CREATE-TOKEN` vs `YCT-CLOSE-TOKEN`+`-CLOSE-YC-TOKEN` | name-only | ops |
| Client↔server token reconcile | divergence detection | client `TOKEN-CREATED`/`YC_TOKEN_BOOK_SUCCESS` vs `YCT-CREATE-TOKEN` | name-only | ops |
| Booking funnel | visit→book→success/error | `YC_TOKEN_BOOK_SCREEN_VISIT`→`_BOOK_CTA_BTN`→`_BOOK_SUCCESS`/`_BOOK_ERROR` | name-only | biz |
| Booking error reasons | why booking fails | `YC_TOKEN_BOOK_ERROR` | +JSON | ops |
| Token banner CTR | feature discovery | `YC_TOKEN_BANNER_CLICKED`→booking | name-only | biz |
| Reservation→swap fulfillment | created→swap provided / no-show | `YCT-CREATE-TOKEN`→`YCT-SWAP-PROVIDED` | name-only | ops |
| Break-time bookings | scheduled vs ad-hoc demand | `TOKEN-CREATION-BREAK-TIME-BOOKING` | name-only | biz |
| Cancellation funnel & reasons | why slots abandoned | `TOKEN-CANCEL-POPUP…`, `TOKEN-CANCEL-FEEDBACK-POPUP…` | name-only / +JSON | biz |
| Reservation penalty incidence | how often penalized | `YC-RESERVATION-PENALTY-INITIATED`, `YC-BIKE-ASSESSMENT-PENALTY-APPLY` | name-only / +JSON | biz |
| **Penalty→churn link** | does penalty drive drop-off | penalty events → later cancels / fewer creates | name-only | biz |
| Same-bike re-attach | hold-my-bike vs true swap | `YC-RESERVATION-SAME-BIKE-ATTACH` | name-only | ops |
| Vehicle-detach reliability | initiated→success/failed | `YCT-VEHICLE-DETACH-INITIATED/-SUCCESS/-FAILED` | name-only | ops |
| Eligibility pass-rate | tokens granted vs blocked | `YCT-YC-CHECK-RESPONSE`, `BATTERY-TOKEN-ELIGIBILITY-DECISION` | name-only / +JSON | ops |
| Image-upload skip | evidence gaps | `YC-IMAGE-UPLOAD-SKIP`, `RTL-HS_YC-PHOTO-LANDSCAPE-ISSUE` | name-only | ops |
| Token webhook failure | station integration alarm | `YUMA-TOKEN-UPDATE-FAILURE` | name-only | ops |
| Free-swap utilization | granted vs already-granted | `LTR-FREE-SWAP-GRANTED` vs `-ALREADY-GRANTED` | name-only | biz |
| Surge exposure on tokens | how often surge hits | `LTR-SURGE-PLAN-CHECK`→`LTR-SURGE-CHARGE-CREATED` | name-only | biz |
| Slot scarcity | requested slot unavailable | `LTR-SLOT-AVAILABILITY-CHECK`, `-RESOLVED-COUNTS` | name-only / +JSON | ops |
| Client slot-booking funnel | selection→confirm | `RL_YC_SLOT_SELECTION_SCREEN`→`_SLOT_CONFIRM_CTA` | name-only | biz |
| Notify-me for sold-out | unmet demand | `RL_YC_SLOT_*_NOTIFY*_CTA` | name-only | biz |
| LBSA creation steps | where token-create stalls | `LBSA-TOKEN-CREATION-0/-1/-4` | name-only | ops |
| Token cooldown/abuse | rapid create/close/cancel | per-user rapid `YCT-*`/`YC-CANCEL-SWAP-REQUEST` | name-only | ops |

## 3. Rides — lifecycle, unlock/lock, QR

**Journey state & accounting (RJS):**

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Ride duration & volume | typical length, rides/day | `RJS-START-JOURNEY`→`RJS-END-JOURNEY` | name-only | biz |
| Orphan-journey detection | started w/o end | start vs end counts per user | name-only | ops |
| Duplicate/double-start | concurrent ghosts | `RJS-DUPLICATE-JOURNEY-DETECTED`, `RJS-START-SKIPPED-ACTIVE-EXISTS` | name-only | ops |
| Discarded-journey rate | invalidated rides | `RJS-JOURNEY-DISCARDED` | name-only / +JSON | ops |
| Malformed start requests | missing params | `RJS-PARAMS-MISSING` | name-only / +JSON | ops |
| Pause/resume frequency | pauses per ride | `RJS-PAUSE-RIDE`/`-RESUME-RIDE`, `OR_PAUSE/RESUME-RIDE_CTA-BTN` | name-only | rider |
| Pause-without-resume | walked away mid-ride | pause w/o resume before end | name-only | ops |
| Extend-pause usage | parking-during-errand | `OR_EXTEND-PAUSE_CTA-BTN`, `OR_PAUSE-TIME_CTA-LIST` | name-only / +JSON | rider |
| Odometer reconciliation | distance-billing integrity | `RJS-ODO-COMPARE-START/-END/-PAUSE/-RESUME` | name-only / +JSON | ops |
| Power/distance mismatch | mis-bill risk | `RJS-POWER-CALCULATION-MISMATCH` | +JSON | ops/biz |
| Billing deduction (BRPA) | balance deducted per ride | `RJS-BRPA-DEDUCTED`, `-END-BRPA-NOT-FOUND` | name-only / +JSON | biz |
| Zero-distance rides | accidental unlocks / probing | `RJS-END-NO-KMS-TO-DEDUCT` | name-only | biz |
| Promo cap at end | discount applied | `RJS-END-PROMO-CAPP` | +JSON | biz |
| Night/non-billable journeys | overnight abandonment | `NB-JOURNEY-IDENTIFIED/-MARKED/-REJECTED`, `NB-WARNING-CALL-SENT` | name-only | ops/biz |
| Warning-call effectiveness | calls→journey closes | `NB-WARNING-CALL-SENT`, `OOZ-WARNING-CALL-SENT` | name-only | ops |

**Pause/resume mechanics & on-ride:**

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Pre-pause check funnel | where pause fails | `PAUSE-R_PRE-PAUSE-CHECK`→`_PAUSE-API-CALL`→`_RIDE-PAUSED` | name-only | rider |
| Pause-lock latency & channel | BLE vs server lock on pause | `PAUSE-R_{BLE,SERVER}-LOCK-CMD-SENT`→`_BLE-LOCKED`/`_BIKE-LOCKED-FROM-SERVER` | name-only | ops |
| Resume power-on channel/success | BLE vs server resume | `RESUME-R_{BLE,SERVER}-POWER-ON-CMD-SENT`→powered-on | name-only | ops |
| Resume polling failure | stuck resuming | `RESUME-R_POLLING-FAILED` | name-only | ops |
| Stranded-during-resume | can't resume paused bike | resume calls w/o `_RIDE-RESUMED` + repeated poll fails | name-only | ops |
| Mid-ride power-on | stall/cutoff restarts | `BLE-POWERON-COMMAND-ONRIDE`, `POWER-ON-TAP-HERE-CLICK-ON-RIDE` | name-only | ops |
| On-ride low-battery exposure | warnings & action | `OR_LOW-BATTERY_POP-UP`(+variants)→navigate/dismiss | name-only | rider |
| On-ride navigation use | destination/nearest-zone | `OR-RIDE-MAP_NAVIGATE`, `OR_SHOW-NEAREST-ZONE_CTA-BTN` | name-only | rider |
| On-ride help engagement | mid-ride distress | `OR_HELP_CTA_BTN`, `OR-INFO_NEED-HELP/_FAILED-CHAT` | name-only | ops |
| On-ride action retry loop | friction hotspots | `OR-INFO_RETRY/-FAILED-TRY-AGAIN/-MOVE-CLOSER` | name-only | rider |
| Shared/multi-ride (MRE) | shared journeys & penalties | `SHARED-MRE-JOURNEY-END`, `shared-ride-ended-penalty` | name-only / +JSON | biz |
| Auto vs manual end | system vs user end | `END_RIDE_AUTO_CONFIRM` vs `ER_CONFIRM-CTA-CLICK` | name-only | ops |

**Unlock / lock / QR:**

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Beacon-scan success | bike discovery rate | `BEACON-SCAN-INITIATED/-STARTED/-SUCCESS/-FAILED` | name-only | ops |
| Beacon retries & QR fallback | unlock effort | `BEACON-RETRY-ATTEMPT`, `BEACON-FALLBACK-QR-CODE-ATTEMPT` | name-only | ops |
| BLE connection funnel | scan→found→connect→command | `S_BLE_SCAN-STARTED`→`_DEVICE-FOUND/-NOT-FOUND`→`_DEVICE-CONNECTED/-DISCONNECTED` | name-only | ops |
| BLE connection latency | unlock speed | `BLE_CONNECTION-TIME` | +JSON | ops |
| BLE invalid-state | Bluetooth-stack bug | `S_BLE_INVALID_STATE` | name-only | ops |
| Start-ride channel split | BLE vs server start | `SR_TRY-TO-START-RIDE-FROM-BLE/-SERVER`, `SR_POWER-ON-SUCCESS/-FAILED` | name-only | ops |
| **Server unlock success/fail** | unlock reliability (verify!) | `SERVER-UNLOCK-COMMAND-SENT/-SUCCESS/-FAILED` | name-only | ops/biz |
| Unlock end-to-end | tap→unlocked | `UNLOCK-CLICK`→`UNLOCK_CTA_SUCCESSFUL`, `SR_RIDE-STATUS-UNLOCK-FAILED` | name-only | rider |
| Server-not-communicating | backend outage at start | `SR_SERVER-IS-NOT-COMMUNICATING`, `TIMEOUT-BLE-CONNECT…` | name-only | ops |
| Terminal start-failure | flow gives up | `SR_UNABLE-TO-START-RIDE` | name-only | biz |
| User-not-near-bike | geofence/ wrong-bike | `SR_USER-IS-NOT-NEAR-BIKE` | name-only / +JSON | rider |
| Get-info / state-desync | app vs hardware disagree | `GET_INFO_SAYS_BIKE_IS_{LOCKED,POWERED_ON}`, `…INVALID_STATE`, `OOZ/NB-BIKE-ALREADY-LOCKED` | name-only / +JSON | ops |
| BLE lock command | lock reliability | `S_BLE_LOCK-COMMAND-SEND/-SUCCESS/-FAILED`, `BLE-FAILED-TO-LOCK-BIKE` | name-only | ops |
| End-ride BLE-lock | BLE end-lock success | `ER_BLE_LOCK-COMMAND-SEND/-SUCCESS/-FAILED`, `pm-end-ride-ble-fail` | name-only | ops |
| **End-ride server-lock** | end-lock reliability (~39% fail) | `SERVER-ENDRIDE-LOCK-COMMAND-SENT/-SUCCESS/-FAILED` | name-only | ops/biz |
| End-lock source segmentation | which end path least reliable | `ENDRIDE-CONFIRM-…`, `CHATBOT-/OOZ-/NB-SERVER-ENDRIDE-LOCK-…` | name-only | ops |
| Lock-retry loop | persistence to lock | `RETRY-END-RIDE-POPUP`, `LOCK-DID-NOT-OPEN-CLICK` | name-only | rider |
| Move vs Miracle reliability | unlock split by vehicle | `BLE-UNLOCK-*-MOVE` vs generic | name-only | ops |
| QR vs manual entry | scan vs type | `QR-SCAN…` vs `BIKE-SCAN_MANUAL`, `…ENTER-VEHICLE-NO` | name-only | ops |
| QR-scan abandonment | open scan, leave | `QR-SCAN_SCREEN_LAUNCH` w/o unlock | name-only | rider |
| QR-scan errors | sticker/camera issues | `START-RIDE-SCAN-ERROR-POP-UP` | name-only | ops |
| Torch usage | low-light proxy | `QR-SCAN_TORCH-ON_CTA-BTN`/`TORCH-ON` | name-only | rider |

**End-ride friction & geofence:**

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| End-ride initiation→completion | where end-ride drops | `OR_END-RIDE_CTA-BTN`→`ER_CONFIRM`→`ER_END-RIDE-API-RESPONSE-SUCCESS`→`ER_RIDE-ENDED` | name-only | rider/ops |
| End-ride API error rate | backend end reliability | `ER_END-RIDE-API-RESPONSE-ERROR` | name-only | ops |
| End-ride cancel/back-out | fee-shock at end | `ER_CANCEL-CTA-CLICK`, `ERD_BACK_CTA-BTN` | name-only | rider |
| Server-forced ride end | voluntary vs forced | `RIDE-END-BY-SERVER`, OOZ/NB force-ends | name-only | ops/biz |
| Post-ride feedback/rating | CSAT capture | `ER_FEEDBACK_FORM`, `ER_SUBMIT_CTA-BTN`, `ERD_RIDE-RATING` | name-only / +JSON | biz |
| Bike-fault report at end | maintenance routing | `RIDE-DETAILS-BIKE-FAULTY`, `END-RENTAL-FAULT-MARKING` | name-only / +JSON | ops |
| End-outside-zone violations | parking compliance | `END-RIDE-ATTEMPT-OUTSIDE-YZ`, `pm-ride-end-attempt-outside-zone` | name-only / +JSON | ops/biz |
| OOZ journey lifecycle | identify→warn→force-end | `OOZ-JOURNEY-IDENTIFIED`, `OOZ-WARNING-*`, `OOZ-SERVER-ENDRIDE-LOCK-*` | name-only / +JSON | ops |
| OOZ force-lock reliability | can stranded bikes be locked | `OOZ-SERVER-ENDRIDE-LOCK-COMMAND-SENT/-SUCCESS/-FAILED` | name-only | ops |
| OOZ firmware-skip | enforcement blind spots | `OOZ-IDENTIFIED-JOURNEY-SKIPPED-FOR-MIRACLE-1.x` | name-only / +JSON | ops |
| Bike-outside-warehouse | unauthorized/theft risk | `BIKE_OUTSIDE_WAREHOUSE_RIDE` | name-only / +JSON | ops |
| Drop-location heatmap | true end locations | `BIKE-LOC-AT-RIDE-END` | +JSON | ops/biz |
| Pre-ride T&C friction | stall before unlock | `PRE-RIDE-TC`→`PR-TC_GOT-IT`/`-MIRACLE-ACCEPT` vs cancel | name-only | rider |
| Auto-start-ride adoption | accept frictionless start | `ASR_ACCEPT_CTA-BTN` vs `ASR_LATER_CTA-BTN` | name-only | rider |

## 4. Rentals & Plans (incl. Long-Term Rental)

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Plan-selection funnel | browse→select→purchase | `RENTALS-PS_SELECT-PLAN/-DURATION/-VEHICLE_CTA`→`_CONT_CTA`, `RENTAL_GM_PLAN_PURCHASE_SUCCESS` | name-only | biz |
| Plan-purchase volume & mix | how many plans, which type | `RENTAL_GM_PLAN_PURCHASE_SUCCESS` | name-only / +JSON | biz |
| Custom-plan-selector churn | pricing indecision | `RENTALS-CPS_PLAN-DUR-INC/-DEC/-SLIDER_CTA` | name-only | rider |
| Plan-detail content reads | policy/history before buy | `RENTALS-PS_POLICY-DETAILS/-VIEW-HISTORY/-SCROLL` | name-only | rider |
| Corporate add at selection | B2B segment | `RENTALS-PS_ADD-COMPANY_CTA` | name-only | biz |
| Plan cancellation | active-plan churn | `RTL-MENU_CANCEL-RTL-PLAN_CTA-BTN` | name-only | biz |
| Rentals onboarding funnel | first-timer→Rent Now | `RENTALS-ONBOARDING-HOME/-LANGUAGE/-STORIES`→`RTL-ONBD-HOME_RENT-NOW` | name-only | biz |
| Onboarding stories engagement | carousel drop-off | `RTL-ONBD-STORIES_NEXT/-PREV/-MUTE/-CANCEL` | name-only | rider |
| Bike-attach API funnel | attach reliability | `RTL-HS_BIKE-ATTACH-START_API`→`-SUCCESS/-FAILED`, `GM-BCS-STATE-BIKE_ATTACH`, `LEASE-JOURNEY-BIKE-ATTACH-FAILED` | name-only | ops |
| Rental ride-start success | start reliability | `RTL-HS_RIDE-START-SUCCESS_API`/`-FAILED_API` | name-only | ops |
| Unlock→attach chained drop | handoff break | `RTL-HS_UNLOCK_TO-BIKE-ATTACH_CTA`→attach success | name-only | rider |
| Locate-vehicle reliance | can't find bike | `RTL-HS_LOCATE_CTA-BTN`, `…NAVIGATE-TO-VEHICLE_TOOLTIP` | name-only | rider |
| Buy-more-km funnel | upsell conversion | `RENTALS_KM-BUY-MORE`→`-INC/-DEC`→`-CONTINUE` vs `-CLOSE` | name-only | biz |
| KM-exceeded → response | cap-hit→upsell | `RENTALS_EXCEEDED-KM_POPUP`→buy-more | name-only | biz |
| Daily-limit hits | plan limits vs usage | `LTR-LIMIT-PER-DAY`, `RENTAL-LIMITING-DIALOG` | name-only | biz |
| In-rental swap entry points | which nudge drives swap | `RTL-HS_FLOATING-SWAP`, `RTL-HS_RECOMMENDED-SWAP`, `RENTAL-TURN-TO-SWAP_*` | name-only | rider |
| Max-station popup funnel | confusing limit gate | `RENTALS_MAX-STN-POPUP`→`_CHECK-IN/-GET-TOKEN/-TURN-TO-SWAP` | name-only | ops |
| Recommended-swap efficacy | nudge→actual swap | `RTL-HS_RECOMMENDED-SWAP_CTA`→swap success | name-only | ops |
| Low-battery alert response | alert→navigate | `RENTALS_LOW-BATTERY-ALERT`→`_DIR_CTA-BTN` | name-only | rider |
| Faulty-vehicle swap funnel | swap due to fault + reasons | `VEHICLE-FAULT-SWAP-POPUP`→tags→continue; `END-RENTAL-FAULT-MARKING` | name-only / +JSON | ops |
| RSA fault-detection accuracy | % checks find real fault | `RSA-DETECT-BIKE-FAULT-HIT`, `RSA-FAULT-DETECTED` vs `RSA-NO-FAULT-FOUND` | name-only | ops |
| LTR surge incidence | surge→charge | `LTR-SURGE-PLAN-CHECK`→`LTR-SURGE-CHARGE-CREATED` | name-only / +JSON | biz |
| LTR free-swap grants | entitlement cost | `LTR-FREE-SWAP-GRANTED` vs `-ALREADY-GRANTED` | name-only | biz |
| LTR penalty-warning lifecycle | warnings issued→cleared | `LTR-PENALTY-WARNING-CLEARED` | name-only | ops |
| LTR slot availability | supply/demand | `LTR-SLOT-AVAILABILITY-CHECK`, `-RESOLVED-COUNTS` | name-only / +JSON | ops |
| Bulk LTR-extension jobs | batch extension health | `BULK-LTR-EXTENSION-INTENT`→`-SUCCESS`/`-RESTRICTION` | name-only | biz |
| LTR end-ride server-lock retry | lock-on-end reliability | `LTR-END-RIDE-SERVER-LOCK1/2/-FAILED` | name-only | ops |
| LTR subscription-end + exit rating | churn funnel + sentiment | `LTR-END-SUBSCRIPTION`→`_SUBMIT`, `_LTR-RATING` | name-only / +JSON | biz |
| Saver-pack ↔ LTR warning | cross-product conflict | `SAVER-PACK-PURCHASE-LTR-WARNING(POPUP/BUY-NOW/CANCEL)` | name-only | biz |
| Lease-journey stop reliability | stop success/fail | `LEASE-JOURNEY-STOP-SUCCESS/-FAILED` | name-only | ops |
| Lease end-plan funnel | lease churn | `LM-HS_END-PLAN_CTA`→`LM-END-PLAN-POPUP_END-PLAN_CTA` | name-only | biz |
| Lease support reliance | lease confusion | `LEASE-SUPPORT-CLICKED`, `LEASE-JOURNEY-NUDGE-…-NEED-HELP` | name-only | rider |
| Extend-plan nudge efficacy | renewal driver | `RTL-HS_EXTEND-PLAN-NUDGE_CTA`, `RTL-HS_EXTEND-PLAN_CTA` | name-only | biz |
| Empty-zone encounters | supply gap | `RTL-HS_EMPTY-ZONE_CTA-BTN` | name-only | ops |
| Usage/purchase history | transparency use | `RENTALS-HISTORY-USAGE`, `RENTALS-PURCHASE-HISTORY` | name-only | rider |
| Invoice/ride-info inspect | billing-dispute proxy | `RTL-INVOICE_RD-INFO_CTA-BTN` | name-only | rider |
| On-ride penalty pay | penalty revenue | `OR-INFO_PAY-PENALTY_CTA-BTN` | name-only / +JSON | biz |
| Bike-assessment penalty | damage/misuse | `YC-BIKE-ASSESSMENT-PENALTY-APPLY` | name-only / +JSON | biz |
| Service-closed encounters | lost demand | `RENTALS-SERVICE-CLOSED`→view-plans | name-only | biz |
| Rentals nav heatmap | menu/money/zone/support mix | `RENTALS_{MENU,MONEY,ZONE,SUPPORT,Home}_CTA-BTN` | name-only | rider |

## 5. Payments & Wallet

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Transaction success rate | overall payment health | `TXN-STATUS_TRANSACTION-SUCCESSFUL`/`-FAILED` (+variants) | name-only / +JSON | biz |
| Failure-reason breakdown | cancel/connection/decline | `TRANSACTION-CANCELLED/-CONNECTION-ERROR/-FAILED` | name-only / +JSON | ops/biz |
| Payment-method/gateway mix | wallet vs gateway | `SELECTED-PAYMENT-OPTION`, `PAY-FROM-WALLET-CLICK`, `PAYTM-TRANSACTION` | name-only / +JSON | biz |
| Pay-now checkout funnel | details→pay→success | `PYMT-DETS_PAY-NOW_CTA`→`EPS_SUBMIT`→`RECHARGE_SUCCESSFUL` | name-only | biz |
| Wallet recharge & amounts | how often/how much | `RECHARGE_SUCCESSFUL`, `NBP_RECHARGE_CTA-BTN` | name-only / +JSON | biz |
| Negative-balance & recovery | hit zero→recharge | `NEGATIVE_BALANCE_POPUP`→`NBP_RECHARGE_CTA`→success | name-only | biz/ops |
| Pay-to-end-ride gate | must pay to end | `OR-INFO_PAY_TO_END_CTA-BTN`→ride ended | name-only | biz/rider |
| Penalty payment volume | penalties charged/paid | `OR-INFO_PAY-PENALTY_CTA`, YC/OOZ penalties | name-only / +JSON | biz |
| Outstanding-dues collection | clear dues post-ride | `ERD_PAY-OUTSTANDING_CTA-BTN` | name-only / +JSON | biz |
| Coupon impact on payment | applied→convert | `PYMT-DETS_APPLY-COUPON_CTA`→pay success | name-only / +JSON | biz |
| Security-deposit funnel | SD completion & amount | `SD-HS_CONTINUE/-SUGGESTED-AMOUNT/-ENTERED-AMOUNT`→`SECURITY_DEPOSIT_SUCCESSFUL` | name-only / +JSON | biz |
| SD nudge efficacy | nudge→deposit | `SD-NUDGE_FIRST/-SECOND/-INFO-DIALOG`→success | name-only | biz |
| SD refund flow | request→complete | `SD-REFUND-DETAILS-SCREEN`/`-REQUEST`→OK/cancel | name-only / +JSON | biz/ops |
| Transaction-history/invoice | review & share invoice | `WALLET-TRANSACTION-HIS`, `WTXN-DETAILS_INVOICE-DOWNLOAD-SUCCESS/-SHARE` | name-only | rider |
| Billing-dispute intent | challenge a fare | `WTXN-DETAILS_CHAT_CTA`, `ERD_TOTAL_FARE_CTA`, `RIDE-DETAILS-REVIEW-FARE` | name-only | ops |
| No-transaction cohort | never-paid users | `WTXN-HIS_NO-TXN_IMAGE` | name-only | rider |
| Wallet surface engagement | eCash/Yulu-Money use | `ECASH-HOME-SCREEN`, `YULU-MONEY-HOME-SCREEN`(+variant) | name-only | rider |
| Savings messaging exposure | value perception | `ERD_SAVING-INFO_BANNER`, `ERD_RCPT` | name-only | biz |

## 6. Onboarding / Auth / OTP

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Landing→Get-Started | top-of-funnel appeal | `LANDING-PAGE-OPEN`→`GET-STARTED-CLICK` | name-only | biz |
| Intro carousel & skip | educate vs annoy | `ONBOARDING-INTRODUCTION`, `ONBD-INTRO_NEXT_CTA`, `ONBOARDING-TUTORIAL-SKIP-CLICK` | name-only | biz |
| Login-method mix | mobile/Truecaller/password/OTP | `ONBOARDING-WITH-{MOBILE,TRUECALLER}`, `SIGN-IN-WITH-{OTP,PASSWORD}-CLICK` | name-only | biz |
| Truecaller availability vs use | one-tap opportunity | `ONBD-TR-CALL_TRUECALLER-ENABLED`→`LOGIN-WITH-TRUECALLER-CLICK/-SUCCESS` | name-only | biz |
| Truecaller success rate | one-tap reliability | `LOGIN-WITH-TRUECALLER-SUCCESS` | name-only | ops |
| Phone autofill efficacy | speeds login | `LGN_AUTOFILL_NUMBER`→continue | name-only | rider |
| Mobile-entry→continue | acquisition gate | `ONBD-MOB_ENTER-MOBILE_FORM`→`_CONTINUE-LOGIN_CTA` | name-only | biz |
| Country-code friction | non-India / dead-end | `ONBD-MOB_COUNTRY-CODE_DROP-DOWN`, `ONBD-CD_*` | name-only | ops |
| OTP request→verify funnel | the master auth funnel | `ONBOARDING-OTP`→`ONBD-OTP_ENTER-OTP_FORM`→`OTP_VERIFY_SUCCESS`; fail `…INCORRECT-OTP_API` | name-only | biz |
| OTP incorrect-entry rate | bad SMS / fat-finger | `ONBD-OTP_INCORRECT-OTP_API` per user | name-only | ops |
| OTP resend / channel fallback | SMS reliability, WhatsApp/call | `ONBD-OTP_RESEND/-GET-OTP-ON-CALL/-ON-WHATSAPP` | name-only | ops |
| Channel success comparison | best OTP channel | channel-selected → `OTP_VERIFY_SUCCESS` | name-only | biz |
| Sign-up vs sign-in split | new vs returning | `ONBD-OTP_SIGN-UP-SUCCESS` vs `-LOGIN-SUCCESS`, `USER-LOGGED-IN` | name-only | biz |
| Password vs OTP usage | keep password auth? | `ONBD-PSWD_*`, `SIGN-IN-WITH-PASSWORD-CLICK` | name-only | biz |
| Password failure & lockout | reject→OTP/forgot | `ONBD-PSWD_INCORRECT-PASSWORD_API`→OTP/forgot | name-only | ops |
| Forgot-password→reset | reset completion | `FORGOT-PASS-POPUP`→`ONBOARDING-RESET-PASSWORD`→continue | name-only | ops |
| Set-password adoption | post-signup password set | `SET-PASS-POPUP`→`_SAVE` vs `_CLOSE` | name-only | rider |
| License accept vs decline | legal-gate loss | `ACCEPT-LICENSE-AGREEMENT` vs `DISAGREE-…` | name-only | biz |
| Corporate enrollment | B2B segment at onboarding | `COMPANY-DETS-POPUP_*` | name-only / +JSON | biz |
| Gender / email capture | demographic completeness | `GENDER-POPUP_*`, `VERIFY-EMAIL-POPUP_*` | name-only / +JSON | biz |
| End-to-end onboarding funnel | open→logged-in→profile | landing→OTP→`USER-LOGGED-IN`→`PROFILE_COMPLETED` | name-only | biz |
| Per-stage latency / API time | stall vs slow API | epoch deltas, `ONBOARDING_API_TIME_EVENT` | name-only / +JSON | ops |
| Auth support-deflection | login issues / chat | `LOGIN-ISSUES-CLICK`, `ONBD-CHAT-CTA_CLICK` | name-only | ops |
| OTP-screen back/abandon | exact death micro-step | `ONBD-OTP_BACK_CTA-BTN` w/o success | name-only | ops |

## 7. KYC / Identity

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| KYC entry-point usage | where KYC starts | `PROFILE-HS_KYC_ADD_CTA`, `KYC-ST_ADD-CTA`, `YUMOVE-ONBOARDING_COMPLETE-KYC_CTA` | name-only | biz |
| KYC start→submit funnel | open→submit doc | `KYC-STATUS-SCREEN`→`KYC-UP_ID_ADD-CTA`→`KYC-UP_SUBMIT-CTA`→`KYC-UPLOADED` | name-only | biz |
| KYC skip/defer rate | un-KYC'd population | `KYC-SKIP-CLICK`, `KYC-UP_ID_CAN-CTA` | name-only | biz |
| Auto-verify outcome split | verified vs failed vs review | `KYC-UP_AUTO_VERIFIED/-VERIFICATION_FAILED/-NEEDS_REVIEW` | name-only | ops |
| Manual-review queue volume | ops capacity planning | `KYC-UP_AUTO_NEEDS_REVIEW` trend | name-only | ops |
| KYC failure retry loop | re-uploads to pass | fail→re-add→submit (counts) | name-only | rider |
| Upload cancel/abandon | camera/picker friction | `KYC-UP_ID_ADD-CTA`→`-ID_CAN-CTA` | name-only | ops |
| Time-to-KYC-complete | verification latency SLA | submit→verified deltas | name-only | ops |
| Status-screen revisits | waiting anxiety | repeated `KYC-STATUS-SCREEN` while pending | name-only | rider |
| Doc-type / rejection reasons | what fails & why | `KYC-UP_AUTO_*` payloads | +JSON | ops |
| KYC→activation correlation | does KYC predict first ride | `KYC-UP_AUTO_VERIFIED`→first `SR-*` | name-only | biz |

## 8. Permissions

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Location grant vs deny | usable-funnel cap | `PERMISSION-LOCATION`→`PERM-LOC_ACCEPT*` vs `_DENY` | name-only | biz |
| While-using vs always | background-feature reach | `PERM-LOC_ACCEPT-ON-APP-USE` vs `_ACCEPT` | name-only | ops |
| Deny→settings recovery | recover a dead-end | `PERM-LOC_DENY`→`_GO-TO-SETTINGS`/`ENABLE-LOCATION-CLICK` | name-only | ops |
| GPS-hardware-off prompt | device vs app cause | `PERM-GPS_TURN-ON-GPS_CTA-BTN` | name-only | ops |
| Location-fetch success | granted-but-failing | `LOCATION_FETCH_EVENT` | +JSON | ops |
| Bluetooth grant vs deny | predicts unlock failures | `PR-PERMS_ALLOW-BT` vs `_DENY-BT` | name-only | ops |
| **BT-deny→unlock-fail link** | permission cost in failures | `PR-PERMS_DENY-BT`→`SERVER-UNLOCK-COMMAND-FAILED` | name-only | ops |
| System-permissions completion | composite gate | `SYSTEM-PERMISSIONS-SCREEN`→`-CONTINUE-CTA` | name-only | biz |
| Permission order & re-prompts | re-prompt fatigue | sequence of all permission events | name-only | ops |
| Banner impression→grant | soft-ask efficacy | `PERM-LOC_BANNER_IMAGE`→accept | name-only | ops |
| *Gap:* notification opt-in | (no dedicated grant event) | only `NOTIFICATIONS-CLICK` | name-only | biz |

## 9. Profile

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Profile-completion rate | logged-in→complete | `PROFILE_COMPLETED`, `PROFILE-HS_SUBMIT_CTA` | name-only | biz |
| Photo-upload funnel + source | camera vs gallery + drop | `PROFILE-PIC-POPUP_{TAKE-A-PHOTO,CHOOSE-FROM-GALLERY,SAVE}`→`-UPLOADED` | name-only | rider |
| Photo-upload success | media-API reliability | save→`PROFILE-PIC-UPLOADED` | name-only | ops |
| Name / email / ID edit | field completion | `PROFILE-{NAME,EMAIL,ID-CARD}-CLICK`→`-UPDATED` | name-only | rider/biz |
| Password change | security hygiene | `PROFILE-PASSWORD-CLICK`→`-UPDATED` | name-only | rider |
| Logout behavior | disengagement signal | `PROFILE-LOGOUT-CLICK` | name-only | biz |
| Overall-stats engagement | self-tracking | `OVERALL-STATS-CLICK` | name-only | rider |
| Field abandonment heatmap | worst profile field | all `PROFILE-*-CLICK` vs `-UPDATED` | name-only | ops |

## 10. YuMove (delivery-partner platform)

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Onboarding stories→start | partner top-of-funnel | `YUMOVE_STORIES_GET_STARTED_CTA`, `YUMOVE-ONBOARDING_WELCOME_CTA` | name-only | biz |
| Terms acceptance | legal gate | `YUMOVE_TERMS_AGREE_CTA` vs `_BACK_CTA` | name-only | biz |
| Test-order training funnel | which sub-step confuses | `YUMOVE_ONBOARDING_TEST_*` chain | name-only | ops |
| Onboarding→first action | KYC/shift/work-area/start | `YUMOVE-ONBOARDING_{COMPLETE-KYC,BOOK-SHIFT,WORK-AREA,START-DELIVERING}_CTA` | name-only | biz |
| Partner permissions grant | blocks routing | `YUMOVE_PERMISSIONS_ALLOW_CTA` vs `_CLOSE` | name-only | ops |
| Work-area select success | go-live by zone | `YUMOVE_WORKAREA_CLUSTER_SELECT_SUCCESS`/`_ERROR` | name-only | ops |
| Shift booking funnel | book success vs error | `YUMOVE_SHIFTS_BOOK_CTA_SUCCESS`/`_ERROR` | name-only | ops |
| Shift cancellation rate | no-show risk | `YUMOVE_SHIFTS_CANCEL_ATTEMPT`→`_SUCCESS` | name-only | ops |
| Online/offline sessions | supply hours | `YuMove_Rider_Online`↔`_Offline`, `YUMOVE_START/STOP_CTA` | name-only | ops |
| Order accept/reject/auto | fulfillment heartbeat | `YUMOVE_ORDER_{ACCEPT_CTA,REJECTED,AUTO_ACCEPTED}` | name-only | ops |
| Forward-order handling | batching efficiency | `YUMOVE_FORWARD_ORDER_*` | name-only | ops |
| Notification→action latency | response speed | `YUMOVE_ORDER_NOTIFICATION_RECEIVED`→accept | name-only | ops |
| Full delivery lifecycle | accept→pick→deliver | `…ACCEPT`→`YUMOVE_ORDER_PICKED`→`_DELIVERED` | name-only | ops |
| Order-detail error/empty | app reliability | `YUMOVE_ORDER_DETAILS_ERROR/_EMPTY` | name-only | ops |
| Auto-accept reliance/outcome | policy effect on completion | `…AUTO_ACCEPTED`→`_DELIVERED` | name-only | biz |
| Demand-hotspot use | repositioning | `YUMOVE_HOTSPOT_REFRESH` | name-only | ops |
| Earnings-page engagement | retention proxy | `YUMOVE_EARN_CLICK`, `_EARNING_PAGE_VISIT` | name-only | rider |
| Withdrawal/payout funnel | payout friction | `YUMOVE_WITHDRAWAL_PAGE_VISIT`→`_WITHDRAW_NOW_CTA` | name-only / +JSON | biz |
| Wallet top-up denominations | preset optimization | `YM-WALLET_ADD-{FIFTY,HUNDRED,TWO-HUNDRED}_CTA` | name-only | biz |
| Partner SD payment | activation gate | `YM-HS_PAY-SD_CTA`→`SECURITY_DEPOSIT_SUCCESSFUL` | name-only | biz |
| Partner SD-refund + retry | exit-payout pain | `YM-HS_REQUEST-REFUND_CTA`, `_REFUND-RETRY_CTA` | name-only | ops |
| Pack engagement (partner) | partner ARPU | `YM-WALLET_VIEW-ALL-PACKS/-RECOMM-PACK-PAY-NOW` | name-only | biz |
| Txn-history / eCash | financial transparency | `YM-HS_TXN-HIST_CTA`, `_ECASH-VIEW-ALL_CTA` | name-only | rider |
| Partner support/help | support load | `YUMOVE_CALL_CTA`, `WYNN-HS_GET-HELP_CTA` | name-only | ops |
| WYNN bike-control mix | unlock/lock/seat/swap | `WYNN-HS_{UNLOCK,LOCK,OPEN-SEAT,SWAP-BATTERY}_CTA` | name-only | ops |
| WYNN mid-shift swap | partner downtime | `WYNN-HS_SWAP-BATTERY_CTA`, `SB-YMAX-SWAP-CLOSE` | name-only | ops |
| WYNN key-sharing | shared-key adoption | `WYNN-KEY-SHARING_KEY_TOGGLE` | name-only | ops |
| **SB-YMAX station lifecycle** | check-in/break/swap at scale | `SB-YMAX-{CHECKIN,CREATE,SEAT-OPEN,SWAP-CLOSE,START-BREAK,END-BREAK,CANCEL}` | name-only | ops |
| Partner break behavior | effective capacity | `SB-YMAX-START-BREAK`↔`-END-BREAK` | name-only | ops |
| Swap-station cancel rate | hardware/UX failures | `SB-YMAX-CANCEL` vs `-CREATE` | name-only | ops |
| **Bike handover gap** | initiate vs complete (~21% gap) | `PRT-BIKE-HANDOVER-INITIATE` vs `-COMPLETE` | name-only | ops |
| **Bike surrender gap** | reconciliation gaps | `PRT-BIKE-SURRENDER-INITIATE` vs `-COMPLETE` | name-only | ops |
| Partner journey integrity (NB) | duplicates/rejects | `NB-JOURNEY-*`, `RJS-DUPLICATE-JOURNEY-DETECTED` | name-only | ops |
| Partner OOZ enforcement | geofence for partners | `OOZ-JOURNEY-IDENTIFIED`, `OOZ-WARNING/LOCK-*` | name-only | ops |
| Partner remote end-lock | stranded-asset rate | `NB-/OOZ-SERVER-ENDRIDE-LOCK-COMMAND-*` | name-only | ops |
| Zomato integration health | demand stream + cancels | `ZOMATO_API_CALL_RES`, `CNCL-RESERVATION-ZMT-SUCCESS/-FAILURE` | name-only / +JSON | biz |

## 11. Home Screen & Engagement

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Home reach rate | launch→usable home | `SPLASH-SCREEN*`→`HOME-SCREEN*` | name-only | ops |
| Home asset-load health | "open" but no bikes | `HOME-SCREEN_OPEN`→`HOME_PAGE_ASSETS_RESPONSE` | name-only / +JSON | ops |
| Primary-action mix | mode intent split | `HS_{QUICK-RIDE,RENTALS,LM,MONEY,WYNN,UNLOCK}_CTA` | name-only | biz |
| Menu heatmap & conversion | which items used / bounce | all `MENU_*_CTA` | name-only | biz |
| Map-interaction intensity | engaged vs passive | `QRD-HS_MAP_DRAG/_PINCH`, `HS_LOCATE-ME-ON-MAP_CTA` | name-only | ops |
| Bike-list engagement | browse→ride | `QRD-HS_BIKE-LIST-OPEN/-SCROLL`→unlock | name-only | ops |
| Destination-search funnel | type→result→submit | `DESTINATION-SEARCH-*`, `HS_ENTER-DESTINATION_FORM` | name-only / +JSON | ops |
| Recent vs new destination | habitual commuters | `…RECENT-DESTINATION-CLICK` vs search-result | name-only | rider |
| Titan reco efficacy | buy vs dismiss | `TITAN_RECO`→`-BUY_NOW`/`_CANCEL` | name-only / +JSON | biz |
| Wynn/RSA card CTR | cross-sell / assistance | `HS_WYNN_CARD`→`WYNN-HOME-SCREEN`; `RSA_CARD_CLICKED` | name-only | biz |
| Home→support escape | confusion on home | `HS_SUPPORT_CTA` w/o ride | name-only | ops |
| "Looker" segment | reach home, never act | home interaction w/o any flow CTA | name-only | biz |
| Locate-me reliance | GPS-drift proxy | `HS_LOCATE-ME-ON-MAP_CTA` repetition | name-only | ops |

## 12. Coupons & Offers

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Coupon view→apply→success | redemption funnel | `COUPON_DETAIL/-TRAY/-FORM`→apply→`COUPON-TRAY_APPLY-SUCCESSFUL` | name-only | biz |
| Apply-failure rate | invalid/expired codes | apply taps minus success | name-only / +JSON | ops |
| Entry method split | typed code vs tray | `COUPON-FORM-POPUP*` vs `-TRAY*` | name-only | biz |
| In-ride coupon apply | promo timing | `COUPON_APPLY_ON_RIDE` | name-only | biz |
| Coupon abandonment | dismiss/remove | `COUPON-*_DISMISS/-REMOVE-COUPON_CTA` | name-only | ops |
| Most-redeemed codes/value | promo ROI/abuse | apply-success (+payload) | +JSON | biz |
| Offers browse depth | tabs/details/TnC | `OFFERS-HOME-SCREEN`→`-COUPON-TYPE_CTA-TAB`→view-details→TnC | name-only | biz |
| Pass/plan activation | view→add→activate | `OFFERS-PP_VIEW-DETAILS`→`-ADD-PASS`→`-ACTIVATE-PASS` | name-only | biz |
| Need-help-from-offers | offer confusion | `OFFERS-HS_NEED-HELP_CTA`, `SP-HS_NEED-HELP_CTA` | name-only | ops |
| Saver-pack purchase funnel | browse→buy + renewal | `SP-HS_*`, `SP-DETS-DIALOG_BUY-NOW`, `SP-HS_RENEW_CTA` | name-only | biz |
| Saver-pack no-packs | inventory/eligibility gap | `SP-HS_NO-PACKS-AVAILABLE_BANNER` | name-only | ops |

## 13. Help & Support

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| **Frustration arc (top value)** | which failure precedes support | failure events → support taps, per user | name-only / +JSON | ops |
| Support contact-rate | tickets per ride/session | any help event vs ride starts | name-only | ops |
| FAQ self-service deflection | resolve vs escalate | `FAQ-*`, `HLP-SUPRT_QUESTION_CTA-LIST`→`-CHAT-WITH-US`/`SUPPORT-TICKET-CREATED` | name-only | ops |
| Answer helpfulness | rate help content | `HLP-SUPRT_LIKE/-DISLIKE_CTA` | name-only / +JSON | ops |
| Top search queries/categories | pain themes | `HLP-SUPRT-HS_SEARCH-QUERY_EDT-FORM`, `-CATEGORY_CTA-LIST` | +JSON / name-only | ops |
| Faulty-bike report funnel | start→fault→submit | `REPORT-FAULTY-BIKE`→`RFB_SELECT-FAULT`→`RFB_SUBMIT_CTA` | name-only / +JSON | ops |
| On-ride escalation | mid-ride distress | `HLP-SUPRT_ON-RIDE-CHAT_CTA`, `RIDE-SCREEN-SUPPORT-CLICK` | name-only | ops |
| Issue-with-ride from history | post-ride disputes | `HLP-SUPRT-HS_ISSUE-WITH-RIDE_CTA-CARD`, `RH-DETS_HELP_CTA` | name-only | ops |
| Report-misuse / zone-issue | vandalism / parking | `HLP-SUPRT_REPORT-MISUSE/-ZONE-ISSUE_CTA-LIST` | name-only | ops |
| Ticket lifecycle funnel | create→view→reply | `SUPPORT-TICKET-CREATED/-DETAILS-VIEWED/-REPLIED` | name-only | ops |
| Chatbot location-share | bot context/dispatch | `CHATBOT-USER-LOCATION-UPDATE` | name-only | ops |
| How-to-use demand | Miracle vs Move gaps | `HLP-SUPRT-HS_HOW-TO-USE-{MIRACLE,MOVE}_CTA-LIST` | name-only | ops |
| Help entry-point attribution | route staffing | all help-entry events by surface | name-only | ops |

## 14. Ride History & Charges

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| History engagement | review past rides | `RIDE-HISTORY-HOMESCREEN`, `MENU_RIDE-HISTORY_CTA` | name-only | rider |
| Detail drill-down | journey/invoice/map interest | `RH-DETS_{JOURNEY-DETS,INVOICE-DETAILS,MAP_CARD}` | name-only | rider |
| Mail-invoice action | expense/reimbursement | `RH-DETS_MAIL-INVOICE_CTA` | name-only | rider |
| Dispute-from-history | billing-clarity issues | history detail→`RH-DETS_HELP_CTA` | name-only | ops |
| Ride-charges discovery | pre-ride price check | `RIDE-CHARGES`, `MENU_RIDE-CHARGES_CTA` | name-only | biz |
| City/service pricing interest | expansion signal | `RD-CHRGS_SELECT-CITY`, `-SERVICE-TYPE_CTA-TAB` | name-only / +JSON | biz |
| Charges unavailability | fare-table gaps | `RD-CHRGS_UNAVAILABILITY` | name-only | ops |

## 15. Refer & Earn

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Referral lifecycle funnel | view→share→track | `REFER-AND-EARN`→`REF-HS_SHARE_CTA`/`REFERRAL_INITIATED`→`-REFER-TRACK` | name-only | biz |
| Entry-point usage | best surface to promote | `MENU_REFER-AND-EARN_CTA`, `EARN-FREE-RIDE-CLICK` | name-only | biz |
| Contacts-permission accept | reach blocker | `REF-CONTACT-PERMISSION_ACCEPT` vs `_CANCEL` | name-only | ops |
| Contact-picker vs manual | input UX | `REF-CONTACT_CONTACT-LIST` vs `_MOB-NO_CTA-FORM` | name-only | biz |
| Form abandonment | submit-step drop | `REF-CONTACT_*`→`_CANCEL` w/o refer | name-only | biz |
| Share-channel mix | channel ROI | `REFER-INVITE-NOW-CLICK-{WHATSAPP,EMAIL,MESSAGE}`, `REFER-CODE-COPY` | name-only | biz |
| Earnings tracking & chase | engaged referrers | `REF-EARNING_{PENDING,SUCCESS}_CTA-TAB`, `_CALL_CTA` | name-only | biz |
| Refer-again repeat | power-referrers | `REF-EARNING_REFER-AGAIN_CTA` | name-only | biz |

## 16. Settings & Account

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Settings usage | baseline traffic | `SETTINGS`, `MENU_SETTINGS_CTA` | name-only | rider |
| **Account-deletion funnel** | hard-churn intent | `STGS-HS_DELETE-ACCOUNT_CTA`→`DELETE-ACC_PROCEED`→confirm vs abort | name-only | biz |
| Logout funnel | confirm vs cancel | `STGS-HS_LOGOUT_CTA`→`-CONFIRM` vs `-CANCEL` | name-only | rider |
| Language-change from settings | localization demand | `STGS-HS_CHANGE_LANG_CTA`→`LCZN-LANGUAGE` | name-only | rider |
| Call-notif toggle | notification fatigue | `STGS-HS_CALL-NOTIF-TOGGLE_CTA` | name-only / +JSON | rider |
| Legal-doc views | consent engagement | `STGS-HS_PRIVACY-POLICY/-TC_CTA` | name-only | biz |
| Settings-as-distress | churn after failure/penalty | failure → delete/logout taps | name-only | biz |

## 17. App & System / Sessions

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Session/DAU count | app opens | `SPLASH-SCREEN`/`_OPEN`/`SPLASH-SCREEEN_OPEN` (union all) | name-only | biz |
| Session frequency & gap | stickiness segments | per-user splash timestamps | name-only | rider |
| Crash proxy | abrupt vs clean exits | relaunch w/o prior `APP-ENTERED-BACKGROUND` | name-only | ops |
| Foreground/background shape | session length, bg-during-ride | `APP-ENTERED-BACKGROUND` pairing | name-only | ops |
| No-internet incidence | connectivity friction | `NO_INTERNET_SNACK_BAR` | name-only | ops |
| Server-down exposure & retry | outage blast-radius | `SERVER-DOWN(-SCREEN)`→`_RETRY_CTA` | name-only | ops |
| Outage→abandon/support | outage cost | server-down→retry/background/support | name-only | biz |
| Notification receipt→open | push effectiveness | `NOTIFICATION_RECEIVED`→app open | name-only / +JSON | biz |
| App-store rating prompt | solicitation timing | `APP-STORE-RATING` | name-only / +JSON | biz |
| Install-referrer attribution | acquisition source | `INSTALL-REFERRER-EVENT` | +JSON | biz |
| Empty/malformed event audit | instrumentation canary | `(empty string)`, `RJS-PARAMS-MISSING` | name-only | ops |

## 18. Localization

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Language-selection funnel | view→select→confirm | `LCZN-LANGUAGE`→`-LANGUAGES_VER-LIST`→`-CONFIRM_CTA` | name-only | rider |
| Language distribution | which languages | `LCZN-LANG_LANGUAGES_VER-LIST` (+value) | +JSON | biz |
| Language-switch churn | translation-quality signal | repeated `-CONFIRM_CTA` per user | name-only / +JSON | rider |
| Language↔behavior | underserved cohorts | language × funnel events | +JSON | biz |

## 19. Yulu Zone

| Use-case | Answers | Key events | Tier | Level |
|---|---|---|---|---|
| Zone-request demand | crowdsourced expansion | `MENU_REQ-YULU-ZONE_CTA`→`SUBMIT-YULU-ZONE-REQUEST-CLICK` | name-only / +JSON | biz |
| Zone-plus popup engagement | parking friction at end | `ZONE_PLUS-POPUP`→submit/help | name-only | ops |
| OOZ-friction→zone-request | place zones where stranded | `END-RIDE-ATTEMPT-OUTSIDE-YZ`→zone-request | name-only | ops |

---

# CROSS-CUTTING ANALYSES (span all domains)

## C-A. Temporal & rhythm
- **Hour-of-day heatmap** — when riders are active (`created_dt` on ride/swap anchors). *ops*
- **Commute-peak detection** — bimodal AM/PM = commuter vs casual. *rider*
- **Day-over-day trend & anomaly** — activity rising/falling, broken days. *biz*
- **Session frequency & widening gap** — leading churn indicator. *rider*
- **Inactivity/dormancy** — previously-active gone silent → win-back. *biz*
- **Token/swap dwell time** — how long sessions stay open. *ops*

## C-B. Behavioral signatures / archetypes
- **Rider archetype clustering** — commuter / casual / heavy-swapper / plan-loyal / gig. *biz*
- **DIY-vs-assisted propensity** — who self-serves swaps (cuts ops cost). *ops*
- **Heavy-swapper / range-anxiety** — swaps per ride + low-battery alerts. *ops*
- **Plan-loyalty lifecycle stage** — buy→use→extend→end position. *biz*
- **Pause-heavy profile** — park-and-hold vs point-to-point. *biz*
- **Price-sensitivity** — only transacts with coupons. *biz*
- **Multi-product user** — quick-ride + rentals + YuMove + YuCharge co-occurrence. *biz*

## C-C. Cross-domain frustration arcs
- **Unlock→fail→retry→support→abandon** — quantifies failure-to-ride. *ops*
- **End-ride lock-fail cascade** — can't end → chat / penalty. *ops*
- **Swap-fail→retry→cancel** — DIY↔assisted switching, give-up. *ops*
- **Payment-fail→recovery** — retry & succeed vs drop. *biz*
- **Permission-wall friction** — blocked mid-flow at BT/GPS gate. *rider*

## C-D. Cross-domain funnels (master journeys)
- **New-user activation** — install→OTP→login→first ride. *biz*
- **First-ride→first-swap→plan-purchase** — trial→committed subscriber. *biz*
- **YuMove gig onboarding→first earning** — supply-side activation. *biz*
- **Security-deposit / wallet-funding** — pre-ride gates. *biz*
- **Unlock→start→end conversion cascade** — intent→completed revenue. *biz*

## C-E. Fleet / station / hotspot (mostly needs-JSON for IDs)
- **Station failure hotspot** — worst swap stations. *ops · +JSON*
- **Faulty-bike repeat-offender** — chronic-fault bikes across riders. *ops · +JSON*
- **Zone saturation / empty-zone map** — no bikes / full parking. *ops · +JSON*
- **Server command reliability dashboard** — fleet-wide lock/unlock rates. *ops*
- **YUMA telemetry pipeline health** — webhook completeness & pairing. *ops*
- **Handover/surrender completion gaps** — field-ops asset control. *ops*

## C-F. Anomaly / fraud / integrity
- **Power-calc mismatch monitoring** — billing errors / energy leakage. *ops · +JSON*
- **Duplicate / ghost journeys** — billing-integrity. *ops*
- **Self-baseline deviation** — account compromise / abuse. *ops*
- **Swap-fraud / power-theft signature** — extract more than billed. *ops · +JSON*
- **No-kms / out-of-zone evasion** — `RJS-END-NO-KMS-TO-DEDUCT`, OOZ/NB. *biz*
- **Reservation-abuse loop** — reserve→re-attach same bike + penalties. *ops*

## C-G. Reliability / data-quality / meta
- **System/bot account detection** — `user_id=2` & `1510448`. *meta*
- **Client-vs-server reconciliation** — silent failures, true state. *ops*
- **Missing-event / sequence-gap inference** — event-loss detection. *ops*
- **Event-name variant audit** — split/misspelled names (incl. en-dash). *meta*
- **Platform (iOS vs Android) divergence** — OS-specific failure rates. *ops · +JSON*
- **App-version regression detection** — bad-build spikes. *ops · +JSON*
- **Polling-heartbeat cost audit** — sampling/storage/query design. *ops*

## C-H. Churn / retention / LTV / engagement
- **Composite engagement score** — single 0–100 lifecycle number. *biz*
- **Churn-risk early-warning** — widening gaps + failure clusters + plan-end. *biz*
- **Account-deletion signature** — what precedes hard churn. *biz*
- **LTV-proxy scoring** — cumulative purchases × tenure × frequency. *biz*
- **Support-deflection mining** — which failures drive human contact. *ops/biz*
- **Self-recovery vs escalation rate** — app resilience. *ops*
- **Nudge/tooltip effectiveness** — kill ineffective nudges. *biz*

---

## Tier summary — what we can do *today* vs after JSON

- **Name-only (available now, ~80% of this catalog):** every outcome (success/fail), every
  funnel and drop-off, durations, retries/struggle, sequences & journey reconstruction,
  cadence/rhythm, archetypes, frustration arcs, reliability rates, data-quality checks.
- **Needs-JSON (the *values* layer):** exact ₹ amounts & penalties, km/distance, battery %,
  station/bike/vehicle IDs (for per-station/per-bike ranking), error reasons/codes,
  plan/coupon IDs, ratings, language, city, lat/long, app version & platform.

**Bottom line:** the single-rider 360 view and almost all ops/reliability/funnel analyses
are buildable from event names + timestamps alone. The JSON upgrades stories
from *"a swap failed at the station-door step"* to *"swap #3 at Station HSR-12 failed
because door-7 jammed; ₹0 charged."*

---

## ✅ JSON TIER CONFIRMED — `last_2000_3_days_event_properties.json`

The event-properties payload (`all_parameters` column) is **real and rich**. Verified
across a 2,000-row, 39-event sample. The "needs-JSON" wishlist above is largely answered:

| Field (real) | Unlocks | Example value |
|---|---|---|
| `ymax_id` | **Station ID** → per-station failure ranking, hotspot map | `356` |
| `bike_name` | **Bike ID** → per-bike fault repeat-offender ranking | `"5116054"` |
| `latitude` / `longitude` | **Drop heatmap, geofence/OOZ, theft** | `19.022794, 72.845432` |
| `jd_units_to_deduct` | **Billing amount per ride/action** | `"0.00"` |
| `mcu_odo_reading_current` | **Odometer → exact distance** | `4504800` |
| `battery_available_energy`, `bms_soc`, `bms_soe`, `combined_battery_available_energy` | **Energy / state-of-charge → swap analytics, power-theft detection** | `0.14` |
| `new_battery_qr_codes`, `battery_id_0`, `old_soc`, `old_bms` | **Which battery in/out, charge delta** | `["ET034777"]` |
| `token_id`, `reservation_id`, `live_journey_id`, `request_id` | **Reliable joins across events** | `56346730` |
| `is_free_swap`, `token_type_id`, `bike_remaining_mileage`, `ping_duration` | **Eligibility decisions & range** | `true`, `11300` |
| `swap_type`, `state`/`state_id`, `source`, `mode`, `fault[]`, `screen_code`, `intent` | **Swap flow detail & error context** | `"SWAP_REQ_CREATED"`, `"self_swap"` |
| `zone_ids`, `slot_counts`, `hold_counts`, `raw_available_count`, `bike_billing_group` | **Zone/slot supply-demand** | `[7803]` |

**Net effect:** the per-station/per-bike rankings, billing-integrity, energy/theft, drop
heatmap, eligibility, and geofence analyses marked *+JSON* throughout this catalog are now
**buildable** — not blocked.

**⚠️ Export caveat:** ~5.5% of sampled rows (110/2,000) have a **truncated** `all_parameters`
value — the large-array payloads (`LTR-SLOT-AVAILABILITY-CHECK`, `LTR-SLOT-RESOLVED-COUNTS`,
`SPC-SKIP-POWER-CAPTURE` with `bike_info`) were cut off and aren't valid JSON. Fix the export
length limit for those events; small/medium payloads are intact.
