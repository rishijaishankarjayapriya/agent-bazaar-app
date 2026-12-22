# Agent Bazaar — Play Console answers (honest, v1)

## ⚠️ Play Billing policy risk — read before submitting
Agent Bazaar sells **digital services inside the app** (agent sessions,
Plus/Pro plans, credit top-ups) and collects payment **outside Play
Billing** (FamPay UPI to 9047070597@fam, verified by email + UTR, access
code unlock). Google Play's Payments policy generally **requires Play
Billing for in-app purchases of digital goods/services**, with limited
exceptions (e.g. physical goods, some reader/real-world services) that do
not obviously cover AI agent sessions/credits. Declaring this honestly may
still lead to rejection or removal; not declaring it risks the developer
account. **Do not go to production until Rishi decides one of:**
1. Integrate Play Billing for sessions/plans/credits in the Play build
   (UPI can remain on the web version), or
2. Ship the Play build free-only (remove/disable in-app purchase flow), or
3. Get a policy basis/exemption in writing.
Closed testing can be prepared meanwhile, but review may flag the payment
flow even there. This is a policy risk, not a technical blocker.

## Data safety (truthful)
- Data collected: **Yes**
  - **Personal info — Email address:** collected (account sign-up +
    payment verification), required for account/purchase, purpose: app
    functionality / account management. Not shared with third parties for
    ads; sent by the user to the developer for verification.
  - **Personal info — Phone number:** collected if provided at sign-up /
    payment record, purpose: account management / payment verification.
  - **Financial info — Purchase history / other financial info (UPI UTR /
    transaction reference, amount, order ID):** collected for payment
    verification. No card/bank/UPI PIN is collected.
  - Account password and app data (credits, favorites, chats, reviews,
    ideas) are stored **on-device** (local storage); declare per current
    Data Safety form guidance for on-device-only data.
- Data shared: **No** (no sale, no ads/analytics SDKs; email/WhatsApp/UPI
  apps are opened by user tap to send the order record / pay)
- Encryption in transit: **Yes** (email/payment providers' encrypted
  connections; app uses HTTPS, cleartext off)
- Deletion: users can clear app storage/uninstall for local data, and
  request deletion of developer-held verification records by emailing
  rishuapp.official@gmail.com (state this deletion method in the form;
  account-deletion URL/email must be provided because accounts exist)

## Permissions declaration
- INTERNET — load fonts/links, open UPI/email/WhatsApp intents
- RECORD_AUDIO — optional voice input, only on tap, device speech service
- No contacts, SMS, call log, camera, or location permissions

## Content rating / target audience
- Category: Productivity · Target age: **18+** (paid digital services) ·
  Not designed for children
- Ads: **No** · In-app purchases: **Yes — digital services sold in app**
  (declare truthfully; see Play Billing risk above). If the Play build is
  changed to free-only, update this to No before submitting.
- User-generated content: reviews/ideas are stored on-device / sent to the
  developer only, not published publicly in v1 — answer questionnaire
  accordingly. No gambling, violence, or financial-advice guarantees;
  finance agents give general educational help only.

## Financial features declaration
- App sells digital services/subscriptions; payment is collected via UPI
  outside Play Billing in v1 (see risk above). It is **not** a lending,
  banking, crypto, or investment app; it does not hold user funds.

## App access (reviewer note — parent/Rishi must supply test access)
> Browsing the store and free starter agents need no payment. Paid
> sessions unlock after UPI payment + manual email/UTR verification and an
> access code, so reviewers should not pay. Provide a test account
> (email/password) and a working access code / pre-unlocked test state in
> Play Console → App access before submitting — do not submit without it,
> or review may reject for inaccessible paid features.

## Store settings
- Countries: India first for closed testing (expand only after the Play
  Billing decision; global tiered pricing exists in-app)
- Contains ads: No · Government app: No · News app: No
- Contact email: rishuapp.official@gmail.com
- Privacy policy: https://rishijaishankarjayapriya.github.io/agent-bazaar/privacy.html
  (verify live 200 before submit)
