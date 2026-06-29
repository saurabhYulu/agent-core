# Developer Event Catalog — Mapping & Coverage

Maps the **448 event-name constants** supplied by the development team to their inferred purpose, and flags whether each one actually appeared in the **last-2-day** snapshot of `yulu_log.event_logs` (documented in [`events.md`](events.md)).

## Coverage summary

| Status | Count | Meaning |
|--------|-------|---------|
| ✅ Logged | 73 | Exact event-name match found in the last-2-day data |
| ⚠️ Variant | 2 | Near-match in the data (differs only by separator/typo) |
| ❌ Not in snapshot | 373 | No match in the last-2-day data |
| **Total** | **448** | Unique developer constants |

> **Why most are "Not in snapshot":** `events.md` only contains event names that *fired within the last 2 days* (2026-06-03 → 2026-06-04). This developer list is the full app catalog — many entries are rare or conditional flows (Prive subscription, SD refunds, BLE error/timeout branches, WYNN key-sharing), or use a naming convention that differs from what is emitted at runtime, so they simply did not occur in that short window. ❌ means **"not seen in 2 days,"** not "does not exist."

### The 2 variant (near-miss) matches

| Developer constant | Logged as |
|--------------------|-----------|
| `SAVER-PACK-PURCHASE-LTR-WARNING-POPUP` |  `SAVER-PACK-PURCHASE-LTR-WARNINGPOPUP` |
| `YULU-MONEY-HOMESCREEN` |  `YULU-MONEY-HOME-SCREEN` |

---

## Full mapping (in developer-supplied order)

Order follows the source list, which roughly traces the app's user flow (launch → login → home → scan → ride → pause/resume → end → wallet → loyalty → support).

| # | Event Name | Category | Purpose | In log? |
|---|------------|----------|---------|---------|
| 1 | `SPLASH-SCREEN` | App Launch | Records that the app splash screen was shown, triggered on app startup. | ✅ Yes |
| 2 | `LANDING-PAGE-OPEN` | Onboarding | Records that the pre-login landing page was displayed to the user. | ❌ No |
| 3 | `GET-STARTED-CLICK` | Onboarding | Records a tap on the "Get Started" button on the landing page. | ❌ No |
| 4 | `AUTOFILL-PHONE-NUMBER` | Login | Records that the user's phone number was auto-filled during login. | ❌ No |
| 5 | `CONTINUE-CLICK` | Login | Records a tap on the "Continue" button to proceed in the login flow. | ❌ No |
| 6 | `LOGIN-CLICK` | Login | Records a tap on the login button to submit credentials/OTP. | ❌ No |
| 7 | `SD-POPUP-OPEN` | Security Deposit | Records that the security deposit popup was shown to the user. | ❌ No |
| 8 | `SD-POPUP-PAY-CLICK` | Security Deposit | Records a tap on the "Pay" button in the security deposit popup. | ❌ No |
| 9 | `OPEN-PRIVE-JOURNEY` | Prive | Records that the user opened the Prive long-term subscription journey. | ❌ No |
| 10 | `PRE-RIDE-MIRACLE-OPEN` | Pre-Ride | Records that the pre-ride screen for a Miracle EV was displayed. | ❌ No |
| 11 | `PRE-RIDE-EV-ACCEPT-CLICK` | Pre-Ride | Records a tap accepting the EV (Miracle) pre-ride terms/instructions. | ❌ No |
| 12 | `PRE-RIDE-MOVE-OPEN` | Pre-Ride | Records that the pre-ride screen for a Move e-moped was displayed. | ❌ No |
| 13 | `PRE-RIDE-MOVE-ACCEPT-CLICK` | Pre-Ride | Records a tap accepting the Move pre-ride terms/instructions. | ❌ No |
| 14 | `PRE-RIDE-MOVE-NOT-NOW-CLICK` | Pre-Ride | Records a tap on "Not Now" dismissing the Move pre-ride screen. | ❌ No |
| 15 | `PRE-RIDE-EV-NOT-NOW-CLICK` | Pre-Ride | Records a tap on "Not Now" dismissing the EV (Miracle) pre-ride screen. | ❌ No |
| 16 | `HOME-OPEN` | Home | Records that the home/map screen was displayed to the user. | ❌ No |
| 17 | `NEAREST-ASSET-DATA` | Home / Map | Records the nearest available vehicle/asset data loaded on the home map. | ❌ No |
| 18 | `NAVIGATE-GMAP-CLICK` | Home / Map | Records a tap to open Google Maps navigation to a vehicle or zone. | ❌ No |
| 19 | `MIRACLE-BTN-CLICK` | Vehicle Selection | Records a tap on the Miracle EV selection button on home. | ❌ No |
| 20 | `MIRACLE-INFO-CLICK` | Vehicle Selection | Records a tap on the Miracle EV info icon to view details. | ❌ No |
| 21 | `MOVE-BTN-CLICK` | Vehicle Selection | Records a tap on the Move e-moped selection button on home. | ❌ No |
| 22 | `MOVE-INFO-CLICK` | Vehicle Selection | Records a tap on the Move e-moped info icon to view details. | ❌ No |
| 23 | `BIKE-CLICK` | Home / Map | Records a tap on a bike marker/icon on the home map. | ❌ No |
| 24 | `ZONE-CLICK` | Yulu Zones | Records a tap on a Yulu Zone marker/icon on the map. | ❌ No |
| 25 | `UNLOCK-CLICK` | Ride Start | Records a tap on the "Unlock" button to begin unlocking a vehicle. | ❌ No |
| 26 | `HOME-TUTORIAL-CLICK` | Tutorial | Records a tap to open the home screen tutorial/walkthrough. | ❌ No |
| 27 | `ON-RIDE-TUTORIAL-CLICK` | Tutorial | Records a tap to open the on-ride tutorial/walkthrough. | ❌ No |
| 28 | `DRAWER-OPEN` | Navigation | Records that the navigation side drawer was opened. | ❌ No |
| 29 | `HOME-SUPPORT-CLICK` | Support | Records a tap on the support/help option from the home screen. | ❌ No |
| 30 | `HOME-CURRENT-LOCATION-CLICK` | Home / Map | Records a tap on the current-location button to recenter the map. | ❌ No |
| 31 | `YULU-KEEP-MESSAGE-CLICK` | Promotions | Records a tap on the Yulu keep/promotional message banner. | ❌ No |
| 32 | `USER-PROFILE-CLICK` | Profile | Records a tap to open the user profile from the drawer. | ❌ No |
| 33 | `NOTIFICATIONS-CLICK` | Notifications | Records a tap to open the notifications list. | ❌ No |
| 34 | `RIDE-HISTORY-CLICK` | Ride History | Records a tap to open the ride history screen. | ❌ No |
| 35 | `TARIFF-CLICK` | Pricing | Records a tap to open the tariff/pricing information screen. | ❌ No |
| 36 | `SAVER-PACKS-CLICK` | Packs | Records a tap to open the saver packs/ride passes screen. | ❌ No |
| 37 | `PROMOTIONS-CLICK` | Promotions | Records a tap to open the promotions/offers screen. | ❌ No |
| 38 | `EARN-FREE-RIDE-CLICK` | Referral | Records a tap on the "Earn Free Ride" referral option. | ❌ No |
| 39 | `FAQS-CLICK` | Support | Records a tap to open the FAQs screen. | ❌ No |
| 40 | `RIDE-SCREEN-DRAWER-OPEN` | Navigation | Records that the side drawer was opened from the ride screen. | ❌ No |
| 41 | `REQUEST-YULU-ZONE-CLICK` | Yulu Zones | Records a tap to request a new Yulu Zone. | ❌ No |
| 42 | `BIKE-SCAN-QR` | Ride Start | Records that the QR code scanner was used to scan a bike. | ❌ No |
| 43 | `BIKE-NUMBER-CLICK` | Ride Start | Records a tap to enter the bike number manually. | ❌ No |
| 44 | `TORCH-ON` | QR Scan | Records that the device torch/flashlight was turned on during scanning. | ✅ Yes |
| 45 | `TORCH-OFF` | QR Scan | Records that the device torch/flashlight was turned off during scanning. | ✅ Yes |
| 46 | `QR-SCAN_CLOSE_CTA_BTN` | QR Scan | Records a tap on the close CTA button on the QR scan screen. | ✅ Yes |
| 47 | `BIKE-SCAN-MANUAL` | Ride Start | Records that the bike was identified via manual number entry. | ✅ Yes |
| 48 | `BIKE-SCAN-COMPLETE` | Ride Start | Records that the bike scan/identification step completed. | ❌ No |
| 49 | `POWER-ON-SUCCESS-PRE-RIDE-SCREEN` | BLE Unlock | Records a successful vehicle power-on shown on the pre-ride screen. | ❌ No |
| 50 | `POWERED-ON-BY-BLE` | BLE Unlock | Records that the vehicle was powered on via a BLE connection. | ❌ No |
| 51 | `BLE-POWEREON-SUCCESS-ON-TAP-HERE` | BLE Unlock | Records a successful BLE power-on after the user taps "Tap Here". | ✅ Yes |
| 52 | `BLE-POWEREON-FAILURE-ON-TAP-HERE` | BLE Unlock | Records a failed BLE power-on after the user taps "Tap Here". | ✅ Yes |
| 53 | `BLE-CONNECTION-SUCCESS-ON-TAP-HERE-MOVE` | BLE Unlock | Records a successful BLE connection to a Move vehicle after tapping "Tap Here". | ❌ No |
| 54 | `BLE-UNLOCK-SUCCESS-ON-TAP-HERE-MOVE` | BLE Unlock | Records a successful BLE unlock of a Move vehicle after tapping "Tap Here". | ❌ No |
| 55 | `BLE-UNLOCK-FAILURE-ON-TAP-HERE-MOVE` | BLE Unlock | Records a failed BLE unlock of a Move vehicle after tapping "Tap Here". | ❌ No |
| 56 | `OVERALL-STATS-CLICK` | Profile / Stats | Records a tap to view the user's overall ride statistics. | ❌ No |
| 57 | `RIDE-DETAILS` | Ride Detail | Records the ride-details screen being shown after a ride ends. | ✅ Yes |
| 58 | `MAIL-INVOICE-CLICK` | Ride Detail | Records a tap to email the ride invoice from ride details. | ❌ No |
| 59 | `SHARE-RIDE-CLICK` | Ride Detail | Records a tap to share ride details with others. | ❌ No |
| 60 | `RIDE-DETAILS-HELP-SUPPORT-CLICK` | Support | Records a tap on help/support from the ride-details screen. | ❌ No |
| 61 | `RIDE-DETAILS-REVIEW-FARE` | Ride Detail | Records a tap to review or dispute the fare on ride details. | ❌ No |
| 62 | `RIDE-DETAILS-BIKE-FAULTY` | Issue Reporting | Records selecting "bike faulty" as an issue from ride details. | ❌ No |
| 63 | `RIDE-DETAILS-BIKE-FAULTY-REPORT-US` | Issue Reporting | Records a tap to report the faulty bike to Yulu from ride details. | ❌ No |
| 64 | `RIDE-DETAILS-REQUEST-YZ` | Yulu Zone | Records a tap to request a new Yulu Zone from ride details. | ❌ No |
| 65 | `RIDE-DETAILS-DIFFERENT-ISSUE` | Issue Reporting | Records selecting a different/other issue option from ride details. | ❌ No |
| 66 | `RIDE-DETAILS-DIFFICULT-FIND-YZ` | Yulu Zone | Records reporting difficulty finding a Yulu Zone from ride details. | ❌ No |
| 67 | `REFER-INVITE-NOW-CLICK` | Referral | Records a tap on "invite now" in the referral flow. | ❌ No |
| 68 | `REFER-INVITE-NOW-CLICK-WHATSAPP` | Referral | Records choosing WhatsApp to send a referral invite. | ❌ No |
| 69 | `REFER-INVITE-NOW-CLICK-EMAIL` | Referral | Records choosing email to send a referral invite. | ❌ No |
| 70 | `REFER-INVITE-NOW-CLICK-MESSAGE` | Referral | Records choosing SMS/message to send a referral invite. | ❌ No |
| 71 | `REFER-CODE-LEARN-MORE-CLICK-EVENT` | Referral | Records a tap on "learn more" about the referral code/program. | ❌ No |
| 72 | `REFER-CODE-COPY-TO-CLIPBOARD` | Referral | Records copying the referral code to the clipboard. | ❌ No |
| 73 | `SUBMIT-YULU-ZONE-REQUEST-CLICK` | Yulu Zone | Records submitting a request for a new Yulu Zone. | ✅ Yes |
| 74 | `EDIT-PROFILE-PIC-CLICK` | Profile | Records a tap to edit the profile picture. | ❌ No |
| 75 | `PROFILE-PIC-UPLOADED` | Profile | Records successful upload of a new profile picture. | ❌ No |
| 76 | `PROFILE-NAME-CLICK` | Profile | Records a tap to edit the profile name field. | ❌ No |
| 77 | `PROFILE-NAME-UPDATED` | Profile | Records the profile name being successfully updated. | ❌ No |
| 78 | `PROFILE-EMAIL-CLICK` | Profile | Records a tap to edit the profile email field. | ❌ No |
| 79 | `PROFILE-EMAIL-UPDATED` | Profile | Records the profile email being successfully updated. | ❌ No |
| 80 | `PROFILE-ID-CARD-CLICK` | Profile/KYC | Records a tap to add or edit the ID card in the profile. | ❌ No |
| 81 | `PROFILE-ID-CARD-UPDATED` | Profile/KYC | Records the ID card being successfully updated. | ❌ No |
| 82 | `PROFILE-PASSWORD-CLICK` | Profile | Records a tap to change the account password. | ❌ No |
| 83 | `PROFILE-PASSWORD-UPDATED` | Profile | Records the password being successfully updated. | ❌ No |
| 84 | `PROFILE-LOGOUT-CLICK` | Profile | Records a tap on logout from the profile screen. | ❌ No |
| 85 | `YULU-MONEY-CLICK` | Wallet | Records a tap to open the Yulu Money/wallet section. | ❌ No |
| 86 | `SD-STATUS-CLICK` | Security Deposit | Records a tap to view the security deposit status. | ❌ No |
| 87 | `ADD-MONEY-CLICK` | Wallet | Records a tap to add money to the wallet. | ❌ No |
| 88 | `TRANSACTIONS-HISTORY-CLICK` | Wallet | Records a tap to view transaction history. | ❌ No |
| 89 | `SAVER-PACKS-SEE-MORE-CLICK` | Plans/Packs | Records a tap on "see more" for saver packs/plans. | ❌ No |
| 90 | `PAY-NOW-CLICK` | Payment | Records a tap on the "pay now" button to initiate payment. | ✅ Yes |
| 91 | `PAY-FROM-WALLET-CLICK` | Payment | Records choosing to pay from the wallet balance. | ❌ No |
| 92 | `SELECTED-PAYMENT-OPTION` | Payment | Records the user selecting a specific payment method/option. | ❌ No |
| 93 | `PAYMENT-SUCCESSFUL` | Payment | Records a payment completing successfully. | ❌ No |
| 94 | `PAYTM-TRANSACTION` | Payment | Records a transaction processed via the Paytm gateway. | ❌ No |
| 95 | `TRANSACTION-SUCCESSFUL` | Payment | Records a transaction completing successfully. | ❌ No |
| 96 | `TRANSACTION-FAILED` | Payment | Records a transaction failing. | ❌ No |
| 97 | `TRANSACTION-CANCELLED` | Payment | Records a transaction being cancelled by the user or gateway. | ❌ No |
| 98 | `TRANSACTION-CONNECTION-ERROR` | Payment | Records a transaction failing due to a connection/network error. | ❌ No |
| 99 | `RIDE-SCREEN-SUPPORT-CLICK` | On-Ride/Support | Records a tap on support from the on-ride screen. | ❌ No |
| 100 | `RIDE-SCREEN-LOCATE-CLICK` | On-Ride | Records a tap to locate the vehicle from the ride screen. | ❌ No |
| 101 | `LOCK-DID-NOT-OPEN-CLICK` | BLE/Unlock | Records reporting that the bike lock did not open. | ❌ No |
| 102 | `SAFETY-RULES-CLICK` | On-Ride | Records a tap to view ride safety rules. | ❌ No |
| 103 | `ON-RIDE-POWER-ON-CLICK` | On-Ride | Records a tap to power on the vehicle during a ride. | ❌ No |
| 104 | `RIDE-SCREEN-CHAT-POPUP` | On-Ride/Support | Records the support chat popup being shown on the ride screen. | ❌ No |
| 105 | `RIDE-SCREEN-REPORT-ISSUE-POPUP` | On-Ride/Issue | Records the report-issue popup being shown on the ride screen. | ❌ No |
| 106 | `RIDE-SCREEN-SEARCH-YZ-POPUP` | On-Ride/Yulu Zone | Records the search-Yulu-Zone popup being shown on the ride screen. | ❌ No |
| 107 | `RIDE-SCREEN-SEARCH-ZONES-CLICK` | On-Ride/Yulu Zone | Records a tap to search for parking zones from the ride screen. | ❌ No |
| 108 | `PAUSE-RIDE-CLICK` | On-Ride | Records a tap on the pause-ride button. | ❌ No |
| 109 | `ACTUAL-PAUSE-RIDE` | On-Ride | Records the confirmed pause-ride action executing. | ❌ No |
| 110 | `RESUME-RIDE-CLICK` | On-Ride | Records a tap on the resume-ride button. | ❌ No |
| 111 | `RESUME-RIDE-CONFIRM` | On-Ride | Records the user confirming the resume-ride action. | ❌ No |
| 112 | `ACTUAL-RESUME-RIDE` | On-Ride | Records the confirmed resume-ride action executing. | ❌ No |
| 113 | `END-RIDE-CLICK` | Ride Lifecycle | Records the user tapping the End Ride button to initiate ride completion. | ❌ No |
| 114 | `END-RIDE-CONFIRM` | Ride Lifecycle | Records the user confirming the end-ride action in the confirmation prompt. | ❌ No |
| 115 | `ACTUAL-END-RIDE` | Ride Lifecycle | Records the actual completion of the ride once the end-ride flow finishes. | ❌ No |
| 116 | `RIDE-END-BY-SERVER` | Ride Lifecycle | Records that the ride was ended by the server rather than by the user. | ❌ No |
| 117 | `NO-PAUSE-AT-YZ-POPUP` | Yulu Zone | Records the popup shown when a user cannot pause the ride at the current Yulu Zone. | ❌ No |
| 118 | `NOT-AT-YZ-POPUP` | Yulu Zone | Records the popup shown when the user is not within a valid Yulu Zone to end the ride. | ❌ No |
| 119 | `RETRY-END-RIDE-POPUP` | Ride Lifecycle | Records the popup prompting the user to retry ending the ride after a failure. | ✅ Yes |
| 120 | `UNLOCK-THROUGH-SERVER` | BLE / Unlock | Records a server-initiated vehicle unlock fallback when BLE unlock is unavailable. | ❌ No |
| 121 | `EXTEND-PAUSE-CLICK` | Ride Lifecycle | Records the user tapping to extend the ride pause duration. | ❌ No |
| 122 | `ACTUAL-EXTEND-PAUSE-CLICK` | Ride Lifecycle | Records the confirmed action that actually extends the pause duration. | ✅ Yes |
| 123 | `BLE-POWERON-COMMAND-TO-RESUME` | BLE / Resume | Records a BLE power-on command sent to resume a paused ride. | ✅ Yes |
| 124 | `BLE-POWERON-FAILED-TO-RESUME` | BLE / Resume | Records that the BLE power-on command to resume the ride failed. | ❌ No |
| 125 | `BLE-POWERON-SUCCESS-TO-RESUME` | BLE / Resume | Records that the BLE power-on command to resume the ride succeeded. | ❌ No |
| 126 | `BLE-UNLOCK-COMMAND-TO-RESUME-MOVE` | BLE / Resume (Move) | Records a BLE unlock command sent to resume a paused Move e-bike ride. | ❌ No |
| 127 | `BLE-UNLOCK-SUCCESS-TO-RESUME-MOVE` | BLE / Resume (Move) | Records that the BLE unlock to resume a Move ride succeeded. | ❌ No |
| 128 | `BLE-UNLOCK-FAILED-TO-RESUME-MOVE` | BLE / Resume (Move) | Records that the BLE unlock to resume a Move ride failed. | ❌ No |
| 129 | `RETRY-POWER-ON-FAILED` | BLE / Resume | Records that a retried power-on attempt failed during ride resume. | ❌ No |
| 130 | `BLE-POWERON-COMMAND-ONRIDE` | BLE / On-Ride | Records a BLE power-on command sent while a ride is active. | ✅ Yes |
| 131 | `BLE-UNLOCK-COMMAND-ONRIDE` | BLE / On-Ride | Records a BLE unlock command sent while a ride is active. | ❌ No |
| 132 | `BLE-POWERON-FAILED-ONRIDE` | BLE / On-Ride | Records a failed BLE power-on command during an active ride. | ❌ No |
| 133 | `BLE-UNLOCK-FAILED-TO-ONRIDE` | BLE / On-Ride | Records a failed BLE unlock command during an active ride. | ❌ No |
| 134 | `BLE-POWERON-SUCCESS-ON-RIDE` | BLE / On-Ride | Records a successful BLE power-on command during an active ride. | ✅ Yes |
| 135 | `BLE-UNLOCK-SUCCESS-ON-RIDE` | BLE / On-Ride | Records a successful BLE unlock command during an active ride. | ❌ No |
| 136 | `SUPPORT-TICKET-CREATED` | Support | Records that the user created a new support ticket. | ✅ Yes |
| 137 | `SUPPORT-VIEW-TICKETS-TAPPED` | Support | Records the user tapping to view their list of support tickets. | ❌ No |
| 138 | `SUPPORT-TICKET-DETAILS-VIEWED` | Support | Records the user opening the details of a specific support ticket. | ❌ No |
| 139 | `SUPPORT-TICKET-REPLY-TAPPED` | Support | Records the user tapping the reply action on a support ticket. | ❌ No |
| 140 | `SUPPORT-TICKET-REPLIED` | Support | Records that the user submitted a reply on a support ticket. | ❌ No |
| 141 | `MOVE-RIDE-START-HELPER-BIKE-LOCKED` | Move / Ride Start | Records the start-helper state showing the Move bike as currently locked. | ❌ No |
| 142 | `MOVE-RIDE-START-HELPER-BIKE-UNLOCKED` | Move / Ride Start | Records the start-helper state showing the Move bike as now unlocked. | ❌ No |
| 143 | `MOVE-RIDE-START-HELPER-UNLOCK-TAPPED` | Move / Ride Start | Records the user tapping unlock within the Move ride-start helper. | ❌ No |
| 144 | `KYC-SKIP-CLICK` | KYC | Records the user tapping to skip the KYC step. | ❌ No |
| 145 | `KYC-CONTINUE-CLICK` | KYC | Records the user tapping continue to proceed through KYC. | ❌ No |
| 146 | `KYC-UPLOADED` | KYC | Records that the user successfully uploaded their KYC document. | ❌ No |
| 147 | `PRIVE-CLICK` | Prive | Records the user tapping to enter the Prive subscription section. | ❌ No |
| 148 | `PRIVE-GET-STARTED` | Prive | Records the user tapping Get Started on the Prive onboarding. | ❌ No |
| 149 | `PRIVE-PAY-CLICKED` | Prive / Payment | Records the user tapping pay to purchase a Prive subscription. | ❌ No |
| 150 | `PRIVE-SUPPORT-CLICKED` | Prive / Support | Records the user tapping support within the Prive flow. | ❌ No |
| 151 | `PRIVE-PAYMENT-SUCCESS` | Prive / Payment | Records a successful Prive subscription payment. | ❌ No |
| 152 | `PRIVE-AWAITING-DELIVERY-SUPPORT-CLICK` | Prive / Support | Records the user tapping support while awaiting Prive vehicle delivery. | ❌ No |
| 153 | `PRIVE-VEHICLE-RECEIVED-CLICKED` | Prive | Records the user confirming receipt of their Prive vehicle. | ❌ No |
| 154 | `PRIVE-BATTERY-SWAP` | Prive / Battery | Records a battery swap action for a Prive vehicle. | ❌ No |
| 155 | `PRIVE-START-JOURNEY` | Prive / Ride | Records the user starting a journey on their Prive vehicle. | ❌ No |
| 156 | `PRIVE-STOP-JOURNEY` | Prive / Ride | Records the user stopping a journey on their Prive vehicle. | ❌ No |
| 157 | `PRIVE-LOCATE-BIKE` | Prive | Records the user tapping to locate their Prive bike. | ❌ No |
| 158 | `PRIVE-RETURN-BIKE` | Prive | Records the user initiating the return of their Prive bike. | ❌ No |
| 159 | `PRIVE-VEHICLE-RETURN-CLICKED` | Prive | Records the user tapping to confirm the Prive vehicle return. | ❌ No |
| 160 | `PRIVE-FAQ-CLICK` | Prive | Records the user tapping to view Prive FAQs. | ❌ No |
| 161 | `PRIVE-EXTEND-CLICKED` | Prive | Records the user tapping to extend their Prive subscription. | ❌ No |
| 162 | `POWER-ON-CLICK` | BLE / Unlock | Records the user tapping to power on the vehicle. | ❌ No |
| 163 | `ON-RIDE-PROMOTIONS-CLICK` | Promotions | Records the user tapping the promotions option during an active ride. | ❌ No |
| 164 | `ON-RIDE-PROMOTIONS-SELECTED` | Promotions | Records the user selecting a specific promotion during an active ride. | ❌ No |
| 165 | `PROMOTION-APPLIED` | Promotions | Records that a promotion was successfully applied. | ❌ No |
| 166 | `ON-RIDE-PROMOTIONS-APPLY-CLICK` | Promotions | Records the user tapping apply on a promotion during an active ride. | ❌ No |
| 167 | `PROMOTIONS-ADD-CLICK` | Promotions | Records the user tapping to add a promotion or coupon. | ❌ No |
| 168 | `PROMOTIONS-VIEW-DETAILS-CLICK` | Promotions | Records the user tapping to view details of a promotion. | ❌ No |
| 169 | `OFFERS-VIEW-DETAILS-CLICK` | Offers/Promotions | Records the user tapping "View Details" on an offer/promotion card. | ❌ No |
| 170 | `FORGOT-PWD-CLICK` | Auth/Login | Records the user tapping the "Forgot Password" link on the login screen. | ❌ No |
| 171 | `REQUEST-OTP-CLICK` | Auth/OTP | Records the user tapping to request an OTP for login/verification. | ❌ No |
| 172 | `RESEND-OTP-CLICK` | Auth/OTP | Records the user tapping to resend the OTP. | ❌ No |
| 173 | `GET-NEW-OTP-CLICK` | Auth/OTP | Records the user tapping to get a fresh OTP. | ❌ No |
| 174 | `RESEND-OTP-BY-CALL-CLICK` | Auth/OTP | Records the user tapping to receive the OTP via phone call instead of SMS. | ❌ No |
| 175 | `RESEND-OTP-ON-CALL` | Auth/OTP | Records that an OTP resend via phone call was triggered/delivered. | ❌ No |
| 176 | `CHANGE-PWD-SUBMIT` | Auth/Account | Records submission of the change-password form. | ❌ No |
| 177 | `SIGN-UP-CLICK` | Auth/Signup | Records the user tapping the sign-up button to start registration. | ❌ No |
| 178 | `SIGN-UP-VERIFY-CLICK` | Auth/Signup | Records the user tapping to verify details during sign-up. | ❌ No |
| 179 | `USER-LOGGED-IN` | Auth/Login | Records a successful user login outcome. | ✅ Yes |
| 180 | `USER-SIGNED-UP` | Auth/Signup | Records a successful new-user registration outcome. | ❌ No |
| 181 | `TRUECALLER-USABLE-TRUE` | Auth/Truecaller | Records that Truecaller login is available/usable on the device. | ✅ Yes |
| 182 | `YLP-GET-STARTED-CLICK` | Loyalty/YLP | Records the user tapping "Get Started" on the YLP loyalty intro. | ❌ No |
| 183 | `YLP-GET-STARTED-CLOSE-CLICK` | Loyalty/YLP | Records the user closing/dismissing the YLP "Get Started" prompt. | ❌ No |
| 184 | `YLP-INTRO-PAGE-OPEN` | Loyalty/YLP | Records that the YLP loyalty intro page was shown. | ❌ No |
| 185 | `DRAWER-YLP-CLICK` | Loyalty/YLP | Records the user tapping the YLP entry from the navigation drawer. | ❌ No |
| 186 | `HOW-TO-EARN-YLP-CLICK` | Loyalty/YLP | Records the user tapping "How to earn" YLP points info. | ❌ No |
| 187 | `YLP-TRANSACTION-HISTORY-CLICK` | Loyalty/YLP | Records the user tapping to view YLP transaction history. | ❌ No |
| 188 | `YLP-HOME-REDEEM-CLICK` | Loyalty/YLP | Records the user tapping redeem on the YLP home screen. | ❌ No |
| 189 | `YLP-ITEM-REDEEM-CLICK` | Loyalty/YLP | Records the user tapping to redeem a specific YLP reward item. | ❌ No |
| 190 | `FROM-YLP-TO-WALLET` | Loyalty/YLP | Records conversion/transfer of YLP coins into the Yulu wallet. | ❌ No |
| 191 | `YLP-ITEM-REDEEM-READ-MORE-CLICK` | Loyalty/YLP | Records the user tapping "Read more" on a YLP redemption item. | ❌ No |
| 192 | `YLP-T-AND-C-CLICK` | Loyalty/YLP | Records the user tapping the YLP terms and conditions link. | ❌ No |
| 193 | `YLP-ON-RIDE-COMPLETE-CLICK` | Loyalty/YLP | Records the user tapping a YLP prompt shown on ride completion. | ❌ No |
| 194 | `YLP-DIALOG-EARNED-YULU-COINS` | Loyalty/YLP | Records that the dialog announcing earned Yulu coins was shown. | ❌ No |
| 195 | `YLP-GOTO-YULU-MONEY-PAGE` | Loyalty/YLP | Records navigation from YLP to the Yulu Money/wallet page. | ❌ No |
| 196 | `YLP-SD-NOT-PAID-DIALOG` | Loyalty/YLP | Records that a dialog warning the security deposit is unpaid was shown in YLP flow. | ❌ No |
| 197 | `YLP-REDEEMED-SUCCESS` | Loyalty/YLP | Records a successful YLP redemption outcome. | ❌ No |
| 198 | `YLP-REDEEMED-FAILED` | Loyalty/YLP | Records a failed YLP redemption outcome. | ❌ No |
| 199 | `SD-REFUND-REQUEST` | Security Deposit | Records the user initiating a security-deposit refund request. | ❌ No |
| 200 | `SD-REFUND-REQUEST-OK` | Security Deposit | Records the user confirming/approving the SD refund request. | ❌ No |
| 201 | `SD-REFUND-REQUEST-CANCEL` | Security Deposit | Records the user cancelling the SD refund request. | ❌ No |
| 202 | `YULU-ZONE-CLICK` | Yulu Zones | Records the user tapping a Yulu Zone on the map. | ❌ No |
| 203 | `DESTINATION-NAVIGATION-CLICK` | Destination Search | Records the user tapping to start navigation to a chosen destination. | ❌ No |
| 204 | `SET-DESTINATION-ON-THE-MAP-CLICK` | Destination Search | Records the user tapping to set a destination directly on the map. | ✅ Yes |
| 205 | `SET-DESTINATION-ON-THE-MAP-SUBMIT-CLICK` | Destination Search | Records the user submitting/confirming the destination picked on the map. | ✅ Yes |
| 206 | `CLEAR-ROUTE-CLICK` | Destination Search | Records the user tapping to clear the current planned route. | ❌ No |
| 207 | `CLEAR-ROUTE-CLICK-ON-RIDE` | Destination Search | Records the user clearing the planned route while on an active ride. | ❌ No |
| 208 | `CHANGE-DROP-YULU-ZONE-CLICK` | Yulu Zones | Records the user tapping to change the drop-off Yulu Zone. | ❌ No |
| 209 | `CHANGE-DROP-YULU-ZONE-CONFIRM-CLICK` | Yulu Zones | Records the user confirming the changed drop-off Yulu Zone. | ❌ No |
| 210 | `DESTINATION-SEARCH-CHARACTER-TYPE` | Destination Search | Records each character typed in the destination search field. | ✅ Yes |
| 211 | `ANNOUNCEMENT-POPUP-CLICK` | Announcements | Records the user tapping the announcement popup. | ❌ No |
| 212 | `ANNOUNCEMENT-POPUP-READ-MORE-CLICK` | Announcements | Records the user tapping "Read more" on the announcement popup. | ❌ No |
| 213 | `CHANGE-DESTINATION-CLICK` | Destination Search | Records the user tapping to change the selected destination. | ❌ No |
| 214 | `HELP-AND-SUPPORT-ICON-CLICK` | Support | Records the user tapping the help-and-support icon. | ❌ No |
| 215 | `DESTINATION-SEARCH-CLICK` | Destination Search | Records the user tapping into/opening the destination search flow. | ✅ Yes |
| 216 | `DESTINATION-SEARCH-MOVE-ZONE-SELECTION-CLICK` | Destination Search | Records the user selecting a Move (e-bike) zone in destination search. | ❌ No |
| 217 | `DESTINATION-SEARCH-MIRACLE-ZONE-SELECTION-CLICK` | Destination Search | Records the user selecting a Miracle (EV) zone in destination search. | ❌ No |
| 218 | `DESTINATION-SEARCH-ZONE-DETAILS-MOVE-CLICK` | Destination Search | Records the user opening Move zone details from destination search. | ❌ No |
| 219 | `DESTINATION-SEARCH-ZONE-DETAILS-MIRACLE-CLICK` | Destination Search | Records the user opening Miracle zone details from destination search. | ❌ No |
| 220 | `DESTINATION-SEARCH-ZONE-DETAILS-PHOTOS-CLICK` | Destination Search | Records the user tapping zone photos in the zone details view. | ❌ No |
| 221 | `DESTINATION-SEARCH-TYPE-SCREEN-CANCEL-CLICK` | Destination Search | Records the user cancelling the destination-search type screen. | ❌ No |
| 222 | `CHANGE-DROP-YULU-ZONE-CLICK-ON-RIDE` | Yulu Zones | Records the user tapping to change the drop-off Yulu Zone during an active ride. | ❌ No |
| 223 | `CHANGE-DROP-YULU-ZONE-CONFIRM-CLICK-ON-RIDE` | Yulu Zones | Records the user confirming the changed drop-off Yulu Zone during an active ride. | ❌ No |
| 224 | `CHANGE-DESTINATION-CLICK-ON-RIDE` | Destination Search | Records the user tapping to change the destination during an active ride. | ❌ No |
| 225 | `PAUSE-QUICK-SELECT-CLICK` | Ride Controls | Records the user tapping a quick-select option to pause the ride. | ❌ No |
| 226 | `RATE-PLAYSTORE-SURE-CLICK` | App Rating | Records the user agreeing to rate the app on the Play Store prompt. | ❌ No |
| 227 | `RATE-PLAYSTORE-MAY-BE-LATER-CLICK` | App Rating | Records the user deferring the Play Store rating prompt with "Maybe later". | ❌ No |
| 228 | `END-RIDE-BLE-STATUS-CHECKED` | End Ride / BLE | Records that the bike's BLE status was checked during the end-ride flow. | ❌ No |
| 229 | `END-RIDE-BIKE-NOT-LOCKED-POPUP` | End Ride | Records a popup shown when the bike is not locked at end-ride. | ❌ No |
| 230 | `END-RIDE-NOT-AT-YZ-POPUP` | End Ride / Yulu Zone | Records a popup shown when the user tries to end a ride outside a Yulu Zone. | ❌ No |
| 231 | `END-RIDE-AT-DIFFERENT-ZONE` | End Ride / Yulu Zone | Records that the ride was ended at a Yulu Zone different from the expected one. | ❌ No |
| 232 | `REFERRAL-URL` | Referral | Records generation or use of a referral URL. | ❌ No |
| 233 | `REFER-CODE` | Referral | Records generation or display of the user's referral code. | ❌ No |
| 234 | `GST-INFO-CLICK-WALLET` | GST Info | Records the user tapping the GST info link on the wallet screen. | ❌ No |
| 235 | `GST-INFO-CLICK-TARIFF` | GST Info | Records the user tapping the GST info link on the tariff screen. | ❌ No |
| 236 | `GST-INFO-CLICK-LEASE` | GST Info | Records the user tapping the GST info link on the lease screen. | ❌ No |
| 237 | `GST-INFO-CLICK-PRIVE` | GST Info | Records the user tapping the GST info link on the Prive screen. | ❌ No |
| 238 | `GST-INFO-CLICK-SAVER-PACK` | GST Info | Records the user tapping the GST info link on the saver-pack screen. | ❌ No |
| 239 | `ENABLE-LOCATION-CLICK` | Permissions | Records the user tapping to enable location permission. | ❌ No |
| 240 | `ONBOARDING-TUTORIAL-SKIP-CLICK` | Onboarding | Records the user skipping the onboarding tutorial. | ❌ No |
| 241 | `LOGIN-WITH-TRUECALLER-CLICK` | Login / Auth | Records the user tapping to log in via Truecaller. | ❌ No |
| 242 | `LOGIN-WITH-TRUECALLER-SUCCESS` | Login / Auth | Records a successful Truecaller login outcome. | ❌ No |
| 243 | `LOGIN-ISSUES-CLICK` | Login / Auth | Records the user tapping the "login issues" help link. | ✅ Yes |
| 244 | `FORGOT-PASSWORD-CLICK` | Login / Auth | Records the user tapping the forgot-password link. | ❌ No |
| 245 | `SIGN-IN-WITH-OTP-CLICK` | Login / Auth | Records the user choosing to sign in using OTP. | ❌ No |
| 246 | `SIGN-IN-WITH-PASSWORD-CLICK` | Login / Auth | Records the user choosing to sign in using a password. | ❌ No |
| 247 | `FORGOT-PASSWORD-SUBMIT-CLICK` | Login / Auth | Records the user submitting the forgot-password form. | ❌ No |
| 248 | `SD-POPUP-PAY-NOW-CLICK` | Security Deposit | Records the user tapping "Pay Now" on the security-deposit popup. | ❌ No |
| 249 | `SD-POPUP-PAY-LATER-CLICK` | Security Deposit | Records the user tapping "Pay Later" on the security-deposit popup. | ❌ No |
| 250 | `GO-TO-SETTINGS-LOCATION-CLICK` | Permissions | Records the user tapping to open device settings for location. | ✅ Yes |
| 251 | `RESET-PASSWORD-CONTINUE-CLICK` | Login / Auth | Records the user tapping continue on the reset-password screen. | ❌ No |
| 252 | `ANNOUNCEMENT-POPUP-CLOSE-CLICK` | Announcements | Records the user closing an announcement popup. | ❌ No |
| 253 | `END-RIDE-SERVER-API-CALL` | End Ride / Server Sync | Records that the end-ride request was sent to the server. | ❌ No |
| 254 | `PROCESSING-END-RIDE-RESPONSE` | End Ride / Server Sync | Records that the end-ride server response is being processed. | ❌ No |
| 255 | `CANT-PROCESS-END-RIDE-RESPONSE` | End Ride / Server Sync | Records a failure to process the end-ride server response. | ❌ No |
| 256 | `POWER-ON-COMMAND-PRE-RIDE-SCREEN` | Start Ride / BLE | Records issuing a power-on command from the pre-ride screen. | ❌ No |
| 257 | `RETRY-POWER-ON-PRE-RIDE-SCREEN` | Start Ride / BLE | Records a retry of the power-on command on the pre-ride screen. | ❌ No |
| 258 | `ON-RIDE-SCREEN-APPEARED` | Ride State Sync | Records that the active on-ride screen was displayed. | ❌ No |
| 259 | `RETRY-POWER-ON-ONRIDE` | Ride State / BLE | Records a retry of the power-on command during an active ride. | ❌ No |
| 260 | `UNLOCK-BTN-CLICKED-TO-RESUME-JOURNEY` | Ride Controls | Records the user tapping unlock to resume a paused journey. | ❌ No |
| 261 | `BLE-TIMEOUT` | BLE/Connectivity | Records that a BLE operation timed out. | ❌ No |
| 262 | `BLE-UNLOCK-COMMAND-ON-PRERIDE-SCREEN` | Start Ride / BLE | Records issuing a BLE unlock command from the pre-ride screen. | ❌ No |
| 263 | `BIKE-UNLOCKED` | BLE/Connectivity | Records that the bike was successfully unlocked. | ❌ No |
| 264 | `BLE-FAILED-TO-UNLOCK-PRE-RIDE-SCREEN` | Start Ride / BLE | Records a failed BLE unlock attempt on the pre-ride screen. | ❌ No |
| 265 | `POWER-ON-FAILURE-PRE-RIDE-SCREEN` | Start Ride / BLE | Records a failed power-on attempt on the pre-ride screen. | ❌ No |
| 266 | `BLE-TIMEOUT-TO-RETRY-POWER-ON-PRE-RIDE-SCREEN` | Start Ride / BLE | Records a BLE timeout triggering a power-on retry on the pre-ride screen. | ❌ No |
| 267 | `BLE-TIMEOUT-TO-UNLOCK-ON-PRE-RIDE-SCREEN` | Start Ride / BLE | Records a BLE timeout during an unlock attempt on the pre-ride screen. | ❌ No |
| 268 | `BIKE-LOCKED-FROM-BLE` | BLE/Connectivity | Records that the bike was locked via a BLE command. | ❌ No |
| 269 | `BIKE-POWERED-OFF-FROM-BLE` | BLE/Connectivity | Records that the bike was powered off via a BLE command. | ❌ No |
| 270 | `WHEEL-MOVING-POP-UP` | Ride Safety | Records a popup shown when wheel movement is detected unexpectedly. | ❌ No |
| 271 | `HAS-OPEN-JOURNEY-DATA-MISSING` | Ride State Sync | Records that an open-journey state was found but its data is missing. | ❌ No |
| 272 | `BLE-COMMAND-TO-LOCK-BIKE` | BLE/Connectivity | Records issuing a BLE command to lock the bike. | ✅ Yes |
| 273 | `START-RIDE-SCAN-ERROR-POP-UP-GOT-IT-CLICK` | Start Ride / BLE | Records the user dismissing a start-ride scan error popup with "Got it". | ❌ No |
| 274 | `OUT-OF-YZ-POPUP-UNLOCK-CLICK` | Yulu Zone | Records the user tapping unlock on the out-of-Yulu-Zone popup. | ❌ No |
| 275 | `OUT-OF-YZ-POPUP-CANCEL-CLICK` | Yulu Zone | Records the user cancelling the out-of-Yulu-Zone popup. | ❌ No |
| 276 | `BLE-SCANNING-START` | BLE/Connectivity | Records the start of BLE peripheral scanning. | ❌ No |
| 277 | `BLE-DISCOVERED-PERIPHERALS` | BLE/Connectivity | Records that BLE peripherals were discovered during scanning. | ❌ No |
| 278 | `BLE-DISCOVERED-ACTUAL-PERIPHERAL` | BLE/Connectivity | Records that the target bike's BLE peripheral was discovered. | ❌ No |
| 279 | `BLE-CONNECTED` | BLE/Connectivity | Records a successful BLE connection to the bike. | ❌ No |
| 280 | `CHECK-USER-NEAR-BIKE-AND-SERVER-COMM` | Start Ride / Server Sync | Records a check verifying the user is near the bike and communicating with the server. | ❌ No |
| 281 | `START-RIDE-FROM-BLE` | Ride Start / BLE | Records that a ride start was initiated via the BLE bike-unlock path. | ❌ No |
| 282 | `START-RIDE-FROM-SERVER` | Ride Start / Server | Records that a ride start was initiated via the server command path. | ❌ No |
| 283 | `UNABLE-TO-START-RIDE` | Ride Start / Error | Records a failure to start the ride after attempting unlock/power-on. | ❌ No |
| 284 | `START-POLLING-TO-CHECK-LOCK-STATE` | State Sync | Records that polling began to query the bike's lock state during start. | ❌ No |
| 285 | `RIDE-STARTED` | Ride Lifecycle | Records that the ride has successfully begun. | ❌ No |
| 286 | `BIKE-POWERED-ON-FROM-SERVER` | State Sync / Server | Records that the server confirmed the bike was powered on. | ❌ No |
| 287 | `RE-INITIATE-PROCESS` | Flow Control | Records that the unlock/start process was restarted after a prior attempt. | ❌ No |
| 288 | `BLE-TIMER-CALL-BACK` | BLE Timing | Records a BLE timer callback firing during the connection/command flow. | ❌ No |
| 289 | `BLE-POWER-OFF-FAILED` | BLE Command / Error | Records that a BLE power-off command failed on the bike. | ❌ No |
| 290 | `BLE-LOCK-DISCONNECTED` | BLE Connection | Records that the BLE link to the bike lock disconnected. | ❌ No |
| 291 | `APP-ENTERED-BACKGROUND` | App Lifecycle | Records that the app moved to the background, likely during a BLE/ride operation. | ✅ Yes |
| 292 | `BLE-TIMER-EXECUTION-CALLED` | BLE Timing | Records that a scheduled BLE timer execution was invoked. | ✅ Yes |
| 293 | `BLE-FAILED-TO-LOCK-BIKE` | BLE Command / Error | Records that a BLE command to lock the bike failed. | ✅ Yes |
| 294 | `BLE-NINE-SECONDS-TIMER-CALLBACK` | BLE Timing | Records the 9-second BLE timeout timer callback firing. | ❌ No |
| 295 | `CONTROLLER-TIMER-CALLBACK` | Timing / Internal | Records a controller-level timer callback firing during the ride flow. | ❌ No |
| 296 | `BLE-FAILED-TO-CONNECT` | BLE Connection / Error | Records that the app failed to establish a BLE connection to the bike. | ❌ No |
| 297 | `BLE-TIMEOUT-TO-POWER-OFF-ON-TRIP-IN-PROGRESS` | BLE Timeout / On-Ride | Records a BLE timeout while sending power-off during an active trip. | ❌ No |
| 298 | `BLE-TIMEOUT-TO-POWER-ON-TRIP-IN-PROGRESS` | BLE Timeout / On-Ride | Records a BLE timeout while sending power-on during an active trip. | ❌ No |
| 299 | `BLE-TIMEOUT-TO-UNLOCK-MOVE-TRIP-IN-PROGRESS` | BLE Timeout / On-Ride | Records a BLE timeout while unlocking a Move e-bike during an active trip. | ❌ No |
| 300 | `DISMISS-BUTTON-TAPPED-ON-TRIP-IN-PROGRESS` | UI / On-Ride | Records the user tapping Dismiss on a trip-in-progress prompt. | ❌ No |
| 301 | `SCAN-TO-UNLOCK-TAPPED-ON-TRIP-IN-PROGRESS` | UI / On-Ride | Records the user tapping Scan-to-unlock during a trip in progress. | ❌ No |
| 302 | `OR-INFO_PAY-PENALTY_CTA-BTN` | On-Ride Info Popup | Records a tap on the Pay-Penalty CTA in the on-ride info popup. | ✅ Yes |
| 303 | `OR-INFO_MOVE-CLOSER-TRY-AGAIN_CTA-BTN` | On-Ride Info Popup | Records a tap on the Move-closer-and-try-again CTA in the on-ride info popup. | ✅ Yes |
| 304 | `OR-INFO_FAILED-TRY-AGAIN_CTA-BTN` | On-Ride Info Popup | Records a tap on the Try-again CTA after a failure in the on-ride info popup. | ✅ Yes |
| 305 | `OR-INFO_FAILED-CHAT_CTA-BTN` | On-Ride Info Popup | Records a tap on the Chat/support CTA after a failure in the on-ride info popup. | ✅ Yes |
| 306 | `GET_INFO_SAYS_BIKE_IS_POWERED_ON` | State Sync / GET_INFO | Records that a GET_INFO query reported the bike is powered on. | ✅ Yes |
| 307 | `GET_INFO_SAYS_BIKE_IS_LOCKED` | State Sync / GET_INFO | Records that a GET_INFO query reported the bike is locked. | ✅ Yes |
| 308 | `GET_INFO_COMMAND_SENT` | State Sync / GET_INFO | Records that a GET_INFO command was dispatched to query bike state. | ✅ Yes |
| 309 | `GET_INFO_COMMAND_FAILED` | State Sync / GET_INFO | Records that a GET_INFO command failed to complete. | ✅ Yes |
| 310 | `GET_INFO_COMMAND_SUCCESS` | State Sync / GET_INFO | Records that a GET_INFO command completed successfully. | ✅ Yes |
| 311 | `GET_INFO_COMMAND_INVALID_RESPONSE` | State Sync / GET_INFO | Records that a GET_INFO command returned an invalid/unparseable response. | ✅ Yes |
| 312 | `ER_END-RIDE_POP_UP` | End Ride / Popup | Records that the end-ride popup was shown to the user. | ✅ Yes |
| 313 | `ER_END-RIDE-API-RESPONSE-ERROR` | End Ride / Error | Records an error response from the end-ride API call. | ✅ Yes |
| 314 | `START-RIDE-OUT-OF-YZ-WARNING-POPUP` | Ride Start / Zone Popup | Records that the start-ride-outside-Yulu-Zone warning popup was shown. | ✅ Yes |
| 315 | `START-RIDE-SCAN-ERROR-POP-UP` | Ride Start / Scan Error | Records that a scan-error popup was shown during ride start. | ✅ Yes |
| 316 | `COUPON-TRAY_APPLY-SUCCESSFUL` | Coupons | Records that a coupon was successfully applied from the coupon tray. | ✅ Yes |
| 317 | `OPEN-LICENSE-AGREEMENT-HOMEPAGE` | License Agreement | Records that the license agreement was opened from the homepage. | ✅ Yes |
| 318 | `ACCEPT-LICENSE-AGREEMENT` | License Agreement | Records the user accepting the license agreement. | ✅ Yes |
| 319 | `DISAGREE-LICENSE-AGREEMENT` | License Agreement | Records the user declining the license agreement. | ✅ Yes |
| 320 | `END-JOURNEY-MARKETING-BANNER-CLICK` | Marketing / Promotion | Records a tap on the marketing banner shown at end of journey. | ❌ No |
| 321 | `VIEW-DETAILS-RECO-YULU-MONEY` | Recommendation / Wallet | Records a tap on View-Details in a Yulu Money recommendation. | ❌ No |
| 322 | `VIEW-ALL-PACKS-RECO-YULU-MONEY` | Recommendation / Wallet | Records a tap on View-All-Packs in a Yulu Money recommendation. | ❌ No |
| 323 | `PAY-NOW-RECO-YULU-MONEY` | Recommendation / Wallet | Records a tap on Pay-Now in a Yulu Money recommendation. | ❌ No |
| 324 | `VIEW-ALL-PACKS-NUDGE-YULU-MONEY` | Nudge / Wallet | Records a tap on View-All-Packs in a Yulu Money nudge. | ❌ No |
| 325 | `POWER-ON-ICON-CLICK-ON-RIDE` | On-Ride UI | Records a tap on the power-on icon during an active ride. | ❌ No |
| 326 | `POWER-ON-TAP-HERE-CLICK-ON-RIDE` | On-Ride UI | Records a tap on the power-on "tap here" prompt during an active ride. | ✅ Yes |
| 327 | `POWER-ON-CLOSE-ON-RIDE` | On-Ride UI | Records closing the power-on prompt during an active ride. | ❌ No |
| 328 | `SHOW-NEAREST-ZONE-BUTTON-CLICK-ON-RIDE` | On-Ride UI / Zones | Records a tap on Show-Nearest-Zone during an active ride. | ❌ No |
| 329 | `PAY-AND-END-CLICK-NYZ-POPUP` | Pay-and-End / NYZ Popup | Records a tap on Pay-and-End in the not-at-Yulu-Zone popup. | ❌ No |
| 330 | `PAY-AND-END-CONFIRM-CLICK-NYZ-POPUP` | Pay-and-End / NYZ Popup | Records confirmation of Pay-and-End in the not-at-Yulu-Zone popup. | ❌ No |
| 331 | `NAVIGATE-CLICK-NYZ-POPUP` | NYZ Popup | Records a tap on Navigate in the not-at-Yulu-Zone popup. | ❌ No |
| 332 | `RETRY-CLICK-NYZ-POPUP` | NYZ Popup | Records a tap on Retry in the not-at-Yulu-Zone popup. | ❌ No |
| 333 | `RESUME-CLICKED-NYZ-POPUP` | NYZ Popup | Records a tap on Resume in the not-at-Yulu-Zone popup. | ❌ No |
| 334 | `NEED-SUPPORT-CLICK-NYZ-POPUP` | NYZ Popup / Support | Records a tap on Need-Support in the not-at-Yulu-Zone popup. | ❌ No |
| 335 | `CANCEL-PAY-AND-END-CLICK` | Pay-and-End | Records the user cancelling the Pay-and-End flow. | ❌ No |
| 336 | `END-RIDE-CANCEL` | End Ride | Records the user cancelling the end-ride action. | ❌ No |
| 337 | `CANCEL-PAUSE-RIDE` | Pause Ride | Records that the user dismissed/aborted the pause flow, likely tapping cancel on the pause confirmation dialog. | ❌ No |
| 338 | `PAUSE-RIDE-CONFIRM` | Pause Ride | Records the user confirming the intent to pause the ride from the pause dialog. | ❌ No |
| 339 | `CANCEL-RESUME-RIDE` | Resume Ride | Records that the user dismissed/aborted the resume flow, likely tapping cancel on the resume confirmation dialog. | ❌ No |
| 340 | `SHOW-NEAREST-ZONE-POPUP-ON-RIDE` | Yulu Zone | Records that the nearest-Yulu-Zone popup was displayed to the user during an active ride. | ❌ No |
| 341 | `DESTINATION-SEARCH-UNLOCK-CLICK` | Destination Search | Records a tap on the unlock action within the destination-search screen. | ❌ No |
| 342 | `DESTINATION-SEARCH-GOT-IT-CLICK` | Destination Search | Records a tap on the "Got it" acknowledgement button in the destination-search flow. | ❌ No |
| 343 | `DESTINATION-SEARCH-RECENT-DESTINATION-CLICK` | Destination Search | Records the user selecting a previously used recent destination from the search list. | ✅ Yes |
| 344 | `BIKE-CATEGORY-SELECT-GOT-IT-CLICK` | Bike Selection | Records a tap on the "Got it" acknowledgement in the bike-category selection screen. | ❌ No |
| 345 | `LOCATE-ME-CLICK` | Map | Records a tap on the locate-me/recenter-to-current-location map control. | ❌ No |
| 346 | `YULU-ZONE-SELECTION-CLICK` | Yulu Zone | Records the user selecting a Yulu Zone on the map. | ❌ No |
| 347 | `BIKE-CATEGORY-SELECT-MIRACLE-CLICK` | Bike Selection | Records the user choosing the Miracle e-bike category. | ❌ No |
| 348 | `BIKE-CATEGORY-SELECT-MOVE-CLICK` | Bike Selection | Records the user choosing the Move e-bike category. | ❌ No |
| 349 | `ZONE-NAVIGATE-CLICK` | Yulu Zone | Records a tap to start navigation toward a selected Yulu Zone. | ❌ No |
| 350 | `DESTINATION-SEARCH-ZONE-NAVIGATE-CLICK` | Destination Search | Records a tap to navigate to a zone initiated from the destination-search screen. | ❌ No |
| 351 | `DESTINATION-SEARCH-ZONE-NAVIGATE-CLICK-ON-RIDE` | Destination Search | Records a tap to navigate to a zone from destination-search while a ride is active. | ❌ No |
| 352 | `SHOW-NEAREST-ZONE-NAVIGATE-CLICK-ON-RIDE` | Yulu Zone | Records a tap to navigate to the nearest zone from the on-ride nearest-zone popup. | ❌ No |
| 353 | `STRAY-BIKE-NAVIGATE-CLICK` | Map | Records a tap to navigate to a stray (out-of-zone) bike. | ❌ No |
| 354 | `SAVER-PACK-HP-BACK-CLICK` | Saver Pack | Records a tap on the back button from the saver pack home page. | ❌ No |
| 355 | `SAVER-PACK-HP-FAQS` | Saver Pack | Records a tap to open the FAQs from the saver pack home page. | ❌ No |
| 356 | `SAVER-PACK-HP-RENEW` | Saver Pack | Records a tap to renew an existing saver pack from the home page. | ❌ No |
| 357 | `SAVER-PACK-HP-RECO-VIEW-DETAILS` | Saver Pack | Records a tap to view details of a recommended saver pack on the home page. | ❌ No |
| 358 | `SAVER-PACK-HP-RECO-BUY-NOW` | Saver Pack | Records a tap on Buy Now for a recommended saver pack on the home page. | ❌ No |
| 359 | `SAVER-PACK-PURCHASE-LTR-WARNING-POPUP` | Saver Pack | Records that a long-term-rental warning popup was shown during saver pack purchase. | ⚠️ `SAVER-PACK-PURCHASE-LTR-WARNINGPOPUP` |
| 360 | `SAVER-PACK-DETAILS-POPUP` | Saver Pack | Records that the saver pack details popup was displayed. | ❌ No |
| 361 | `SAVER-PACK-DETAILS-CLOSE` | Saver Pack | Records a tap to close the saver pack details popup. | ❌ No |
| 362 | `SAVER-PACK-DETAILS-BUY-NOW` | Saver Pack | Records a tap on Buy Now within the saver pack details popup. | ❌ No |
| 363 | `SAVER-PACK-HP-CARD-DETAILS` | Saver Pack | Records a tap on a saver pack card to view its details from the home page. | ❌ No |
| 364 | `NO-PAUSE-AT-YZ-POPUP-UNLOCK-CLICK` | Pause Ride | Records a tap on Unlock in the popup shown when pausing is not allowed at a Yulu Zone. | ❌ No |
| 365 | `NO-PAUSE-AT-YZ-POPUP-END-RIDE-CLICK` | Pause Ride | Records a tap on End Ride in the no-pause-at-YZ popup. | ❌ No |
| 366 | `RD-PAGE-OPEN` | Ride Detail | Records that the ride-detail page was opened/viewed. | ❌ No |
| 367 | `RD-PAGE-TARIFF-CLICK` | Ride Detail | Records a tap on the tariff/pricing element on the ride-detail page. | ❌ No |
| 368 | `RD-PAGE-CONTINUE-CLICK` | Ride Detail | Records a tap on the continue button on the ride-detail page. | ❌ No |
| 369 | `PRE-PAUSE-CHECK` | Ride State Sync | Records the pre-pause eligibility/state check performed before starting the pause process. | ❌ No |
| 370 | `PAUSE-START-BLE-CONNECT` | Pause Ride | Records the start of the BLE connection attempt to the bike for pausing. | ❌ No |
| 371 | `SHOWING-PAUSE-DIALOG` | Pause Ride | Records that the pause dialog is being displayed to the user. | ❌ No |
| 372 | `START-PAUSE-PROCESS` | Pause Ride | Records the initiation of the pause state-machine process. | ❌ No |
| 373 | `BLE-LOCK-COMMAND-SEND` | Ride State Sync | Records that a lock command was sent to the bike over BLE during pause. | ❌ No |
| 374 | `TIMEOUT-BLE-CONNECT-SERVER-LOCK-COMMAND-SEND` | Ride State Sync | Records a BLE connect timeout causing fallback to sending the lock command via server. | ❌ No |
| 375 | `BLE-LOCKED` | Ride State Sync | Records that the bike reported a locked state over BLE. | ❌ No |
| 376 | `SERVER-DEVICE-SURE-LOCKED` | Ride State Sync | Records that the server confirmed (SURE) the device is in a locked state. | ❌ No |
| 377 | `SERVER-COMM-DEVICE-STATE-LOCK-BYPASS` | Ride State Sync | Records that the device-state lock check was bypassed during server communication. | ❌ No |
| 378 | `ERROR-DEVICE-STATE-API` | Ride State Sync | Records an error returned by the device-state API call. | ❌ No |
| 379 | `SERVER-LOCK-COMMAND-SEND-SURE` | Ride State Sync | Records that the server lock command was sent with confirmed device state. | ❌ No |
| 380 | `PAUSE-ERROR` | Pause Ride | Records that an error occurred during the pause process. | ❌ No |
| 381 | `PAUSE-API-CALL` | Pause Ride | Records the backend pause API call being invoked. | ❌ No |
| 382 | `RESUME-START-BLE-CONNECT` | Resume Ride | Records the start of the BLE connection attempt to the bike for resuming. | ❌ No |
| 383 | `START-RESUME-PROCESS` | Resume Ride | Records the initiation of the resume state-machine process. | ❌ No |
| 384 | `BLE-UNLOCK-COMMAND-SEND` | Ride State Sync | Records that an unlock command was sent to the bike over BLE during resume. | ❌ No |
| 385 | `TIMEOUT-BLE-CONNECT-SERVER-POWER-ON-COMMAND-SEND` | Ride State Sync | Records a BLE connect timeout causing fallback to sending the power-on command via server. | ✅ Yes |
| 386 | `BLE-POWERED-ON` | Ride State Sync | Records that the bike reported a powered-on state over BLE. | ❌ No |
| 387 | `SERVER-DEVICE-SURE-POWER-ON` | Ride State Sync | Records that the server confirmed (SURE) the device is powered on. | ❌ No |
| 388 | `SERVER-COMM-DEVICE-STATE-POWER-ON-BYPASS` | Ride State Sync | Records that the device-state power-on check was bypassed during server communication. | ❌ No |
| 389 | `RESUME-ERROR` | Resume Ride | Records that an error occurred during the resume process. | ❌ No |
| 390 | `SERVER-POWER-ON-COMMAND-SEND-SURE` | Ride State Sync | Records that the server power-on command was sent with confirmed device state. | ❌ No |
| 391 | `RESUME-API-CALL` | Resume Ride | Records the backend resume API call being invoked. | ❌ No |
| 392 | `YULU-MONEY-HOMESCREEN` | Wallet | Records that the Yulu Money (wallet) home screen was viewed. | ⚠️ `YULU-MONEY-HOME-SCREEN` |
| 393 | `YM-HS_BACK_CTA-BTN` | Wallet/Yulu Money | Records tapping the back button on the Yulu Money home screen. | ✅ Yes |
| 394 | `YM-HS_ADD-MONEY_CTA-BTN` | Wallet/Yulu Money | Records tapping the Add Money button on the Yulu Money home screen. | ✅ Yes |
| 395 | `YM-HS_SD-STATUS_CTA-BTN` | Wallet/Yulu Money | Records tapping the security deposit status entry on the Yulu Money home screen. | ❌ No |
| 396 | `YM-HS_TXN-HIST_CTA-BTN` | Wallet/Yulu Money | Records tapping the transaction history button on the Yulu Money home screen. | ✅ Yes |
| 397 | `YM-HS_REFUND-STATUS_CTA-BTN` | Wallet/Yulu Money | Records tapping the refund status button on the Yulu Money home screen. | ❌ No |
| 398 | `YM-HS_ACTIVE-PACKS_VER-LIST` | Wallet/Yulu Money | Records interaction with the vertical list of active packs on the Yulu Money home screen. | ❌ No |
| 399 | `YM-HS_REQ-REFUND_CTA-BTN` | Wallet/Yulu Money | Records tapping the request refund button on the Yulu Money home screen. | ❌ No |
| 400 | `YM-HS_BAL-INFO_CTA-BTN` | Wallet/Yulu Money | Records tapping the balance info button on the Yulu Money home screen. | ❌ No |
| 401 | `SD-RDS_NEED-HELP_CTA-BTN` | SD Refund | Records tapping Need Help on the security deposit refund details screen. | ❌ No |
| 402 | `SD-RDS_CTA-BTN` | SD Refund | Records tapping the primary CTA on the security deposit refund details screen. | ✅ Yes |
| 403 | `SD-REFUND-DETAILS-SCREEN` | SD Refund | Records that the security deposit refund details screen was shown. | ✅ Yes |
| 404 | `SD-RDS_BACK_CTA-BTN` | SD Refund | Records tapping the back button on the security deposit refund details screen. | ✅ Yes |
| 405 | `SD-NUDGE_CLOSE_CTA-BTN` | SD Refund | Records closing the security deposit reminder nudge. | ❌ No |
| 406 | `SD-NUDGE_FIRST_CTA-BTN` | SD Refund | Records tapping the first CTA on the security deposit reminder nudge. | ✅ Yes |
| 407 | `SD-NUDGE_SECOND_CTA-BTN` | SD Refund | Records tapping the second CTA on the security deposit reminder nudge. | ✅ Yes |
| 408 | `SD-NUDGE-INFO-DIALOG` | SD Refund | Records that the security deposit nudge info dialog was shown. | ✅ Yes |
| 409 | `GET_SD_RESPONSE` | SD Refund | Records receiving the server response for security deposit details. | ✅ Yes |
| 410 | `GET_HAS_OPEN_JOURNEY_RESPONSE` | SD Refund | Records receiving the server response indicating whether the user has an open journey. | ❌ No |
| 411 | `WYNN-HS_OPEN-SEAT_CTA-BTN` | Battery Swap (WYNN) | Records tapping the open seat button on the WYNN home screen. | ✅ Yes |
| 412 | `WYNN-HOME-SCREEN` | Battery Swap (WYNN) | Records that the WYNN home screen was shown. | ✅ Yes |
| 413 | `WYNN-HS_SWAP-BATTERY_CTA-BTN` | Battery Swap (WYNN) | Records tapping the swap battery button on the WYNN home screen. | ✅ Yes |
| 414 | `WYNN-HS_GET-HELP_CTA-BTN` | Battery Swap (WYNN) | Records tapping the Get Help button on the WYNN home screen. | ✅ Yes |
| 415 | `HS_WYNN_CARD` | Battery Swap (WYNN) | Records tapping the WYNN card surfaced on the app home screen. | ✅ Yes |
| 416 | `WYNN-KEY-SHARING-CTA-BTN` | Key Sharing | Records tapping the entry point to the WYNN key sharing feature. | ❌ No |
| 417 | `WYNN-KEY-SHARING-SHARE-KEY_CTA-BTN` | Key Sharing | Records tapping the share key button in the WYNN key sharing flow. | ❌ No |
| 418 | `WYNN-KEY-SHARING-SHARE-KEY-CONFIRM_CTA-BTN` | Key Sharing | Records confirming sharing the station access key with a contact. | ❌ No |
| 419 | `WYNN-KEY-SHARING_KEY_TOGGLE` | Key Sharing | Records toggling a shared key on or off in the WYNN key sharing screen. | ✅ Yes |
| 420 | `WYNN-KEY-SHARING_CONTACT_CTA-BTN` | Key Sharing | Records selecting a contact to share the WYNN key with. | ❌ No |
| 421 | `WYNN-KEY-SHARING_ADD_CTA-BTN` | Key Sharing | Records tapping the add button to add a contact in the WYNN key sharing flow. | ❌ No |
| 422 | `WYNN-SELECT-BIKE-POPUP_SELECT_CTA-BTN` | Battery Swap (WYNN) | Records selecting a bike in the WYNN select-bike popup. | ✅ Yes |
| 423 | `WYNN-FAULT-ALERT-POPUP_REPORT_CTA-BTN` | Battery Swap (WYNN) | Records tapping Report on the WYNN fault-alert popup. | ❌ No |
| 424 | `OTP_VERIFY_SUCCESS` | Login/Auth | Records successful OTP verification during login. | ✅ Yes |
| 425 | `LOGIN_WITH_TRUECALLER_SUCCESS` | Login/Auth | Records a successful login via Truecaller. | ❌ No |
| 426 | `PROFILE_COMPLETED` | Login/Auth | Records that the user completed their profile. | ❌ No |
| 427 | `YULU_MONEY_SCREEN` | Payments | Records that the Yulu Money payment screen was shown. | ❌ No |
| 428 | `YULU_MONEY_PAY_NOW_CLICK` | Payments | Records tapping Pay Now on the Yulu Money screen. | ❌ No |
| 429 | `CHOOSE_PAYMENT_MODE_SCREEN` | Payments | Records that the choose payment mode screen was shown. | ❌ No |
| 430 | `PAYMENT_SUCCESSFUL` | Payments | Records a successful payment outcome. | ❌ No |
| 431 | `TXN_STATUS_TRANSACTION_SUCCESSFUL` | Payments | Records a successful transaction on the transaction status screen. | ✅ Yes |
| 432 | `SECURITY_DEPOSIT_SUCCESSFUL` | Payments | Records a successful security deposit payment. | ✅ Yes |
| 433 | `RECHARGE_SUCCESSFUL` | Payments | Records a successful wallet/plan recharge. | ✅ Yes |
| 434 | `UNLOCK_CTA_SUCCESSFUL` | Ride Lifecycle | Records a successful vehicle unlock after tapping the unlock CTA. | ✅ Yes |
| 435 | `START_RIDE_SCREEN` | Ride Lifecycle | Records that the start ride screen was shown. | ❌ No |
| 436 | `START_RIDE_CTA_CLICK` | Ride Lifecycle | Records tapping the start ride CTA. | ❌ No |
| 437 | `PAUSE_RIDE_CLICK` | Ride Lifecycle | Records tapping the pause ride button. | ❌ No |
| 438 | `PAUSE_RIDE_CONFIRM` | Ride Lifecycle | Records confirming the pause ride action. | ❌ No |
| 439 | `PAUSE_RIDE_TIME_CONFIRM` | Ride Lifecycle | Records confirming the pause duration/time for the ride. | ❌ No |
| 440 | `RESUME_RIDE_CLICK` | Ride Lifecycle | Records tapping the resume ride button. | ❌ No |
| 441 | `RESUME_RIDE_CONFIRM` | Ride Lifecycle | Records confirming the resume ride action. | ❌ No |
| 442 | `END_RIDE_CLICK` | Ride Lifecycle | Records tapping the end ride button. | ❌ No |
| 443 | `END_RIDE_CONFIRM` | Ride Lifecycle | Records confirming the end ride action. | ❌ No |
| 444 | `END_RIDE_AUTO_CONFIRM` | Ride Lifecycle | Records an automatic confirmation of ending the ride. | ✅ Yes |
| 445 | `ACTUAL_END_RIDE` | Ride Lifecycle | Records the actual end of the ride being registered. | ❌ No |
| 446 | `SECURITY_DEPOSIT_REFUND_SUCCESS` | Payments | Records a successful security deposit refund. | ❌ No |
| 447 | `END_RIDE_ON_PAUSE_CLICK` | Ride Lifecycle | Records tapping end ride while the ride is in a paused state. | ❌ No |
| 448 | `RENTAL_GM_PLAN_PURCHASE_SUCCESS` | Payments | Records a successful rental/GM plan purchase. | ✅ Yes |

---

## Appendix — events NOT in the last-2-day snapshot (373, alphabetical)

- `ACTUAL-END-RIDE`
- `ACTUAL-PAUSE-RIDE`
- `ACTUAL-RESUME-RIDE`
- `ACTUAL_END_RIDE`
- `ADD-MONEY-CLICK`
- `ANNOUNCEMENT-POPUP-CLICK`
- `ANNOUNCEMENT-POPUP-CLOSE-CLICK`
- `ANNOUNCEMENT-POPUP-READ-MORE-CLICK`
- `AUTOFILL-PHONE-NUMBER`
- `BIKE-CATEGORY-SELECT-GOT-IT-CLICK`
- `BIKE-CATEGORY-SELECT-MIRACLE-CLICK`
- `BIKE-CATEGORY-SELECT-MOVE-CLICK`
- `BIKE-CLICK`
- `BIKE-LOCKED-FROM-BLE`
- `BIKE-NUMBER-CLICK`
- `BIKE-POWERED-OFF-FROM-BLE`
- `BIKE-POWERED-ON-FROM-SERVER`
- `BIKE-SCAN-COMPLETE`
- `BIKE-SCAN-QR`
- `BIKE-UNLOCKED`
- `BLE-CONNECTED`
- `BLE-CONNECTION-SUCCESS-ON-TAP-HERE-MOVE`
- `BLE-DISCOVERED-ACTUAL-PERIPHERAL`
- `BLE-DISCOVERED-PERIPHERALS`
- `BLE-FAILED-TO-CONNECT`
- `BLE-FAILED-TO-UNLOCK-PRE-RIDE-SCREEN`
- `BLE-LOCK-COMMAND-SEND`
- `BLE-LOCK-DISCONNECTED`
- `BLE-LOCKED`
- `BLE-NINE-SECONDS-TIMER-CALLBACK`
- `BLE-POWER-OFF-FAILED`
- `BLE-POWERED-ON`
- `BLE-POWERON-FAILED-ONRIDE`
- `BLE-POWERON-FAILED-TO-RESUME`
- `BLE-POWERON-SUCCESS-TO-RESUME`
- `BLE-SCANNING-START`
- `BLE-TIMEOUT`
- `BLE-TIMEOUT-TO-POWER-OFF-ON-TRIP-IN-PROGRESS`
- `BLE-TIMEOUT-TO-POWER-ON-TRIP-IN-PROGRESS`
- `BLE-TIMEOUT-TO-RETRY-POWER-ON-PRE-RIDE-SCREEN`
- `BLE-TIMEOUT-TO-UNLOCK-MOVE-TRIP-IN-PROGRESS`
- `BLE-TIMEOUT-TO-UNLOCK-ON-PRE-RIDE-SCREEN`
- `BLE-TIMER-CALL-BACK`
- `BLE-UNLOCK-COMMAND-ON-PRERIDE-SCREEN`
- `BLE-UNLOCK-COMMAND-ONRIDE`
- `BLE-UNLOCK-COMMAND-SEND`
- `BLE-UNLOCK-COMMAND-TO-RESUME-MOVE`
- `BLE-UNLOCK-FAILED-TO-ONRIDE`
- `BLE-UNLOCK-FAILED-TO-RESUME-MOVE`
- `BLE-UNLOCK-FAILURE-ON-TAP-HERE-MOVE`
- `BLE-UNLOCK-SUCCESS-ON-RIDE`
- `BLE-UNLOCK-SUCCESS-ON-TAP-HERE-MOVE`
- `BLE-UNLOCK-SUCCESS-TO-RESUME-MOVE`
- `CANCEL-PAUSE-RIDE`
- `CANCEL-PAY-AND-END-CLICK`
- `CANCEL-RESUME-RIDE`
- `CANT-PROCESS-END-RIDE-RESPONSE`
- `CHANGE-DESTINATION-CLICK`
- `CHANGE-DESTINATION-CLICK-ON-RIDE`
- `CHANGE-DROP-YULU-ZONE-CLICK`
- `CHANGE-DROP-YULU-ZONE-CLICK-ON-RIDE`
- `CHANGE-DROP-YULU-ZONE-CONFIRM-CLICK`
- `CHANGE-DROP-YULU-ZONE-CONFIRM-CLICK-ON-RIDE`
- `CHANGE-PWD-SUBMIT`
- `CHECK-USER-NEAR-BIKE-AND-SERVER-COMM`
- `CHOOSE_PAYMENT_MODE_SCREEN`
- `CLEAR-ROUTE-CLICK`
- `CLEAR-ROUTE-CLICK-ON-RIDE`
- `CONTINUE-CLICK`
- `CONTROLLER-TIMER-CALLBACK`
- `DESTINATION-NAVIGATION-CLICK`
- `DESTINATION-SEARCH-GOT-IT-CLICK`
- `DESTINATION-SEARCH-MIRACLE-ZONE-SELECTION-CLICK`
- `DESTINATION-SEARCH-MOVE-ZONE-SELECTION-CLICK`
- `DESTINATION-SEARCH-TYPE-SCREEN-CANCEL-CLICK`
- `DESTINATION-SEARCH-UNLOCK-CLICK`
- `DESTINATION-SEARCH-ZONE-DETAILS-MIRACLE-CLICK`
- `DESTINATION-SEARCH-ZONE-DETAILS-MOVE-CLICK`
- `DESTINATION-SEARCH-ZONE-DETAILS-PHOTOS-CLICK`
- `DESTINATION-SEARCH-ZONE-NAVIGATE-CLICK`
- `DESTINATION-SEARCH-ZONE-NAVIGATE-CLICK-ON-RIDE`
- `DISMISS-BUTTON-TAPPED-ON-TRIP-IN-PROGRESS`
- `DRAWER-OPEN`
- `DRAWER-YLP-CLICK`
- `EARN-FREE-RIDE-CLICK`
- `EDIT-PROFILE-PIC-CLICK`
- `ENABLE-LOCATION-CLICK`
- `END-JOURNEY-MARKETING-BANNER-CLICK`
- `END-RIDE-AT-DIFFERENT-ZONE`
- `END-RIDE-BIKE-NOT-LOCKED-POPUP`
- `END-RIDE-BLE-STATUS-CHECKED`
- `END-RIDE-CANCEL`
- `END-RIDE-CLICK`
- `END-RIDE-CONFIRM`
- `END-RIDE-NOT-AT-YZ-POPUP`
- `END-RIDE-SERVER-API-CALL`
- `END_RIDE_CLICK`
- `END_RIDE_CONFIRM`
- `END_RIDE_ON_PAUSE_CLICK`
- `ERROR-DEVICE-STATE-API`
- `EXTEND-PAUSE-CLICK`
- `FAQS-CLICK`
- `FORGOT-PASSWORD-CLICK`
- `FORGOT-PASSWORD-SUBMIT-CLICK`
- `FORGOT-PWD-CLICK`
- `FROM-YLP-TO-WALLET`
- `GET-NEW-OTP-CLICK`
- `GET-STARTED-CLICK`
- `GET_HAS_OPEN_JOURNEY_RESPONSE`
- `GST-INFO-CLICK-LEASE`
- `GST-INFO-CLICK-PRIVE`
- `GST-INFO-CLICK-SAVER-PACK`
- `GST-INFO-CLICK-TARIFF`
- `GST-INFO-CLICK-WALLET`
- `HAS-OPEN-JOURNEY-DATA-MISSING`
- `HELP-AND-SUPPORT-ICON-CLICK`
- `HOME-CURRENT-LOCATION-CLICK`
- `HOME-OPEN`
- `HOME-SUPPORT-CLICK`
- `HOME-TUTORIAL-CLICK`
- `HOW-TO-EARN-YLP-CLICK`
- `KYC-CONTINUE-CLICK`
- `KYC-SKIP-CLICK`
- `KYC-UPLOADED`
- `LANDING-PAGE-OPEN`
- `LOCATE-ME-CLICK`
- `LOCK-DID-NOT-OPEN-CLICK`
- `LOGIN-CLICK`
- `LOGIN-WITH-TRUECALLER-CLICK`
- `LOGIN-WITH-TRUECALLER-SUCCESS`
- `LOGIN_WITH_TRUECALLER_SUCCESS`
- `MAIL-INVOICE-CLICK`
- `MIRACLE-BTN-CLICK`
- `MIRACLE-INFO-CLICK`
- `MOVE-BTN-CLICK`
- `MOVE-INFO-CLICK`
- `MOVE-RIDE-START-HELPER-BIKE-LOCKED`
- `MOVE-RIDE-START-HELPER-BIKE-UNLOCKED`
- `MOVE-RIDE-START-HELPER-UNLOCK-TAPPED`
- `NAVIGATE-CLICK-NYZ-POPUP`
- `NAVIGATE-GMAP-CLICK`
- `NEAREST-ASSET-DATA`
- `NEED-SUPPORT-CLICK-NYZ-POPUP`
- `NO-PAUSE-AT-YZ-POPUP`
- `NO-PAUSE-AT-YZ-POPUP-END-RIDE-CLICK`
- `NO-PAUSE-AT-YZ-POPUP-UNLOCK-CLICK`
- `NOT-AT-YZ-POPUP`
- `NOTIFICATIONS-CLICK`
- `OFFERS-VIEW-DETAILS-CLICK`
- `ON-RIDE-POWER-ON-CLICK`
- `ON-RIDE-PROMOTIONS-APPLY-CLICK`
- `ON-RIDE-PROMOTIONS-CLICK`
- `ON-RIDE-PROMOTIONS-SELECTED`
- `ON-RIDE-SCREEN-APPEARED`
- `ON-RIDE-TUTORIAL-CLICK`
- `ONBOARDING-TUTORIAL-SKIP-CLICK`
- `OPEN-PRIVE-JOURNEY`
- `OUT-OF-YZ-POPUP-CANCEL-CLICK`
- `OUT-OF-YZ-POPUP-UNLOCK-CLICK`
- `OVERALL-STATS-CLICK`
- `PAUSE-API-CALL`
- `PAUSE-ERROR`
- `PAUSE-QUICK-SELECT-CLICK`
- `PAUSE-RIDE-CLICK`
- `PAUSE-RIDE-CONFIRM`
- `PAUSE-START-BLE-CONNECT`
- `PAUSE_RIDE_CLICK`
- `PAUSE_RIDE_CONFIRM`
- `PAUSE_RIDE_TIME_CONFIRM`
- `PAY-AND-END-CLICK-NYZ-POPUP`
- `PAY-AND-END-CONFIRM-CLICK-NYZ-POPUP`
- `PAY-FROM-WALLET-CLICK`
- `PAY-NOW-RECO-YULU-MONEY`
- `PAYMENT-SUCCESSFUL`
- `PAYMENT_SUCCESSFUL`
- `PAYTM-TRANSACTION`
- `POWER-ON-CLICK`
- `POWER-ON-CLOSE-ON-RIDE`
- `POWER-ON-COMMAND-PRE-RIDE-SCREEN`
- `POWER-ON-FAILURE-PRE-RIDE-SCREEN`
- `POWER-ON-ICON-CLICK-ON-RIDE`
- `POWER-ON-SUCCESS-PRE-RIDE-SCREEN`
- `POWERED-ON-BY-BLE`
- `PRE-PAUSE-CHECK`
- `PRE-RIDE-EV-ACCEPT-CLICK`
- `PRE-RIDE-EV-NOT-NOW-CLICK`
- `PRE-RIDE-MIRACLE-OPEN`
- `PRE-RIDE-MOVE-ACCEPT-CLICK`
- `PRE-RIDE-MOVE-NOT-NOW-CLICK`
- `PRE-RIDE-MOVE-OPEN`
- `PRIVE-AWAITING-DELIVERY-SUPPORT-CLICK`
- `PRIVE-BATTERY-SWAP`
- `PRIVE-CLICK`
- `PRIVE-EXTEND-CLICKED`
- `PRIVE-FAQ-CLICK`
- `PRIVE-GET-STARTED`
- `PRIVE-LOCATE-BIKE`
- `PRIVE-PAY-CLICKED`
- `PRIVE-PAYMENT-SUCCESS`
- `PRIVE-RETURN-BIKE`
- `PRIVE-START-JOURNEY`
- `PRIVE-STOP-JOURNEY`
- `PRIVE-SUPPORT-CLICKED`
- `PRIVE-VEHICLE-RECEIVED-CLICKED`
- `PRIVE-VEHICLE-RETURN-CLICKED`
- `PROCESSING-END-RIDE-RESPONSE`
- `PROFILE-EMAIL-CLICK`
- `PROFILE-EMAIL-UPDATED`
- `PROFILE-ID-CARD-CLICK`
- `PROFILE-ID-CARD-UPDATED`
- `PROFILE-LOGOUT-CLICK`
- `PROFILE-NAME-CLICK`
- `PROFILE-NAME-UPDATED`
- `PROFILE-PASSWORD-CLICK`
- `PROFILE-PASSWORD-UPDATED`
- `PROFILE-PIC-UPLOADED`
- `PROFILE_COMPLETED`
- `PROMOTION-APPLIED`
- `PROMOTIONS-ADD-CLICK`
- `PROMOTIONS-CLICK`
- `PROMOTIONS-VIEW-DETAILS-CLICK`
- `RATE-PLAYSTORE-MAY-BE-LATER-CLICK`
- `RATE-PLAYSTORE-SURE-CLICK`
- `RD-PAGE-CONTINUE-CLICK`
- `RD-PAGE-OPEN`
- `RD-PAGE-TARIFF-CLICK`
- `RE-INITIATE-PROCESS`
- `REFER-CODE`
- `REFER-CODE-COPY-TO-CLIPBOARD`
- `REFER-CODE-LEARN-MORE-CLICK-EVENT`
- `REFER-INVITE-NOW-CLICK`
- `REFER-INVITE-NOW-CLICK-EMAIL`
- `REFER-INVITE-NOW-CLICK-MESSAGE`
- `REFER-INVITE-NOW-CLICK-WHATSAPP`
- `REFERRAL-URL`
- `REQUEST-OTP-CLICK`
- `REQUEST-YULU-ZONE-CLICK`
- `RESEND-OTP-BY-CALL-CLICK`
- `RESEND-OTP-CLICK`
- `RESEND-OTP-ON-CALL`
- `RESET-PASSWORD-CONTINUE-CLICK`
- `RESUME-API-CALL`
- `RESUME-CLICKED-NYZ-POPUP`
- `RESUME-ERROR`
- `RESUME-RIDE-CLICK`
- `RESUME-RIDE-CONFIRM`
- `RESUME-START-BLE-CONNECT`
- `RESUME_RIDE_CLICK`
- `RESUME_RIDE_CONFIRM`
- `RETRY-CLICK-NYZ-POPUP`
- `RETRY-POWER-ON-FAILED`
- `RETRY-POWER-ON-ONRIDE`
- `RETRY-POWER-ON-PRE-RIDE-SCREEN`
- `RIDE-DETAILS-BIKE-FAULTY`
- `RIDE-DETAILS-BIKE-FAULTY-REPORT-US`
- `RIDE-DETAILS-DIFFERENT-ISSUE`
- `RIDE-DETAILS-DIFFICULT-FIND-YZ`
- `RIDE-DETAILS-HELP-SUPPORT-CLICK`
- `RIDE-DETAILS-REQUEST-YZ`
- `RIDE-DETAILS-REVIEW-FARE`
- `RIDE-END-BY-SERVER`
- `RIDE-HISTORY-CLICK`
- `RIDE-SCREEN-CHAT-POPUP`
- `RIDE-SCREEN-DRAWER-OPEN`
- `RIDE-SCREEN-LOCATE-CLICK`
- `RIDE-SCREEN-REPORT-ISSUE-POPUP`
- `RIDE-SCREEN-SEARCH-YZ-POPUP`
- `RIDE-SCREEN-SEARCH-ZONES-CLICK`
- `RIDE-SCREEN-SUPPORT-CLICK`
- `RIDE-STARTED`
- `SAFETY-RULES-CLICK`
- `SAVER-PACK-DETAILS-BUY-NOW`
- `SAVER-PACK-DETAILS-CLOSE`
- `SAVER-PACK-DETAILS-POPUP`
- `SAVER-PACK-HP-BACK-CLICK`
- `SAVER-PACK-HP-CARD-DETAILS`
- `SAVER-PACK-HP-FAQS`
- `SAVER-PACK-HP-RECO-BUY-NOW`
- `SAVER-PACK-HP-RECO-VIEW-DETAILS`
- `SAVER-PACK-HP-RENEW`
- `SAVER-PACKS-CLICK`
- `SAVER-PACKS-SEE-MORE-CLICK`
- `SCAN-TO-UNLOCK-TAPPED-ON-TRIP-IN-PROGRESS`
- `SD-NUDGE_CLOSE_CTA-BTN`
- `SD-POPUP-OPEN`
- `SD-POPUP-PAY-CLICK`
- `SD-POPUP-PAY-LATER-CLICK`
- `SD-POPUP-PAY-NOW-CLICK`
- `SD-RDS_NEED-HELP_CTA-BTN`
- `SD-REFUND-REQUEST`
- `SD-REFUND-REQUEST-CANCEL`
- `SD-REFUND-REQUEST-OK`
- `SD-STATUS-CLICK`
- `SECURITY_DEPOSIT_REFUND_SUCCESS`
- `SELECTED-PAYMENT-OPTION`
- `SERVER-COMM-DEVICE-STATE-LOCK-BYPASS`
- `SERVER-COMM-DEVICE-STATE-POWER-ON-BYPASS`
- `SERVER-DEVICE-SURE-LOCKED`
- `SERVER-DEVICE-SURE-POWER-ON`
- `SERVER-LOCK-COMMAND-SEND-SURE`
- `SERVER-POWER-ON-COMMAND-SEND-SURE`
- `SHARE-RIDE-CLICK`
- `SHOW-NEAREST-ZONE-BUTTON-CLICK-ON-RIDE`
- `SHOW-NEAREST-ZONE-NAVIGATE-CLICK-ON-RIDE`
- `SHOW-NEAREST-ZONE-POPUP-ON-RIDE`
- `SHOWING-PAUSE-DIALOG`
- `SIGN-IN-WITH-OTP-CLICK`
- `SIGN-IN-WITH-PASSWORD-CLICK`
- `SIGN-UP-CLICK`
- `SIGN-UP-VERIFY-CLICK`
- `START-PAUSE-PROCESS`
- `START-POLLING-TO-CHECK-LOCK-STATE`
- `START-RESUME-PROCESS`
- `START-RIDE-FROM-BLE`
- `START-RIDE-FROM-SERVER`
- `START-RIDE-SCAN-ERROR-POP-UP-GOT-IT-CLICK`
- `START_RIDE_CTA_CLICK`
- `START_RIDE_SCREEN`
- `STRAY-BIKE-NAVIGATE-CLICK`
- `SUPPORT-TICKET-DETAILS-VIEWED`
- `SUPPORT-TICKET-REPLIED`
- `SUPPORT-TICKET-REPLY-TAPPED`
- `SUPPORT-VIEW-TICKETS-TAPPED`
- `TARIFF-CLICK`
- `TIMEOUT-BLE-CONNECT-SERVER-LOCK-COMMAND-SEND`
- `TRANSACTION-CANCELLED`
- `TRANSACTION-CONNECTION-ERROR`
- `TRANSACTION-FAILED`
- `TRANSACTION-SUCCESSFUL`
- `TRANSACTIONS-HISTORY-CLICK`
- `UNABLE-TO-START-RIDE`
- `UNLOCK-BTN-CLICKED-TO-RESUME-JOURNEY`
- `UNLOCK-CLICK`
- `UNLOCK-THROUGH-SERVER`
- `USER-PROFILE-CLICK`
- `USER-SIGNED-UP`
- `VIEW-ALL-PACKS-NUDGE-YULU-MONEY`
- `VIEW-ALL-PACKS-RECO-YULU-MONEY`
- `VIEW-DETAILS-RECO-YULU-MONEY`
- `WHEEL-MOVING-POP-UP`
- `WYNN-FAULT-ALERT-POPUP_REPORT_CTA-BTN`
- `WYNN-KEY-SHARING-CTA-BTN`
- `WYNN-KEY-SHARING-SHARE-KEY-CONFIRM_CTA-BTN`
- `WYNN-KEY-SHARING-SHARE-KEY_CTA-BTN`
- `WYNN-KEY-SHARING_ADD_CTA-BTN`
- `WYNN-KEY-SHARING_CONTACT_CTA-BTN`
- `YLP-DIALOG-EARNED-YULU-COINS`
- `YLP-GET-STARTED-CLICK`
- `YLP-GET-STARTED-CLOSE-CLICK`
- `YLP-GOTO-YULU-MONEY-PAGE`
- `YLP-HOME-REDEEM-CLICK`
- `YLP-INTRO-PAGE-OPEN`
- `YLP-ITEM-REDEEM-CLICK`
- `YLP-ITEM-REDEEM-READ-MORE-CLICK`
- `YLP-ON-RIDE-COMPLETE-CLICK`
- `YLP-REDEEMED-FAILED`
- `YLP-REDEEMED-SUCCESS`
- `YLP-SD-NOT-PAID-DIALOG`
- `YLP-T-AND-C-CLICK`
- `YLP-TRANSACTION-HISTORY-CLICK`
- `YM-HS_ACTIVE-PACKS_VER-LIST`
- `YM-HS_BAL-INFO_CTA-BTN`
- `YM-HS_REFUND-STATUS_CTA-BTN`
- `YM-HS_REQ-REFUND_CTA-BTN`
- `YM-HS_SD-STATUS_CTA-BTN`
- `YULU-KEEP-MESSAGE-CLICK`
- `YULU-MONEY-CLICK`
- `YULU-ZONE-CLICK`
- `YULU-ZONE-SELECTION-CLICK`
- `YULU_MONEY_PAY_NOW_CLICK`
- `YULU_MONEY_SCREEN`
- `ZONE-CLICK`
- `ZONE-NAVIGATE-CLICK`

