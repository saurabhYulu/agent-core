# Yulu App — Event Log Reference

Reference for every distinct `event_name` recorded in the `yulu_log.event_logs` analytics table. These are client-side analytics events emitted by the Yulu mobile app (Indian EV micro-mobility — quick rides, rentals, battery swap, the YuMove delivery-partner platform, YuCharge tokens, payments, and KYC/onboarding).

## How this was generated

- **Source table:** `yulu_log.event_logs` (~649M rows; `created_dt` is a Unix epoch integer, not a datetime)
- **Window:** distinct event names from the last 2 days (2026-06-03 → 2026-06-04)
- **Query:**

```sql
SELECT DISTINCT event_name
FROM yulu_log.event_logs
WHERE created_dt >= UNIX_TIMESTAMP(DATE_SUB(CURDATE(), INTERVAL 2 DAY))
  AND created_dt <  UNIX_TIMESTAMP(CURDATE())
ORDER BY event_name;
```

- **Total distinct events:** 938 (including 1 empty-string event name)
- Purposes are **inferred** from naming conventions, not read from source code — treat as a best-effort interpretation to be cross-checked against app behaviour.

### Naming conventions

| Token | Meaning |
|-------|---------|
| `_CTA-BTN` | A call-to-action button was tapped |
| `_CTA-LIST`, `_HOR-LIST` | A list / horizontal-list item was interacted with |
| `-CLICK`, `-CLICKED` | An element was tapped |
| `-POPUP` | A popup / bottom-sheet was shown |
| `-STARTED`, `-SUCCESS`, `-FAILED` | Lifecycle / outcome states of an operation |
| `-INTENT`, `_OPEN_INTENT` | Screen opened / navigation intent fired |
| `BATTERY_SWAP`, `YUMA` | Battery-swap station hardware (YUMA SDK controls station doors/seats over BLE) |
| `BLE`, `BEACON` | Bluetooth bike unlock / lock |
| `SR`, `ASR` | Start Ride / Auto-Start-Ride |
| `OR` | On-Ride |
| `ER`, `ERD`, `END-RIDE` | End Ride |
| `RTL`, `RENTALS`, `LTR` | Rentals / Long-Term Rental |
| `QR` | QR scan |
| `LGN`, `OTP`, `KYC` | Login / OTP auth / identity verification |
| `YM`, `YUMOVE` | YuMove delivery-partner platform |
| `YC`, `YUCHARGE` | YuCharge tokens |
| `HS` | Home screen |
| `RD` | Ride detail |

## Categories

| Category | Event count |
|----------|-------------|
| [Rentals](#rentals) | 149 |
| [Battery Swap](#battery-swap) | 105 |
| [YuMove](#yumove) | 97 |
| [Onboarding/Auth](#onboardingauth) | 87 |
| [Home Screen](#home-screen) | 57 |
| [On Ride](#on-ride) | 54 |
| [Payments & Wallet](#payments-wallet) | 47 |
| [BLE/Beacon](#blebeacon) | 46 |
| [End Ride](#end-ride) | 38 |
| [Coupons & Offers](#coupons-offers) | 37 |
| [Help & Support](#help-support) | 33 |
| [Start Ride](#start-ride) | 30 |
| [Ride History](#ride-history) | 25 |
| [Refer & Earn](#refer-earn) | 22 |
| [YuCharge Tokens](#yucharge-tokens) | 22 |
| [Settings & Account](#settings-account) | 17 |
| [Permissions](#permissions) | 14 |
| [Profile](#profile) | 14 |
| [QR Scan](#qr-scan) | 14 |
| [KYC/Onboarding](#kyconboarding) | 12 |
| [App & System](#app-system) | 10 |
| [Localization](#localization) | 3 |
| [Miscellaneous](#miscellaneous) | 3 |
| [Yulu Zone](#yulu-zone) | 2 |

---

## Event details by category

### Rentals (149)

| Event Name | Purpose |
|------------|---------|
| `ACTUAL-EXTEND-PAUSE-CLICK` | Records the user tapping to extend or pause an active ride/rental session. |
| `LEASE-JOURNEY-BIKE-ATTACH-FAILED` | Records that attaching a bike to a lease journey failed. |
| `LEASE-JOURNEY-MY-VEHICLE-CLICK` | Records a tap on the my-vehicle option in the lease journey. |
| `LEASE-JOURNEY-NUDGE-POP-UP-NEED-HELP-CLICK` | Records a tap on the need-help option in a lease-journey nudge popup. |
| `LEASE-JOURNEY-STOP-FAILED` | Records that stopping/ending a lease journey failed. |
| `LEASE-JOURNEY-STOP-SUCCESS` | Records that stopping/ending a lease journey succeeded. |
| `LEASE-SUPPORT-CLICKED` | Records a tap on the support option within the lease flow. |
| `LM-END-PLAN-POPUP_END-PLAN_CTA-BTN` | Records a tap to confirm ending a plan in the lease-mobility end-plan popup. |
| `LM-HS_END-PLAN_CTA-BTN` | Records a tap on the end-plan button on the lease-mobility home screen. |
| `LTR-END-RIDE-SERVER-LOCK-FAILED` | Records that the server-side lock command during a long-term-rental end-ride failed. |
| `LTR-END-RIDE-SERVER-LOCK1` | Records the first server lock attempt while ending a long-term-rental ride. |
| `LTR-END-RIDE-SERVER-LOCK2` | Records the second (retry) server lock attempt while ending a long-term-rental ride. |
| `LTR-END-RIDE-START` | Marks the start of the end-ride flow for a long-term rental. |
| `LTR-END-SUBSC_CLOSE_CTA-BTN` | Fires when the user taps close/dismiss on the end-subscription screen. |
| `LTR-END-SUBSC_LTR-RATING` | Records the rating submitted when ending a long-term-rental subscription. |
| `LTR-END-SUBSC_SUBMIT_CTA-BTN` | Fires when the user taps submit to end their long-term-rental subscription. |
| `LTR-END-SUBSCRIPTION` | Records the end-subscription screen view or completion for a long-term rental. |
| `LTR-LIMIT-PER-DAY` | Records when the daily usage/distance limit for a long-term rental is reached or shown. |
| `RENTAL_GM_PLAN_PURCHASE_SUCCESS` | Records a successful purchase of a rental GM (monthly/GoMile) plan. |
| `RENTAL-BATTERY-SWAP-DIALOG` | Records the battery-swap dialog being shown within the rentals flow. |
| `RENTAL-HOME` | Records the rentals home screen being viewed/opened. |
| `RENTAL-LIMITING-DIALOG` | Records a usage-limiting dialog being shown in the rentals flow. |
| `RENTAL-TURN-TO-SWAP_CTA-BTN` | Records a tap on the turn-to-swap button in the rentals flow. |
| `RENTAL-TURN-TO-SWAP_POPUP` | Records the turn-to-swap popup being shown in the rentals flow. |
| `RENTALS_ACTIVE-TOKEN-NUDGE_CARD` | Records an active-token nudge card being shown on the rentals screen. |
| `RENTALS_ACTIVE-TOKEN-NUDGE_CTA-BTN` | Records a tap on the active-token nudge card's CTA button. |
| `RENTALS_BUY-MORE-KM-CLOSE_CTA_BTN` | Records a tap closing the buy-more-km dialog on the rentals screen. |
| `RENTALS_BUY-MORE-KM-CONTINUE_CTA-BTN` | Records a tap on continue in the buy-more-km flow on the rentals screen. |
| `RENTALS_BUY-MORE-KM-DEC_CTA-BTN` | Records a tap decrementing the km quantity in the buy-more-km flow. |
| `RENTALS_BUY-MORE-KM-INC_CTA-BTN` | Records a tap incrementing the km quantity in the buy-more-km flow. |
| `RENTALS_EXCEEDED-KM_POPUP` | Records a popup shown when the user has exceeded their rental km allowance. |
| `RENTALS_Home_CTA-BTN` | Records a tap on the home button on the rentals screen. |
| `RENTALS_KM-BUY-MORE_CTA_BTN` | Records a tap on the buy-more-km button on the rentals screen. |
| `RENTALS_KM-TOOLTIP-CLOSE_CTA_BTN` | Records a tap closing the km-usage tooltip on the rentals screen. |
| `RENTALS_KM-USAGE_CARD` | Records the km-usage card being shown on the rentals screen. |
| `RENTALS_LOW-BATTERY-ALERT` | Records a low-battery alert being shown during a rental. |
| `RENTALS_LOW-BATTERY-ALERT_DIR_CTA-BTN` | Records a tap on the directions button in the rentals low-battery alert. |
| `RENTALS_MAX-STN-POPUP` | Records a popup shown when the user reaches the maximum swap-station limit. |
| `RENTALS_MAX-STN-POPUP_CHECK-IN_CTA-BTN` | Records a tap on the check-in button in the max-station popup. |
| `RENTALS_MAX-STN-POPUP_CLOSE-BTN` | Records a tap closing the max-station popup. |
| `RENTALS_MAX-STN-POPUP_DIR_INFOTIP_CTA-BTN` | Records a tap on the directions infotip in the max-station popup. |
| `RENTALS_MAX-STN-POPUP_GET_TOKEN_CTA-BTN` | Records a tap on the get-token button in the max-station popup. |
| `RENTALS_MAX-STN-POPUP_GET-TOKEN_CTA-BTN` | Records a tap on the get-token button (variant) in the max-station popup. |
| `RENTALS_MAX-STN-POPUP_TOKEN_CANCEL_CTA-BTN` | Records a tap cancelling token retrieval in the max-station popup. |
| `RENTALS_MAX-STN-POPUP_TURN_TO_SWAP_CTA-BTN` | Records a tap on the turn-to-swap button in the max-station popup. |
| `RENTALS_MENU_CTA-BTN` | Records a tap on the menu button on the rentals screen. |
| `RENTALS_MONEY_CTA-BTN` | Records a tap on the money/wallet button on the rentals screen. |
| `RENTALS_MY-VEHICLE_CARD` | Records the my-vehicle card being shown on the rentals screen. |
| `RENTALS_SUPPORT_CTA-BTN` | Records a tap on the support button on the rentals screen. |
| `RENTALS_VEHICLE_SWAP_FLOW_START` | Records the start of the vehicle-swap flow within rentals. |
| `RENTALS_ZONE_CTA-BTN` | Records a tap on the zone button on the rentals screen. |
| `RENTALS-CPS_PLAN-DUR-DEC_CTA-BTN` | Records a tap decrementing the plan duration on the rentals custom-plan selector. |
| `RENTALS-CPS_PLAN-DUR-INC_CTA-BTN` | Records a tap incrementing the plan duration on the rentals custom-plan selector. |
| `RENTALS-CPS_PLAN-DUR-SLIDER_CTA-BTN` | Records the user adjusting the plan-duration slider on the rentals custom-plan selector. |
| `RENTALS-DT` | Records the rentals detail/dashboard screen being viewed/opened. |
| `RENTALS-DT_CONNECT_CTA-BTN` | Records a tap on the connect button on the rentals detail screen. |
| `RENTALS-DT_HELP_CTA-BTN` | Records a tap on the help button on the rentals detail screen. |
| `RENTALS-DT_LOCK_CTA-BTN` | Records a tap on the lock button on the rentals detail screen. |
| `RENTALS-DT_SWAP-BATTERY_CTA-BTN` | Records tapping the swap-battery call-to-action button on the rental detail screen. |
| `RENTALS-DT_UNLOCK_CTA-BTN` | Records tapping the unlock call-to-action button on the rental detail screen. |
| `RENTALS-HISTORY-USAGE` | Records viewing the rental usage history screen. |
| `RENTALS-MAX-STN-POPUP_CLOSE-BTN` | Records closing the max-station-reached popup in rentals. |
| `RENTALS-MAX-STN-POPUP_DIR_INFOTIP_CTA-BTN` | Records tapping the directions info-tip CTA on the max-station popup. |
| `RENTALS-MAX-STN-POPUP_TOKEN_CANCEL_CTA-BTN` | Records tapping the token cancel CTA on the max-station popup. |
| `RENTALS-ONBOARDING-HOME` | Records viewing the rentals onboarding home screen. |
| `RENTALS-ONBOARDING-LANGUAGE` | Records the language-selection step of rentals onboarding. |
| `RENTALS-ONBOARDING-STORIES` | Records viewing the onboarding stories during rentals onboarding. |
| `RENTALS-PLAN-SELECT` | Records selecting a rental plan. |
| `RENTALS-PS_ADD-COMPANY_CTA` | Records tapping the add-company CTA on the rentals plan-selection screen. |
| `RENTALS-PS_BACK_CTA-BTN` | Records tapping back on the rentals plan-selection screen. |
| `RENTALS-PS_CONT_CTA-BTN` | Records tapping continue on the rentals plan-selection screen. |
| `RENTALS-PS_GOT-IT_CTA-BTN` | Records tapping the got-it CTA on the rentals plan-selection screen. |
| `RENTALS-PS_PLAN-SCROLL-HOR-LIST` | Records horizontal scrolling through plans on the plan-selection screen. |
| `RENTALS-PS_POLICY-DETAILS_CTA-BTN` | Records tapping the policy-details CTA on the plan-selection screen. |
| `RENTALS-PS_SELECT-DURATION_CTA-BTN` | Records selecting a plan duration on the plan-selection screen. |
| `RENTALS-PS_SELECT-PLAN_CTA-CARD` | Records selecting a plan card on the plan-selection screen. |
| `RENTALS-PS_SELECT-VEHICLE_CTA-BTN` | Records selecting a vehicle on the plan-selection screen. |
| `RENTALS-PS_VIEW-HISTORY_CTA-BTN` | Records tapping view-history on the plan-selection screen. |
| `RENTALS-PURCHASE-HISTORY` | Records viewing the rentals purchase history screen. |
| `RENTALS-SERVICE-CLOSED` | Records display of the rentals service-closed state. |
| `RENTALS-SERVICE-CLOSED_GOT-IT_CTA-BTN` | Records tapping got-it on the rentals service-closed screen. |
| `RENTALS-SERVICE-CLOSED_VIEW-PLANS_CTA-BTN` | Records tapping view-plans on the rentals service-closed screen. |
| `RTL-BOOK_BACK_CTA-BTN` | Records tapping back on the rental booking screen. |
| `RTL-BSD_LANGUAGE_SELECT` | Records language selection on the rentals bottom-sheet dialog. |
| `RTL-BSD_SECOND_CTA-BTN` | Records tapping the second CTA on the rentals bottom-sheet dialog. |
| `RTL-EXTEND-PLAN-PAGE-NUDGE_CTA-BTN` | Records tapping the extend-plan nudge CTA on the rentals extend-plan page. |
| `RTL-HS_BACK_CTA-BTN` | Records tapping back on the rentals home screen. |
| `RTL-HS_BATTERY-SWAP-FEEDBACK_SHOWN` | Records that battery-swap feedback was shown on the rentals home screen. |
| `RTL-HS_BIKE-ATTACH-FAILED_API` | Records that the bike-attach API call failed on the rentals home screen. |
| `RTL-HS_BIKE-ATTACH-START_API` | Records that the bike-attach API call started on the rentals home screen. |
| `RTL-HS_BIKE-ATTACH-SUCCESS_API` | Records that the bike-attach API call succeeded on the rentals home screen. |
| `RTL-HS_BIKE-DETAILS_HOR-LIST` | Records interaction with the bike-details horizontal list on the rentals home screen. |
| `RTL-HS_BIKE-DETAILS-TO-ATTACH-FAILED_API` | Records that the bike-details-to-attach API call failed on the rentals home screen. |
| `RTL-HS_EMPTY-ZONE_CTA-BTN` | Records tapping the empty-zone CTA on the rentals home screen. |
| `RTL-HS_EMPTY-ZONE-CLOSE_CTA-BTN` | Records closing the empty-zone prompt on the rentals home screen. |
| `RTL-HS_EXTEND-PLAN_CTA-BTN` | Records tapping extend-plan on the rentals home screen. |
| `RTL-HS_EXTEND-PLAN-NUDGE_CTA-BTN` | Records tapping the extend-plan nudge CTA on the rentals home screen. |
| `RTL-HS_FLOATING-SWAP_CTA` | Records tapping the floating battery-swap CTA on the rentals home screen. |
| `RTL-HS_IN-APP-NOTIFICATION_CTA-BTN` | Records tapping an in-app notification CTA on the rentals home screen. |
| `RTL-HS_LOCATE_CTA-BTN` | Records tapping the locate-vehicle CTA on the rentals home screen. |
| `RTL-HS_LOCK_CTA-BTN` | Records tapping the lock CTA on the rentals home screen. |
| `RTL-HS_NAVIGATE-TO-VEHICLE_TOOLTIP` | Records display of the navigate-to-vehicle tooltip on the rentals home screen. |
| `RTL-HS_NAVIGATE-TO-ZONE_TOOLTIP` | Records display of the navigate-to-zone tooltip on the rentals home screen. |
| `RTL-HS_NUDGE-POP-UP_API` | Records the nudge popup API call on the rentals home screen. |
| `RTL-HS_NUDGE-POP-UP-FIRST_CTA-BTN` | Records tapping the first CTA on the rentals home-screen nudge popup. |
| `RTL-HS_NUDGE-POP-UP-LANGUAGE_SELECT` | Records language selection on the rentals home-screen nudge popup. |
| `RTL-HS_NUDGE-POP-UP-NEED-HELP_CTA-BTN` | Records tapping need-help on the rentals home-screen nudge popup. |
| `RTL-HS_NUDGE-POP-UP-SECOND_CTA-BTN` | Records tapping the second CTA on the rentals home-screen nudge popup. |
| `RTL-HS_RECOMMENDED-SWAP_CTA-BTN` | Records tapping the recommended-swap CTA on the rentals home screen. |
| `RTL-HS_RIDE-START-FAILED_API` | Records that the ride-start API call failed on the rentals home screen. |
| `RTL-HS_RIDE-START-SUCCESS_API` | Records that the ride-start API call succeeded on the rentals home screen. |
| `RTL-HS_UNLOCK_CTA-BTN` | Records tapping the unlock CTA on the rentals home screen. |
| `RTL-HS_UNLOCK_TO-BIKE-ATTACH_CTA-BTN` | Records tapping the unlock-to-bike-attach CTA on the rentals home screen. |
| `RTL-HS_UNLOCK-TO-BIKE-ATTACH_CTA-BTN` | Records tapping the unlock-to-bike-attach CTA (variant) on the rentals home screen. |
| `RTL-HS_VEHICLE-INFO-CLOSE_CTA-BTN` | Records closing the vehicle-info panel on the rentals home screen. |
| `RTL-HS_YC-PHOTO-LANDSCAPE-ISSUE` | Records a YuCharge photo landscape-orientation issue on the rentals home screen. |
| `RTL-HS_YZ-BIKE-DETAILS_HOR-LIST` | Records interaction with the YuZone bike-details horizontal list on the rentals home screen. |
| `RTL-INVOICE_RD-INFO_CTA-BTN` | Records a tap on the ride-info CTA button within the rental invoice/ride-detail screen. |
| `RTL-INVOICE_RD-INFO-GOT-IT_CTA-BTN` | Records a tap on the "Got it" button on the rental invoice ride-info dialog. |
| `RTL-LD_LANGUAGE_SELECT` | Records selecting a language on the rental landing/loading screen. |
| `RTL-LD_SECOND_CTA-BTN` | Records a tap on the secondary CTA button on the rental landing screen. |
| `RTL-MENU_CANCEL-RTL-PLAN_CTA-BTN` | Records a tap to cancel an active rental plan from the rental menu. |
| `RTL-MENU_SWAP_CTA-BTN` | Records a tap on the battery-swap action from the rental menu. |
| `RTL-ONBD-HOME_PLAY-STORIES_CTA-BTN` | Records a tap to play onboarding stories on the rental onboarding home screen. |
| `RTL-ONBD-HOME_RENT-NOW_CTA-BTN` | Records a tap on "Rent Now" on the rental onboarding home screen. |
| `RTL-ONBD-HOME_ZONE-FILTER_CTA-BTN` | Records a tap on the zone filter control on the rental onboarding home screen. |
| `RTL-ONBD-HOME_ZONE-ZONE_PLUS_CTA-BTN` | Records a tap on the zone "plus"/expand control on the rental onboarding home screen. |
| `RTL-ONBD-HOME-POPUP_BIKE-DETAILS_HOR-LIST` | Records interaction with a bike-details item in the horizontal list of the rental onboarding home popup. |
| `RTL-ONBD-LANG_CANCEL_CTA-BTN` | Records a tap to cancel the language selection on the rental onboarding language screen. |
| `RTL-ONBD-LANG_LANGUAGE_CTA-LIST` | Records selecting a language list item on the rental onboarding language screen. |
| `RTL-ONBD-STORIES_CANCEL_CTA-BTN` | Records a tap to cancel/close the rental onboarding stories. |
| `RTL-ONBD-STORIES_LANGUAGE_CTA-BTN` | Records a tap on the language control within the rental onboarding stories. |
| `RTL-ONBD-STORIES_MUTE_CTA-BTN` | Records a tap to mute/unmute audio within the rental onboarding stories. |
| `RTL-ONBD-STORIES_NEXT-PAGE_CTA` | Records advancing to the next page of the rental onboarding stories. |
| `RTL-ONBD-STORIES_PREV-PAGE_CTA` | Records going back to the previous page of the rental onboarding stories. |
| `RTL-PURCH-HIS_VIEW-DETAILS_CTA-BTN` | Records a tap on "View Details" in the rental purchase history screen. |
| `RTL-YID_INFO_CTA-BTN` | Records a tap on the info CTA button on the rental Yulu-ID (YID) screen. |
| `RTL–TRAFFIC-WARNING-DIALOG` | Records display of the traffic-warning dialog during a rental. |
| `SWAP-VEHICLE-POPUP` | Records the swap-vehicle popup being shown to the user. |
| `SWAP-VEHICLE-POPUP_BIKE-DETAILS_HOR-LIST` | Records interaction with a bike detail item in the swap-vehicle popup list. |
| `SWAP-VEHICLE-POPUP_LOCATE-VEHICLE_CTA-BTN` | Records the user tapping locate vehicle in the swap-vehicle popup. |
| `SWAP-VEHICLE-POPUP_SWAP-VEHICLE_CTA-BTN` | Records the user confirming a vehicle swap in the popup. |
| `SWAP-VEHICLE-POPUP_YULU-ZONE_CTA-BTN` | Records the user tapping the Yulu Zone option in the swap-vehicle popup. |
| `VEHICLE-FAULT-SWAP_CANCEL_CTA-BTN` | Records the user cancelling a faulty-vehicle swap flow. |
| `VEHICLE-FAULT-SWAP_CANCEL-CTA-BTN` | Records the user cancelling a faulty-vehicle swap (variant naming). |
| `VEHICLE-FAULT-SWAP_CONTINUE-CTA-BTN` | Records the user continuing the faulty-vehicle swap flow. |
| `VEHICLE-FAULT-SWAP_FEEDBACK-TAGS_CTA-BTN` | Records the user selecting feedback tags describing the vehicle fault. |
| `VEHICLE-FAULT-SWAP_VEHICLE-SWAP_CARD` | Records the user interacting with the vehicle-swap card in the fault flow. |
| `VEHICLE-FAULT-SWAP-POPUP` | Records the faulty-vehicle swap popup being shown. |

### Battery Swap (105)

| Event Name | Purpose |
|------------|---------|
| `BATTERY_SWAP_BLE_POWER_OFF_SUCCESS` | Records successful BLE command to power off the battery-swap station hardware. |
| `BATTERY_SWAP_BLE_SEAT_CLOSE_SUCCESS` | Records successful BLE command to close the station seat/door. |
| `BATTERY_SWAP_BLE_SEAT_OPEN_SUCCESS` | Records successful BLE command to open the station seat/door. |
| `BATTERY_SWAP_HELP_BUTTON_CLICKED` | Records the user tapping the Help button on the battery-swap screen. |
| `BATTERY_SWAP_RATING` | Records a battery-swap experience rating being shown or submitted. |
| `BATTERY_SWAP-BLE-POWER-OFF-STARTED` | Records the start of the BLE power-off command to the station hardware. |
| `BATTERY_SWAP-BLE-SEAT-CLOSE-STARTED` | Records the start of the BLE seat-close command to the station. |
| `BATTERY_SWAP-BLE-SEAT-OPEN-STARTED` | Records the start of the BLE seat-open command to the station. |
| `BATTERY_SWAP-YUMA_SDK_NO_PERIFERAL_FOUND` | Records the YUMA SDK failing to find any BLE peripheral (station) to connect to. |
| `BATTERY-SWAP-AFTER-YUMA-SDK-INIT` | Records the state immediately after the YUMA SDK has finished initializing. |
| `BATTERY-SWAP-AFTER-YUMA-SUBMIT-SUCCESS` | Records the state after a successful YUMA SDK submit operation. |
| `BATTERY-SWAP-API-BUTTON-ACTION-NOT-AVAILABLE` | Records that the API returned no available action for a tapped button. |
| `BATTERY-SWAP-API-CAN-CLOSE-SEAT-PROCESS-FAILED` | Records failure of the API check determining whether the seat-close process can proceed. |
| `BATTERY-SWAP-API-CAN-CLOSE-SEAT-PROCESS-SUCCESS` | Records success of the API check confirming the seat-close process can proceed. |
| `BATTERY-SWAP-API-CAN-OPEN-QR-CODE-SCAN-SCREEN-FAILED` | Records API failure when checking if the QR-scan screen can be opened. |
| `BATTERY-SWAP-API-CAN-OPEN-QR-CODE-SCAN-SCREEN-SUCCESS` | Records API success confirming the QR-scan screen can be opened. |
| `BATTERY-SWAP-API-CLOSE-SEAT-PROCESS-SUCCESS` | Records successful API call to complete the seat-close process. |
| `BATTERY-SWAP-API-CLOSE-TOKEN-FAILED` | Records failure of the API call to close the swap session token. |
| `BATTERY-SWAP-API-CLOSE-TOKEN-SUCCESS` | Records success of the API call to close the swap session token. |
| `BATTERY-SWAP-API-FEEDBACK-FAILED` | Records failure of the API call submitting battery-swap feedback. |
| `BATTERY-SWAP-API-FEEDBACK-SUCCESS` | Records success of the API call submitting battery-swap feedback. |
| `BATTERY-SWAP-API-GET-NEXT-API-FAILED` | Records failure of the API call fetching the next step in the swap flow. |
| `BATTERY-SWAP-API-GET-NEXT-API-SUCCESS` | Records success of the API call fetching the next step in the swap flow. |
| `BATTERY-SWAP-API-POPUP-BUTTON-ACTION-NOT-AVAILABLE` | Records that the API returned no available action for a popup button tap. |
| `BATTERY-SWAP-API-PROCESS-DATA-NOT-AVAILABLE` | Records that expected process data was missing from the API response. |
| `BATTERY-SWAP-API-SWAP-REQUEST-CANCELLED` | Records that a battery-swap request was cancelled via the API. |
| `BATTERY-SWAP-API-SWAP-REQUEST-CREATED` | Records that a battery-swap request was successfully created via the API. |
| `BATTERY-SWAP-API-SWAP-REQUEST-FAILED` | Records that creating a battery-swap request via the API failed. |
| `BATTERY-SWAP-API-UPDATE-DIY-STATUS-FAILED` | Records failure of the API call updating the DIY swap status. |
| `BATTERY-SWAP-API-UPDATE-DIY-STATUS-SUCCESS` | Records success of the API call updating the DIY swap status. |
| `BATTERY-SWAP-BACK-BUTTON-CLICKED` | Records the user tapping the back button on a battery-swap screen. |
| `BATTERY-SWAP-BEACON-NOT-ENABLED` | Records that beacon/bluetooth scanning was not enabled when needed for the swap. |
| `BATTERY-SWAP-BEACON-SCAN-FAILED` | Records failure of the beacon scan to detect the station. |
| `BATTERY-SWAP-BEACON-SCAN-FINISHED` | Records the beacon scan completing its cycle. |
| `BATTERY-SWAP-BEACON-SCAN-INITIATED` | Records the beacon scan being initiated for station discovery. |
| `BATTERY-SWAP-BEACON-SCAN-STARTED` | Records the beacon scan actually starting. |
| `BATTERY-SWAP-BEACON-SCAN-SUCCESS` | Records the beacon scan successfully detecting the station. |
| `BATTERY-SWAP-BLE-BLUETOOTH-DISABLED` | Records that Bluetooth was found disabled during the swap flow. |
| `BATTERY-SWAP-BLE-BLUETOOTH-ENABLED` | Records that Bluetooth was found enabled during the swap flow. |
| `BATTERY-SWAP-BLE-BLUETOOTH-IS-OFF` | Records detection that Bluetooth is off, blocking the BLE swap flow. |
| `BATTERY-SWAP-BLE-BMS-INFO-COMMAND-FAILED` | Records failure of the BLE command to read battery management system (BMS) info. |
| `BATTERY-SWAP-BLE-POWER-OFF-FAILED` | Records failure of the BLE power-off command to the station hardware. |
| `BATTERY-SWAP-BLE-POWER-OFF-STARTED` | Records the start of the BLE power-off command to the station hardware. |
| `BATTERY-SWAP-BLE-POWER-OFF-SUCCESS` | Records success of the BLE power-off command to the station hardware. |
| `BATTERY-SWAP-BLE-POWER-ON-FAILED` | Records failure of the BLE power-on command to the station hardware. |
| `BATTERY-SWAP-BLE-POWER-ON-STARTED` | Records the start of the BLE power-on command to the station hardware. |
| `BATTERY-SWAP-BLE-POWER-ON-SUCCESS` | Records success of the BLE power-on command to the station hardware. |
| `BATTERY-SWAP-BLE-SEAT-CLOSE-FAILED` | Records failure of the BLE seat-close command to the station. |
| `BATTERY-SWAP-BLE-SEAT-CLOSE-STARTED` | Records the start of the BLE seat-close command to the station. |
| `BATTERY-SWAP-BLE-SEAT-CLOSE-SUCCESS` | Records success of the BLE seat-close command to the station. |
| `BATTERY-SWAP-BLE-SEAT-OPEN-FAILED` | Records failure of the BLE seat-open command to the station. |
| `BATTERY-SWAP-BLE-SEAT-OPEN-STARTED` | Records the start of the BLE seat-open command to the station. |
| `BATTERY-SWAP-BLE-SEAT-OPEN-SUCCESS` | Records success of the BLE seat-open command to the station. |
| `BATTERY-SWAP-BLE-STATUS-COMMAND-FAILED` | Records failure of the BLE command to query station status. |
| `BATTERY-SWAP-BOTTOM-SHEET-CTA-CLICKED` | Records the user tapping the CTA in the battery-swap bottom sheet. |
| `BATTERY-SWAP-CONTINUE-BUTTON-CLICKED` | Records the user tapping the Continue button in the swap flow. |
| `BATTERY-SWAP-DIY-DISCONNECTION-CASE-ON-EXCHANGE-BATTERY` | Records a BLE disconnection occurring during the DIY exchange-battery step. |
| `BATTERY-SWAP-DIY-EXCHANGE-BATTERY` | Records the DIY exchange-battery step being performed. |
| `BATTERY-SWAP-DIY-EXCHANGE-BATTERY-COMPUTE-DIFF` | Records computation of the battery charge difference during the DIY exchange. |
| `BATTERY-SWAP-FEEDBACK-DETAILS-BACK-BUTTON-CLICKED` | Records the user tapping back on the feedback details screen. |
| `BATTERY-SWAP-FEEDBACK-DISMISS-BUTTON-CLICKED` | Records the user dismissing the battery-swap feedback prompt. |
| `BATTERY-SWAP-FEEDBACK-SUBMIT-BUTTON-CLICKED` | Records the user submitting battery-swap feedback. |
| `BATTERY-SWAP-FLOW-CLOSED` | Records the battery-swap flow being closed/exited. |
| `BATTERY-SWAP-FLOW-INITIAL-REQUEST` | Records the initial request that begins the battery-swap flow. |
| `BATTERY-SWAP-FLOW-UNKNOWN-ERROR` | Records an unclassified error occurring in the battery-swap flow. |
| `BATTERY-SWAP-HELP-BUTTON-CLICKED` | Records the user tapping the Help button on the battery-swap screen. |
| `BATTERY-SWAP-INTRO-POPUP` | Records the battery-swap intro/onboarding popup being shown. |
| `BATTERY-SWAP-INTRO-POPUP_GOT-IT_CTA-BTN` | Records the user tapping Got It on the battery-swap intro popup. |
| `BATTERY-SWAP-LEASE-DATA-NOT-AVAILABLE` | Records that lease/subscription data needed for the swap was unavailable. |
| `BATTERY-SWAP-OPEN-SEAT` | Records the seat/door open action being triggered in the swap flow. |
| `BATTERY-SWAP-OPEN-SEAT-FROM-POP-UP` | Records the seat-open action triggered from a popup prompt. |
| `BATTERY-SWAP-OPEN-SEAT-TIMER-CANCELLED` | Records the seat-open countdown timer being cancelled. |
| `BATTERY-SWAP-POP-UP-SHOWN` | Records a battery-swap popup being displayed to the user. |
| `BATTERY-SWAP-QR-CODE-SCAN-CANCELLED` | Records the user cancelling the QR-code scan in the swap flow. |
| `BATTERY-SWAP-QR-CODE-SCANNED` | Records a station QR code being successfully scanned. |
| `BATTERY-SWAP-SCREEN-CREATED` | Records the battery-swap screen being created/opened. |
| `BATTERY-SWAP-SCREEN-DESTROYED` | Records the battery-swap screen being destroyed/closed. |
| `BATTERY-SWAP-YUMA-SDK-CONFIG-SET` | Records the YUMA SDK configuration being set/applied. |
| `BATTERY-SWAP-YUMA-SDK-DB-DOOR-ALREADY-NOT-OPEN` | Records the SDK finding the station door already in a not-open state. |
| `BATTERY-SWAP-YUMA-SDK-DB-DOOR-ALREADY-OPEN` | Records the SDK finding the station door already open. |
| `BATTERY-SWAP-YUMA-SDK-DB-DOOR-CHECK` | Records the SDK performing a station door-state check. |
| `BATTERY-SWAP-YUMA-SDK-DIY-FLOW-INITIATED` | Records the YUMA SDK DIY swap flow being initiated. |
| `BATTERY-SWAP-YUMA-SDK-ERROR` | Records a generic YUMA SDK error during the swap. |
| `BATTERY-SWAP-YUMA-SDK-ERROR-NETWORK-ERROR` | Records a YUMA SDK network error during the swap. |
| `BATTERY-SWAP-YUMA-SDK-ERROR-SYSTEM-SYNC-FAILED-EXCHANGE` | Records a YUMA SDK system-sync failure during the battery exchange step. |
| `BATTERY-SWAP-YUMA-SDK-FLOW-COMPLETE` | Records the YUMA SDK swap flow completing successfully. |
| `BATTERY-SWAP-YUMA-SDK-INIT-CALLED` | Records that initialization of the YUMA station SDK was invoked, triggered when a battery swap session begins. |
| `BATTERY-SWAP-YUMA-SDK-INIT-SUCCESS` | Records successful initialization of the YUMA station SDK, fired when the BLE handshake with the station completes. |
| `BATTERY-SWAP-YUMA-SDK-RESPONSE-STATE` | Captures the response/state returned by the YUMA SDK during a swap, logged when the station reports its current status. |
| `BATTERY-SWAP-YUMA-SDK-SUBMIT-SUCCESS` | Records that a swap command was successfully submitted to the YUMA station SDK. |
| `BATTERY-SWAP-YUMA-SDK-SYNC-DIFFERENCE` | Logs a detected sync discrepancy between app state and YUMA station state during a swap. |
| `BATTERY-SWAP-YUMA-SDK-SYNC-DIFFERENCE-BATTERY-COUNT-MATCHED` | Records a sync check where the battery count from the station matched the expected count. |
| `BATTERY-SWAP-YUMA-SDK-SYNC-DIFFERENCE-BATTERY-COUNT-MISMATCHED` | Records a sync check where the battery count from the station did not match the expected count. |
| `BATTERY-SWAP-YUMA-SDK-UNKNOWN-RESPONSE` | Logs an unrecognized/unknown response received from the YUMA station SDK. |
| `BS-POPUP_CTA-BTN` | Records a tap on the CTA button within a battery swap popup. |
| `RENTALS_BATTERY-SWAP_BTN` | Records a tap on the battery-swap button on the rentals screen. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-ACCESS-TYPE-FAILED` | Records a YUMA SDK error when the station access-type check fails during battery swap. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-CONNECTION-FAILED` | Records a YUMA SDK error when the BLE connection to the swap station fails. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-DISCONNECTED` | Records a YUMA SDK error when the station BLE link disconnects during a swap. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-NETWORK-ERROR` | Records a YUMA SDK network error during a battery swap operation. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-QUICK-SCANNING-FAILED` | Records a YUMA SDK error when quick scanning of the swap station fails. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-SUBMIT-FAILED` | Records a YUMA SDK error when submitting the swap request fails. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-SWAP-UNAVAILABLE` | Records a YUMA SDK error when the swap service is unavailable at the station. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-SYSTEM-SYNC-FAILED_EXCHANGE` | Records a YUMA SDK error when system sync fails during the battery exchange step. |
| `YUMA_SDK_BATTERY-SWAP-YUMA-SDK-ERROR-SYSTEM-SYNC-FAILED_SCAN` | Records a YUMA SDK error when system sync fails during the station scan step. |

### YuMove (97)

| Event Name | Purpose |
|------------|---------|
| `LOGISTICS_COMPLETE_SCREEN` | Records display of the logistics-complete screen in the YuMove delivery flow. |
| `LOGISTICS_HOME_OPEN_INTENT` | Records the open/navigation intent for the logistics home screen. |
| `WYNN-HOME-SCREEN` | Records the Wynn delivery-partner home screen being shown. |
| `WYNN-HS_GET-HELP_CTA-BTN` | Records the user tapping get help on the Wynn home screen. |
| `WYNN-HS_LOCK_CTA-BTN` | Records the user tapping lock on the Wynn home screen. |
| `WYNN-HS_OPEN-SEAT_CTA-BTN` | Records the user tapping open seat on the Wynn home screen. |
| `WYNN-HS_SWAP-BATTERY_CTA-BTN` | Records the user tapping swap battery on the Wynn home screen. |
| `WYNN-HS_UNLOCK_CTA-BTN` | Records the user tapping unlock on the Wynn home screen. |
| `WYNN-KEY-SHARING_KEY_TOGGLE` | Records the user toggling key-sharing access on the Wynn platform. |
| `WYNN-ORDER-DETAILS` | Records the Wynn order details screen being viewed. |
| `WYNN-SELECT-BIKE-POPUP_SELECT_CTA-BTN` | Records the user selecting a bike in the Wynn select-bike popup. |
| `WYNN-TURN-TO-SWAP_CTA-BTN` | Records the user tapping turn-to-swap in the Wynn battery swap flow. |
| `WYNN-TURN-TO-SWAP_POPUP` | Records the turn-to-swap popup being shown in the Wynn flow. |
| `WYNN-WEB-SCREEN` | Records a Wynn web/embedded screen being shown. |
| `YM-HS_ADD-MONEY_CTA-BTN` | Records the YuMove partner tapping add money on the home screen. |
| `YM-HS_BACK_CTA-BTN` | Records the YuMove partner tapping back on the home screen. |
| `YM-HS_ECASH-VIEW-ALL_CTA-BTN` | Records the YuMove partner tapping view all on the eCash section of the home screen. |
| `YM-HS_PAY_SD_CTA_BTN` | Records a tap on the pay/security-deposit CTA button on the YuMove home screen. |
| `YM-HS_PAY-SD_CTA-BTN` | Records a tap on the pay security-deposit CTA button on the YuMove home screen (kebab-case variant). |
| `YM-HS_REFUND_DETAILS_CTA_BTN` | Records a tap on the refund details CTA button on the YuMove home screen. |
| `YM-HS_REFUND_RETRY_CTA_BTN` | Records a tap on the refund retry CTA button on the YuMove home screen. |
| `YM-HS_REFUND-RETRY_CTA-BTN` | Records a tap on the refund retry CTA button on the YuMove home screen (kebab-case variant). |
| `YM-HS_REQUEST-REFUND_CTA-BTN` | Records a tap on the request-refund CTA button on the YuMove home screen. |
| `YM-HS_SD-REFUND-DETAILS_CTA-BTN` | Records a tap on the security-deposit refund details CTA button on the YuMove home screen. |
| `YM-HS_SP-VIEW-ALL_CTA-BTN` | Records a tap on the "view all" CTA for service packs/special offers on the YuMove home screen. |
| `YM-HS_TXN-HIST_CTA-BTN` | Records a tap on the transaction history CTA button on the YuMove home screen. |
| `YM-WALLET_ADD-FIFTY_CTA-BTN` | Records a tap on the "add ₹50" CTA button in the YuMove wallet. |
| `YM-WALLET_ADD-HUNDRED_CTA-BTN` | Records a tap on the "add ₹100" CTA button in the YuMove wallet. |
| `YM-WALLET_ADD-TWO-HUNDRED_CTA-BTN` | Records a tap on the "add ₹200" CTA button in the YuMove wallet. |
| `YM-WALLET_BACK_CTA-BTN` | Records a tap on the back CTA button on the YuMove wallet screen. |
| `YM-WALLET_RECOMM-PACK-PAY-NOW_CTA-BTN` | Records a tap on the "pay now" CTA for a recommended pack in the YuMove wallet. |
| `YM-WALLET_SAVER-KNOW-MORE_CTA-BTN` | Records a tap on the "know more" CTA for a saver pack in the YuMove wallet. |
| `YM-WALLET_VIEW-ALL-PACKS_CTA-BTN` | Records a tap on the "view all packs" CTA button in the YuMove wallet. |
| `YUMOVE_CALL_CTA_BTN` | Records a tap on the call CTA button (e.g. to contact customer or support) in YuMove. |
| `YUMOVE_EARN_CLICK` | Records a tap on the earnings/earn entry point in YuMove. |
| `YUMOVE_EARNING_HISTORY_PAGE_VISIT` | Records a visit to the YuMove earnings history page. |
| `YUMOVE_EARNING_PAGE_VISIT` | Records a visit to the YuMove earnings page. |
| `YUMOVE_FORWARD_ORDER_ACCEPT_SCREEN` | Records display of the forward-order accept screen in YuMove. |
| `YUMOVE_FORWARD_ORDER_ALLOCATION_REQUEST` | Records a forward-order allocation request sent to the delivery partner. |
| `YUMOVE_FORWARD_ORDER_AUTO_ACCEPTED` | Records a forward order being auto-accepted on the partner's behalf. |
| `YUMOVE_GENERAL_OVERLAY` | Records display of a general informational overlay in YuMove. |
| `YUMOVE_HOME_VISIT` | Records a visit to the YuMove home screen. |
| `YUMOVE_HOTSPOT_REFRESH` | Records a refresh of the demand hotspot map in YuMove. |
| `YUMOVE_ONBOARDING_BACK_CTA_BTN` | Records a tap on the back CTA button during YuMove onboarding. |
| `YUMOVE_ONBOARDING_LANGUAGE_SELECTED_CTA_BTN` | Records a language selection CTA tap during YuMove onboarding. |
| `YUMOVE_ONBOARDING_TEST_ACCEPT_ORDER_ACCEPT_CTA_BTN` | Records the "accept" CTA tap in the onboarding test-order accept step. |
| `YUMOVE_ONBOARDING_TEST_ACCEPT_ORDER_CONFIRM_DROP_CTA_BTN` | Records the "confirm drop" CTA tap in the onboarding test-order flow. |
| `YUMOVE_ONBOARDING_TEST_ACCEPT_ORDER_PICKED_CTA_BTN` | Records the "picked" CTA tap in the onboarding test-order flow. |
| `YUMOVE_ONBOARDING_TEST_ACCEPT_ORDER_REACHED_DROP_CTA_BTN` | Records the "reached drop" CTA tap in the onboarding test-order flow. |
| `YUMOVE_ONBOARDING_TEST_ACCEPT_ORDER_REACHED_PICK_CTA_BTN` | Records the "reached pickup" CTA tap in the onboarding test-order flow. |
| `YUMOVE_ONBOARDING_TEST_GO_ONLINE_CTA_BTN` | Records the "go online" CTA tap in the onboarding test flow. |
| `YUMOVE_ORDER_ACCEPT_CTA_BTN` | Records a tap on the order-accept CTA button for a live delivery order. |
| `YUMOVE_ORDER_ACCEPT_SCREEN` | Records display of the order accept screen for a live delivery order. |
| `YUMOVE_ORDER_ALLOCATION_REQUEST` | Records a delivery-order allocation request sent to the partner. |
| `YUMOVE_ORDER_AUTO_ACCEPTED` | Records a delivery order being auto-accepted on the partner's behalf. |
| `YUMOVE_ORDER_AUTO_ACCEPTED_SCREEN` | Records display of the auto-accepted order screen. |
| `YUMOVE_ORDER_DELIVERED` | Records that a delivery order was marked delivered. |
| `YUMOVE_ORDER_DETAILS_EMPTY` | Records display of the order-details screen in its empty state. |
| `YUMOVE_ORDER_DETAILS_ERROR` | Records an error state on the order-details screen. |
| `YUMOVE_ORDER_DETAILS_HOME` | Records display of the order-details home view in YuMove. |
| `YUMOVE_ORDER_NOTIFICATION_RECEIVED` | Records that a new-order notification was received by the partner app. |
| `YUMOVE_ORDER_PICKED` | Records that an order was marked picked up by the delivery partner. |
| `YUMOVE_ORDER_REJECTED` | Records that a delivery order was rejected by the partner. |
| `YUMOVE_PERMISSIONS_ALLOW_CTA_BTN` | Records a tap on the "allow" CTA on the YuMove permissions prompt. |
| `YUMOVE_PERMISSIONS_CLOSE_CTA_BTN` | Records a tap on the "close" CTA on the YuMove permissions prompt. |
| `YuMove_Rider_Offline` | Records that the delivery rider went offline (stopped accepting orders). |
| `YuMove_Rider_Online` | Records that the delivery rider went online (available for orders). |
| `YUMOVE_SHIFTS_BOOK_CTA_BTN` | Records a tap on the book-shift CTA button in YuMove. |
| `YUMOVE_SHIFTS_BOOK_CTA_ERROR` | Records a failure when booking a shift in YuMove. |
| `YUMOVE_SHIFTS_BOOK_CTA_SUCCESS` | Records a successful shift booking in YuMove. |
| `YUMOVE_SHIFTS_CANCEL_ATTEMPT` | Records an attempt to cancel a booked shift in YuMove. |
| `YUMOVE_SHIFTS_CANCEL_SUCCESS` | Records a successful shift cancellation in YuMove. |
| `YUMOVE_SHIFTS_CTA_MENU` | Records a tap opening the shifts menu/options in YuMove. |
| `YUMOVE_SHIFTS_PAGE_VISIT` | Records a visit to the YuMove shifts page. |
| `YUMOVE_START_CTA_BTN` | Records a tap on the start CTA button (e.g. start working/duty) in YuMove. |
| `YUMOVE_STOP_CTA_BTN` | Records a tap on the stop CTA button (e.g. stop working/duty) in YuMove. |
| `YUMOVE_STORIES_GET_STARTED_CTA_BTN` | Records a tap on the "get started" CTA at the end of the YuMove stories intro. |
| `YUMOVE_TERMS_AGREE_CTA_BTN` | Records a tap on the "agree" CTA on the YuMove terms screen. |
| `YUMOVE_TERMS_BACK_CTA_BTN` | Records a tap on the back CTA on the YuMove terms screen. |
| `YUMOVE_WITHDRAW_NOW_CTA_BTN` | Records a tap on the "withdraw now" CTA to cash out earnings in YuMove. |
| `YUMOVE_WITHDRAWAL_HISTORY_PAGE_VISIT` | Records a visit to the YuMove withdrawal history page. |
| `YUMOVE_WITHDRAWAL_INFO` | Records display of withdrawal information/details in YuMove. |
| `YUMOVE_WITHDRAWAL_PAGE_VISIT` | Records a visit to the YuMove withdrawal page. |
| `YUMOVE_WORKAREA_CLUSTER_SELECT_ERROR` | Records a failure when selecting a work-area cluster in YuMove. |
| `YUMOVE_WORKAREA_CLUSTER_SELECT_SUCCESS` | Records a successful work-area cluster selection in YuMove. |
| `YUMOVE_WORKAREA_CTA_HOMEPAGE` | Records a tap on the work-area CTA on the YuMove homepage. |
| `YUMOVE_WORKAREA_CTA_HOMEPAGE_VISIT` | Records a visit to the work-area section from the YuMove homepage CTA. |
| `YUMOVE_WORKAREA_DETAILS_VISIT` | Records a visit to the work-area details screen in YuMove. |
| `YUMOVE-ONBOARDING_BOOK-SHIFT_CTA-BTN` | Records a tap on the book-shift CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_COMPLETE-KYC_CTA-BTN` | Records a tap on the complete-KYC CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_START-DELIVERING_CTA-BTN` | Records a tap on the "start delivering" CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_TEST-ACCEPT-ORDER_CTA-BTN` | Records a tap on the test "accept order" CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_TEST-GO-ONLINE_CTA-BTN` | Records a tap on the test "go online" CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_TEST-ORDER-PICKUP_CTA-BTN` | Records a tap on the test "order pickup" CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_TEST-REACH-DROP_CTA-BTN` | Records a tap on the test "reach drop" CTA during YuMove onboarding. |
| `YUMOVE-ONBOARDING_WELCOME_CTA-BTN` | Records a tap on the CTA on the YuMove onboarding welcome screen. |
| `YUMOVE-ONBOARDING_WORK-AREA_CTA-BTN` | Records a tap on the work-area CTA during YuMove onboarding. |

### Onboarding/Auth (87)

| Event Name | Purpose |
|------------|---------|
| `ACCEPT-LICENSE-AGREEMENT` | Records the user accepting the license/terms agreement during onboarding. |
| `BIKE-ATTACH-INTRO-POPUP` | Records that the bike-attach introduction popup was shown to the user. |
| `BIKE-ATTACH-INTRO-POPUP_GOT-IT_CTA-BTN` | Records a tap on the "Got it" CTA button in the bike-attach intro popup. |
| `CHNG-PASS-POPUP` | Records that the change-password popup was shown. |
| `CHNG-PASS-POPUP_CLOSE_CTA-BTN` | Records a tap on the close CTA button in the change-password popup. |
| `CHNG-PASS-POPUP_FORGOT-PASS_CTA-BTN` | Records a tap on the "forgot password" CTA button in the change-password popup. |
| `CHNG-PASS-POPUP_SAVE_CTA-BTN` | Records a tap on the save CTA button to submit a new password. |
| `COMPANY-DETS-POPUP` | Records that the company-details popup (corporate/employer info) was shown. |
| `COMPANY-DETS-POPUP_CLOSE_CTA-BTN` | Records a tap on the close CTA button in the company-details popup. |
| `COMPANY-DETS-POPUP_COMPANY_CTA-LIST` | Records selection of a company from the list in the company-details popup. |
| `COMPANY-DETS-POPUP_SEARCH-COMPANY_FORM` | Records interaction with the company-search input form in the company-details popup. |
| `COMPANY-DETS-POPUP_SUBMIT_CTA-BTN` | Records a tap on the submit CTA button to save company details. |
| `DISAGREE-LICENSE-AGREEMENT` | Records that the user disagreed with/declined the license agreement. |
| `FORGOT-PASS-POPUP` | Records display of the forgot-password popup. |
| `FORGOT-PASS-POPUP_RESEND-OTP_CTA-BTN` | Records a tap on resend-OTP in the forgot-password popup. |
| `FORGOT-PASS-POPUP_VERIFY_CTA-BTN` | Records a tap on the verify button in the forgot-password popup. |
| `GENDER-POPUP` | Records display of the gender-selection popup. |
| `GENDER-POPUP_CLOSE_CTA-BTN` | Records a tap to close the gender-selection popup. |
| `GENDER-POPUP_GENDER_CTA-LIST` | Records selection of a gender option from the popup list. |
| `LGN_AUTOFILL_NUMBER` | Records that the phone number was auto-filled on the login screen. |
| `LOGIN-ISSUES-CLICK` | Records a tap on the login-issues/help link on the login screen. |
| `ONBD_OTP_GET_OTP_ON_WHATSAPP_CTA_BTN` | Fires when the user taps Get OTP on WhatsApp during onboarding. |
| `ONBD-CALL-OTP_OPTION_SELECTED` | Records selection of the receive-OTP-via-call option during onboarding. |
| `ONBD-CD_CLOSE_CTA-BTN` | Fires when the user closes the country-code selection screen. |
| `ONBD-CD_ENTER-COUNTRY_FORM` | Records interaction with the enter-country form during onboarding. |
| `ONBD-CD_SELECT-COUNTRY_LIST` | Fires when the user selects a country from the country-code list. |
| `ONBD-CHAT-CTA_CLICK` | Fires when the user taps the chat/support CTA during onboarding. |
| `ONBD-INTRO_CAROUSEL` | Records interaction with the onboarding introduction carousel. |
| `ONBD-INTRO_NEXT_BOTTOM-CAROUSEL` | Fires when the user advances the onboarding intro via the bottom carousel control. |
| `ONBD-INTRO_NEXT_CTA-BTN` | Fires when the user taps Next on the onboarding intro screen. |
| `ONBD-MOB_CONTINUE-LOGIN_CTA-BTN` | Fires when the user taps Continue/Login on the mobile-number entry screen. |
| `ONBD-MOB_COUNTRY-CODE_DROP-DOWN` | Fires when the user opens the country-code dropdown on the mobile entry screen. |
| `ONBD-MOB_ENTER-MOBILE_FORM` | Records interaction with the mobile-number entry form during onboarding. |
| `ONBD-MOB_TC_CTA-BTN` | Fires when the user taps the terms-and-conditions CTA on the mobile entry screen. |
| `ONBD-OTP_BACK_CTA-BTN` | Fires when the user taps back on the OTP entry screen. |
| `ONBD-OTP_ENTER-OTP_FORM` | Records interaction with the OTP entry form. |
| `ONBD-OTP_FORGOT-PSWD-CONT_CTA-BTN` | Fires when the user taps Continue on the forgot-password flow from the OTP screen. |
| `ONBD-OTP_GET-NEW-OTP_CTA-BTN` | Fires when the user taps Get New OTP. |
| `ONBD-OTP_GET-OTP-ON-CALL_CTA-BTN` | Fires when the user taps Get OTP on Call. |
| `ONBD-OTP_GET-OTP-ON-WHATSAPP_CTA-BTN` | Fires when the user taps Get OTP on WhatsApp. |
| `ONBD-OTP_INCORRECT-OTP_API` | Records an API response indicating the entered OTP was incorrect. |
| `ONBD-OTP_LOGIN-ISSUE_CTA-BTN` | Fires when the user taps the login-issue/help CTA on the OTP screen. |
| `ONBD-OTP_LOGIN-SUCCESS` | Records a successful login via OTP. |
| `ONBD-OTP_PSWD-SIGN-IN_CTA-BTN` | Fires when the user chooses to sign in with password from the OTP screen. |
| `ONBD-OTP_RESEND-OTP_CTA-BTN` | Fires when the user taps Resend OTP. |
| `ONBD-OTP_SIGN-IN-CONT_CTA-BTN` | Fires when the user taps Continue to sign in from the OTP screen. |
| `ONBD-OTP_SIGN-UP-CONT_CTA-BTN` | Fires when the user taps Continue to sign up from the OTP screen. |
| `ONBD-OTP_SIGN-UP-SUCCESS` | Records a successful sign-up via OTP. |
| `ONBD-OTP-PSWD_OPTION_SELECTED` | Records selection of the password-instead-of-OTP login option. |
| `ONBD-PSWD_BACK_CTA-BTN` | Fires when the user taps back on the password entry screen. |
| `ONBD-PSWD_CONTINUE_CTA-BTN` | Fires when the user taps Continue on the password entry screen. |
| `ONBD-PSWD_FORGOT-PSWD_CTA-BTN` | Fires when the user taps Forgot Password on the password entry screen. |
| `ONBD-PSWD_INCORRECT-PASSWORD_API` | Records an API response indicating the entered password was incorrect. |
| `ONBD-PSWD_OTP-SIGN-IN_CTA-BTN` | Fires when the user chooses to sign in with OTP from the password screen. |
| `ONBD-PSWD_PSWD-FIELD_FORM` | Records interaction with the password input field. |
| `ONBD-RES-PSWD_BACK_CTA-BTN` | Fires when the user taps back on the reset-password screen. |
| `ONBD-RES-PSWD_CONFIRM-PSWD_FORM` | Records interaction with the confirm-password field on the reset-password screen. |
| `ONBD-RES-PSWD_CONTINUE_CTA-BTN` | Fires when the user taps Continue on the reset-password screen. |
| `ONBD-RES-PSWD_ENTER-PSWD_FORM` | Records interaction with the enter-new-password field on the reset-password screen. |
| `ONBD-SMS-OTP_OPTION_SELECTED` | Records selection of the receive-OTP-via-SMS option. |
| `ONBD-TR-CALL_ENTER-MOBILE_FORM` | Records mobile-number entry within the Truecaller login flow. |
| `ONBD-TR-CALL_TRUECALLER-ENABLED` | Records that Truecaller-based login is available/enabled on the device. |
| `ONBD-TR-CALL_TRUECALLER-UNABLED` | Records that Truecaller-based login is unavailable/disabled on the device. |
| `ONBD-WHATSAPP-OTP_OPTION_SELECTED` | Records selection of the receive-OTP-via-WhatsApp option. |
| `ONBOARDING_API_TIME_EVENT` | Records the latency/timing of an onboarding API call. |
| `ONBOARDING-COUNTRY-CODE` | Records that the country-code selection screen was viewed during onboarding. |
| `ONBOARDING-INTRODUCTION` | Records that the onboarding introduction screen was viewed. |
| `ONBOARDING-OTP` | Records that the OTP screen was viewed during onboarding. |
| `ONBOARDING-PASSWORD` | Records that the password entry screen was viewed during onboarding. |
| `ONBOARDING-RESET-PASSWORD` | Records that the reset-password screen was viewed during onboarding. |
| `ONBOARDING-SPLASH-SCREEN` | Records that the app splash screen was shown at launch/onboarding. |
| `ONBOARDING-WITH-MOBILE` | Records that the mobile-number-based onboarding screen was viewed. |
| `ONBOARDING-WITH-TRUECALLER` | Records that the Truecaller-based onboarding screen was viewed. |
| `OPEN-LICENSE-AGREEMENT-HOMEPAGE` | Records that the license/driving-license agreement was opened from the homepage. |
| `OTP_VERIFY_SUCCESS` | Records successful OTP verification during login/auth. |
| `PHONE-NUMBER-OPTION-CHOOSE` | Records the user choosing a phone-number option during login. |
| `SET-PASS-POPUP` | Records display of the set-password popup. |
| `SET-PASS-POPUP_CLOSE_CTA-BTN` | Records a tap to close the set-password popup. |
| `SET-PASS-POPUP_SAVE_CTA-BTN` | Records a tap to save the password in the set-password popup. |
| `TRUECALLER-USABLE-TRUE` | Records that Truecaller-based login is available and usable for the user. |
| `USER-LOGGED-IN` | Records that the user successfully logged into the app. |
| `VERIFY-EMAIL-POPUP` | Records the verify-email popup being shown to the user. |
| `VERIFY-EMAIL-POPUP_CANCEL_CTA-BTN` | Records the user cancelling the verify-email popup. |
| `VERIFY-EMAIL-POPUP_GOT-IT_CTA-BTN` | Records the user acknowledging the verify-email popup. |
| `VERIFY-EMAIL-POPUP_RESEND-EMAIL_CTA-BTN` | Records the user requesting a resend of the verification email. |
| `WELCOME_NEXT_CTA` | Records the user tapping next on the welcome screen. |
| `WELCOME_SCREEN` | Records the welcome screen being shown. |

### Home Screen (57)

| Event Name | Purpose |
|------------|---------|
| `DESTINATION-SEARCH-CHARACTER-TYPE` | Records that the user typed a character into the destination search field. |
| `DESTINATION-SEARCH-CLICK` | Records a tap on the destination search field/entry. |
| `DESTINATION-SEARCH-RECENT-DESTINATION-CLICK` | Records a tap on a recent destination suggestion in destination search. |
| `DST-SRH-HS_RECENT-SEARCH_CTA-VER-LIST` | Records selection of a recent search item from the vertical list on the home screen destination search. |
| `DST-SRH-HS_SEARCH-RESULT_CTA_VER-LIST` | Records selection of a search-result item from the vertical list on the home screen destination search. |
| `HOME_PAGE_ASSETS_RESPONSE` | Records receipt of the home-page assets API response. |
| `HOME-SCREEN` | Records display of the home screen. |
| `HOME-SCREEN_OPEN` | Records the open/navigation event for the home screen. |
| `HS_BIKE_CTA-MARKER` | Records a tap on a bike marker on the home-screen map. |
| `HS_ENTER-DESTINATION_FORM` | Records interaction with the enter-destination form on the home screen. |
| `HS_HOME_CTA-BTN` | Records a tap on the home tab/button on the home screen. |
| `HS_LM_CTA-BTN` | Records a tap on the long-term/LM (lease-mobility) button on the home screen. |
| `HS_LOCATE-ME-ON-MAP_CTA-BTN` | Records a tap on the locate-me button to center the home-screen map. |
| `HS_MENU_CTA-BTN` | Records a tap on the menu button on the home screen. |
| `HS_MONEY_CTA-BTN` | Records a tap on the money/wallet button on the home screen. |
| `HS_NEW-QUICK-RIDE_START_CTA-BTN` | Records a tap on the start button for a new quick ride from the home screen. |
| `HS_QUICK-RIDE_CTA-BTN` | Records a tap on the quick-ride button on the home screen. |
| `HS_RENTALS_CTA-BTN` | Records a tap on the rentals button on the home screen. |
| `HS_SUPPORT_CTA-BTN` | Records a tap on the support button on the home screen. |
| `HS_UNLOCK_CTA-BTN` | Records a tap on the unlock button on the home screen. |
| `HS_WYNN_CARD` | Records display of or interaction with the Wynn promotional card on the home screen. |
| `HS_YZ_CTA-MARKER` | Records a tap on a YZ (Yulu Zone) marker on the home-screen map. |
| `MENU_BATTERY-SWAP_CTA` | Fires when the user taps the Battery Swap option from the menu. |
| `MENU_BUY-EXTRA-KM_CTA-BTN` | Fires when the user taps Buy Extra KM from the menu. |
| `MENU_END-RENTAL-PLAN_CTA` | Fires when the user taps End Rental Plan from the menu. |
| `MENU_EXTEND-RENTAL-PLAN_CTA` | Fires when the user taps Extend Rental Plan from the menu. |
| `MENU_LOCATE_VEHICLE_CTA` | Fires when the user taps Locate Vehicle from the menu. |
| `MENU_LOCATE-VEHICLE_CTA` | Fires when the user taps Locate Vehicle from the menu (variant naming). |
| `MENU_OFFERS_CTA` | Fires when the user taps Offers from the menu. |
| `MENU_PROFILE-EDIT_CTA` | Fires when the user taps Edit Profile from the menu. |
| `MENU_REFER-AND-EARN_CTA` | Fires when the user taps Refer and Earn from the menu. |
| `MENU_REQ-YULU-ZONE_CTA-BTN` | Fires when the user taps Request a Yulu Zone from the menu. |
| `MENU_RIDE-CHARGES_CTA` | Fires when the user taps Ride Charges from the menu. |
| `MENU_RIDE-HISTORY_CTA` | Fires when the user taps Ride History from the menu. |
| `MENU_SAVER-PACKS_CTA` | Fires when the user taps Saver Packs from the menu. |
| `MENU_SETTINGS_CTA` | Fires when the user taps Settings from the menu. |
| `MENU-HOME-SCREEN` | Records that the menu home screen was opened/viewed. |
| `MENU-HOMESCREEN` | Records that the menu home screen was opened/viewed (variant naming). |
| `QRD-HS_BACK-CTA-BTN` | Records a tap on the back button on the quick-ride detail home screen. |
| `QRD-HS_BIKE-LIST-CLOSE-CTA-BTN` | Records a tap closing the nearby-bike list on the home screen. |
| `QRD-HS_BIKE-LIST-OPEN` | Records the nearby-bike list being opened on the home screen. |
| `QRD-HS_BIKE-LIST-SCROLL-VER-LIST` | Records the user vertically scrolling the nearby-bike list on the home screen. |
| `QRD-HS_MAP_DRAG` | Records the user dragging/panning the map on the home screen. |
| `QRD-HS_MAP_PINCH` | Records the user pinch-zooming the map on the home screen. |
| `QRD-HS_RC-TO-UNLOCK_CTA-BTN` | Records a tap on the remote-control-to-unlock button on the home screen. |
| `QRD-HS_SCROLL_HOR_LIST` | Records the user horizontally scrolling a list item carousel on the home screen. |
| `QRD-HS_ZONE_CLICK` | Records a tap on a zone marker on the home screen map. |
| `QUICK-RIDE-HOMESCREEN` | Records the quick-ride home screen being viewed/opened. |
| `RSA_CARD_CLICKED` | Records tapping a roadside-assistance card. |
| `SET-DESTINATION-ON-THE-MAP-CLICK` | Records a tap to set a destination on the map. |
| `SET-DESTINATION-ON-THE-MAP-SUBMIT-CLICK` | Records submitting the chosen destination on the map. |
| `TITAN_RECO` | Records that a Titan recommendation (vehicle/plan suggestion) was shown to the user. |
| `TITAN_RECO_CANCEL_CTA-BTN` | Records the user dismissing or cancelling a Titan recommendation. |
| `TITAN_RECO-BUY_NOW_CTA-BTN` | Records the user tapping buy now on a Titan recommendation. |
| `TITAN_RECO-BUY_OTHER_CTA-BTN` | Records the user choosing to buy a different option from a Titan recommendation. |
| `TITAN-HS_REC_TOOLTIP` | Records the Titan recommendation tooltip being shown on the home screen. |
| `TITAN-HS_REC_TOOLTIP_DISMISS` | Records the user dismissing the Titan recommendation tooltip on the home screen. |

### On Ride (54)

| Event Name | Purpose |
|------------|---------|
| `OR_BACK_CTA_BTN` | Fires when the user taps back on the on-ride screen. |
| `OR_CANCEL_CTA-BTN` | Fires when the user taps Cancel on the on-ride screen. |
| `OR_CONFIRM_CTA-BTN` | Records the user tapping the confirm button on the on-ride screen. |
| `OR_DURATION_CTA_BTN` | Records the user tapping the ride-duration option button on the on-ride screen. |
| `OR_EXTEND-PAUSE_CTA-BTN` | Records the user tapping to extend the ride pause duration. |
| `OR_HELP_CTA_BTN` | Records the user tapping the help button on the on-ride screen. |
| `OR_LOW-BATTERY_POP-UP` | Records display of the low-battery warning popup during a ride. |
| `OR_LOW-BATTERY_POP-UP_NAVIGATE_CTA-BTN` | Records the user tapping navigate on the low-battery popup to find a swap/station. |
| `OR_PAUSE-RIDE_CTA-BTN` | Records the user tapping the pause-ride call-to-action. |
| `OR_PAUSE-TIME_CTA-LIST` | Records the user selecting a pause-time option from a list. |
| `OR_RESUME-RIDE_CTA-BTN` | Records the user tapping the resume-ride call-to-action after a pause. |
| `OR_SCREEN_LAUNCH` | Records the on-ride screen being launched/displayed. |
| `OR_SHOW-NEAREST-ZONE_CTA-BTN` | Records the user tapping to show the nearest parking/end zone during a ride. |
| `OR-INFO_CANCEL_CTA-BTN` | Records the user cancelling on the on-ride info dialog. |
| `OR-INFO_FAILED-CHAT_CTA-BTN` | Records the user tapping to open chat after an on-ride info failure. |
| `OR-INFO_FAILED-TRY-AGAIN_CTA-BTN` | Records the user retrying after an on-ride info action failure. |
| `OR-INFO_MOVE-CLOSER-TRY-AGAIN_CTA-BTN` | Records the user retrying after being prompted to move closer to the bike/zone. |
| `OR-INFO_NAVIGATE_CTA-BTN` | Records the user tapping navigate from the on-ride info dialog. |
| `OR-INFO_NEED-HELP_CTA-BTN` | Records the user tapping need-help from the on-ride info dialog. |
| `OR-INFO_RETRY_CTA-BTN` | Records the user retrying an action on the on-ride info dialog. |
| `OR-LOW-BATTERY_POP-UP` | Records display of the low-battery popup during a ride. |
| `OR-LOW-BATTERY_POPUP_CROSS-CTA-BTN` | Records the user dismissing the low-battery popup via the cross/close button. |
| `OR-LOW-BATTERY_POPUP_NAVIGATE_CTA-BTN` | Records the user tapping navigate on the low-battery popup. |
| `OR-RIDE` | Records the on-ride state/screen being entered for an active ride. |
| `OR-RIDE-MAP_BACK_CTA-BTN` | Records the user tapping back on the on-ride map screen. |
| `OR-RIDE-MAP_BIKE-LIST-CLOSE-CTA-BTN` | Records the user closing the bike list on the on-ride map. |
| `OR-RIDE-MAP_BIKE-LIST-OPEN` | Records the bike list being opened on the on-ride map. |
| `OR-RIDE-MAP_ENTER-DESTINATION_FORM` | Records the user interacting with the enter-destination form on the on-ride map. |
| `OR-RIDE-MAP_MAP_PINCH` | Records the user pinch-zooming the on-ride map. |
| `OR-RIDE-MAP_NAVIGATE_CTA-BTN` | Records the user tapping navigate on the on-ride map screen. |
| `OR-RIDE-MAP_SCREEN` | Records the on-ride map screen being displayed. |
| `OR-RIDE-MAP_SCROLL_HOR_LIST` | Records the user scrolling a horizontal list on the on-ride map screen. |
| `OR-RIDE-MAP_YZ_CTA-MARKER` | Records the user tapping a Yulu Zone marker on the on-ride map. |
| `OR-RIDE-MAP_ZONE_CLICK` | Records the user tapping a zone on the on-ride map. |
| `PAUSE-POPUP` | Records display of the ride-pause popup. |
| `PAUSE-R_BIKE-LOCKED-FROM-SERVER` | Records confirmation from the server that the bike was locked during a pause. |
| `PAUSE-R_PAUSE-API-CALL` | Records the pause-ride API call being made. |
| `PAUSE-R_PRE-PAUSE-CHECK` | Records a pre-pause eligibility/state check before pausing the ride. |
| `PAUSE-R_RIDE-PAUSED` | Records the ride successfully entering the paused state. |
| `PAUSE-R_SERVER-LOCK-CMD-SENT` | Records a server-side lock command being sent during a pause. |
| `POWER-ON-TAP-HERE-CLICK-ON-RIDE` | Records the user tapping the power-on "tap here" prompt during a ride. |
| `RESUME-R_BIKE-POWERED-ON-FROM-BLE` | Records that the bike was powered on via BLE during ride resume. |
| `RESUME-R_BIKE-POWERED-ON-FROM-SERVER` | Records that the bike was powered on via server command during ride resume. |
| `RESUME-R_BLE-POWER-ON-CMD-SENT` | Records that a BLE power-on command was sent while resuming a ride. |
| `RESUME-R_CANCEL-CTA-CLICK` | Records tapping cancel on the resume-ride prompt. |
| `RESUME-R_CONFIRM-CTA-CLICK` | Records tapping confirm on the resume-ride prompt. |
| `RESUME-R_POLLING-FAILED` | Records that status polling failed during ride resume. |
| `RESUME-R_RESUME-API-CALL` | Records that the resume-ride API call was made. |
| `RESUME-R_RIDE-RESUMED` | Records that the ride was successfully resumed. |
| `RESUME-R_SERVER-POWER-ON-CMD-SENT` | Records that a server power-on command was sent while resuming a ride. |
| `RESUME-R_START-BLE-CONNECT` | Records the start of a BLE connection attempt during ride resume. |
| `SHARED-MRE-JOURNEY-END` | Records the end of a shared multi-ride (MRE) journey. |
| `shared-ride-ended-mre-journey` | Records that a shared ride ended as part of an MRE journey. |
| `shared-ride-ended-penalty` | Records that a shared ride ended with a penalty applied. |

### Payments & Wallet (47)

| Event Name | Purpose |
|------------|---------|
| `ECASH-HOME-SCREEN` | Records that the eCash/wallet home screen was viewed. |
| `EPS` | Records an EPS (electronic payment system) event, likely a payment screen view or initiation. |
| `EPS_SUBMIT_CTA-BTN` | Records a tap on the submit CTA button in the EPS payment flow. |
| `EPS_SUBMIT_FORM` | Records submission of the EPS payment form. |
| `NBP_RECHARGE_CTA-BTN` | Fires when the user taps Recharge from the negative-balance prompt. |
| `NEGATIVE_BALANCE_POPUP` | Records that the negative wallet balance popup was shown. |
| `NEGATIVE-BALANCE_POPUP` | Records that the negative wallet balance popup was shown (variant naming). |
| `OR-INFO_PAY_TO_END_CTA-BTN` | Records the user tapping pay-to-end-ride from the on-ride info dialog. |
| `OR-INFO_PAY-PENALTY_CTA-BTN` | Records the user tapping to pay a penalty from the on-ride info dialog. |
| `PAY-NOW-CLICK` | Records the user tapping the pay-now action. |
| `PAYMENT-DETAILS` | Records the payment-details screen being displayed. |
| `PR_APPLY_COUPON_CTA_BTN` | Records the user tapping apply-coupon on the pre-ride/payment screen. |
| `PYMT-DETS_APPLY-COUPON_CTA-BTN` | Records the user tapping apply-coupon on the payment-details screen. |
| `PYMT-DETS_BACK_CTA-BTN` | Records the user tapping back on the payment-details screen. |
| `PYMT-DETS_PAY-NOW_CTA-BTN` | Records the user tapping pay-now on the payment-details screen. |
| `PYMT-DETS_YULU-MONEY-BAL_TXT` | Records display/interaction with the Yulu Money balance text on the payment-details screen. |
| `RECHARGE_SUCCESSFUL` | Records a successful wallet/account recharge. |
| `SD-HS_BACK_CTA-BTN` | Records a tap on the back button on the security-deposit home screen. |
| `SD-HS_CONTINUE_CTA-BTN` | Records a tap on the continue button on the security-deposit home screen. |
| `SD-HS_ENTERED-AMOUNT_FORM` | Records the user entering a custom amount in the security-deposit form. |
| `SD-HS_RD-AMOUNT_BANNER` | Records display of the ride-amount banner on the security-deposit home screen. |
| `SD-HS_RIDE-CHARGES_CTA-BTN` | Records a tap on the ride-charges CTA on the security-deposit home screen. |
| `SD-HS_SUGGESTED-AMOUNT_CTA-LIST` | Records selecting a suggested deposit amount from the list on the security-deposit home screen. |
| `SD-NUDGE_FIRST_CTA-BTN` | Records a tap on the first CTA in a security-deposit nudge. |
| `SD-NUDGE_INFO-DIALOG` | Records display of the info dialog within a security-deposit nudge. |
| `SD-NUDGE_LANGUAGE_CTA-BTN` | Records a tap on the language control in a security-deposit nudge. |
| `SD-NUDGE_SECOND_CTA-BTN` | Records a tap on the second CTA in a security-deposit nudge. |
| `SD-NUDGE-INFO-DIALOG` | Records display of the security-deposit nudge info dialog (alternate naming). |
| `SD-RDS_BACK_CTA-BTN` | Records a tap on the back button on the security-deposit refund-details screen. |
| `SD-RDS_CTA-BTN` | Records a tap on the primary CTA on the security-deposit refund-details screen. |
| `SD-REFUND-DETAILS-SCREEN` | Records viewing the security-deposit refund-details screen. |
| `SECURITY DEPOSIT` | Records viewing or interacting with the security-deposit feature. |
| `SECURITY_DEPOSIT_SUCCESSFUL` | Records a successful security-deposit payment. |
| `TXN_STATUS_TRANSACTION_SUCCESSFUL` | Records a successful payment transaction status (snake_case variant). |
| `TXN-STATUS_TRANSACTION-FAILED` | Records a failed payment transaction status. |
| `TXN-STATUS_TRANSACTION-SUCCESSFUL` | Records a successful payment transaction status. |
| `WALLET-TRANSACTION-DETAILS` | Records the wallet transaction details screen being viewed. |
| `WALLET-TRANSACTION-HIS` | Records the wallet transaction history screen being viewed. |
| `WTXN-DETAILS_BACK_CTA-BTN` | Records the user tapping back on the wallet transaction details screen. |
| `WTXN-DETAILS_CHAT_CTA-BTN` | Records the user tapping chat/support from the wallet transaction details screen. |
| `WTXN-DETAILS_INVOICE-DOWNLOAD-SUCCESS` | Records a successful invoice download from the wallet transaction details screen. |
| `WTXN-DETAILS_SHARE-INVOICE_CTA-BTN` | Records the user tapping share invoice from the wallet transaction details screen. |
| `WTXN-HIS_BACK_CTA-BTN` | Records the user tapping back on the wallet transaction history screen. |
| `WTXN-HIS_NO-TXN_IMAGE` | Records the empty-state image shown when there are no wallet transactions. |
| `WTXN-HIS_TXN_LIST` | Records the user interacting with a transaction item in the wallet history list. |
| `YULU-MONEY-HOME-SCREEN` | Records a view of the Yulu Money home screen. |
| `YULU-MONEY-WALLET` | Records a view of the Yulu Money wallet screen. |

### BLE/Beacon (46)

| Event Name | Purpose |
|------------|---------|
| `BEACON_SCAN_INITIATED` | Records that a Bluetooth beacon scan for bike unlock was initiated. |
| `BEACON-FALLBACK-QR-CODE-ATTEMPT` | Records that the app fell back to QR-code scanning after beacon detection failed. |
| `BEACON-RETRY-ATTEMPT` | Records a retry attempt of the beacon scan after an initial failure. |
| `BEACON-SCAN-FAILED` | Records that the beacon scan failed to detect the bike's bluetooth beacon. |
| `BEACON-SCAN-FINISH` | Records that the beacon scan process completed (regardless of outcome). |
| `BEACON-SCAN-INITIATED` | Records that a beacon scan was initiated for bike discovery. |
| `BEACON-SCAN-STARTED` | Records that the beacon scan actually started running. |
| `BEACON-SCAN-SUCCESS` | Records that the beacon scan successfully detected the target bike's beacon. |
| `BIKE_CONSOLIDATED_FLAG` | Logs a consolidated bike status/feature flag value evaluated during a ride or unlock. |
| `BIKE_CONSOLIDATED_FLAG_DEBUG` | Logs the consolidated bike flag in debug mode for diagnostic purposes. |
| `BLE_CONNECTION-TIME` | Logs the time taken to establish a BLE connection with the bike. |
| `BLE-COMMAND-TO-LOCK-BIKE` | Records that a BLE lock command was sent to the bike. |
| `BLE-FAILED-TO-LOCK-BIKE` | Records that the BLE command to lock the bike failed. |
| `BLE-POWEREON-FAILURE-ON-TAP-HERE` | Records a failure to power on the bike via BLE after the user tapped the "tap here" prompt. |
| `BLE-POWEREON-SUCCESS-ON-TAP-HERE` | Records a successful BLE power-on of the bike after the user tapped the "tap here" prompt. |
| `BLE-POWERON-COMMAND-ONRIDE` | Records that a BLE power-on command was sent to the bike during an active ride. |
| `BLE-POWERON-COMMAND-TO-RESUME` | Records a BLE power-on command sent to resume the bike after a pause. |
| `BLE-POWERON-SUCCESS-ON-RIDE` | Records a successful BLE power-on of the bike during an on-ride state. |
| `BlE-PROCESSING-FOR-YC` | Records that a BLE operation is being processed for a YuCharge (YC) action. |
| `BLE-TIMER-EXECUTION-CALLED` | Records that a BLE timer/retry execution routine was invoked. |
| `BLUETOOTH-OFF-POPUP` | Records that a popup prompting the user to turn on Bluetooth was shown. |
| `GET_INFO_COMMAND_FAILED` | Records that a BLE get-info command to the bike failed. |
| `GET_INFO_COMMAND_INVALID_RESPONSE` | Records that the bike returned an invalid response to a get-info command. |
| `GET_INFO_COMMAND_SENT` | Records that a get-info command was sent to the bike over BLE. |
| `GET_INFO_COMMAND_SUCCESS` | Records that a get-info command to the bike succeeded. |
| `GET_INFO_SAYS_BIKE_IS_LOCKED` | Records that the get-info response reports the bike is locked. |
| `GET_INFO_SAYS_BIKE_IS_POWERED_ON` | Records that the get-info response reports the bike is powered on. |
| `GET_SD_RESPONSE` | Records receipt of the secure-data (SD) response from the bike over BLE. |
| `PAUSE-R_BLE-LOCK-CMD-SENT` | Records a BLE lock command being sent to the bike during a pause flow. |
| `PAUSE-R_BLE-LOCKED` | Records the bike being locked over BLE during a pause. |
| `PAUSE-R_START-BLE-CONNECT` | Records the start of a BLE connection attempt during the pause flow. |
| `S_BLE_CONNECTION-COMMAND-SEND` | Records that a BLE connection command was sent to the bike during start-ride. |
| `S_BLE_DEVICE-CONNECTED` | Records that the BLE device (bike) successfully connected. |
| `S_BLE_DEVICE-DISCONNECTED` | Records that the BLE device disconnected. |
| `S_BLE_DEVICE-FOUND` | Records that the target BLE device was discovered during scan. |
| `S_BLE_DEVICE-NOT-FOUND` | Records that the target BLE device was not found during scan. |
| `S_BLE_INVALID_STATE` | Records that the BLE stack/connection was in an invalid state. |
| `S_BLE_LOCK-COMMAND-FAILED` | Records that a BLE lock command failed. |
| `S_BLE_LOCK-COMMAND-SEND` | Records that a BLE lock command was sent to the bike. |
| `S_BLE_LOCK-COMMAND-SUCCESS` | Records that a BLE lock command succeeded. |
| `S_BLE_POWER-ON-COMMAND-SEND` | Records that a BLE power-on command was sent to the bike. |
| `S_BLE_POWER-ON-COMMAND-SUCCESS` | Records that a BLE power-on command succeeded. |
| `S_BLE_SCAN-STARTED` | Records that a BLE scan for the bike has started. |
| `S_BLE_STATUS-COMMAND-SUCCESS` | Records that a BLE status-query command succeeded. |
| `TIMEOUT-BLE-CONNECT-SERVER-POWER-ON-COMMAND-SEND` | Records a timeout while sending the server power-on command over a BLE connection. |
| `UNLOCK_CTA_SUCCESSFUL` | Records that the unlock action completed successfully after the user tapped unlock. |

### End Ride (38)

| Event Name | Purpose |
|------------|---------|
| `END_RIDE_AUTO_CONFIRM` | Records that the end-ride was auto-confirmed without explicit user action. |
| `END-RIDE-DETAILS` | Records that the end-ride details screen was viewed. |
| `ER_BIKE_POWER_OFF_INVALID_STATE` | Records that the bike reported an invalid state when attempting to power off during end ride. |
| `ER_BLE_LOCK-COMMAND-FAILED` | Records that the BLE lock command during end ride failed. |
| `ER_BLE_LOCK-COMMAND-SEND` | Records that a BLE lock command was sent during end ride. |
| `ER_BLE_LOCK-COMMAND-SUCCESS` | Records that the BLE lock command during end ride succeeded. |
| `ER_CANCEL-CTA-CLICK` | Records a tap on the cancel CTA in the end-ride flow. |
| `ER_CLOSE` | Records that the end-ride screen/popup was closed. |
| `ER_CONFIRM-CTA-CLICK` | Records a tap on the confirm CTA to end the ride. |
| `ER_END-RIDE_POP_UP` | Records that the end-ride confirmation popup was shown. |
| `ER_END-RIDE-API-CALL` | Records that the end-ride API call was initiated. |
| `ER_END-RIDE-API-RESPONSE-ERROR` | Records that the end-ride API returned an error response. |
| `ER_END-RIDE-API-RESPONSE-SUCCESS` | Records that the end-ride API returned a successful response. |
| `ER_FEEDBACK_FORM` | Records that the post-ride feedback form was shown. |
| `ER_GET_INFO_COMMAND_SENT` | Records that a get-info command was sent to the bike during end ride. |
| `ER_GET_INFO_COMMAND_SUCCESS` | Records that the get-info command to the bike during end ride succeeded. |
| `ER_RIDE-ENDED` | Records that the ride was successfully ended. |
| `ER_SUBMIT_CTA-BTN` | Records a tap on the submit CTA button in the end-ride flow (e.g. feedback submission). |
| `ER_SUGGESTED-FEEDBACK_CTA-LIST` | Records selection of a suggested-feedback item from the list in the end-ride feedback flow. |
| `ERD_BACK_CTA-BTN` | Records a tap on the back button in the end-ride detail screen. |
| `ERD_CHAT_CTA-BTN` | Records a tap on the chat/support button from the end-ride detail screen. |
| `ERD_PAY-OUTSTANDING_CTA-BTN` | Records a tap on the pay-outstanding-dues button on the end-ride detail screen. |
| `ERD_RCPT` | Records when the end-ride receipt screen is shown to the user. |
| `ERD_RCPT_BACK_CTA_BTN` | Records a tap on the back button on the end-ride receipt screen. |
| `ERD_RIDE-RATING` | Records the ride-rating interaction shown after ending a ride. |
| `ERD_SAVING-INFO_BANNER` | Records display of the savings-info banner on the end-ride detail screen. |
| `ERD_TOTAL_FARE_CTA_BTN` | Records a tap on the total-fare breakdown button on the end-ride detail screen. |
| `OR_END-RIDE_CTA-BTN` | Records the user tapping the end-ride call-to-action during an active ride. |
| `pm-end-ride-ble-fail` | Records a BLE failure encountered during the end-ride flow. |
| `pm-end-ride-inside-zone` | Records an end-ride attempt detected as inside a valid parking zone. |
| `pm-end-ride-started` | Records the end-ride flow being initiated. |
| `pm-end-ride-zone-pnr-case` | Records an end-ride zone park-and-return (PNR) case being handled. |
| `pm-ride-end-attempt-outside-zone` | Records an end-ride attempt made outside a valid parking zone. |
| `pm-ride-ended` | Records the ride being successfully ended. |
| `RETRY-END-RIDE-POPUP` | Records display of the retry-end-ride popup. |
| `server-lock-failed` | Records that the server-side lock (end-ride) command failed. |
| `server-lock-started` | Records that the server-side lock (end-ride) command was initiated. |
| `server-lock-success` | Records that the server-side lock (end-ride) command succeeded. |

### Coupons & Offers (37)

| Event Name | Purpose |
|------------|---------|
| `Copoun logs` | Generic log marker/category for coupon-related events. |
| `COUPON_APPLY_ON_RIDE` | Records that a coupon was applied during an active ride. |
| `COUPON_DETAIL` | Records that the coupon detail screen was viewed. |
| `COUPON_DETAIL_APPLY_COUPON_CTA_BTN` | Records a tap on the apply-coupon CTA button from the coupon detail screen. |
| `COUPON-FORM-POPUP` | Records that the coupon-entry form popup was shown. |
| `COUPON-FORM-POPUP_APPLY_CTA-BTN` | Records a tap on the apply CTA button in the coupon-entry form popup. |
| `COUPON-FORM-POPUP_DISMISS_CTA-BTN` | Records a tap on the dismiss CTA button in the coupon-entry form popup. |
| `COUPON-TRAY_ADD_CTA-BTN` | Records a tap on the add CTA button in the coupon tray. |
| `COUPON-TRAY_APPLY-COUPON_CTA-BTN` | Records a tap on the apply-coupon CTA button in the coupon tray. |
| `COUPON-TRAY_APPLY-SUCCESSFUL` | Records that a coupon was successfully applied from the coupon tray. |
| `COUPON-TRAY_DISMISS_CTA-BTN` | Records a tap on the dismiss CTA button in the coupon tray. |
| `COUPON-TRAY_REMOVE-COUPON_CTA-BTN` | Records a tap on the remove-coupon CTA button in the coupon tray. |
| `COUPON-TRAY-POPUP` | Records that the coupon tray popup was shown. |
| `OFFERS-HOME-SCREEN` | Records that the offers home screen was opened/viewed. |
| `OFFERS-HS_BACK_CTA-BTN` | Fires when the user taps back on the offers home screen. |
| `OFFERS-HS_COUPON-TYPE_CTA-TAB` | Fires when the user switches the coupon-type tab on the offers home screen. |
| `OFFERS-HS_NEED-HELP_CTA-BTN` | Fires when the user taps Need Help on the offers home screen. |
| `OFFERS-PP_ACTIVATE-PASS_CTA-BTN` | Fires when the user taps Activate Pass on the pass/plan offers screen. |
| `OFFERS-PP_ADD-PASS_CTA-BTN` | Fires when the user taps Add Pass on the pass/plan offers screen. |
| `OFFERS-PP_VIEW-DETAILS_CTA-BTN` | Fires when the user taps View Details on a pass/plan offer. |
| `OFFERS-RC_VIEW-DETAILS_CTA-BTN` | Fires when the user taps View Details on a recharge/coupon offer. |
| `OFFERS-TNC_CONTINUE_CTA-BTN` | Fires when the user taps Continue on an offer's terms-and-conditions screen. |
| `SAVER-PACK-DETAIL-DIALOG` | Records display of the saver-pack detail dialog. |
| `SAVER-PACK-HOME-SCREEN` | Records viewing the saver-pack home screen. |
| `SAVER-PACK-HOMESCREEN` | Records viewing the saver-pack home screen (alternate naming). |
| `SAVER-PACK-PURCHASE-LTR-WARNINGBUY-NOW` | Records tapping "Buy Now" on the saver-pack long-term-rental warning during purchase. |
| `SAVER-PACK-PURCHASE-LTR-WARNINGCANCEL` | Records tapping "Cancel" on the saver-pack long-term-rental warning during purchase. |
| `SAVER-PACK-PURCHASE-LTR-WARNINGPOPUP` | Records display of the saver-pack long-term-rental warning popup during purchase. |
| `SP-DETS-DIALOG_BUY-NOW_CTA-BTN` | Records a tap on "Buy Now" in the saver-pack details dialog. |
| `SP-DETS-DIALOG_CLOSE_CTA-BTN` | Records a tap to close the saver-pack details dialog. |
| `SP-HS_BACK_CTA-BTN` | Records a tap on the back button on the saver-pack home screen. |
| `SP-HS_CAROUSEL` | Records interaction with the carousel on the saver-pack home screen. |
| `SP-HS_NEED-HELP_CTA-BTN` | Records a tap on "Need Help" on the saver-pack home screen. |
| `SP-HS_NO-PACKS-AVAILABLE_BANNER` | Records display of the "no packs available" banner on the saver-pack home screen. |
| `SP-HS_PACK-DETAILS_CTA-LIST` | Records selecting a pack-details item from the list on the saver-pack home screen. |
| `SP-HS_RENEW_CTA-BTN` | Records a tap on "Renew" on the saver-pack home screen. |
| `SP-HS_USER-PACK-STATUS_CARD` | Records interaction with the user pack-status card on the saver-pack home screen. |

### Help & Support (33)

| Event Name | Purpose |
|------------|---------|
| `CHATBOT-USER-LOCATION-UPDATE` | Records that the user's location was updated/shared within the support chatbot. |
| `FAQ-CATEGORY-CLICK` | Records a tap on an FAQ category in the help section. |
| `FAQ-CHAT-NOW-CLICK` | Records a tap on the "chat now" option from the FAQ screen. |
| `FAQ-ISSUE-WITH-RIDE-DETAIL-CLICK` | Records a tap on the "issue with ride" detail entry within FAQs. |
| `FAQ-SEARCH-QUESTION-CHARACTER-TYPE` | Records each character typed in the FAQ question search box. |
| `HELP-AND-SUPPORT-HOME-SCREEN` | Records display of the help-and-support home screen. |
| `HLP-SUPRT_BACK_CTA-BTN` | Records a tap on the back button in the help & support screen. |
| `HLP-SUPRT_CHAT-WITH-US_CTA-BTN` | Records a tap on the chat-with-us button in help & support. |
| `HLP-SUPRT_CLEAR-SEARCH_CTA-BTN` | Records a tap to clear the search box in help & support. |
| `HLP-SUPRT_DISLIKE_CTA-BTN` | Records a tap on the dislike/thumbs-down feedback button for a help answer. |
| `HLP-SUPRT_ISSUE-WITH-VEHICLE_CTA-BTN` | Records a tap on the issue-with-vehicle button in help & support. |
| `HLP-SUPRT_LIKE_CTA-BTN` | Records a tap on the like/thumbs-up feedback button for a help answer. |
| `HLP-SUPRT_ON-RIDE-CHAT_CTA-BTN` | Records a tap on the on-ride chat button in help & support. |
| `HLP-SUPRT_QUESTION_CTA-LIST` | Records selection of a question from the help & support list. |
| `HLP-SUPRT_REPORT-MISUSE_CTA-LIST` | Records selection of the report-misuse option from the help list. |
| `HLP-SUPRT_SEARCH-CHAT_CTA-BTN` | Records a tap on the search-within-chat button in help & support. |
| `HLP-SUPRT_SEARCH-QUES-CHARACTER-TYPE` | Records each character typed in the help & support question search. |
| `HLP-SUPRT_SEARCH-QUESTION_CTA-LIST` | Records selection of a searched question from the help list. |
| `HLP-SUPRT_VEHICLE-ISSUE_CTA-LIST` | Records selection of a vehicle-issue option from the help list. |
| `HLP-SUPRT_ZONE-ISSUE_CTA-LIST` | Records selection of a zone-issue option from the help list. |
| `HLP-SUPRT_ZONE-PLUS_CTA-BTN` | Records a tap on the zone-plus button in help & support. |
| `HLP-SUPRT-HS_CATEGORY_CTA-LIST` | Records selection of a help category from the help home screen list. |
| `HLP-SUPRT-HS_HOW-TO-USE-MIRACLE_CTA-LIST` | Records selection of the "how to use Miracle" help item on the help home screen. |
| `HLP-SUPRT-HS_HOW-TO-USE-MOVE_CTA-LIST` | Records selection of the "how to use Move" help item on the help home screen. |
| `HLP-SUPRT-HS_ISSUE-WITH-RIDE_CTA-CARD` | Records a tap on the issue-with-ride card on the help home screen. |
| `HLP-SUPRT-HS_RECOMM-HELP_CTA-LIST` | Records selection of a recommended-help item on the help home screen. |
| `HLP-SUPRT-HS_SEARCH-QUERY_EDT-FORM` | Records text entry into the search-query field on the help home screen. |
| `HLP-SUPRT-HS_VIEW_TKTS_CTA-BTN` | Records a tap on the view-tickets button on the help home screen. |
| `REPORT-FAULTY-BIKE` | Records initiating a report of a faulty bike. |
| `RFB_CLOSE_CTA-BTN` | Records closing the report-faulty-bike flow. |
| `RFB_SELECT-FAULT_CTA-LIST` | Records selecting a fault from the report-faulty-bike list. |
| `RFB_SUBMIT_CTA-BTN` | Records submitting the report-faulty-bike form. |
| `SUPPORT-TICKET-CREATED` | Records that a customer support ticket was successfully created. |

### Start Ride (30)

| Event Name | Purpose |
|------------|---------|
| `ASR_ACCEPT_CTA-BTN` | Records the user tapping the Accept button on the auto-start-ride prompt. |
| `ASR_LATER_CTA-BTN` | Records the user tapping the Later/dismiss button on the auto-start-ride prompt. |
| `ASR_POS-REACT_CTA-BTN` | Records a positive reaction CTA tap in the auto-start-ride flow. |
| `PR-INFO_GOT-IT_CTA-BTN` | Records the user tapping got-it on a pre-ride info dialog. |
| `PR-RIDE-TC-DIALOG` | Records display of the pre-ride terms-and-conditions dialog. |
| `PR-TC_CANCEL_CTA-BTN` | Records the user cancelling the pre-ride terms-and-conditions dialog. |
| `PR-TC_CANCLE_CTA-BTN` | Records the user cancelling the pre-ride T&C dialog (alternate spelling). |
| `PR-TC_GOT-IT_CTA-BTN` | Records the user tapping got-it on the pre-ride T&C dialog. |
| `PR-TC_MIRACLE-ACCEPT_CTA-BTN` | Records the user accepting terms on the pre-ride Miracle T&C dialog. |
| `PR-TC_MIRACLE-CANCEL_CTA-BTN` | Records the user cancelling the pre-ride Miracle T&C dialog. |
| `PRE-RIDE-TC` | Records the pre-ride terms-and-conditions being shown. |
| `SR_BIKE-POWERED-ON-FROM-SERVER` | Records that the bike was powered on via a server command during start-ride. |
| `SR_BIKE-SCAN-COMPLETE` | Records that the BLE bike scan completed during start-ride. |
| `SR_BLE-CONNECTED` | Records that the BLE connection to the bike was established during start-ride. |
| `SR_BLE-DISCOVERED-ACTUAL-PERIPHERAL` | Records that the actual target BLE peripheral (bike) was discovered during start-ride. |
| `SR_BLE-FAILED-TO-CONNECT` | Records that the BLE connection to the bike failed during start-ride. |
| `SR_POWER-ON-CMD-SENT` | Records that a power-on command was sent to the bike during start-ride. |
| `SR_POWER-ON-FAILED` | Records that the bike power-on failed during start-ride. |
| `SR_POWER-ON-SUCCESS` | Records that the bike power-on succeeded during start-ride. |
| `SR_QUICK-RIDE-STATUS-FAILED` | Records that fetching/confirming the quick-ride status failed during start-ride. |
| `SR_RIDE-STARTED` | Records that the ride was successfully started. |
| `SR_RIDE-STATUS-UNLOCK-FAILED` | Records that the unlock step failed while checking ride status during start-ride. |
| `SR_SERVER-IS-NOT-COMMUNICATING` | Records that the start-ride flow failed because the backend server was unreachable or unresponsive. |
| `SR_START-POLLING` | Records that the app began polling the server to confirm ride start status. |
| `SR_TRY-TO-START-RIDE-FROM-BLE` | Records an attempt to start the ride via direct BLE connection to the bike. |
| `SR_TRY-TO-START-RIDE-FROM-SERVER` | Records an attempt to start the ride through a server-side command. |
| `SR_UNABLE-TO-START-RIDE` | Records that the ride could not be started after attempts failed. |
| `SR_USER-IS-NOT-NEAR-BIKE` | Records that start-ride was blocked because the user is too far from the bike. |
| `START-RIDE-OUT-OF-YZ-WARNING-POPUP` | Records the warning popup shown when a user tries to start a ride outside a Yulu Zone. |
| `START-RIDE-SCAN-ERROR-POP-UP` | Records the error popup shown when QR scanning fails during start-ride. |

### Ride History (25)

| Event Name | Purpose |
|------------|---------|
| `QRD-RIDE-CHARGES-DETAIL-DIALOG` | Records the ride-charges detail dialog being shown on the quick-ride detail screen. |
| `QRD-RIDE-CHARGES-DETAIL-DIALOG_CLOSE_CTA-BTN` | Records a tap closing the ride-charges detail dialog. |
| `QRD-RIDE-CHARGES-DETAIL-DIALOG_GOT-IT_CTA-BTN` | Records a tap on the "Got it" acknowledgment button in the ride-charges detail dialog. |
| `RD-CHRGS_BACK_CTA-BTN` | Records a tap on the back button on the ride-charges screen. |
| `RD-CHRGS_BANNER_IMG` | Records the user tapping or viewing the banner image on the ride-charges screen. |
| `RD-CHRGS_SELECT-CITY_CTA-BTN` | Records a tap on the select-city button on the ride-charges screen. |
| `RD-CHRGS_SERVICE-TYPE_CTA-TAB` | Records a tap selecting a service-type tab on the ride-charges screen. |
| `RD-CHRGS_UNAVAILABILITY` | Records that ride charges are unavailable for the selected context on the ride-charges screen. |
| `RD-CHRGS_VEHCL-CHARGES_CTA-BTN` | Records a tap to view vehicle charges on the ride-charges screen. |
| `RD-CHRGS-IN-CITY-POPUP` | Records an in-city ride-charges popup being shown. |
| `RD-CHRGS-POPUP_CANCEL_CTA-BTN` | Records a tap on the cancel button in the ride-charges popup. |
| `RD-CHRGS-POPUP_CITIES_CTA-LIST` | Records the user selecting a city from the list in the ride-charges popup. |
| `RH-DETS_BACK_CTA-BTN` | Records tapping back on the ride-history details screen. |
| `RH-DETS_HELP_CTA-BTN` | Records tapping help on the ride-history details screen. |
| `RH-DETS_INVOICE-DETAILS_VER-LIST` | Records interacting with the invoice-details vertical list on ride-history detail. |
| `RH-DETS_JOURNEY-DETS_CTA-BTN` | Records tapping journey-details on the ride-history detail screen. |
| `RH-DETS_MAIL-INVOICE_CTA-BTN` | Records tapping mail-invoice on the ride-history detail screen. |
| `RH-DETS_MAP_CARD` | Records tapping the map card on the ride-history detail screen. |
| `RH-HS_BACK_CTA-BTN` | Records tapping back on the ride-history home screen. |
| `RH-HS_BANNER_IMAGE` | Records interaction with the banner image on the ride-history home screen. |
| `RH-HS_RIDE-HIST_CTA-LIST` | Records tapping a ride entry in the ride-history list. |
| `RIDE-CHARGES` | Records viewing the ride charges screen. |
| `RIDE-DETAILS` | Records viewing the ride details screen. |
| `RIDE-HISTORY-DETAILS` | Records viewing the ride-history details screen. |
| `RIDE-HISTORY-HOMESCREEN` | Records viewing the ride-history home screen. |

### Refer & Earn (22)

| Event Name | Purpose |
|------------|---------|
| `REF-CONTACT_CANCEL_CTA-BTN` | Records a tap on the cancel button on the refer-a-contact screen. |
| `REF-CONTACT_CONTACT-LIST_CTA-BTN` | Records a tap to open the contact list when referring a contact. |
| `REF-CONTACT_MOB-NO_CTA-FORM` | Records the user entering a mobile number in the refer-a-contact form. |
| `REF-CONTACT_NAME_CTA-FORM` | Records the user entering a name in the refer-a-contact form. |
| `REF-CONTACT_REFER_CTA-BTN` | Records a tap on the refer button to submit a contact referral. |
| `REF-CONTACT-LIST-CONTACT-DETAILS_CTA-BTN` | Records a tap selecting a contact's details from the contact list to refer. |
| `REF-CONTACT-PERMISSION_ACCEPT_CTA-BTN` | Records a tap accepting the contacts-access permission for referrals. |
| `REF-CONTACT-PERMISSION_CANCEL_CTA-BTN` | Records a tap declining the contacts-access permission for referrals. |
| `REF-EARNING_CALL_CTA-BTN` | Records a tap to call a referred contact from the referral earnings screen. |
| `REF-EARNING_PENDING_CTA-TAB` | Records a tap on the pending-earnings tab on the referral earnings screen. |
| `REF-EARNING_REFER-AGAIN_CTA-BTN` | Records a tap on the refer-again button on the referral earnings screen. |
| `REF-EARNING_SEARCH_CTA-BTN` | Records a tap on the search button on the referral earnings screen. |
| `REF-EARNING_SUCCESS_CTA-TAB` | Records a tap on the successful-earnings tab on the referral earnings screen. |
| `REF-HS_EARNINGS_CTA-BTN` | Records a tap to view earnings from the refer-and-earn home screen. |
| `REF-HS_REFER-TRACK_CTA-BTN` | Records a tap to track referrals from the refer-and-earn home screen. |
| `REF-HS_SHARE_CTA-BTN` | Records a tap on the share button on the refer-and-earn home screen. |
| `REFER-AND-EARN` | Records the refer-and-earn home screen being viewed/opened. |
| `REFER-AND-EARN-CONTACT` | Records the refer-a-contact screen being viewed/opened. |
| `REFER-AND-EARN-CONTACT-LIST` | Records the contact-list screen for referrals being viewed/opened. |
| `REFER-AND-EARN-CONTACT-PERMISSION` | Records the contacts-permission prompt for referrals being shown. |
| `REFER-AND-EARN-EARNING` | Records the referral earnings screen being viewed/opened. |
| `REFERRAL_INITIATED` | Records that a referral has been initiated by the user. |

### YuCharge Tokens (22)

| Event Name | Purpose |
|------------|---------|
| `RL_YC_SLOT_CONFIRM_CTA` | Records confirming a YuCharge charging slot in rentals. |
| `RL_YC_SLOT_INVOICE_PAGE_EDIT` | Records editing on the YuCharge slot invoice page. |
| `RL_YC_SLOT_PLAN_SCREEN_NOTIFY_CTA` | Records tapping notify-me on the YuCharge slot plan screen. |
| `RL_YC_SLOT_PURCHASED_NOTIFY_ME_CTA` | Records tapping notify-me after a YuCharge slot purchase. |
| `RL_YC_SLOT_SELECTION_BACK_CTA` | Records tapping back on the YuCharge slot-selection screen. |
| `RL_YC_SLOT_SELECTION_SCREEN` | Records viewing the YuCharge slot-selection screen. |
| `TOKEN-CANCEL-FEEDBACK-POPUP` | Records the feedback popup shown when a user cancels a charge token. |
| `TOKEN-CANCEL-FEEDBACK-POPUP_SKIP-CTA-BTN` | Records the user skipping the token cancellation feedback. |
| `TOKEN-CANCEL-FEEDBACK-POPUP_SUBMIT-CTA-BTN` | Records the user submitting feedback after cancelling a token. |
| `TOKEN-CANCEL-POPUP` | Records the token cancellation confirmation popup being shown. |
| `TOKEN-CANCEL-POPUP_CANCEL-TOKEN_CTA-BTN` | Records the user confirming token cancellation in the popup. |
| `TOKEN-CANCEL-POPUP_NOT-NOW_CTA-BTN` | Records the user declining to cancel the token (not now) in the popup. |
| `TOKEN-CREATED` | Records that a charge/swap token was successfully created. |
| `YC_TOKEN_BANNER_CLICKED` | Records the user tapping the YuCharge token banner. |
| `YC_TOKEN_BOOK_CTA_BTN` | Records the user tapping the book button to reserve a YuCharge token. |
| `YC_TOKEN_BOOK_ERROR` | Records an error encountered while booking a YuCharge token. |
| `YC_TOKEN_BOOK_SCREEN_VISIT` | Records the user visiting the YuCharge token booking screen. |
| `YC_TOKEN_BOOK_SUCCESS` | Records a successful YuCharge token booking. |
| `YC_TOKEN_CLOSE_CTA_BTN` | Records the user closing the YuCharge token screen. |
| `YC_TOKEN_SUCCESS_SCREEN_CLOSE_CTA_BTN` | Records the user closing the YuCharge token success screen. |
| `YC_TOKEN_SUCCESS_SCREEN_CTA_BTN` | Records the user tapping the primary CTA on the YuCharge token success screen. |
| `YC_TOKEN_SUCCESS_SCREEN_VISIT` | Records the user landing on the YuCharge token success screen. |

### Settings & Account (17)

| Event Name | Purpose |
|------------|---------|
| `DELETE-ACC_BACK_CTA` | Records a tap on the back CTA in the delete-account flow. |
| `DELETE-ACC_PROCEED_CTA` | Records a tap on the proceed CTA to continue account deletion. |
| `DELETE-ACC-POPUP` | Records that the delete-account confirmation popup was shown. |
| `DELETE-ACC-POPUP_ACTION_CTA` | Records a tap on the action CTA confirming account deletion in the popup. |
| `DELETE-ACC-POPUP_CLOSE_CTA` | Records a tap on the close CTA dismissing the delete-account popup. |
| `DELETE-ACCOUNT-SCREEN` | Records that the delete-account screen was viewed. |
| `SETTINGS` | Records viewing or opening the app settings screen. |
| `STGS-HS_BACK_CTA-BTN` | Records the user tapping the back button on the settings home screen. |
| `STGS-HS_CALL-NOTIF-TOGGLE_CTA-BTN` | Records the user toggling call notification preference in settings. |
| `STGS-HS_CHANGE_LANG_CTA-BTN` | Records the user tapping the change language option in settings. |
| `STGS-HS_DELETE-ACCOUNT_CTA-BTN` | Records the user tapping the delete account option in settings. |
| `STGS-HS_LOGOUT_CTA-BTN` | Records the user tapping the logout button in settings. |
| `STGS-HS_LOGOUT-CANCEL_CTA-BTN` | Records the user cancelling the logout confirmation in settings. |
| `STGS-HS_LOGOUT-CONFIRM_CTA-BTN` | Records the user confirming logout in settings. |
| `STGS-HS_PRIVACY-POLICY_CTA-BTN` | Records the user tapping the privacy policy link in settings. |
| `STGS-HS_TC_CTA-BTN` | Records the user tapping the terms and conditions link in settings. |
| `STGS-HS-LOGOUT-CONFIRM_CTA-BTN` | Records the user confirming logout from the settings screen (variant naming). |

### Permissions (14)

| Event Name | Purpose |
|------------|---------|
| `GO-TO-SETTINGS-LOCATION-CLICK` | Records a tap on the prompt to open device settings to enable location. |
| `LOCATION_FETCH_EVENT` | Records an attempt to fetch the user's current location. |
| `PERM-GPS_TURN-ON-GPS_CTA-BTN` | Records the user tapping to turn on GPS from a permission prompt. |
| `PERM-LOC_ACCEPT_CTA-BTN` | Records the user accepting the location permission. |
| `PERM-LOC_ACCEPT-ON-APP-USE_CTA-BTN` | Records the user granting location permission only while using the app. |
| `PERM-LOC_BANNER_IMAGE` | Records display of the location-permission banner image. |
| `PERM-LOC_DENY_CTA-BTN` | Records the user denying the location permission. |
| `PERM-LOC_ENABLE-LOCATION_CTA-BTN` | Records the user tapping enable-location from a permission prompt. |
| `PERM-LOC_GO-TO-SETTINGS_CTA-BTN` | Records the user tapping go-to-settings to grant location permission. |
| `PERMISSION-LOCATION` | Records the location-permission prompt being shown or its state. |
| `PR-PERMS_ALLOW-BT_CTA-BTN` | Records the user allowing Bluetooth permission in the pre-ride flow. |
| `PR-PERMS_DENY-BT_CTA-BTN` | Records the user denying Bluetooth permission in the pre-ride flow. |
| `SYSTEM-PERMISSIONS-CONTINUE-CTA-BTN` | Records the user tapping continue on the system permissions screen. |
| `SYSTEM-PERMISSIONS-SCREEN` | Records the system permissions request screen being shown. |

### Profile (14)

| Event Name | Purpose |
|------------|---------|
| `PRF-PIC-UPDT_CANCEL_CTA-BTN` | Records the user cancelling a profile-picture update. |
| `PRF-PIC-UPDT_CHOOSE-PHOTO_CTA-BTN` | Records the user tapping choose-photo during a profile-picture update. |
| `PRF-PIC-UPDT_PIC-UPLOADED_SUCCESS` | Records a profile picture being successfully uploaded. |
| `PRF-PIC-UPDT_TAKE-PHOTO_CTA-BTN` | Records the user tapping take-photo during a profile-picture update. |
| `PROFILE-HS` | Records the profile section on the home screen being viewed. |
| `PROFILE-HS_PROFILE-PIC_CTA-BTN` | Records the user tapping the profile-picture control on the profile screen. |
| `PROFILE-HS_SET-PASSWORD_CTA-BTN` | Records the user tapping set-password from the profile screen. |
| `PROFILE-HS_SUBMIT_CTA-BTN` | Records the user submitting profile changes from the profile screen. |
| `PROFILE-PIC-POPUP` | Records display of the profile-picture popup. |
| `PROFILE-PIC-POPUP_CANCEL_CTA-BTN` | Records the user cancelling the profile-picture popup. |
| `PROFILE-PIC-POPUP_CHOOSE-FROM-GALLERY_CTA-BTN` | Records the user choosing a photo from gallery in the profile-picture popup. |
| `PROFILE-PIC-POPUP_CLOSE_CTA-BTN` | Records the user closing the profile-picture popup. |
| `PROFILE-PIC-POPUP_SAVE_CTA-BTN` | Records the user saving a photo from the profile-picture popup. |
| `PROFILE-PIC-POPUP_TAKE-A-PHOTO_CTA-BTN` | Records the user tapping take-a-photo in the profile-picture popup. |

### QR Scan (14)

| Event Name | Purpose |
|------------|---------|
| `BIKE-SCAN_MANUAL` | Records that the user entered manual bike-scan mode to type the bike ID instead of scanning. |
| `BIKE-SCAN_MANUAL_BACK_CTA-BTN` | Records a tap on the back CTA button from the manual bike-scan screen. |
| `BIKE-SCAN-MANUAL` | Records entry into the manual bike-scan flow (alternate naming for manual bike ID entry). |
| `QR-SCAN` | Records a QR scan action for bike unlock/identification. |
| `QR-SCAN_CLOSE_CTA_BTN` | Records a tap on the close button to exit the QR scan screen. |
| `QR-SCAN_ENTER-BIKE-NO_FORM` | Records the user interacting with the manual bike-number entry form on the QR scan screen. |
| `QR-SCAN_ENTER-VEHICLE-NO_CTA-BTN` | Records a tap on the button to manually enter the vehicle number instead of scanning. |
| `QR-SCAN_SCAN-QR_CTA-BTN` | Records a tap on the scan-QR button to initiate code scanning. |
| `QR-SCAN_SCREEN_LAUNCH` | Records the QR scan screen being launched/opened. |
| `QR-SCAN_TORCH-OFF_CTA-BTN` | Records a tap turning the camera torch off on the QR scan screen. |
| `QR-SCAN_TORCH-ON_CTA-BTN` | Records a tap turning the camera torch on for scanning in low light. |
| `QR-SCAN_UNLOCK_CTA-BTN` | Records a tap on the unlock button after scanning a vehicle's QR code. |
| `TORCH-OFF` | Records the user turning off the camera torch during QR scanning. |
| `TORCH-ON` | Records the user turning on the camera torch during QR scanning. |

### KYC/Onboarding (12)

| Event Name | Purpose |
|------------|---------|
| `KYC-CH_CONT-CTA` | Records a tap on the continue button in the KYC check step. |
| `KYC-ST_ADD-CTA` | Records a tap on the add button in the KYC status step. |
| `KYC-ST_BACK-CTA` | Records a tap on the back button in the KYC status step. |
| `KYC-ST_OKAY-CTA` | Records a tap on the okay button in the KYC status step. |
| `KYC-STATUS-SCREEN` | Records display of the KYC status screen. |
| `KYC-UP_AUTO_NEEDS_REVIEW` | Records that automated KYC upload verification flagged the document for manual review. |
| `KYC-UP_AUTO_VERIFICATION_FAILED` | Records that automated KYC upload verification failed. |
| `KYC-UP_AUTO_VERIFIED` | Records that automated KYC upload verification succeeded. |
| `KYC-UP_ID_ADD-CTA` | Records a tap on the add-ID button during KYC document upload. |
| `KYC-UP_ID_CAN-CTA` | Records a tap on the cancel button during KYC ID upload. |
| `KYC-UP_SUBMIT-CTA` | Records a tap on the submit button to upload KYC documents. |
| `PROFILE-HS_KYC_ADD_CTA-BTN` | Records the user tapping to add/start KYC from the profile screen. |

### App & System (10)

| Event Name | Purpose |
|------------|---------|
| `APP-ENTERED-BACKGROUND` | Records when the app moves to the background (user switched away or locked the device). |
| `APP-STORE-RATING` | Records the app-store rating prompt being shown or a rating action taken by the user. |
| `NO_INTERNET_SNACK_BAR` | Records that the no-internet-connection snackbar was displayed. |
| `NOTIFICATION_RECEIVED` | Records that a push notification was received by the app. |
| `SERVER-DOWN` | Records that the app detected a server-down/unavailable condition. |
| `SERVER-DOWN_RETRY_CTA-BTN` | Records a tap on the retry button on the server-down screen. |
| `SERVER-DOWN-SCREEN` | Records display of the server-down screen. |
| `SPLASH-SCREEEN_OPEN` | Records the splash screen opening (misspelled variant). |
| `SPLASH-SCREEN` | Records display of the app splash screen. |
| `SPLASH-SCREEN_OPEN` | Records the splash screen opening. |

### Localization (3)

| Event Name | Purpose |
|------------|---------|
| `LCZN-LANG_CONFIRM_CTA-BTN` | Records a tap on the confirm button in the language-selection screen. |
| `LCZN-LANG_LANGUAGES_VER-LIST` | Records selection of a language from the vertical language list. |
| `LCZN-LANGUAGE` | Records display of or entry into the language/localization screen. |

### Miscellaneous (3)

| Event Name | Purpose |
|------------|---------|
| `(empty string)` | Empty event name, likely a logging placeholder or malformed/uninitialized event with no identifier. |
| `CRICKET_LEADERBOARD-SCREEN` | Records that the cricket campaign leaderboard screen was viewed. |
| `INSTALL-REFERRER-EVENT` | Records the install-referrer attribution data captured at first launch. |

### Yulu Zone (2)

| Event Name | Purpose |
|------------|---------|
| `SUBMIT-YULU-ZONE-REQUEST-CLICK` | Records the user submitting a request for a new or nearby Yulu Zone. |
| `ZONE_PLUS-POPUP` | Records display of the zone-plus (parking/riding zone) popup. |

