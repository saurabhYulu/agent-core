# Event → Parameter Map (one sample per event)

*For every event that carries a JSON payload, one **representative** sample value and every parameter inside it (nested keys flattened with dot-paths, array element keys shown with `[].`). Built from `event_properties_repaired.json`.*

**Events covered:** 50  ·  **Source rows:** 2000

> The sample chosen for each event is the **richest** row (most fields), so the parameter list is the fullest a single value can give. Other rows of the same event may omit optional fields or add a few. Payloads come from the capped export, so a few array-heavy events show only the elements that fit before truncation.


## Battery Swap / Hardware

### `BATTERY-COUNT-INFO`
*153 rows in sample · 11 parameters*

**Sample value:**
```json
{
  "battery_count_event": {
    "ymax_id": 518,
    "bike_name": "5040633",
    "latitude": 19.2311917,
    "longitude": 72.8581017,
    "getAvailableBatteryData_initial": [
      {
        "charged_batteries": 0,
        "discharged_batteries": 0,
        "total_batteries": 0
      }
    ],
    "mre_bike": false,
    "getAvailableBatteryData_final": []
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `battery_count_event` | object |  |
| `battery_count_event.ymax_id` | int | 518 |
| `battery_count_event.bike_name` | string | 5040633 |
| `battery_count_event.latitude` | float | 19.2311917 |
| `battery_count_event.longitude` | float | 72.8581017 |
| `battery_count_event.getAvailableBatteryData_initial` | array<object> |  |
| `battery_count_event.getAvailableBatteryData_initial[].charged_batteries` | int | 0 |
| `battery_count_event.getAvailableBatteryData_initial[].discharged_batteries` | int | 0 |
| `battery_count_event.getAvailableBatteryData_initial[].total_batteries` | int | 0 |
| `battery_count_event.mre_bike` | bool | false |
| `battery_count_event.getAvailableBatteryData_final` | array[0] | [] |

### `BATTERY-TOKEN-ELIGIBILITY-DECISION`
*46 rows in sample · 8 parameters*

**Sample value:**
```json
{
  "token_id": 56350509,
  "reservation_id": 7844653,
  "token_type_id": 1,
  "ymax_id": 777,
  "bike_name": "5100776",
  "ping_duration": 9,
  "bike_remaining_mileage": 14000,
  "is_free_swap": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350509 |
| `reservation_id` | int | 7844653 |
| `token_type_id` | int | 1 |
| `ymax_id` | int | 777 |
| `bike_name` | string | 5100776 |
| `ping_duration` | int | 9 |
| `bike_remaining_mileage` | int | 14000 |
| `is_free_swap` | bool | true |

### `CONSUMPTION-SWAP-POWER-CAPTURE`
*78 rows in sample · 17 parameters*

**Sample value:**
```json
{
  "bike_name": "5083242",
  "event": "seat_close",
  "battery_available_energy": 0.89,
  "state": "online",
  "timestamp": 1782320363,
  "source": "self_swap",
  "intent": 56350392,
  "bike_remaining_mileage": 48200,
  "latitude": 12.949481,
  "longitude": 77.697384,
  "mcu_odo_reading_current": 17149200,
  "battery_id_0": 52569,
  "battery_available_energy_0": 0.89,
  "from_cache": false,
  "from_bms": true,
  "combined_battery_available_energy": 0.89,
  "skip_process": false
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5083242 |
| `event` | string | seat_close |
| `battery_available_energy` | float | 0.89 |
| `state` | string | online |
| `timestamp` | int | 1782320363 |
| `source` | string | self_swap |
| `intent` | int | 56350392 |
| `bike_remaining_mileage` | int | 48200 |
| `latitude` | float | 12.949481 |
| `longitude` | float | 77.697384 |
| `mcu_odo_reading_current` | int | 17149200 |
| `battery_id_0` | int | 52569 |
| `battery_available_energy_0` | float | 0.89 |
| `from_cache` | bool | false |
| `from_bms` | bool | true |
| `combined_battery_available_energy` | float | 0.89 |
| `skip_process` | bool | false |

### `DIY-BATTERY-SWAP-FAILURE`
*17 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "popup_code": "OPEN_SEAT_AGAIN",
  "swap_type": 2,
  "can_close_seat": 0,
  "new_battery_qr_codes": [],
  "is_old_battery_removed": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `popup_code` | string | OPEN_SEAT_AGAIN |
| `swap_type` | int | 2 |
| `can_close_seat` | int | 0 |
| `new_battery_qr_codes` | array[0] | [] |
| `is_old_battery_removed` | bool | true |

### `DIY-BATTERY-SWAP-SUCCESS`
*26 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "screen_code": "OPEN_SEAT",
  "swap_type": 2,
  "can_close_seat": 0,
  "new_battery_qr_codes": [],
  "is_old_battery_removed": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `screen_code` | string | OPEN_SEAT |
| `swap_type` | int | 2 |
| `can_close_seat` | int | 0 |
| `new_battery_qr_codes` | array[0] | [] |
| `is_old_battery_removed` | bool | true |

### `DIY-SELF-SWAP`
*97 rows in sample · 11 parameters*

**Sample value:**
```json
{
  "beacon_enable": true,
  "bike": "5083242",
  "fault": [
    11
  ],
  "old_soc": "100",
  "old_bms": "00050442EA51860B",
  "request_id": "185449665",
  "state_id": 6,
  "state": "SWAP_COMPLETED",
  "timestamp": 1782320364398,
  "token_id": 56350392,
  "mode": "PARK"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `beacon_enable` | bool | true |
| `bike` | string | 5083242 |
| `fault` | array[1] | [11] |
| `old_soc` | string | 100 |
| `old_bms` | string | 00050442EA51860B |
| `request_id` | string | 185449665 |
| `state_id` | int | 6 |
| `state` | string | SWAP_COMPLETED |
| `timestamp` | int | 1782320364398 |
| `token_id` | int | 56350392 |
| `mode` | string | PARK |

### `LBSA-TOKEN-CREATION-1`
*46 rows in sample · 4 parameters*

**Sample value:**
```json
{
  "ymax_id": 403,
  "bike_name": "5085510",
  "latitude": 19.130085,
  "longitude": 72.816435
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `ymax_id` | int | 403 |
| `bike_name` | string | 5085510 |
| `latitude` | float | 19.130085 |
| `longitude` | float | 72.816435 |

### `RSA-ACTIVE-STATE-CHECK`
*1 rows in sample · 4 parameters*

**Sample value:**
```json
{
  "rsa_active": true,
  "timings": {
    "end_hr": 24,
    "start_hr": 7
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `rsa_active` | bool | true |
| `timings` | object |  |
| `timings.end_hr` | int | 24 |
| `timings.start_hr` | int | 7 |

### `RSA-DETECT-BIKE-FAULT-HIT`
*1 rows in sample · 6 parameters*

**Sample value:**
```json
{
  "payload": {
    "bike_name": "5107207",
    "latitude": 12.8835794,
    "longitude": 77.6734169,
    "order_id": 7867402,
    "source_type_id": 3
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `payload` | object |  |
| `payload.bike_name` | string | 5107207 |
| `payload.latitude` | float | 12.8835794 |
| `payload.longitude` | float | 77.6734169 |
| `payload.order_id` | int | 7867402 |
| `payload.source_type_id` | int | 3 |

### `RSA-NO-FAULT-FOUND`
*1 rows in sample · 13 parameters*

**Sample value:**
```json
{
  "source_type_id": 3,
  "reason": "No fault detected, manual RSA suggested",
  "final_action": "rsa_manual",
  "response": {
    "title": "Call for road side assitance",
    "subtitle": "We will try our best to assist you",
    "title_color": "#1D1D1D",
    "subtitle_color": "#414141",
    "cta_button_text": "Call",
    "cta_button_color": "#277DF1",
    "cta_button_action": "rsa_manual",
    "is_fault_found": false,
    "lottie_type_id": 0
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source_type_id` | int | 3 |
| `reason` | string | No fault detected, manual RSA suggested |
| `final_action` | string | rsa_manual |
| `response` | object |  |
| `response.title` | string | Call for road side assitance |
| `response.subtitle` | string | We will try our best to assist you |
| `response.title_color` | string | #1D1D1D |
| `response.subtitle_color` | string | #414141 |
| `response.cta_button_text` | string | Call |
| `response.cta_button_color` | string | #277DF1 |
| `response.cta_button_action` | string | rsa_manual |
| `response.is_fault_found` | bool | false |
| `response.lottie_type_id` | int | 0 |

### `SPC-SKIP-POWER-CAPTURE`
*1 rows in sample · 17 parameters*

**Sample value:**
```json
{
  "bike_name": "5088142",
  "event": "journey_end",
  "battery_available_energy": 0.33,
  "state": "offline",
  "timestamp": 1782320357,
  "source": "ltr_end_journey",
  "intent": 153839300,
  "bike_remaining_mileage": 13800,
  "latitude": 12.957591,
  "longitude": 77.70288,
  "mcu_odo_reading_current": 19626300,
  "battery_id_0": 67974,
  "battery_available_energy_0": 0.33,
  "from_cache": false,
  "from_bms": false,
  "skip_process": false,
  "journey": []
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5088142 |
| `event` | string | journey_end |
| `battery_available_energy` | float | 0.33 |
| `state` | string | offline |
| `timestamp` | int | 1782320357 |
| `source` | string | ltr_end_journey |
| `intent` | int | 153839300 |
| `bike_remaining_mileage` | int | 13800 |
| `latitude` | float | 12.957591 |
| `longitude` | float | 77.70288 |
| `mcu_odo_reading_current` | int | 19626300 |
| `battery_id_0` | int | 67974 |
| `battery_available_energy_0` | float | 0.33 |
| `from_cache` | bool | false |
| `from_bms` | bool | false |
| `skip_process` | bool | false |
| `journey` | array[0] | [] |

### `SS-BATTERY-SWAP-FAILURE`
*55 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "popup_code": "SUCCESS_NEW_BATTERIES",
  "swap_type": 1,
  "can_close_seat": 1,
  "new_battery_qr_codes": [
    "ET007729"
  ],
  "is_old_battery_removed": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `popup_code` | string | SUCCESS_NEW_BATTERIES |
| `swap_type` | int | 1 |
| `can_close_seat` | int | 1 |
| `new_battery_qr_codes` | array[1] | ["ET007729"] |
| `is_old_battery_removed` | bool | true |

### `SS-BATTERY-SWAP-SUCCESS`
*84 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "screen_code": "ASK_FEEDBACK",
  "swap_type": 1,
  "can_close_seat": 2,
  "new_battery_qr_codes": [],
  "is_old_battery_removed": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `screen_code` | string | ASK_FEEDBACK |
| `swap_type` | int | 1 |
| `can_close_seat` | int | 2 |
| `new_battery_qr_codes` | array[0] | [] |
| `is_old_battery_removed` | bool | true |

### `SWAP-POWER-CAPTURE`
*77 rows in sample · 15 parameters*

**Sample value:**
```json
{
  "bike_name": "5083242",
  "event": "seat_close",
  "battery_available_energy": 0.89,
  "state": "online",
  "timestamp": 1782320363,
  "source": "self_swap",
  "intent": 56350392,
  "bike_remaining_mileage": 48200,
  "latitude": 12.949481,
  "longitude": 77.697384,
  "mcu_odo_reading_current": 17149200,
  "battery_id_0": 52569,
  "battery_available_energy_0": 0.89,
  "from_cache": false,
  "from_bms": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5083242 |
| `event` | string | seat_close |
| `battery_available_energy` | float | 0.89 |
| `state` | string | online |
| `timestamp` | int | 1782320363 |
| `source` | string | self_swap |
| `intent` | int | 56350392 |
| `bike_remaining_mileage` | int | 48200 |
| `latitude` | float | 12.949481 |
| `longitude` | float | 77.697384 |
| `mcu_odo_reading_current` | int | 17149200 |
| `battery_id_0` | int | 52569 |
| `battery_available_energy_0` | float | 0.89 |
| `from_cache` | bool | false |
| `from_bms` | bool | true |

### `YUMA-WEBHOOK-DATA-BBCS-CACHE-DATA`
*66 rows in sample · 2 parameters*

**Sample value:**
```json
{
  "bms_soc": 100,
  "bms_soe": 100
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bms_soc` | int | 100 |
| `bms_soe` | int | 100 |

### `YUMA-WEBHOOK-DATA-BCS-DATA`
*65 rows in sample · 2 parameters*

**Sample value:**
```json
{
  "bms_soc": 100,
  "bms_soe": 100
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bms_soc` | int | 100 |
| `bms_soe` | int | 100 |


## Other

### `QR-BCS-STATE`
*1 rows in sample · 3 parameters*

**Sample value:**
```json
{
  "bike_name": "5047269",
  "location_status_id": 12,
  "state_id": 40
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5047269 |
| `location_status_id` | int | 12 |
| `state_id` | int | 40 |


## Rentals / Plans

### `GM-BCS-STATE-BIKE_ATTACH`
*2 rows in sample · 3 parameters*

**Sample value:**
```json
{
  "bike_name": 5035232,
  "location_status_id": 12,
  "state_id": 40
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | int | 5035232 |
| `location_status_id` | int | 12 |
| `state_id` | int | 40 |


## Rides / Lifecycle / Lock

### `RJS-BRPA-DEDUCTED`
*2 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "user_id": 2,
  "rider_user_id": 7988521,
  "journey_id": 153839300,
  "promo_amount": 47.5,
  "brpa_id": 6920723
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 2 |
| `rider_user_id` | int | 7988521 |
| `journey_id` | int | 153839300 |
| `promo_amount` | float | 47.5 |
| `brpa_id` | int | 6920723 |

### `RJS-END-JOURNEY`
*2 rows in sample · 10 parameters*

**Sample value:**
```json
{
  "user_id": 2,
  "rider_user_id": 7988521,
  "bike_name": "5088142",
  "latitude": 12.957591,
  "longitude": 77.70288,
  "kms_to_deduct": 47.5,
  "units_to_deduct": "0.93",
  "mcu_odo_reading_current": 19626300,
  "battery_available_energy": 0.33,
  "action": "lock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 2 |
| `rider_user_id` | int | 7988521 |
| `bike_name` | string | 5088142 |
| `latitude` | float | 12.957591 |
| `longitude` | float | 77.70288 |
| `kms_to_deduct` | float | 47.5 |
| `units_to_deduct` | string | 0.93 |
| `mcu_odo_reading_current` | int | 19626300 |
| `battery_available_energy` | float | 0.33 |
| `action` | string | lock |

### `RJS-ODO-COMPARE-END`
*2 rows in sample · 10 parameters*

**Sample value:**
```json
{
  "user_id": 2,
  "rider_user_id": 7988521,
  "bike_name": "5088142",
  "reservation_id": 7368660,
  "odo_current_flow": 19626300,
  "odo_new_table": 58392100,
  "mcu_odo_reading_current": 19626300,
  "bike_odo_reading_before_mcu_swap": 58084500,
  "mcu_odo_reading_at_swap": 19318700,
  "action": "lock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 2 |
| `rider_user_id` | int | 7988521 |
| `bike_name` | string | 5088142 |
| `reservation_id` | int | 7368660 |
| `odo_current_flow` | int | 19626300 |
| `odo_new_table` | int | 58392100 |
| `mcu_odo_reading_current` | int | 19626300 |
| `bike_odo_reading_before_mcu_swap` | int | 58084500 |
| `mcu_odo_reading_at_swap` | int | 19318700 |
| `action` | string | lock |

### `RJS-ODO-COMPARE-PAUSE`
*182 rows in sample · 10 parameters*

**Sample value:**
```json
{
  "user_id": 10156216,
  "rider_user_id": 10156216,
  "bike_name": "5044297",
  "reservation_id": 7872923,
  "odo_current_flow": 30078100,
  "odo_new_table": 64298800,
  "mcu_odo_reading_current": 28393000,
  "bike_odo_reading_before_mcu_swap": 52333200,
  "mcu_odo_reading_at_swap": 16427400,
  "action": "lock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 10156216 |
| `rider_user_id` | int | 10156216 |
| `bike_name` | string | 5044297 |
| `reservation_id` | int | 7872923 |
| `odo_current_flow` | int | 30078100 |
| `odo_new_table` | int | 64298800 |
| `mcu_odo_reading_current` | int | 28393000 |
| `bike_odo_reading_before_mcu_swap` | int | 52333200 |
| `mcu_odo_reading_at_swap` | int | 16427400 |
| `action` | string | lock |

### `RJS-ODO-COMPARE-RESUME`
*158 rows in sample · 10 parameters*

**Sample value:**
```json
{
  "user_id": 10244058,
  "rider_user_id": 10244058,
  "bike_name": "5091259",
  "reservation_id": 7899319,
  "odo_current_flow": 22809800,
  "odo_new_table": 56801500,
  "mcu_odo_reading_current": 22809800,
  "bike_odo_reading_before_mcu_swap": 56701500,
  "mcu_odo_reading_at_swap": 22709800,
  "action": "unlock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 10244058 |
| `rider_user_id` | int | 10244058 |
| `bike_name` | string | 5091259 |
| `reservation_id` | int | 7899319 |
| `odo_current_flow` | int | 22809800 |
| `odo_new_table` | int | 56801500 |
| `mcu_odo_reading_current` | int | 22809800 |
| `bike_odo_reading_before_mcu_swap` | int | 56701500 |
| `mcu_odo_reading_at_swap` | int | 22709800 |
| `action` | string | unlock |

### `RJS-ODO-COMPARE-START`
*4 rows in sample · 10 parameters*

**Sample value:**
```json
{
  "user_id": 2,
  "rider_user_id": 7988521,
  "bike_name": "5088142",
  "reservation_id": 7368660,
  "odo_current_flow": 19626300,
  "odo_new_table": 58392100,
  "mcu_odo_reading_current": 19626300,
  "bike_odo_reading_before_mcu_swap": 58084500,
  "mcu_odo_reading_at_swap": 19318700,
  "action": "lock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 2 |
| `rider_user_id` | int | 7988521 |
| `bike_name` | string | 5088142 |
| `reservation_id` | int | 7368660 |
| `odo_current_flow` | int | 19626300 |
| `odo_new_table` | int | 58392100 |
| `mcu_odo_reading_current` | int | 19626300 |
| `bike_odo_reading_before_mcu_swap` | int | 58084500 |
| `mcu_odo_reading_at_swap` | int | 19318700 |
| `action` | string | lock |

### `RJS-PAUSE-RIDE`
*183 rows in sample · 9 parameters*

**Sample value:**
```json
{
  "user_id": 9263310,
  "rider_user_id": 9263310,
  "bike_name": "5080726",
  "reservation_id": 5880009,
  "mcu_odo_reading_current": 5263300,
  "battery_available_energy": 0.44,
  "live_journey_id": 153863027,
  "action": "lock",
  "jd_units_to_deduct": "0.00"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 9263310 |
| `rider_user_id` | int | 9263310 |
| `bike_name` | string | 5080726 |
| `reservation_id` | int | 5880009 |
| `mcu_odo_reading_current` | int | 5263300 |
| `battery_available_energy` | float | 0.44 |
| `live_journey_id` | int | 153863027 |
| `action` | string | lock |
| `jd_units_to_deduct` | string | 0.00 |

### `RJS-RESUME-RIDE`
*157 rows in sample · 9 parameters*

**Sample value:**
```json
{
  "user_id": 10390037,
  "rider_user_id": 10390037,
  "bike_name": "5100867",
  "reservation_id": 7923955,
  "mcu_odo_reading_current": 46824000,
  "battery_available_energy": 0.18,
  "live_journey_id": 153862758,
  "action": "unlock",
  "jd_units_to_deduct": "0.00"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 10390037 |
| `rider_user_id` | int | 10390037 |
| `bike_name` | string | 5100867 |
| `reservation_id` | int | 7923955 |
| `mcu_odo_reading_current` | int | 46824000 |
| `battery_available_energy` | float | 0.18 |
| `live_journey_id` | int | 153862758 |
| `action` | string | unlock |
| `jd_units_to_deduct` | string | 0.00 |

### `RJS-START-JOURNEY`
*4 rows in sample · 8 parameters*

**Sample value:**
```json
{
  "user_id": 2,
  "rider_user_id": 7988521,
  "bike_name": "5088142",
  "reservation_id": 7368660,
  "mcu_odo_reading_current": 19626300,
  "battery_available_energy": 0.33,
  "switch_time": 1782325800,
  "action": "lock"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 2 |
| `rider_user_id` | int | 7988521 |
| `bike_name` | string | 5088142 |
| `reservation_id` | int | 7368660 |
| `mcu_odo_reading_current` | int | 19626300 |
| `battery_available_energy` | float | 0.33 |
| `switch_time` | int | 1782325800 |
| `action` | string | lock |

### `SERVER-ENDRIDE-LOCK-COMMAND-FAILED`
*6 rows in sample · 1 parameters*

**Sample value:**
```json
{
  "bike_name": "5085677"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5085677 |

### `SERVER-ENDRIDE-LOCK-COMMAND-SENT`
*17 rows in sample · 1 parameters*

**Sample value:**
```json
{
  "bike_name": "5085677"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5085677 |

### `SERVER-ENDRIDE-LOCK-COMMAND-SUCCESS`
*11 rows in sample · 1 parameters*

**Sample value:**
```json
{
  "bike_name": "5085677"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5085677 |

### `SERVER-UNLOCK-COMMAND-FAILED`
*10 rows in sample · 1 parameters*

**Sample value:**
```json
{
  "bike_name": "5085516"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5085516 |

### `SERVER-UNLOCK-COMMAND-SENT`
*10 rows in sample · 1 parameters*

**Sample value:**
```json
{
  "bike_name": "5085516"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `bike_name` | string | 5085516 |


## Tokens / Recharge / Slots

### `LTR-FREE-SWAP-ALREADY-GRANTED`
*1 rows in sample · 3 parameters*

**Sample value:**
```json
{
  "source": "free bike swap added from yuzen",
  "existing_brr_id": 185411339,
  "free_bike_swaps": 1
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | free bike swap added from yuzen |
| `existing_brr_id` | int | 185411339 |
| `free_bike_swaps` | int | 1 |

### `LTR-PENALTY-WARNING-CLEARED`
*1 rows in sample · 3 parameters*

**Sample value:**
```json
{
  "source": "free bike swap added from yuzen",
  "brr_id": 185449912,
  "free_bike_swaps": 1
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | free bike swap added from yuzen |
| `brr_id` | int | 185449912 |
| `free_bike_swaps` | int | 1 |

### `LTR-SLOT-AVAILABILITY-CHECK`
*92 rows in sample · 11 parameters*

**Sample value:**
```json
{
  "source": "getSlotBikeCountsV2",
  "zone_ids": [
    8263
  ],
  "slot_counts": [
    {
      "slot_id": 4658,
      "yz_id": 8263,
      "bike_category": 5,
      "bike_billing_group": 2,
      "raw_available_count": 5
    }
  ],
  "hold_counts": [
    {
      "slot_id": 4658,
      "hold_count": 2
    }
  ]
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | getSlotBikeCountsV2 |
| `zone_ids` | array[1] | [8263] |
| `slot_counts` | array<object> |  |
| `slot_counts[].slot_id` | int | 4658 |
| `slot_counts[].yz_id` | int | 8263 |
| `slot_counts[].bike_category` | int | 5 |
| `slot_counts[].bike_billing_group` | int | 2 |
| `slot_counts[].raw_available_count` | int | 5 |
| `hold_counts` | array<object> |  |
| `hold_counts[].slot_id` | int | 4658 |
| `hold_counts[].hold_count` | int | 2 |

### `LTR-SLOT-RESOLVED-COUNTS`
*92 rows in sample · 12 parameters*

**Sample value:**
```json
{
  "source": "resolveSlotCountsV2",
  "zone_ids": [
    6975,
    8311
  ],
  "resolved_counts": [
    {
      "zone_id": 6975,
      "bike_count": 0,
      "by_category": {
        "5": {
          "total": 0,
          "by_bbg": [
            {
              "bbg": 1,
              "count": 0,
              "slot_id": 4680
            }
          ]
        }
      }
    },
    {
      "zone_id": 8311,
      "bike_count": 0,
      "by_category": {
        "5": {
          "total": 0,
          "by_bbg": [
            {
              "bbg": 1,
              "count": 0,
              "slot_id": 4699
            }
          ]
        }
      }
    }
  ]
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | resolveSlotCountsV2 |
| `zone_ids` | array[2] | [6975, 8311] |
| `resolved_counts` | array<object> |  |
| `resolved_counts[].zone_id` | int | 6975 |
| `resolved_counts[].bike_count` | int | 0 |
| `resolved_counts[].by_category` | object |  |
| `resolved_counts[].by_category.5` | object |  |
| `resolved_counts[].by_category.5.total` | int | 0 |
| `resolved_counts[].by_category.5.by_bbg` | array<object> |  |
| `resolved_counts[].by_category.5.by_bbg[].bbg` | int | 1 |
| `resolved_counts[].by_category.5.by_bbg[].count` | int | 0 |
| `resolved_counts[].by_category.5.by_bbg[].slot_id` | int | 4680 |

### `LTR-SURGE-CHARGE-CREATED`
*2 rows in sample · 8 parameters*

**Sample value:**
```json
{
  "source": "createExtensionRequest",
  "reservation_id": 7595822,
  "surge_request_id": 185449885,
  "plan_id": 21734,
  "cost": 10,
  "amount": 70,
  "days_max": 7,
  "group_id": 185449884
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | createExtensionRequest |
| `reservation_id` | int | 7595822 |
| `surge_request_id` | int | 185449885 |
| `plan_id` | int | 21734 |
| `cost` | int | 10 |
| `amount` | int | 70 |
| `days_max` | int | 7 |
| `group_id` | int | 185449884 |

### `LTR-SURGE-PLAN-CHECK`
*2 rows in sample · 7 parameters*

**Sample value:**
```json
{
  "source": "createExtensionRequest",
  "reservation_id": 7595822,
  "request_id": 185449884,
  "bg_change_available": true,
  "cost": 10,
  "plan_id": 21734,
  "will_charge": true
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | createExtensionRequest |
| `reservation_id` | int | 7595822 |
| `request_id` | int | 185449884 |
| `bg_change_available` | bool | true |
| `cost` | int | 10 |
| `plan_id` | int | 21734 |
| `will_charge` | bool | true |

### `TOKEN-CREATION-BREAK-TIME-BOOKING`
*6 rows in sample · 6 parameters*

**Sample value:**
```json
{
  "ymax_id": 777,
  "bike_name": "5100776",
  "latitude": 28.5639248,
  "longitude": 77.3335414,
  "start_time_diff": 36,
  "end_time_diff": 1836
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `ymax_id` | int | 777 |
| `bike_name` | string | 5100776 |
| `latitude` | float | 28.5639248 |
| `longitude` | float | 77.3335414 |
| `start_time_diff` | int | 36 |
| `end_time_diff` | int | 1836 |

### `YCT-CLOSE-YC-TOKEN`
*2 rows in sample · 9 parameters*

**Sample value:**
```json
{
  "user_id": 10387722,
  "reservation_id": 7929942,
  "response": {
    "is_updated": false
  },
  "payload": {
    "user_id": 10387722,
    "action": "close",
    "current_bike_name": 5035232
  },
  "bike_name": 5035232
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `user_id` | int | 10387722 |
| `reservation_id` | int | 7929942 |
| `response` | object |  |
| `response.is_updated` | bool | false |
| `payload` | object |  |
| `payload.user_id` | int | 10387722 |
| `payload.action` | string | close |
| `payload.current_bike_name` | int | 5035232 |
| `bike_name` | int | 5035232 |

### `YCT-CREATE-TOKEN`
*1 rows in sample · 3 parameters*

**Sample value:**
```json
{
  "source": "CREATE-TOKEN-FROM-ISSUE-WITH-VEHICLE",
  "payload": {
    "reservation_id": 7867402
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `source` | string | CREATE-TOKEN-FROM-ISSUE-WITH-VEHICLE |
| `payload` | object |  |
| `payload.reservation_id` | int | 7867402 |

### `YCT-SWAP-PROVIDED`
*1 rows in sample · 9 parameters*

**Sample value:**
```json
{
  "yuzen_request": {
    "reservation_id": 7884895,
    "request_type_id": 1,
    "token_id": 1537645,
    "yuzen_user_id": 9746911,
    "cust_user_id": 8115361
  },
  "source": "YUZEN",
  "action_id": 1,
  "action_desc": "Bike swap with Vehicle"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `yuzen_request` | object |  |
| `yuzen_request.reservation_id` | int | 7884895 |
| `yuzen_request.request_type_id` | int | 1 |
| `yuzen_request.token_id` | int | 1537645 |
| `yuzen_request.yuzen_user_id` | int | 9746911 |
| `yuzen_request.cust_user_id` | int | 8115361 |
| `source` | string | YUZEN |
| `action_id` | int | 1 |
| `action_desc` | string | Bike swap with Vehicle |

### `YCT-TOKEN-STATUS`
*213 rows in sample · 19 parameters*

**Sample value:**
```json
{
  "response": {
    "yz_id": 0,
    "yz_name": "",
    "user_id": 0,
    "token_id": 0,
    "action_id": 0,
    "token_number": 0,
    "token_type_id": 0,
    "token_status_id": 0,
    "expiry_at": 0,
    "checkin_enable": false,
    "pos_in_queue": 0
  },
  "source": "TOKEN-CHECK",
  "payload": {
    "latitude": 18.9682387,
    "longitude": 72.8235361,
    "reservation_id": 7140333,
    "user_id": 7609716,
    "status_scope": [
      "COMPLETED",
      "CANCELLED",
      "ACTIVE"
    ]
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `response` | object |  |
| `response.yz_id` | int | 0 |
| `response.yz_name` | string |  |
| `response.user_id` | int | 0 |
| `response.token_id` | int | 0 |
| `response.action_id` | int | 0 |
| `response.token_number` | int | 0 |
| `response.token_type_id` | int | 0 |
| `response.token_status_id` | int | 0 |
| `response.expiry_at` | int | 0 |
| `response.checkin_enable` | bool | false |
| `response.pos_in_queue` | int | 0 |
| `source` | string | TOKEN-CHECK |
| `payload` | object |  |
| `payload.latitude` | float | 18.9682387 |
| `payload.longitude` | float | 72.8235361 |
| `payload.reservation_id` | int | 7140333 |
| `payload.user_id` | int | 7609716 |
| `payload.status_scope` | array[3] | ["COMPLETED", "CANCELLED", "ACTIVE"] |

### `YCT-YC-CHECK-RESPONSE`
*9 rows in sample · 8 parameters*

**Sample value:**
```json
{
  "response": null,
  "source": "CREATE-TOKEN-FROM-CREATE-CHECKIN",
  "payload": {
    "reservation_id": 0,
    "latitude": 19.1135717,
    "longitude": 72.8376489,
    "token_yc_enabled": true,
    "billing_type_id": 1
  }
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `response` | null | null |
| `source` | string | CREATE-TOKEN-FROM-CREATE-CHECKIN |
| `payload` | object |  |
| `payload.reservation_id` | int | 0 |
| `payload.latitude` | float | 19.1135717 |
| `payload.longitude` | float | 72.8376489 |
| `payload.token_yc_enabled` | bool | true |
| `payload.billing_type_id` | int | 1 |


## YuMove / Partner

### `SB-YMAX-CANCEL`
*2 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "token_id": 56350375,
  "ymax_id": 957,
  "bike_name": "5083474",
  "latitude": 28.6174121,
  "longitude": 77.4216071
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350375 |
| `ymax_id` | int | 957 |
| `bike_name` | string | 5083474 |
| `latitude` | float | 28.6174121 |
| `longitude` | float | 77.4216071 |

### `SB-YMAX-CHECKIN`
*2 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "token_id": 56350502,
  "ymax_id": 274,
  "bike_name": "5084551",
  "latitude": 12.9811187,
  "longitude": 77.5966674
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350502 |
| `ymax_id` | int | 274 |
| `bike_name` | string | 5084551 |
| `latitude` | float | 12.9811187 |
| `longitude` | float | 77.5966674 |

### `SB-YMAX-CREATE`
*4 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "token_id": 56350506,
  "ymax_id": 647,
  "bike_name": "5098113",
  "latitude": 12.9695095,
  "longitude": 77.649243
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350506 |
| `ymax_id` | int | 647 |
| `bike_name` | string | 5098113 |
| `latitude` | float | 12.9695095 |
| `longitude` | float | 77.649243 |

### `SB-YMAX-SEAT-OPEN`
*1 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "token_id": 56350001,
  "ymax_id": 173,
  "bike_name": "5102240",
  "latitude": 12.9241492,
  "longitude": 77.6188345
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350001 |
| `ymax_id` | int | 173 |
| `bike_name` | string | 5102240 |
| `latitude` | float | 12.9241492 |
| `longitude` | float | 77.6188345 |

### `SB-YMAX-SWAP-CLOSE`
*3 rows in sample · 5 parameters*

**Sample value:**
```json
{
  "token_id": 56350426,
  "ymax_id": 897,
  "bike_name": "5096109",
  "latitude": 12.9797186,
  "longitude": 77.7540088
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `token_id` | int | 56350426 |
| `ymax_id` | int | 897 |
| `bike_name` | string | 5096109 |
| `latitude` | float | 12.9797186 |
| `longitude` | float | 77.7540088 |

### `ZOMATO_API_CALL_RES`
*1 rows in sample · 11 parameters*

**Sample value:**
```json
{
  "error": {
    "code": 200,
    "message": "OK",
    "error_code": "OK_1"
  },
  "valid": true,
  "fe_id": "FE6261585",
  "location": {
    "Latitude": 19.149272,
    "Longitude": 72.819983
  },
  "is_rider_mature": true,
  "company": "Zomato"
}
```
**Parameters:**

| Parameter | Type | Example |
|---|---|---|
| `error` | object |  |
| `error.code` | int | 200 |
| `error.message` | string | OK |
| `error.error_code` | string | OK_1 |
| `valid` | bool | true |
| `fe_id` | string | FE6261585 |
| `location` | object |  |
| `location.Latitude` | float | 19.149272 |
| `location.Longitude` | float | 72.819983 |
| `is_rider_mature` | bool | true |
| `company` | string | Zomato |
