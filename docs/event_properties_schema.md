# Event-Properties Schema (sample-derived)

*Per-event field reference for the `all_parameters` JSON payload. Derived from `last_2000_3_days_event_properties.json` — a 2,000-row, 39-event sample.*

**Sampled query date:** 2026-06-24  ·  **Rows:** 2000  ·  **Distinct events:** 39

> ⚠️ **Sample, not ground truth.** Field presence/types reflect this 2,000-row slice only; rarer fields/events won't appear. Rows whose payload was truncated in the export (over-long arrays) are counted as *truncated* and excluded from field stats.

**Legend:** `% present` = share of that event's *parseable* rows containing the field. Type is the dominant JSON type seen.


## Coverage by event

| Event | Rows | Truncated | Distinct fields |
|---|---:|---:|---:|
| `YCT-TOKEN-STATUS` | 204 | 22 | 3 |
| `RJS-ODO-COMPARE-PAUSE` | 175 | 0 | 10 |
| `RJS-PAUSE-RIDE` | 174 | 0 | 9 |
| `RJS-RESUME-RIDE` | 164 | 0 | 9 |
| `RJS-ODO-COMPARE-RESUME` | 164 | 0 | 10 |
| `BATTERY-COUNT-INFO` | 131 | 0 | 1 |
| `LTR-SLOT-RESOLVED-COUNTS` | 104 | 37 | 3 |
| `LTR-SLOT-AVAILABILITY-CHECK` | 103 | 36 | 4 |
| `DIY-SELF-SWAP` | 100 | 0 | 11 |
| `CONSUMPTION-SWAP-POWER-CAPTURE` | 88 | 0 | 17 |
| `SS-BATTERY-SWAP-SUCCESS` | 85 | 0 | 5 |
| `SWAP-POWER-CAPTURE` | 83 | 6 | 15 |
| `YUMA-WEBHOOK-DATA-BBCS-CACHE-DATA` | 63 | 0 | 2 |
| `YUMA-WEBHOOK-DATA-BCS-DATA` | 61 | 0 | 2 |
| `BATTERY-TOKEN-ELIGIBILITY-DECISION` | 40 | 0 | 8 |
| `LBSA-TOKEN-CREATION-1` | 40 | 0 | 4 |
| `SS-BATTERY-SWAP-FAILURE` | 35 | 0 | 5 |
| `DIY-BATTERY-SWAP-FAILURE` | 25 | 0 | 5 |
| `DIY-BATTERY-SWAP-SUCCESS` | 24 | 0 | 5 |
| `SERVER-ENDRIDE-LOCK-COMMAND-SENT` | 21 | 0 | 1 |
| `SERVER-ENDRIDE-LOCK-COMMAND-SUCCESS` | 14 | 0 | 1 |
| `SERVER-UNLOCK-COMMAND-SENT` | 12 | 0 | 1 |
| `SERVER-UNLOCK-COMMAND-FAILED` | 12 | 0 | 1 |
| `RJS-ODO-COMPARE-START` | 8 | 0 | 10 |
| `RJS-ODO-COMPARE-END` | 8 | 0 | 10 |
| `RJS-END-JOURNEY` | 8 | 0 | 10 |
| `RJS-START-JOURNEY` | 8 | 0 | 8 |
| `SERVER-ENDRIDE-LOCK-COMMAND-FAILED` | 7 | 0 | 1 |
| `RJS-BRPA-DEDUCTED` | 7 | 0 | 5 |
| `YCT-YC-CHECK-RESPONSE` | 6 | 6 | 0 |
| `SB-YMAX-CHECKIN` | 5 | 0 | 5 |
| `LTR-SURGE-PLAN-CHECK` | 5 | 0 | 7 |
| `SPC-SKIP-POWER-CAPTURE` | 4 | 3 | 17 |
| `LTR-SURGE-CHARGE-CREATED` | 3 | 0 | 8 |
| `SB-YMAX-SEAT-OPEN` | 2 | 0 | 5 |
| `SB-YMAX-CREATE` | 2 | 0 | 5 |
| `COMMANDER-BATTERY-SWAP-STATUS` | 2 | 0 | 5 |
| `YCT-CREATE-TOKEN` | 2 | 0 | 3 |
| `RSA-NO-FAULT-FOUND` | 1 | 0 | 4 |

## Battery Swap / Hardware

### `BATTERY-COUNT-INFO`
*131 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `battery_count_event` | 100% | object | {"ymax_id": 457, "bike_name": "5047415", … |

### `DIY-SELF-SWAP`
*100 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `beacon_enable` | 100% | bool | true |
| `bike` | 100% | string | 5095919 |
| `fault` | 100% | array | [11] |
| `old_soc` | 100% | string | 44 |
| `old_bms` | 100% | string | 000504430651E136 |
| `request_id` | 100% | string | 185437858 |
| `state_id` | 100% | int | 1 |
| `state` | 100% | string | SWAP_REQ_CREATED |
| `timestamp` | 100% | int | 1782317638765 |
| `token_id` | 100% | int | 56346715 |
| `mode` | 100% | string | PARK |

### `CONSUMPTION-SWAP-POWER-CAPTURE`
*88 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5089650 |
| `event` | 100% | string | seat_close |
| `battery_available_energy` | 100% | float | 0.98 |
| `state` | 100% | string | online |
| `timestamp` | 100% | int | 1782317639 |
| `bike_remaining_mileage` | 100% | int | 53700 |
| `latitude` | 100% | float | 19.022794 |
| `longitude` | 100% | float | 72.845432 |
| `mcu_odo_reading_current` | 100% | int | 24974100 |
| `battery_id_0` | 100% | int | 27680 |
| `battery_available_energy_0` | 100% | float | 0.98 |
| `from_cache` | 100% | bool | false |
| `from_bms` | 100% | bool | true |
| `combined_battery_available_energy` | 100% | float | 0.98 |
| `skip_process` | 100% | bool | false |
| `source` | 90% | string | self_swap |
| `intent` | 90% | int | 56346669 |

### `SS-BATTERY-SWAP-SUCCESS`
*85 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `screen_code` | 100% | string | CLOSE_SEAT |
| `swap_type` | 100% | int | 1 |
| `can_close_seat` | 100% | int | 1 |
| `new_battery_qr_codes` | 100% | array | ["ET034777"] |
| `is_old_battery_removed` | 100% | bool | true |

### `SWAP-POWER-CAPTURE`
*83 rows · 6 truncated*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5089518 |
| `event` | 100% | string | seat_open |
| `battery_available_energy` | 100% | float | 0.2 |
| `state` | 100% | string | online |
| `timestamp` | 100% | int | 1782317639 |
| `source` | 100% | string | self_swap |
| `intent` | 100% | int | 56346613 |
| `bike_remaining_mileage` | 100% | int | 6400 |
| `latitude` | 100% | float | 19.28785 |
| `longitude` | 100% | float | 72.865624 |
| `mcu_odo_reading_current` | 100% | int | 45318400 |
| `battery_id_0` | 100% | int | 61143 |
| `battery_available_energy_0` | 100% | float | 0.2 |
| `from_cache` | 100% | bool | false |
| `from_bms` | 100% | bool | true |

### `YUMA-WEBHOOK-DATA-BBCS-CACHE-DATA`
*63 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bms_soc` | 100% | int/float | 100 |
| `bms_soe` | 100% | int/float | 100 |

### `YUMA-WEBHOOK-DATA-BCS-DATA`
*61 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bms_soc` | 100% | int/float | 14 |
| `bms_soe` | 100% | int/float | 21 |

### `BATTERY-TOKEN-ELIGIBILITY-DECISION`
*40 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `token_id` | 100% | int | 56346730 |
| `reservation_id` | 100% | int | 7496176 |
| `token_type_id` | 100% | int | 1 |
| `ymax_id` | 100% | int | 356 |
| `bike_name` | 100% | string | 5091720 |
| `is_free_swap` | 100% | bool | true |
| `ping_duration` | 92% | int | 14 |
| `bike_remaining_mileage` | 92% | int | 11300 |

### `LBSA-TOKEN-CREATION-1`
*40 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `ymax_id` | 100% | int | 356 |
| `bike_name` | 100% | string | 5091720 |
| `latitude` | 100% | float | 12.9851183 |
| `longitude` | 100% | float | 77.771565 |

### `SS-BATTERY-SWAP-FAILURE`
*35 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `popup_code` | 100% | string | SUCCESS_NEW_BATTERIES |
| `swap_type` | 100% | int | 1 |
| `can_close_seat` | 100% | int | 1 |
| `new_battery_qr_codes` | 100% | array | ["ET071438"] |
| `is_old_battery_removed` | 100% | bool | true |

### `DIY-BATTERY-SWAP-FAILURE`
*25 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `popup_code` | 100% | string | OPEN_SEAT_AGAIN |
| `swap_type` | 100% | int | 2 |
| `can_close_seat` | 100% | int | 0 |
| `new_battery_qr_codes` | 100% | array | ["ET013945"] |
| `is_old_battery_removed` | 100% | bool | true |

### `DIY-BATTERY-SWAP-SUCCESS`
*24 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `screen_code` | 100% | string | EXCHANGE_BATTERY |
| `swap_type` | 100% | int | 2 |
| `can_close_seat` | 100% | int | 0 |
| `new_battery_qr_codes` | 100% | array |  |
| `is_old_battery_removed` | 100% | bool | true |

### `SPC-SKIP-POWER-CAPTURE`
*4 rows · 3 truncated*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5088272 |
| `event` | 100% | string | journey_end |
| `battery_available_energy` | 100% | float | 0.18 |
| `state` | 100% | string | offline |
| `timestamp` | 100% | int | 1782317629 |
| `source` | 100% | string | ltr_end_journey |
| `intent` | 100% | int | 153857420 |
| `bike_remaining_mileage` | 100% | int | 8300 |
| `latitude` | 100% | float | 19.035342 |
| `longitude` | 100% | float | 72.868848 |
| `mcu_odo_reading_current` | 100% | int | 63224700 |
| `battery_id_0` | 100% | int | 30347 |
| `battery_available_energy_0` | 100% | float | 0.18 |
| `from_cache` | 100% | bool | false |
| `from_bms` | 100% | bool | false |
| `skip_process` | 100% | bool | false |
| `journey` | 100% | array |  |

### `COMMANDER-BATTERY-SWAP-STATUS`
*2 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `popup_code` | 100% | string | FEEDBACK |
| `order_id` | 100% | int | 185436790 |
| `request_status` | 100% | int | 5 |
| `state_id` | 100% | int | 0 |
| `is_diy_swap` | 100% | bool | false |


## Other

### `RSA-NO-FAULT-FOUND`
*1 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source_type_id` | 100% | int | 0 |
| `reason` | 100% | string | No fault detected, manual RSA suggested |
| `final_action` | 100% | string | vehicle_swap |
| `response` | 100% | object | {"title": "No issues found", "subtitle": … |


## Rides / Lifecycle / Lock

### `RJS-ODO-COMPARE-PAUSE`
*175 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 10390398 |
| `rider_user_id` | 100% | int | 10390398 |
| `bike_name` | 100% | string | 5098790 |
| `reservation_id` | 100% | int | 7929222 |
| `odo_current_flow` | 100% | int | 48985300 |
| `odo_new_table` | 100% | int/null | 49022700 |
| `action` | 100% | string | lock |
| `mcu_odo_reading_current` | 96% | int | 48985300 |
| `bike_odo_reading_before_mcu_swap` | 96% | int | 48866400 |
| `mcu_odo_reading_at_swap` | 96% | int | 48829000 |

### `RJS-PAUSE-RIDE`
*174 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 10390398 |
| `rider_user_id` | 100% | int | 10390398 |
| `bike_name` | 100% | string | 5098790 |
| `reservation_id` | 100% | int | 7929222 |
| `mcu_odo_reading_current` | 100% | int | 48985300 |
| `battery_available_energy` | 100% | float/int | 0.79 |
| `live_journey_id` | 100% | int | 153869969 |
| `action` | 100% | string | lock |
| `jd_units_to_deduct` | 100% | string | 50.00 |

### `RJS-RESUME-RIDE`
*164 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 8177457 |
| `rider_user_id` | 100% | int | 8177457 |
| `bike_name` | 100% | string | 5116054 |
| `reservation_id` | 100% | int | 7615953 |
| `mcu_odo_reading_current` | 100% | int | 4504800 |
| `battery_available_energy` | 100% | float/int | 0.14 |
| `live_journey_id` | 100% | int | 153825576 |
| `action` | 100% | string | unlock |
| `jd_units_to_deduct` | 100% | string | 0.00 |

### `RJS-ODO-COMPARE-RESUME`
*164 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 10335051 |
| `rider_user_id` | 100% | int | 10335051 |
| `bike_name` | 100% | string | 5085981 |
| `reservation_id` | 100% | int | 7909004 |
| `odo_current_flow` | 100% | int | 329400 |
| `odo_new_table` | 100% | int/null | 50053000 |
| `action` | 100% | string | unlock |
| `mcu_odo_reading_current` | 93% | int | 329400 |
| `bike_odo_reading_before_mcu_swap` | 93% | int | 50022000 |
| `mcu_odo_reading_at_swap` | 93% | int | 298400 |

### `SERVER-ENDRIDE-LOCK-COMMAND-SENT`
*21 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5102327 |

### `SERVER-ENDRIDE-LOCK-COMMAND-SUCCESS`
*14 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5102327 |

### `SERVER-UNLOCK-COMMAND-SENT`
*12 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5113691 |

### `SERVER-UNLOCK-COMMAND-FAILED`
*12 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5113691 |

### `RJS-ODO-COMPARE-START`
*8 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 2 |
| `rider_user_id` | 100% | int | 9975954 |
| `bike_name` | 100% | string | 5090232 |
| `reservation_id` | 100% | int | 7897876 |
| `odo_current_flow` | 100% | int | 57089600 |
| `odo_new_table` | 100% | int | 52323600 |
| `mcu_odo_reading_current` | 100% | int | 0 |
| `bike_odo_reading_before_mcu_swap` | 100% | int | 52323600 |
| `mcu_odo_reading_at_swap` | 100% | int | 0 |
| `action` | 100% | string | lock |

### `RJS-ODO-COMPARE-END`
*8 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 2 |
| `rider_user_id` | 100% | int | 9975954 |
| `bike_name` | 100% | string | 5090232 |
| `reservation_id` | 100% | int | 7897876 |
| `odo_current_flow` | 100% | int | 57089600 |
| `odo_new_table` | 100% | int | 52323600 |
| `mcu_odo_reading_current` | 100% | int | 0 |
| `bike_odo_reading_before_mcu_swap` | 100% | int | 52323600 |
| `mcu_odo_reading_at_swap` | 100% | int | 0 |
| `action` | 100% | string | lock |

### `RJS-END-JOURNEY`
*8 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 2 |
| `rider_user_id` | 100% | int | 9975954 |
| `bike_name` | 100% | string | 5090232 |
| `latitude` | 100% | float | 19.16085 |
| `longitude` | 100% | float | 72.885856 |
| `kms_to_deduct` | 100% | float/int | 19.5 |
| `units_to_deduct` | 100% | string | 0.37 |
| `mcu_odo_reading_current` | 100% | int | 57089600 |
| `battery_available_energy` | 100% | float | 0.4 |
| `action` | 100% | string | lock |

### `RJS-START-JOURNEY`
*8 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 2 |
| `rider_user_id` | 100% | int | 9975954 |
| `bike_name` | 100% | string | 5090232 |
| `reservation_id` | 100% | int | 7897876 |
| `mcu_odo_reading_current` | 100% | int | 57089600 |
| `battery_available_energy` | 100% | float | 0.4 |
| `switch_time` | 100% | int | 1782325800 |
| `action` | 100% | string | lock |

### `SERVER-ENDRIDE-LOCK-COMMAND-FAILED`
*7 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `bike_name` | 100% | string | 5097767 |

### `RJS-BRPA-DEDUCTED`
*7 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `user_id` | 100% | int | 2 |
| `rider_user_id` | 100% | int | 8656598 |
| `journey_id` | 100% | int | 153829633 |
| `promo_amount` | 100% | float/int | 2.7 |
| `brpa_id` | 100% | int | 7004117 |


## Tokens / Recharge / Slots

### `YCT-TOKEN-STATUS`
*204 rows · 22 truncated*

| Field | % present | Type | Example |
|---|---:|---|---|
| `response` | 100% | object | {"yz_id": 0, "yz_name": "", "user_id": 0,… |
| `source` | 100% | string | TOKEN-CHECK |
| `payload` | 100% | object | {"latitude": 19.0529967, "longitude": 72.… |

### `LTR-SLOT-RESOLVED-COUNTS`
*104 rows · 37 truncated*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source` | 100% | string | resolveSlotCountsV2 |
| `zone_ids` | 100% | array | [7803] |
| `resolved_counts` | 100% | array | [{"zone_id": 7803, "bike_count": 0, "by_c… |

### `LTR-SLOT-AVAILABILITY-CHECK`
*103 rows · 36 truncated*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source` | 100% | string | getSlotBikeCountsV2 |
| `zone_ids` | 100% | array | [7803] |
| `slot_counts` | 100% | array | [{"slot_id": 4638, "yz_id": 7803, "bike_c… |
| `hold_counts` | 100% | array | [{"slot_id": 4661, "hold_count": 1}] |

### `YCT-YC-CHECK-RESPONSE`
*6 rows · 6 truncated*

_No parseable payloads in sample._

### `LTR-SURGE-PLAN-CHECK`
*5 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source` | 100% | string | createExtensionRequest |
| `reservation_id` | 100% | int | 7929751 |
| `bg_change_available` | 100% | bool | false |
| `cost` | 100% | int | 0 |
| `plan_id` | 100% | int | 0 |
| `will_charge` | 100% | bool | false |
| `request_id` | 40% | int | 185437847 |

### `LTR-SURGE-CHARGE-CREATED`
*3 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source` | 100% | string | createReservation |
| `reservation_id` | 100% | int | 7929767 |
| `surge_request_id` | 100% | int | 185437773 |
| `plan_id` | 100% | int | 22608 |
| `cost` | 100% | int | 15 |
| `amount` | 100% | int | 105 |
| `days_max` | 100% | int | 7 |
| `group_id` | 100% | int | 7929767 |

### `YCT-CREATE-TOKEN`
*2 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `source` | 100% | string | CREATE-TOKEN-FROM-PAYMENT-ACK |
| `payload` | 100% | object | {"reservation_id": 7929764} |
| `response` | 50% | object | {"yz_id": 0, "yz_name": "", "user_id": 80… |


## YuMove / Partner

### `SB-YMAX-CHECKIN`
*5 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `token_id` | 100% | int | 56346366 |
| `ymax_id` | 100% | int | 995 |
| `bike_name` | 100% | string | 5109472 |
| `latitude` | 100% | float | 12.9481684 |
| `longitude` | 100% | float | 77.7134305 |

### `SB-YMAX-SEAT-OPEN`
*2 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `token_id` | 100% | int | 56346715 |
| `ymax_id` | 100% | int | 508 |
| `bike_name` | 100% | string | 5095919 |
| `latitude` | 100% | float | 28.6167858 |
| `longitude` | 100% | float | 77.4181031 |

### `SB-YMAX-CREATE`
*2 rows*

| Field | % present | Type | Example |
|---|---:|---|---|
| `token_id` | 100% | int | 56346725 |
| `ymax_id` | 100% | int | 1023 |
| `bike_name` | 100% | string | 5091265 |
| `latitude` | 100% | float | 19.01586 |
| `longitude` | 100% | float | 72.852765 |
