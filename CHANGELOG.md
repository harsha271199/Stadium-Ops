# Changelog

Builds are tagged in `index.html` as `BUILD_TAG` and shown on the login
screen footer. Newest first. Dates are the build date, not necessarily
the deploy date — always verify the tag on the live site after deploying.

## 2026-12-15-fix-195 · Yellow Dog: restock after Count Out goes into Count Out

- Download / copy-paste follow the manager's rule: **Count In** (anything delivered before
  Count In is already in it) · **Manual Restock** (delivered during the game) · S to S In/Out ·
  Waste · **Count Out = counted + delivered after Count Out** (40 cups counted + 40 restocked
  after = 80, the stock the stand closed with and the next game's expected).
- The separate "Restock (before Count In)" and "After Count Out" columns are removed; the CSV
  keeps two (info) columns at the end — Counted Out on sheet, Added after Count Out — to check.
- Copy-paste screen: Count In · Manual · Waste · Count Out (changed ones show counted+added);
  "Copy Count In · Waste · Count Out" and the Non-Chargeables copy use the new Count Out.
- Read-only check: 11/25 DFA 143 Coors 15+12=27, Dos Equis 17+12=29, Life Water 15+24=39,
  DFA 111 hot dogs 0+25=25 (same as the hand-made 11/25 sheet). Includes fix-191 to fix-194.

## 2026-12-14-fix-194 · Time sheet: one line per shift

- Checked out, then checked in again later (morning DFA + afternoon MAS on 12/14, or the
  12/04 game-1 close-out and game-2 re-check-in) now shows as two lines — "Shift 1 of 2",
  "Shift 2 of 2" — each with its own Time-In, Time-Out, breaks and hours, under that
  shift's stand. Before it was one line from first in to last out, and the gap was paid.
- Moves during one shift (no check-out) stay one line. Absent corrections still remove the
  shift they apply to. Screen, CSV and print follow the same lines.
- Read-only check on live data: 12/14 Yuvraj = DFA 111 7:17–10:09 + 209P from 11:38;
  12/04 total 179.7 h → 139.3 h (the 5:01–6:30 PM gap is no longer counted).

## 2026-12-14-fix-193 · Two shifts on one day stay on the right stand

- The 30-second "were you moved?" check read the schedule without shift times, so someone with
  a morning DFA shift and an afternoon MAS shift was moved to the afternoon stand early
  (12/14: Avinash 113P → 210 at 9:01 AM; Vidya did 232's Count In at 7:32 AM from BEV MKT).
  It now reads start/end times and picks the shift happening now, the same rule as sign-in.
- Checked read-only on the real 12/14 schedule: at 9 AM Avinash 113P, Yuvraj DFA 111, Vidya
  BEV MKT; at noon 210, 209P, 232. Includes fix-191 and fix-192.

## 2026-12-14-fix-192 · Supervisor on both venues sees both

- On a two-venue day, a Concessions Supervisor scheduled at BOTH venues (Steven Skinner,
  12/14 Graduation: 210 at Mountain America Stadium + DFA 143) now sees every stand at both.
  fix-188 used only the first schedule row it found, so he saw MAS only.
- Supervisors at one venue are unchanged (Ebony 12/14: MAS stands only, DFA hidden).
- Checked read-only against the real 12/14 schedule: fix-191 Steven = 4 MAS stands;
  fix-192 Steven = all 10 stands; Ebony = 4 MAS stands in both.

## 2026-12-12-fix-191 · Yellow Dog download splits restocks by time

- Every restock, Force Restock, undo and stand-to-stand transfer is placed by its time against
  that stand's own Count In and Count Out:
  - **Before Count In** → new **Restock (before Count In)** column. Already inside Count In, so it
    goes only in Yellow Dog's Restock column (feeds Expected Count In), never added again.
  - **During the game** → **Manual Restock** (warehouse / Force Restock) or S to S In / Out.
  - **After Count Out** → new **After Count Out (next game)** column, left out of this game.
- Undone Force Restocks are subtracted (before, +2 → undo → +3 showed 5).
- Sold in the app report uses only what moved during the game. 12/08 DFA 111: Bucket 160oz
  showed 149 sold (34 delivered before Count In counted twice); now 115.
- Copy-paste screen: new Restock / Manual / After Out columns and two copy buttons
  (Restock, Manual Restock). The existing Count In · Waste · Count Out copy is unchanged.
- Inventory CSV and the on-screen inventory table show the same before / after columns.
- No change to counting, restocking or expected counts — report and downloads only.
- Checked against live data (read only): 11/20 (undo), 11/25 (after Count Out), 12/08 (before Count In).

## 2026-12-04-fix-190 · Premium closer to the mockups

- Check-in rows: ✓ / ✕ / ⋯ — Move and Rate moved into the ⋯ menu (same actions); rated people
  get a "Rated good / Needs work" tag; shift times no longer cut off.
- Location groups: pin icon + mini progress bar.
- Bottle Tracker: one card per tab with a title, short help and numbered steps; Read number and
  the type-a-number box side by side under the scan tile (Pink/Green roll chips kept);
  "Saved on this phone · All sent" card at the bottom (waiting/failed scans still show on top).
- Employee: "Checked in <time>" chip and real role/shift from today's Premium schedule; teammates
  show their real role. Sellers get a brown "Sell a bottle" card on the home screen.
- Same saves and data as before. Undo = fix-189 zip.

## 2026-12-04-fix-189 · Premium + Bottle Tracker new look (mockups)

- Premium home: "Premium / Hi <name>" header, dark-brown game-day card, Bottle Tracker card
  with live "open / sold today" chips, Check-ins with counts on the filter chips and a
  green/red progress bar, cream location groups, square ✓ / ✕ buttons. Employees see
  "Your location today" and "Also covering".
- Bottle Tracker: back-chevron header, pill tabs, dark "Tap to scan the barcode" tile.
- Fixes: Bottle Tracker Close/back sat under the iPhone clock; the scanner's Done button sat
  in the iPhone home-bar area. Both now clear.
- Unchanged on purpose: roll colours (Pink/Green), the pink Read-number button and frame,
  scanner, Dymo labels, saves, offline queue, sell access, CSV/PDF. Undo = fix-188 zip.

## 2026-12-04-fix-188 · supervisors see only their own venue on two-venue days

- When today's schedule has stands at two venues (e.g. football at Mountain America Stadium
  and volleyball at DFA), a Concessions Supervisor only sees the stands at the venue they are
  scheduled at: All Stands Live, Stand Status, Team by Stand, requests, transfers, chat.
- Read-side only: other-venue rows are left out of what the supervisor's screens load;
  nothing is written or deleted. One venue today = no change. Managers, admins, leads
  (including multi-stand leads) and warehouse are unchanged.
- Undo = fix-187 zip.

## 2026-11-30-fix-187 · back buttons on iPhone, golf cart access list, warehouse look

- Back buttons: on the installed iPhone app the redesigned inner screens (Checks, Requests,
  Count In/Out, Food Safety, My Team, Chat, All Stands Live, Stand Status, tracker…) had lost
  the status-bar space, so the back button sat under the clock and could not be tapped. Fixed
  for every inner screen.
- Golf cart: first-time drivers crashed on the policy screen (a removed "license" step was still
  referenced) and never saw "Verification complete". Fixed.
- Warehouse manager → Carts → "Who can drive": whole warehouse team with Give access / Remove,
  plus search for anyone (staff or anyone on a schedule). Remove = turn off, nothing deleted.
  Old ID form kept as "Add by employee ID".
- Warehouse employee screen: mockup header, no emoji, "Assigned to you" / "Urgent" pills,
  each Short / Can't-fill row names its order when a stand has several.
- No data or permission changes. Undo = fix-186 zip (or fix-185, the build on the site now).

## 2026-11-30-fix-186 · supervisor/manager detail screens: All Stands Live, Stand Status, tracker

- One clean header (chevron back, red subtitle, bold title) on All Stands Live, Stand Status,
  Checkout & Inventory Tracker, Transfer record, Alerts and Stand requests.
- Stand Status: one table — Open · In · Mid · Xfer · Out · Close · Food. Green = done (tap to
  view), grey = not done (tap opens that stand's task), same functions as before.
- All Stands Live: tiles Open & OK / Need help / Not open yet, filter chips, one row per stand
  with the reason (short staff, past shift end, not open yet); tap a stand to see its people.
  Clock out works the same.
- Tracker: 2×2 tiles on phones, rounded cards, shorter subtitle.
- No data or permission changes. Undo = fix-185 zip.

## 2026-11-30-fix-185 · premium polish: Public Sans, live tile chips, no leftover emoji / all-caps, mockup text sizes

- **Public Sans everywhere** (the mockups' font). The font files ship inside the zip in `/fonts` (no Google call, cached for a year); the phone's own font shows while they load. License: `fonts/LICENSE-PublicSans.txt` (SIL Open Font License).
- **Live chips on the home tiles** (leads, supervisors, managers, and anyone who sees the tiles): Checks "Next: Opening" / "2 of 5 done · Next: Count In" / "All 5 done"; Requests "1 on the way · 3 waiting" / "Nothing open"; Food Safety "Not logged yet" / "Sanitizer 2 of 3"; My Team "4 of 6 here" (hidden when nobody else is scheduled). Read-only — the same data the screens use; loads once when home opens and every minute after.
- **Clean-up:** emoji removed from chat "Send to" / who-answers lines, team in/out times and the manager inventory list; role pills read "Manager", "Concession stand lead" instead of ALL CAPS; manager inventory stand list restyled.
- **Text sizes** brought to the mockup scale (titles 17–20, card titles 15–16, details 13).
- Tested on the test project: chips correct for lead and manager; every manager / support / admin button routes as in fix-184; sign-in (15), lead Start/break/back, Count, chat, warehouse worker flow, warehouse home and golf carts pass; no page errors.
- **Undo:** fix-184 zip.

## 2026-11-29-fix-184 · Manager Tools: new look, Inventory trimmed to Yellow Dog copy-paste + CSV

- Every Manager Tool (Inventory, Feedback & Records, Break Time Sheets, Transfers, Refunds, Maintenance, Runner coverage, Admin Control) opens under one header: back square · "Manager Tools" · the tool name. The old "Manager · MANAGER · Game-day operations" line (it said Manager even for Admin) is gone while a tool is open. Buttons: white outlined / dark main button.
- **Inventory** now shows only: date · Today · Load, the stand list, **Yellow Dog copy-paste (sheet order)** and **Download CSV (sheet order)**. Removed from this screen: Printable view, View/Export warehouse counts, Load stock ledger, Export raw ledger, Export summary (the code is kept; warehouse keeps its own counts screen). Tested: CSV downloads in sheet order and the Yellow Dog copy-paste opens with the stand's counts.
- Same routes for every manager / support manager / admin button as fix-183; sign-in, lead Start/break/back and chat pass; no page errors.
- **Undo:** fix-183 zip.

## 2026-11-29-fix-183 · Manager / Support Manager / Admin home = the approved mockup + Premium seller Sell only

- **Manager, Support Manager and Admin home** (`Manager.dc.html`): new header "aramark · Manager / Support manager / Admin" with the date, dark-mode, alerts and **sign out** buttons; game-day card with a yellow **Details** button; **Game-Day Feedback** row; the 4 tiles (Checks, Requests, Food Safety, My Team) with line icons and a red **"3 open"** chip on Requests; the all-stand rows (Checkout & Inventory Tracker, Sign-in help & QR, All Stands Live, Stand Status, Who has alerts on) and **Manager Tools** items (Inventory reports, Feedback & Records, Break Time Sheets, Transfers, Refunds, Maintenance, Runner coverage, Admin Control, Restock access, Bottle Tracker) with line icons. Laptop: centered, 4 tiles in a row and the all-stand rows two per row.
- Same buttons and functions for every role (tested: every button on manager, support manager and admin opens the same thing as fix-182).
- **Premium sellers: Sell only.** The bottle tracker no longer shows "Look up" to sellers (they never had the CSV; the CSV download now also refuses a seller).
- Tested on the test project; sign-in (15), lead Start/break/back, Count, chat and golf carts pass; no page errors.
- **Undo:** fix-182 zip.

## 2026-11-29-fix-182 · one Chat / Call button + chat and contacts in the new look

- **One floating button.** The red "Chat" pill is back (people without chat see "Call"); the separate 📞 button never shows. Chat has a **Call** tab with the emergency numbers, so one button does both. The automatic alerts / contacts pop-ups stay off (UI_QUIET).
- **Chat screen** (`Chat.dc.html` look): new header, Chat / Call tabs, dark bubbles for your messages, white for others, request buttons (Refund, Customer complaint, Comp / price, SOS) and "Send to" as pills, round red Send. Same messages, same people get the alert.
- **Contacts list**: clean rows with a red-outline Call button.
- Tested on the test project: the button shows on home, Checks and Count; a message sends and shows; contacts open; sign-in (15), golf carts, lead Start/break/back, Count sections and warehouse home pass; no page errors.
- **Undo:** fix-181 zip.

## 2026-11-28-fix-181 · quieter screens + Count sections like the mockup

- **Quiet for now** (one switch, `UI_QUIET = true` in index.html): no "Add to Home Screen" banner, no automatic "Game-day alerts" or contacts pop-up after sign-in (the 🔔 button still opens alerts), and the floating chat/contacts button is hidden. Food team still has its own chat link. Set `UI_QUIET = false` to bring them all back.
- **Report an app problem**: only "Something broke" and "Idea".
- **Requests**: Stand Leads no longer see "My Stand · Requests today" (Open now shows the same list and opens it). Supervisors and multi-stand leads keep it (it has the All stands view).
- **Home**: a small note "New look, still updating — some screens still have the old look" with a close button (stays closed on that phone).
- **Count In / Transfer / Count Out — sections like the mockup** (look only): Beer & seltzer · Soda & water · Food · Cups, BIB & CO2 · Supplies (· Add-ons). One section open at a time, each says "4 left of 4" or "All 4 counted"; header bars follow the sections; keyboard Next and "Next blank" move into the next section by themselves; search and "Only blank" show matches from every section. Each line shows **"Expected 20 · −19 check"** or **"Matches expected 20"** as you type. Inside a section the items keep the sheet order and sheet number.
- **What is saved and the Yellow Dog download / copy-paste order are unchanged** — they are built from the stand sheet's sort order, not from the screen. Tested: the same Count In typed on fix-180 and fix-181 saved identical counts.
- Tested on the test project: pop-ups and chat button gone, problem kinds, lead Requests, Count sections (open/close, Next across sections, search, Only blank, expected line), Checks/Requests buttons, lead Start/break/back, sign-in (15), warehouse worker flow, golf carts and warehouse home pass; no page errors. (Test data was moved to 11/28 after the 6 AM roll-over.)
- **Undo:** fix-180 zip.

## 2026-11-28-fix-180 · Food Safety Log + My Team = the approved mockup (look only)

- **Food Safety** (`FoodSafety.dc.html`): mockup header, Sanitizer / Fridge / Cooking / Holding as pill tabs, a clean 150–400 ppm range bar. Each sanitizer reading card shows **In range / Too low / Too high / Not taken** and gets a **red border** when out of range; the corrective-action box shows when the reading is out of range (or already has text) and says it is required. Same fields, same Save buttons, same saved data.
- **My Team** (`Team.dc.html`): mockup header with a **refresh** button, filter chips with counts (**All 3 · Working 1 · Not arrived 2…**), one compact row per person (initials, name, status, "Student · since 4:58 PM") that **opens on tap** to show the **same** buttons as before (Check in / Absent / Break / Check out / Move / Feedback / stand access). Rows stay open across the auto-refresh; Feedback opens its row. **Add worker** is pinned at the bottom. Who-can-do-what rules are untouched.
- Tested on the test project: the same sanitizer log saved on fix-179 and fix-180 is **identical**; reopening restores readings and chips; the same team check-in gives the same buttons and status on both builds; Checks/Requests buttons, Count screen, lead Start/break/back, sign-in (15), warehouse, golf cart and warehouse home tests pass; no page errors.
- **Undo:** fix-179 zip.

## 2026-11-28-fix-179 · Count In / Transfer / Count Out = the approved mockup (look only)

- **Look only** (`Count.dc.html`). Counting, the phone draft, the zero check, submit, carry-forward and the Yellow Dog order are **unchanged** (same boxes, ids and functions).
- Green header: stand name, the phase as the title (Count In / Transfer / Count Out), an **"x / y"** counter, the three phases as tabs, and one bar per section (Chargeables / Non-chargeables / Supplies) that fills as you count.
- Search ("Find: coors 24, cl 24, gloves") with an **Only blank** button; section headers say "6 / 9" or "All 9 counted"; bigger count boxes that turn green when filled; amber "Exp start" line; floating **Next blank** button.
- Bottom bar: "Saved on this phone as you type · safe to close" (true: the app already saves a draft every time you type), the button says **"10 left to count"** until everything has a number, then **Submit Count In ✓**; "The download / report is in Yellow Dog sheet order." The Online pill moves to the bottom-left on this screen so it doesn't cover the counter.
- Tested on the test project with a copy of a real stand sheet: the same Count In typed on fix-178 and fix-179 saved **identical** counts (16 items); Only blank, Next blank, phase tabs and the counter checked; Checks/Requests buttons, lead Start/break/back, sign-in (15), warehouse, golf cart and warehouse home tests pass; no page errors.
- **Undo:** fix-178 zip.

## 2026-11-28-fix-178 · Checks + Requests screens = the approved mockup (UI redesign step 3b, part 1)

- **Checks** (`Checks.dc.html`): new header (back square, stand name in red, title), **Tonight's progress** card with a green bar ("2 of 5 done"), one flat list with line icons and a status chip on every row: **Done** (green, "Done 4:41 PM by Maharshi"), **Do now** (red border on the next step), **Add** (Transfers / Wastage, only if needed), **Not yet**. Same buttons and functions (`goChecklist`, `checksOpenInv`, `goWastage`); the supervisor stand picker still works.
- **Requests** (`Requests.dc.html`): red **My Stand Order** card with **Stock / Food / IT-Fix** shortcuts (open the same order screen, scrolled to that section), a live **Open now** card for stand leads and supervisors (oldest first, Sent → On the way / Being made → Delivered bar, red when waiting 15+ min, "Show N more open"), and a **Done today** line. Both read the same data as the full Requests list; tapping opens that list. All other buttons kept, with line icons. Workers' Requests menu: same buttons as before (no Open now card).
- Tested on the test project: every Checks and Requests button opens the same screen as fix-177 for lead, supervisor and worker; status chips and progress checked for not-started, part-done and all-done; shortcuts land on the right section; sign-in (15), warehouse worker flow, golf carts, warehouse home and lead home tests pass; no page errors; light and dark mode checked.
- **Undo:** fix-177 zip.

## 2026-11-28-fix-177 · stand lead + supervisor home = the approved mockup (UI redesign step 3a)

- **Stand lead and supervisor home** now follow the approved mockup:
  - New header "aramark · Stand lead / Supervisor" with the game date, dark-mode and alerts buttons (the old purple header is hidden, not deleted).
  - Stand card with a location pin, line icons on the 4 tiles (Checks, Requests, Food Safety, My Team / Team by Stand) and on the supervisor rows (All Stands Live, Stand Status, Stand Transfer Record).
  - Start / Start break / Back from break / Leave this stand use line icons; the same functions run (`markStarted`, `markBreakStart`, `markBreakEnd`, `confirmLeave`).
  - Runners line is now one slim row of chips (Warehouse · Food).
  - The Online pill sits bottom-left on the home screen so it no longer covers the header.
- **New: "Report an app problem"** at the bottom of home. Pick Something broke / Too slow / Confusing / Idea, type what happened, Send. It saves to the new table `app_problem_reports` (`sql/32_app_problem_reports.sql`, applied to live): the app can only **add** reports; nobody can read them with the public key — Admin reads them in Supabase.
- Worker / NPO / subcontractor homes: same buttons as before, plus the Report button and the new header.
- Tested on the test project: every home tile and supervisor row opens the same screen as fix-176 (lead 9/9, supervisor 12/12); Start → Start break → Back from break works; a report saves; sign-in 15 cases, warehouse worker job flow, golf cart rules and warehouse home all pass; no page errors. Live: one test report inserted (201), public read refused, test row deleted.
- **Undo:** fix-176 zip. (The new table is harmless if left; to remove: `drop table public.app_problem_reports;`)

## 2026-11-28-fix-176 · warehouse manager/supervisor home = the approved mockup

- fix-175 only restyled the old warehouse screens, so they still looked old. The warehouse **manager and supervisor** home is now built from the approved mockup (`docs/ui-redesign-mockups/Main.dc.html`):
  - Header "Warehouse · Today" with a **Live** pill (turns red "Offline" without signal) and a **menu** button.
  - **Today**: game line, four tiles **Late / Waiting / Moving / Done** (tap opens the matching list), **Typical delivery today** (median request→delivered, goal 20) and **Wait to claim** (median request→claimed), a blue bar when deliveries wait for your sign-off, **Get someone on these** (late first, then oldest waiting) with **Send runner** / **Change runner** on each, and My jobs / Request stock / Quick Drop.
  - **Bottom bar**: Today · Deliveries (red count of late) · Carts · Team.
  - **Menu**: Game day (restock access, Quick Drop, request stock, my jobs) · Transfers (create, all, approvals with count) · Plan (assign areas & stands, stand transfer report, golf carts, my team) · This phone (alerts, dark mode, sign out). On request-only days the transfer items are hidden, as before.
  - Laptop/tablet: content centered (max 1080px), cards two per row, bottom bar centered.
  - Leaders now start on Today; phone back from a list returns to Today.
- **Every button calls the existing function** (`whOpenRequests`, `whMgrOpenPane`, `whReassignOpen`, `openRestockAccess`, `whScanToOpen`, `whNewRequest`, …). The old tiles stay in the page hidden so code that updates them by id keeps working. `mapStock` now also keeps `claimedAt` / `deliveredAt` (for the two times).
- **Warehouse workers' screen is unchanged.**
- Tested on the test project with a made-up busy game: lands on Today; all 4 tiles, all 4 bottom-bar tabs (and highlight), all 9 menu items open the right place; Send runner opens the runner picker and **saves** (request assigned, card then says "Sent to …"); worker screen unchanged; worker job flow, golf cart rules (10/10) and the 15 sign-in cases still pass; no page errors; phone, laptop and dark mode checked by screenshot.
- **Undo:** fix-175 zip.

## 2026-11-28-fix-175 · warehouse new look + one golf cart per person (UI redesign step 2)

- **One golf cart per person.** A driver could take a second key while still holding one (only two people grabbing the *same* key was blocked). Now:
  - **Server rule** (`sql/31_one_cart_per_person.sql`): the database refuses a second checked-out key for the same employee, so it also holds for phones still running an old copy of the app.
  - **App:** while you hold a key, the other free keys are grey and say "🔒 Return Key N first" and can't be tapped; if someone gets through anyway they see "You already have Key N. Return it before you take another cart."
  - Nothing else about carts changed: 12 questions on a cart's first use of the day, 4 after, 4 on return, problem reports.
- **Warehouse + golf cart screens have the new look** (CSS only, scoped to warehouse screens): bigger "Right now" count tiles (Waiting / On the way / Overdue / To verify), rounded job cards with a strong red border when late and blue when it is your job, bigger Short / Can't fill buttons, segmented tabs, larger key tiles. Dark mode kept. No markup or logic changes to warehouse lists.
- Tested on the test project with a made-up busy game (40 stock requests: 25 waiting, many overdue, 8 claimed, 7 delivered):
  - Golf cart: repro of the bug on fix-174 (one driver held keys 1 and 2), then on fix-175 + server rule: second key refused (also with the old app), locked tiles shown, tapping a locked key does nothing, return then take another works, a second driver can take a different key, nobody can take a key in use — 10/10.
  - Warehouse worker: tap job → sheet with items → On my way (claims all that stand's requests) → Finish delivery → confirm: delivery saved as confirmed and requests delivered — identical results on fix-174 and fix-175.
  - Manager: every Manager Tools tile opens the same pane as on fix-174, no page errors.
  - The 15 sign-in cases still pass.
- **Undo:** app: fix-174 zip (or `backups/ui-before-redesign-fix-173/`). Server rule: `drop index if exists public.cart_keys_one_per_person;` (either alone is safe).

## 2026-11-28-fix-174 · new sign-in screen (UI redesign step 1)

- **Sign-in page has the new look** from the approved design: thin red bar, "Stadium Ops · aramark · game day", big "Sign in", one card with an **Employee | NPO group** switch. No venue names, no "Welcome", no subcontractor box.
- Typing a shared ID shows a small hint: **60000** "Warehouse: type your last name", **70000** "Premium: type your last name", **50000** "Subcontractor stand: type your stand number or login word" (the second label still changes for 50000 as before).
- The NPO form has the same look; the "Employee" tab goes back. Dark mode button is an icon now. Header sits below the Online pill so it no longer covers the dark-mode button.
- **No sign-in logic changed**: same field IDs (`login-empid`, `login-lastname`, `npo-*`), same `doLogin()` / `doNpoLogin()` / `goNpoLogin()`, subcontractor QR auto-login untouched. Only `scLoginLabel()` gained the hint line.
- Tested on the test project: the 15 sign-in cases from fix-173 (worker, wrong name, manager, warehouse 60000, premium 70000, tech, lead, admin ID + PIN, admin wrong PIN, NPO lead, pass, refresh, sign-out, no page errors) pass on fix-174 exactly as on fix-173; plus 15 tap-through cases on an iPhone-size screen (hints, typing + tapping Sign in, sign-out returns here, NPO tab and back, dark mode, no sideways scroll, build tag).
- **Undo:** `backups/ui-before-redesign-fix-173/` (exact live files) or the fix-173 zip.

## 2026-11-27-fix-173 · security step 3a: server sign-in pass (no rules yet)

- **At sign-in the app now also gets a pass from the server** (`issue_pass`, `sql/30_server_pass_step1.sql`). The server re-checks the same things the app checks: Admin ID + PIN; staff last-5 or shared code (60000 warehouse, 70000 premium, 90000 managers) + last name (same forgiving name match as the app); workers on today's / last night's schedule (leads and supervisors any day); NPO group PIN + roster member; 50000 subcontractor stand; bottle sellers switched on today. Wrong last name or PIN → no pass.
- The pass is sent with every request (`x-stadium-pass` header: REST, sign-in checks, staff account changes, offline queue replay, bottle tracker). It is not awaited at sign-in, so signing in is not slower (timed the same as fix-172b).
- **Nothing is blocked.** A request with no pass or a bad pass works exactly as before. People already signed in keep working; they get a pass the next time they sign in.
- How long a pass lasts: workers, leads, students, NPO, subcontractors until 6 AM (end of the stadium day). Admin and staff accounts 7 days, renewed quietly while the app is open. Sign out ends the pass.
- The server keeps a small log of which kind of pass made each change (`pass_audit`, 51 tables, one row per save). Used to check the access rules (`docs/ACCESS_RULES_DRAFT.md`) against real game-day use before any rule is switched on. Old log rows are cleaned up nightly. The public key cannot read or write the pass tables.
- Tested on a separate test project (`stadium-ops-test`, made-up people only): 39 server cases (right/wrong PIN, name typos, inactive account, staff pretending to be Admin, wrong shared code, off-schedule worker, test rows, NPO wrong PIN / wrong group, fake subcontractor stand, pass tables locked, saves work with no / fake / real pass, sign-out ends the pass) and 15 browser cases with the real app (every sign-in kind, pass survives refresh, saves carry it, sign-out clears it, no page errors). Dry run of the SQL on live in a rolled-back transaction: saves OK, pass tables refused, log works.
- **Undo:** `sql/30_server_pass_step1_UNDO.sql` and/or the previous zip. Either one alone is safe: the app without the SQL just gets no pass; the SQL without the app just logs "no pass".

## 2026-11-27-fix-172b (live) · security: lock staff account changes

- **Staff logins can only be changed through a database check.** Before, the public website key could create or change any staff account directly (PIN, role, active), e.g. make anyone a manager. Now every change goes through `staff_account_write`, which checks the caller on every call:
  - **Admin** (own ID + own PIN): create/edit name, role, PIN, active. Never an admin account and never role admin.
  - **Warehouse manager and warehouse supervisor** (own ID + last name, as at their sign-in — they do not use PINs): only "add temp worker": a new 60000 warehouse login, or switch an existing warehouse login back on.
  - 11/27 (fix-172b): only Admin signs in with a PIN, so only Admin is asked for one; everyone else confirms with their last name.
- The app asks once per sign-in ("Confirm it's you" — Admin: PIN, masked, number keypad; everyone else: last name) and keeps it in memory only. Wrong PIN asks again; Cancel saves nothing.
- Changed: Admin → Access save, Admin → Runners add/move, Warehouse → add temp worker. No other screen writes staff accounts.
- Tested: the database check in a rolled-back transaction as the public key (10 cases: wrong PIN, wrong last name, unknown caller, make-admin and edit-admin refused, supervisor full edit refused, temp-add over a manager account refused; create, edit-keep-PIN and temp-add allowed). The app with captured calls: PIN asked once, wrong-then-right, cancel, refusal messages, supervisor last-name prompt, Admin Access save and Runners add send the right fields, new runner gets a 4-digit PIN, zero direct writes left. No page errors.
- **Go-live order:** (1) upload this build; (2) check Admin → Access save and a warehouse temp add; (3) run `sql/28_security_step2_GO_LIVE.sql` to remove direct writes from the public key. **Undo:** `sql/28_security_step2_UNDO.sql` + the previous zip. The checked function (`sql/28_security_step2_staff_write.sql`) is already in the database and changes nothing on its own.

## 2026-11-27-fix-171 (built, not live)

- **348 San Tan Venezia's opened as an empty stand.** Dropdown values (stand pickers, people pickers, admin lists) were built with the onclick escape, which puts a backslash before an apostrophe, so picking **348 San Tan Venezia's** opened `348 San Tan Venezia\'s`: a different stand with no item list. Ebony's 11/21 counts and Kijana's 11/7 Count Out were saved under that broken name, and the real 65-item 348 list was never counted. All 34 dropdown/input values now use the HTML escape (no backslash); onclick code is unchanged.
- Tested as Ebony on 11/21: live fix-169 opens the broken name with 3 items; this build opens the real 348 with 65 items. No page errors.
- 348 is the only active stand with an apostrophe. Data saved under the broken name is not moved by this build.

## 2026-11-27-fix-170

- **Yellow Dog copy-paste now lines up row for row.** On 11/21 only 2 of 52 stands pasted correctly: the rest slid by one or more rows, so counts landed on the wrong items. Three causes, all fixed:
  - **Yellow Dog renamed items** ("CAN 19.2OZ DEVILS HALO AMBER" → "BEER - CAN 19.2OZ DEVILS HALO AMBER", "BOTTLE SODA 20OZ PEPSI" → "BOTTLED 20OZ PEPSI", "PORK/BEEF 5X1 HOTDOG" → "HOTDOG - PORK/BEEF 5X1", discontinued "zBEEF - …", BIB box sizes 3GAL ↔ 5GAL, Huss IPA). Items now match when the words are the same in any order without filler words, and only when that match is unique on both sides.
  - **The app ignored the loaded PDF.** When the PDF differed from the stand's list by 3+ items it silently fell back to the app's older list. A PDF for the **same date** as the download is now always followed row for row: Yellow Dog items the app doesn't have paste as 0 in their place; app-only items go to "enter by hand" and never into the paste. A PDF from a **different date** still falls back, with a clear warning naming both dates.
  - **Stand matching:** a stand Yellow Dog renamed ("334 San Tan Favorites" → "334 San Tan Burgers & Tenders", 442 Huss) matches when it is the only one with that number and letter on both sides and the names share a word.
- The copy screen and CSV show Yellow Dog's own item name, with the app's name in grey when they differ.
- Tested with the real 11/21 Yellow Dog PDF and 11/21 counts, using the app's own PDF reader: **45 of 45** stands with a Yellow Dog sheet line up exactly (was 2 of 52). The 7 stands with no Yellow Dog sheet (Bahama Bucks, StreetEats, 217P BarS Draft, 221P Taco Bar, 226P Beer Portable) are unchanged. An 11/7 download with the 11/21 PDF on the device falls back and shows the date warning. A DFA download with no PDF is unchanged (DFA 143 11/25: same 35/29 rows). No page errors.

## 2026-11-24 · database security step 1 (no app change, live build stays fix-169)

- **Staff PINs are hidden from the public.** The website's public key can no longer read the `pin` column of `staff_accounts`. Names, IDs, roles and active flags still load. Sign-in checks PINs through `staff_pin_match` / `staff_accounts_safe`, which never return a PIN. The app has used only those checks since fix-156.
- SQL: `sql/27_security_step1_hide_pins.sql`. **Undo:** `sql/27_security_step1_UNDO.sql` (one line).
- Tested first as a rolled-back dry run, then live. From outside, reading `pin` or `select *` is refused and names/roles still read. Real sign-ins all work: premium manager (70000 + last name, and the PIN), manager 90000, warehouse 60000, student, supervisor and runner (last 5 + last name). A wrong last name and a wrong PIN are refused.
- Still open (step 2): the public key can still **change** `staff_accounts` rows (insert/update), so someone could set a PIN or role. Fixing that needs Admin saves to go through a checked database function.

## 2026-11-21-fix-169

- **Coca-Cola products hidden on every count screen:** Dasani, Powerade and Smart Water now follow the same rule as Coke, Diet Coke, Coke Zero and Sprite. Staff were still typing 0 for them at every game (DFA Chick-fil-A, 104P, 113P, Soccer). Add Stock, requests and orders hide them too.
- **The download still has them in Yellow Dog order, with 0:** the Yellow Dog copy-paste, the CSV and the print keep each one in its sheet row, so a pasted column still lines up row for row. Tested on 104P (11/20 real data): Smart Water stays row 6 and Dasani row 9, both 0, out of 19 rows.
- **Warehouse assignments drop 221B Fork Em BBQ and 216P SunDeck Grill:** "Copy last game's plan" no longer copies them from 11/07, the stand list behind a person's plan leaves them out, and Matt's per-person summary doesn't list them. Old plan rows are not changed.

## 2026-11-21-fix-168

- Hid **221B Fork Em BBQ** and **216P SunDeck Grill** (and its old name "216 Sundeck Grill") from every stand picker: schedule, coverage, requests, inventory and the 50000 subcontractor login. These stands are not open. Their item lists and history are kept.
- 221B was also turned off in the stands table (Admin → Stands shows it as "off"), so the live site hides it before this build is deployed. Turn it back on there if needed.

## 2026-11-21-fix-167
- **Matt's Assign & Team: only people scheduled today — nobody else.** Replaces fix-165's "signed in" rule (not what was wanted). The list, the counter ("Scheduled today") and the 🕳 Stand gaps person picker show only people on today's warehouse roster, signed in or not. The "Show N not on today's roster" / "not signed in yet" buttons are gone — everyone else is simply not shown. "📋 Copy last game's plan" only copies people scheduled today. With no warehouse roster for the day, it says so and lists nobody.
- Tested on the real database (read-only): 11/21 → exactly the 19 scheduled, no extra buttons, picker offers the same 19; a day with no roster → nobody, with the note.

## 2026-11-21-fix-166
- **Fix: Manager → 🧭 Runner coverage stayed open.** After opening it, its stand list stayed on screen when switching to another tool and after Back, sitting over the "All Stands" section (Sign-in help & QR, All Stands Live…). It was missing from the list of manager panels that get hidden when you switch; added, plus the same panel layout as the other tools.
- Tested as manager and admin: open Runner coverage → open Maintenance → Back; Runner coverage hides each time and All Stands shows Sign-in help & QR as before.

## 2026-11-21-fix-165
- **Matt's Assign & Team only lists people who signed in today.** "Signed in" = opened the app today, or checked in at the Warehouse on 👥 My Team. Rostered people who haven't signed in yet sit behind "Show N on today's roster not signed in yet"; people not on the roster stay behind their own button. The summary shows "Signed in x/19". The 🕳 Stand gaps person picker offers signed-in people only (falls back to the roster when nobody has signed in yet). 👥 My Team is unchanged — it still lists everyone scheduled so he can check them in.
- Matched by employee ID or by name in any order (shared 60000 accounts match by name).
- Tested on the real database (read-only) at 3:30 PM game day: 0/19 signed in with a clear note and the "Show 19" button; with sign-ins added, only those people show in the list and the gap picker.

## 2026-11-21-fix-164
- **Runner transparency.** Stand leads, supervisors and managers can now see who is assigned to each stand.
  - Stand Lead / Supervisor home: a "👥 Your runners today" card at the top of their tools — 🚚 Warehouse (from Matt's Assign & Team) and 🍔 Food runners for their stand, 🟢 = has the app open now. When nobody is assigned it says so ("any warehouse runner takes your requests").
  - Manager → Manage → **🧭 Runner coverage**: every stand open today (schedule + NPO stands) with its warehouse and food people, a search box, and counts of stands with no warehouse / no food runner (stands without warehouse coverage get an orange edge). Also in the manager/admin tools list.
  - Same data the request routing already uses; one person with two accounts shows once.
- Tested on the real database (read-only): today with no assignments (clear "not assigned" text), and with the 11/07 warehouse plan (229 shows Shawn Harris · Digvijay Rathod · Larry Purcell); manager list = the 42 open stands; full manager walkthrough 0 errors.

## 2026-11-21-fix-163
- **Stand Transfer Report now includes stock moved between stands.** It only listed warehouse → stand deliveries and waste; stand-to-stand moves (`stand_transfers`, 176 this season) were never in it, so e.g. the 277 souvenir cups Steven moved Soccer → Softball on 11/04 could not be traced from any download. Each stand's CSV lines and PDF page now add "🔁 Moved between stands" (OUT → stand / IN ← stand, item, qty, status, who, time) for that game day (6 AM – 6 AM Arizona). Stands that only had moves now get their own page too.
- Tested on the real database (read-only): 11/04 went from 1 stand (442 Huss) to 3 (Soccer 16 out, Softball 16 in, incl. the 277 cups); 11/07 game day: 33 stands, 55 deliveries, 6 moves.

## 2026-11-21-fix-162
- **Warehouse → Assign & Team lists only today's warehouse crew.** It showed all 34 warehouse accounts (including concession runners who once had a warehouse login) because 11/21's warehouse roster had not been loaded. Loaded it from the 11/21 ReadyOn roster: 19 people (Flenard, Larry, 10 warehouse workers, 6 warehouse runners, Alex). The other 15 accounts sit behind "Show 15 people not on today's roster".
- Roster matching now ignores name order and also matches by employee ID, so "Raymond Gilmer" = "Gilmer, Raymond" and "FNU, SooryaSathish" = "SooryaSathish, FNU" (before they could drop off the working list).
- Tested on the real database (read-only) at game time: 19 working today, the exact roster; the Stand gaps person picker offers the same 19.

## 2026-11-21-fix-161
- **Warehouse → Assign & Team: "🕳 Stand gaps".** The same plan seen from the stands' side: every stand open today (on today's schedule, or an NPO group's stand) that no warehouse person covers is listed in an orange card ("26 of 42 stands have nobody"). Tap a stand, tap a person (number = how many stands they already have, fewest first) and it is added to that person's stands; nothing else they had changes. When every open stand is covered it says "✅ No gaps". Before anyone is assigned it explains that everyone sees every stand.
- **Premium Manager: floating "📱 App QR" button** (bottom-left, every screen after sign-in). Shows the app's QR (built in, works offline) with "scan → tap the link → sign in with the last 5 digits of your ID + last name", plus "Share the link" (phone share sheet, or copies the link). Only the Premium Manager sees it.
- Data: liquor bottles are protected. Snapshot `liquor_bottles_backup_20261121` (868 bottles) and `liquor_bottle_events_backup_20261121` (1,776 events); `liquor_bottles_history` keeps the old and new version of every bottle on every insert/update/delete; a daily automatic backup at 3:15 AM Arizona (`liquor_bottles_daily`, kept 30 days); the public key can no longer delete or wipe bottles or bottle events (the app never does). Tag / sell / empty still save (checked inside a rolled-back test).
- Tested: gaps with nobody assigned, with last game's plan (no gaps), and with only 3 people assigned (26 of 42 gaps; tap → saves that stand to the person); NPO stands that list several stands are split. App QR button shows only for the Premium Manager, decodes to https://asu-aramark.netlify.app/.

## 2026-11-21-fix-160
- **Chat updates faster.** New messages, unread badges and the pop-up banner were checked every 20 s. Now every 8 s on any screen, every 4 s while the chat list is open, and every 3 s inside an open conversation (was 5 s). Each check only fetches messages newer than the last one seen, and two checks never run at once on slow signal.
- Checked (no change needed): Bottle Tracker → Sell already shows the people to switch on. On game day 11/21 Nestor sees the 12 Suite Attendants first, "Everyone" (all 77 premium staff) and "Switched on"; tapping a person turns selling on for that day only.

## 2026-11-21-fix-159
- **Count In / Count Out search finds words in any order.** "coors light", "light coors", "24oz coors", "dasani", "m&m" and "mm peanut" all find the item; punctuation and spacing no longer matter. Same search in Force Restock / Add Stock.
- **Items added at a stand now stay for the next game, and every Count Out carries over.** After a Count Out the app updated the stand's list one item at a time (~80 saves) in the background while it already went back home; closing the app in those seconds left the list half-updated (seen at DFA 191, 217P) and items added while counting never reached the list. Now 8 at a time (80 items ≈ 1.5 s), finished before the screen changes, a failed save is retried once, and a toast says if anything still failed.
- **Force Restock / Add Stock shows every item.** It listed only chargeable items, so cups, napkins, syrup boxes and gloves were "missing". Chargeable items still come first; the rest follow under "📦 Supplies & non-chargeable". The 80-item cap on that list is gone.
- **Subcontractor sign-in QR no longer repeats in Contacts.** Contacts shows phone numbers only; the App QR and the 32 subcontractor logins stay behind 🏪 Sign-in help (Chat and home).
- **Warehouse screen is steadier.** Its 10-second refresh could start before the last one finished on slow stadium signal (lists redrew out of order and flickered) and could redraw while someone typed a quantity. Refreshes no longer overlap, and the automatic one waits while someone is typing.
- Data: Raymond Gilmer had two active warehouse logins, so "60000 + Gilmer" was refused; the older duplicate is switched off (kept, renamed "(duplicate, off)"). Karthik Ponugoti (warehouse runner 11/21) got a warehouse login like the other runners.
- Tested: search cases above; 229 inventory search; Add Stock lists for 442 / 334 / 229; Contacts has no QR and Sign-in help still does; warehouse sign-in for all 26 crew logins (real database, nothing saved), refresh every 10 s, paused while typing; Count Out carry-over on a fake 80-item stand (all rolled, failed save retried, new item added); night-shift and lead check-in tests; read-only manager walkthrough of every screen with 0 errors.

## 2026-11-21-fix-158
- **Night-game shifts that end after midnight are no longer flagged as overdue.** The 11/21 football roster runs 4:30 PM – 1:30 AM. The manager Live view read "1:30 AM" as 1:30 AM on the morning of the game, so every checked-in worker showed "⚠ 15h past scheduled end" and landed in NEEDS ATTENTION. A shift whose end time is earlier than its start time now ends on the next day.
  - Tested: a 4:30 PM – 1:30 AM shift at 8 PM shows 5 hours left (not overdue); a shift that really ended hours ago is still flagged; a shift with no start time and an end before 6 AM is treated as overnight.

## 2026-11-18-fix-157
- **Stand leads can check in early, like supervisors.** Before, a stand lead could only check in from 5 minutes before their shift start, so leads who came early to restock and count in got "Check-in opens 5 minutes before your shift" and managers had to move their start time. Leads and supervisors can now check in any time on their scheduled day. Workers still check in from 5 minutes before their start.
  - Tested: a worker 3 hours early is still blocked with the same message; a lead and a supervisor 3 hours early get through.
  - Nothing else changed from fix-156 (which is live).

## 2026-11-16-fix-156 (built and tested, NOT live yet)
- **Security step 1: staff PINs are no longer read by the app.** Every PIN check (main sign-in, warehouse 60000, manager/admin/warehouse/IT PIN pages) now asks the database "does this PIN match?" through two new checks, `staff_accounts_safe` and `staff_pin_match`. They return the person, never the PIN. Sign-in looks and works the same for everyone.
  - Admin → Access: the current PIN is no longer shown. Leave PIN empty to keep it, or type a new one. Moving a runner to warehouse keeps their own PIN and only gives 60000 to someone without one.
  - **Go-live order:** (1) upload fix-156 to Netlify and check sign-ins; (2) run `step1_GO_LIVE.sql` to hide the PIN column from the public. **Undo:** `step1_UNDO.sql` plus re-uploading the previous zip.
  - **Tested:** all 17 demo sign-ins with PINs hidden; wrong PIN refused; last-name, shared 60000, 70000 and admin PIN pages; admin edit keeps the PIN. On the real database (2 QA accounts, switched off afterwards): right and wrong PIN, last name, 60000, manager PIN page, no PIN returned. The hide-PIN change was tried inside a rolled-back transaction: the public can't read PINs, and the checks still sign people in.
- Demo: the fake database now has the same two checks and hides PINs, and adds a shared 60000 warehouse login (ID 60000 · Walker).

## 2026-11-16-fix-155
- **Easier "Who can sell bottles today" (Bottle Tracker → 💵 Sell), for phone and computer.**
  - **🔍 Search a name:** filters as you type, by name, location or ID.
  - **Quick filters with counts:** Suite Attendants (default) · Everyone · Switched on. They share the width evenly on a phone.
  - **✅ Turn on all Suite Attendants** and **⛔ Turn everyone off:** one tap, with a confirm that lists the names.
  - **➕ Add someone who is not on today's list:** name, employee ID, where they work and role. They are added to today's Premium list as a walk-in (checked in) and switched on. They sign in with the last 5 of that ID + last name. An ID is required, since without it they couldn't sign in. Someone already on the list is just switched on.
  - **Layout:** the people list is 2 columns on a computer and 1 on a phone, scrolls inside the card, and every row is a large tap target. Tapping a switch only updates the counts, without redrawing the list under your finger.
  - Saving re-reads today's list first, so two managers switching people on at the same time don't overwrite each other. Every change is logged in the bottle history.
- Tested on a phone (iPhone size) and a desktop with 12 people: default filter shows 5 Suite Attendants; search "lee" finds 1; one tap saves 1; turn on all takes it to 6; the Switched on filter shows those 6; turn everyone off clears it; adding a new person saves them as a walk-in and switches them on, and they then sign in and sell a bottle; a bad ID is refused with a clear message. The full Bottle Tracker regression (tag, move, sell, empty, look up, undo, seller login and limits, QR labels) passes with no page errors.

## 2026-11-16-fix-154
- **Bottle Tracker: cleaner look. Same tabs, same places, same steps.**
  - **Header:** shows who is signed in ("Hernandez, Nestor · Premium liquor"), with a proper Close button. It stays at the top while scrolling.
  - **Tabs:** tiles with the icon above the name, in a neat 4-column grid. The open tab is solid maroon. Suite Attendants see 2 large tiles (Sell a bottle, Look up).
  - **Each screen's form sits in a card** in the same order as before (where → which bottle → Scan / Read number → or type the number). "On this phone" lists are their own card with a count badge.
  - **Who can sell bottles today** (top of 💵 Sell): green on/off switches instead of small checkboxes, a count badge, and a one-line explanation. A switch always shows the saved state, and goes back if saving fails.
  - **⚙️ Setup:** new optional step 4, "Let Suite Attendants sell → 💵 Sell tab", which jumps to the switches. Nothing was moved or removed.
  - Grey buttons (Read number, Save, Undo) now fit dark mode. Location cards on 📋 Bottles match the other cards.
  - All styles are scoped to the Bottle Tracker and use the app's theme colours, so other screens are untouched.
- **Tested in the browser (dark and light, desktop and phone):** tag ×3, move, sell, empty, look up, list and setup. Tapping a Suite Attendant's switch, their login and sale, and a Bartender not switched on being refused. Selling twice and emptying a sold bottle are both refused, undoing a sale works, and switching a seller off blocks their next sale. The 1×1 and 2-per-label QR labels still read back. No page errors, and the results are identical to before the change.

## Demo site (2026-11-14)
- **New: a separate demo of the app for people who want to try it** (`demo/`). `python3 demo/build_demo.py` builds `demo/dist/` from the current `index.html`. Upload that folder as its own Netlify site, never over the real one.
  - **No real data, and no way to reach it.** The real database address and key are replaced with dummy values, and the build stops if either is still in the page. `demo-shim.js` answers every database call inside the browser from a small fake database (real stand and item names, made-up people). Each tester's changes stay in their own browser, and the data resets every game day or with ↺ Reset.
  - **Every role can sign in.** A yellow "DEMO · fake data" badge with 🔑 Logins lists the test sign-ins: worker, student, lead, supervisor, bartender, manager, support manager, warehouse manager and runner, food manager and runner, IT, Premium Manager, Suite Attendant (bottle selling), NPO lead and member, and Admin at /manager.
  - No service worker and no OCR files. The page asks search engines not to index it.
  - Tested in the browser: all 17 sign-ins land on the right screen. A lead's stock request shows up for the warehouse runner. The Suite Attendant sells a bottle and the Premium Manager sees it as sold. 0 requests went to the real database.

## 2026-11-14-fix-153
- **Merged the Bus Code of Conduct update from the live site.** On 11/14 at 12:57 AM AZ another session uploaded `2026-11-13-bus-coc-1` to Netlify. It was built on fix-151, so it left out fix-152 (two QR codes per label on the 30336 roll). This build is that live file plus fix-152, so nothing from either is lost. What the bus update adds:
  - Workers scheduled at a stand listed in `app_settings.bus_conduct_stands` (now "UA Away Trip") must e-sign the Employer Bus Code of Conduct when they open the app: tick to agree, type their name, sign on screen. Signing saves to the new `bus_conduct_signatures` table and checks them in (attendance = working).
  - My Team shows who has signed.
  - Database: migration `bus_conduct_signatures` (insert/select only, one signature per person per day). 11/14 has 31 people at "UA Away Trip"; 0 have signed so far.
- Checked in the browser: the page loads with no errors, the bus, bottle Sell/Move and Premium download functions are present, and the 2-QR label prints.

## 2026-11-12-fix-152
- **Bottle labels: 2 small QR codes on the current 1" × 2-1/8" roll (Dymo 30336).** New choice in ⚙️ Setup → Label size: "Dymo 30336 roll — 2 small QR codes per label (cut in half)". Each label prints two QR stickers (0.7" QR with the number under it) and a dotted cut line, so cutting it gives two ~1" × 1" squares without buying the 30332 roll. With an odd count, the last half is left blank. Tested: labels 3000001–3000003 printed on 2 labels, and each QR reads back its own number.

## 2026-11-09-fix-151
- **Premium check-in downloads now show in the manager's 🕐 Time sheet when it is opened from the manager menu.** The card was only switched on through the old tab bar, so a manager opening Time sheet from the menu (the normal way) never saw it. The menu tile now reads "Breaks · tip export · Premium". Tested: Reno (00590000) sees ⭐ Premium check-ins (CSV / PDF) under the break sheet buttons, and another manager doesn't.

## 2026-11-09-fix-150
- **Premium card in the manager Times tab now uses the Premium Managers' own exports.** It replaces the hours-based tip sheet from fix-149. The ⬇️ CSV and 🖨️ PDF are the same check-in files a Premium Manager downloads from the Premium check-in card, for the game date picked in the Times tab. Same access as before: Admin, `premium_team_access`, and `premium_timesheet_access` (Reno, 00590000), download only.
  - Tested in the browser: Reno's CSV has the same columns as the Premium Manager CSV, and the PDF opens the same "⭐ Premium — Check-ins" page. Another manager doesn't see the card.
- **Data:** Jorge Flores (DFA Tailgate, 11/7) marked present. His check-in time is set to 5:00 PM, when the rest of DFA Tailgate was checked in. Backup: `premium_schedule_backup_jorge_20261109`.

## 2026-11-09-fix-149
- **⭐ Premium tip sheet in the manager Times tab.** Under the concession break sheet there is now a Premium card with **⬇️ Premium tip sheet (CSV)** and **🖨️ Premium time sheet (PDF)** for the game date picked above.
  - Grouped by location with a location total, like the concession sheet. The CSV columns are Location, Employee ID, Name, Role, Scheduled Start/End, Status, Tapped In At, Checked Out, Hours, Hours From, Walk-in.
  - **Hours:** Premium check-in has no check-out (11/7: 80 checked in, 0 checked out), and the check-in time is when the manager tapped them in (e.g. 4:53 PM for a 1:30 PM shift). So hours = the **scheduled shift** for everyone marked In, overnight shifts included. A real check-out time is used if one exists. Not checked in or absent = 0. Walk-ins with no scheduled times are flagged "add hours by hand".
  - **Who sees it:** Admin, managers on `premium_team_access`, and managers on the new `premium_timesheet_access`. The new key gives download only, with no Premium check-in or Bottle Tracker powers. Reno Andriyansa (00590000) was added to it.
  - Tested in the browser: Reno sees the card, other managers don't, and the CSV and PDF totals are right (7.5 + 4.5 + 7.5 hrs).

## 2026-11-09-fix-148
- **🍾 Bottle Tracker: sell whole bottles, and move bottles between locations.**
  - **💵 Sell:** a guest buys a whole bottle (e.g. wine in a suite). Pick where it was sold, scan the sticker, and it is recorded as **SOLD** (not empty): who sold it, where and when.
    - A sold bottle can't be sold again or marked empty, and the message says who sold it and where.
    - Undo works for 5 minutes, the same as Tag and Empty.
    - 📋 Bottles shows "Sold today" per location, and the CSV has Sold / Sold by / Sold at columns.
  - **🚚 Move:** pick "Move to" (e.g. Premium Warehouse → Suites 300), then scan each sticker. Only open bottles move, and every move is kept in the bottle's history ("From Premium Warehouse to Suites 300").
  - **Suite Attendants can sell, with no new accounts.** On the 💵 Sell tab, a Premium Manager ticks who can sell bottles today; the list is today's Premium schedule, with Suite Attendants first.
    - Those people sign in with **their own ID + last name** and only see 💵 Sell a bottle and 🔎 Look up. The "Sold at" choice starts on their scheduled location.
    - Access ends at the end of the day. If a manager switches it off, the next sale is refused.
    - Someone on the Premium schedule who isn't switched on gets "Bottle selling isn't switched on for you today — ask your Premium Manager".
    - Stored as `app_settings` key `bottle_sell_access:YYYY-MM-DD` (employee IDs); each change is logged in the bottle history.
  - **Database:** `liquor_bottles` status now allows `sold`; new columns `sold_at`, `sold_by`, `sold_to`. Nothing was removed or changed for existing bottles.
- **Square 1" × 1" Dymo labels (Dymo 30332).** New size in ⚙️ Setup → Label size. A striped barcode is too thin to scan at 1", so the square label prints a **QR code** with the number under it. The scanner now reads QR as well as the old Code 39 / Code 128 labels, so old labels keep working.
  - The QR tool is shipped with the app (`/vendor/qrcode.js`, MIT licence), so it doesn't depend on a CDN.
- Tested in the browser against a fake database: tag → move → sell → sell again refused → empty-a-sold-bottle refused → undo sale; grant → Suite Attendant login → sell; a Bartender not granted is refused; tag and move are blocked for the attendant; revoking blocks the next sale. Printed square labels for 3000001 and 1592345 decode correctly.

## 2026-11-08-fix-147
- **Chat: messages no longer repeat.** On 11/7, 19 of 79 chat messages were saved more than once. One NPO lead's "Went to fan fuel on the other side…" was saved 7 times in 0.8 s, and "🙋 REQUEST · SOS" twice 1.2 s apart. There were two causes:
  - **Repeated taps sent again:** Send checked who was on duty (about 1 s) before clearing the text box, so every extra tap sent the same text again. Now:
    - The box clears right away, and only one send runs at a time.
    - The same text to the same chat is ignored for 3 s.
    - The request buttons (SOS, Comp, Complaint) allow one request per 3 s.
    - If a send fails, or the stand is missing for a group message, the text comes back so nothing is lost.
  - **Overlapping reloads showed rows twice:** the 5-second refresh and the reload after Send could run together, both fetch the same new rows and both add them. Now only one load runs at a time, and each message is added once, by its id.
  - **Old duplicates:** copies already saved (same person, same text, within 5 s) show once in the thread. Nothing is deleted from the database.
  - Tested in the browser with a fake chat: 7 taps → saved once, SOS twice → 1 request, 3 overlapping reloads → each message once, an old duplicate pair → shown once.

## 2026-11-07-fix-146
- **8 Yellow Dog-only Beer Portables turned off:** 202P, 206P, 209P, 220P, 229P, 230P, 231P, 234P. They were added to the stand list on 10/10 from the Yellow Dog inventory but were never scheduled. 206P and 220P were counted once, on 10/10; the others never were. Yellow Dog numbers portables differently: its 202P is our 203P, and its 209P is our 210P.
  - **Where:** added to `HIDDEN_INACTIVE_STANDS_2026` in the app, and the `stands` rows set to "Mountain America Stadium - Inactive". They no longer show in stand lists, the PDF upload or inventory. Nothing is deleted. Backups: `stands_backup_20261107`, `stand_sheets_backup_ydfam3_20261107`.
  - **Real Beer Portables now:** 203P, 208P, 210P, 212P, 217P, 224P, 226P, 228P, 310P, 316P. Checked in the browser: exactly these 10 show.
- **Data:**
  - **210P Beer Portable:** takes Yellow Dog 209P's counts (Coors Light 185, Miller Lite 138, Topo Chico 193…).
  - **226P Beer Portable:** takes Yellow Dog 228P's item list, keeping its own counts.
  - **NPO stands and members for 11/7** were updated from the gameday sheet:
    - 39 members switched back on and 20 added; nobody switched off.
    - Backups: `npo_groups_backup_20261107`, `npo_members_backup_20261107`.

## 2026-11-07-fix-145
- **Yellow Dog PDF: the new export's date no longer breaks stand matching.** The 11/7 football PDFs print the event and print time after each stand name ("140 Inferno Favorites 2026-11-07 17:00 2026-11-07 08:03"). The reader kept that text as part of the name, so 9 stands matched nothing (140 Inferno, 142 Inferno Burgers, 216P SunDeck Grill, 221B Fork Em BBQ, 414 Sun Devil Favorites…). It now stops at a YYYY-MM-DD date and strips it, as it already did for M/D/YYYY. Tested with both 11/7 PDFs: 60 stand sheets read, 57 matched automatically.
- **Old-item cleanup on upload uses this season only.** "Requested / delivered / counted above 0" now looks at the last 45 days. Coke-era lines the Pepsi switch replaced (Dasani, Powerade, Smart Water, old "BIB DR PEPPER 5 GAL" / "BIB LEMONADE 2.5 GAL") are removed like Coke/Sprite, even if a stand asked for them in September. Tested: a requested Dasani row was removed; requested, delivered and counted items stayed.
- **Data (11/7 football, from Matt's two Yellow Dog PDFs, pages 1–90 and 91–179):** 59 stands replaced with 1,795 PDF rows, using the PDF's expected counts. Two Yellow Dog stands had different names and were matched by number: 334 San Tan Burgers & Tenders → 334 San Tan Favorites, and 442 Huss Hideout Burgers & Tenders → 442 Huss Hideout Favorites.
  - **Removed:** 742 old rows (Coke-era items, untouched 0 leftovers, and lines duplicating a PDF line under another name: PRETZELS, BEER - COORS BANQUET 24OZ, BUN POTATO 4").
  - **Kept:** 73 items stands requested, received or counted since 10/1, such as ice, Pitchfork dogs, wine cans, pulled pork and Sour Patch Kids.
  - **Skipped:** 205P Kona Ice SC, which has no app stand.
  - **Not in the PDFs (lists unchanged):** 203P Beer Portable, 209P / 218P / 229P Fan Fuel Beverage MKT, 210P and 226P Beer Portable.
  - **Backups:** `stand_sheets_backup_ydfb_20261107` (taken right before) and `stand_sheets_backup_mas_20261107`.
- **Data, follow-up (same day):** every active Mountain America stand now has a list (85 stands).
  - **57 from their own Yellow Dog sheet.**
  - **2 from the same stand's sheet under Yellow Dog's name, counts included:** 203P Beer Portable ← YD 202P Beer Portable, and 206P Bar S Sausage ← YD 208P BarS Sausage (208P BarS is switched off in the app).
  - **9 borrow a same-kind stand's item list.** Each keeps its own previous expected count per item, or 0 for items new to it. Requested, delivered or counted items stay.
    - 209P, 218P and 229P Fan Fuel ← 204P Fan Fuel
    - 210P Beer Portable ← 209P Beer Portable
    - 226P Beer Portable ← 224P Beer Portable
    - 231P BarS ← 229P BarS
    - 217P BarS Draft ← YD 208P BarS
    - 227P Chick-Fil-A ← 226P Chick-Fil-A
    - 219P Venezia ← 224P Venezia
  - **17 have no sheet of their kind in the PDFs** (Stinger, Bahama Bucks, Lemonade, Kathy's, StreetEats, BBQ Trailer, Taco Bar, SW Gate). Their lists are kept, with 29 Coke-era rows removed.
  - **Backup:** `stand_sheets_backup_ydfam_20261107`.
  - **The last 14 no-sheet stands, as Harsha picked:**
    - 219T BBQ Trailer and 221P Taco Bar ← 221B Fork Em BBQ (YD)
    - 218T StreetEats and 219 Kathy's Cookies ← 226P Chick-Fil-A (YD). StreetEats sold the same bottled sodas and water on 10/24.
    - All 5 Stinger stands ← 243P Lemonade SC's list
    - The other 5 Bahama Bucks ← 206P Bahama Bucks (no Bahama Bucks sheet in Yellow Dog)
    - SW Gate-138 left as is.
    - Each keeps its own count per item, or 0 for new items, and its requested or used items. 117 rows replaced with 92, plus 3 kept at Taco Bar.
    - **Backup:** `stand_sheets_backup_ydfam2_20261107`.

## 2026-11-07-fix-144
- **Yellow Dog PDF upload for football: the warehouse's new counts win, and old items are cleaned off.** The warehouse manager updated football inventory in Yellow Dog. Before, the upload kept the app's expected counts for any stand that had counted out in the app, and it kept every old item the new PDF didn't list (old Coke-era rows stayed on lists as 0s, as found at DFA on 11/6). Now:
  - **Expected counts:** a new box on the upload preview, ticked by default: "Football (Mountain America) stands: use this PDF's expected counts". Mountain America stands take the PDF's Exp Start / On-Hand. Other venues (DFA, Softball, Soccer) still keep the app's counts (last Count Out + restocks), as before.
  - **Old items not in the PDF:** removed, except items that stand actually uses. Those are items it asked for in a stock request, had delivered or transferred in through the app, or counted above 0. Kept items stay at the end of the list with their counts. Retired items (Coke/Sprite) always go. If the request, delivery or count history can't be loaded, nothing is removed.
  - **Stock request lists follow:** the Request Stock screen reads the same stand list, so it updates in the same upload.
  - After saving, the screen shows how many old items were removed and how many kept.
  - Tested with a fake database: a football stand took the PDF's 40 over the app's 5, and a DFA stand kept 5. The requested, delivered and counted items stayed. The untouched 0 item, the item counted as 0, and the Sprite row were removed.

## 2026-11-07-fix-143
- **⚡ Restock access for the day.** The Warehouse Manager, Warehouse Supervisors and Stand Supervisors (supervisors and multi-stand leads; managers and Admin too) can let a **regular worker or runner scheduled today** do **Force Restock**. Before, that was only for leads, supervisors, warehouse and managers.
  - **Where:** the Warehouse Manager / Supervisor home screen has a **⚡ Give restock access** button at the top ("2 people have restock access today"), plus a Manager-tools tile. Supervisors have it in the Requests menu; Admin / managers in 🧰 Manager Tools.
  - **How:** search today's schedule by name, ID or stand → **⚡ Give — <their stand>** or **All stands**. A multi-stand lead can only pick their own stands ("All my stands"). The "Has access today" list has **Remove**.
  - **For the worker:** a **⚡ Force Restock** button shows in the Requests menu ("Access today for DFA 111 · given by …"), and the stand QR sticker works, for the stands they were given. Each restock is saved with their name (Done By in the warehouse downloads).
  - **Today only:** stored per game day in app_settings `restock_access:YYYY-MM-DD`, so access ends by itself after the game day. Removed access stays in the list with who removed it, as a record. The list is re-read before every save, so two people giving access at once don't overwrite each other. Subcontractor logins can't be given access.
  - Tested: worker blocked before → Warehouse Manager gives DFA 111 → worker can restock DFA 111 but not DFA 143. Another worker and a subcontractor login stay blocked. "All stands" works on any stand. Remove → blocked again, record kept ("removed by Van Gampler, Matthew"). Next day → blocked. A supervisor can give access; a worker can't. The button shows for the Warehouse Manager and Supervisor, not for warehouse employees.

## 2026-11-07-fix-142
- **Warehouse downloads show who did each transfer.** Matt's "warehouse transfers" CSV had a blank "Initiated By" on force restocks, e.g. #380 DFA 111 after the 11/2 game. The blank is on purpose: the app uses an empty initiated_by to tell force restocks and self-serve deliveries apart from a manager's planned request. The person is stored in `delivered_by`, which the download didn't show. Now:
  - **Warehouse transfers CSV:** new **Type** column (Force restock / Manager request / Delivery (stock request / self-serve)) and **Done By** column (delivered_by, else assigned/confirmed/initiated). "Initiated By (manager)" is kept for planned requests.
  - **Stand transfer report CSV:** Type shows Force restock / Manager request / Delivery instead of "Transfer"; By uses the same Done By.
  - **Printed transfer sheet:** shows "Done by: Mason, Jori · Force restock" when there is no manager.
  - Tested with copies of the live rows: #380 → Force restock, Done By Mason, Jori; #381 (DFA 191) → Force restock, Done By **Mason, Gary**; #379 → Manager request, Van Gampler, Matthew; #371 → Delivery, Rodriquez, Robert. No data changed; every force restock already had the name in delivered_by.

## 2026-11-07-fix-141
- **Yellow Dog copy-paste / "Download all stands (Yellow Dog order)": an out-of-date Yellow Dog PDF saved on the device is no longer used.** Harsha's 11/5 download didn't follow the new Yellow Dog order and still listed old items, e.g. **BEEF - PITCHFORK DOG 5/1 at DFA 111**, which isn't on the new Yellow Dog. Checked: DFA 111's list in the app (84 rows) has no Pitchfork (it is in `zz-archived 2026-11-05 / DFA 111` since the 11/5 Yellow Dog update), and the 11/5 Count In / Count Out at 111 don't have it either. The cause: this download prefers a Yellow Dog PDF **saved on that phone/computer** the last time one was loaded in the app. The new 11/5 lists were applied directly to the stand lists, so the device still had the older PDF, with the old order and the dropped items as empty rows.
  - Now: if the saved PDF and the stand's current list differ by more than a couple of items (more than 2 or 5%), the stand's current list is used (it follows the latest Yellow Dog). A warning shows: "The Yellow Dog PDF saved on this device (loaded …) doesn't match DFA 111's current list: 18 item(s) no longer on the list… Load this event's PDF to match it exactly." A PDF that matches is still used as before.
  - Tested with a stand shaped like DFA 111 (63 sheet rows + 21 add-ons, 18 archived items incl. Pitchfork): the old PDF was detected (18 items not on the list) → current order, no Pitchfork. A matching PDF was still used.

## 2026-11-07-fix-140
- **🍾 Bottle Tracker: camera going black on iPhone (Nestor, 11/6–11/7).** On his iPhone the first barcode scan saved, then the camera went black and wouldn't scan another tag; the next day it was black straight away. Two causes the code allowed:
  1. **The beep:** after each scan the app played a short sound through the browser's audio, and on iPhones playing sound while the camera is running can pause the camera. On iPhone/iPad the sound is now replaced by a **green/red flash of the scan box** (and vibration where supported).
  2. **No recovery:** once the camera was paused or dropped, nothing started it again. A **camera watchdog** now checks every second; if the picture hasn't moved for 2.5 s or the camera ended, it restarts the camera by itself (up to 3 times), then shows **🔄 Restart camera** with "If it stays black, close the app fully and open it again". The camera is also started with an explicit play() and fully released on Done/Cancel. Same for 🔢 Read number.
  - Tested (Chromium, fake camera; not on a real iPhone): scanned → camera cut → restarted in ~3 s → scanning continued; a paused video resumed; after 3 failed restarts the button appeared and brought the camera back; Done closes cleanly. Barcode, Read number and the safety tests still pass.
- **Premium WH location:** not added, because **"Premium Warehouse" already exists** (premium_locations, active) and Nestor tagged 21 bottles there on 11/6 between 08:03 and 08:13. A second name would split that location in two.

## 2026-11-06-fix-139
- **🍾 Bottle Tracker: 🔢 Read number is about 3× faster.** Harsha: "working but taking too much time". Measured with the browser's CPU slowed 4× to act like a phone, 50 test images:
  - **Library default** (finds text on a 960 px image; we sent 720): **1.1 s a read**, 38 right / 0 wrong.
  - **Now** (320 px search on a 360 px box image): **0.4 s a read**, 40 right / **0 wrong**.
  - **2 matching reads instead of 3:** the new reader gave 0 wrong numbers in every test; the roll check, open-bottle check and the manager's Yes stay.
  - **Background warm-up:** opening Bottle Tracker starts the reader in the background, but only if it's already on the phone (it never starts the first download by itself). Tested: not loaded on the very first visit; already loaded after it was downloaded once.
  - **Result** (phone-speed CPU, camera start included): about **2 s from tapping Read number to the check screen** once warm; **5–6 s the first time after opening the app**. Tested on pink 1592345, green 2037781, dark green and a tilted pink 1592357.
- Nothing is installed on the phone and nothing runs on a server: the reader downloads from the app's own site once (cached), and the reading runs on the phone.

## 2026-11-06-fix-138
- **🍾 Bottle Tracker: 🔢 Read number now uses PaddleOCR instead of Tesseract.** Harsha's test: Tesseract only read pink when very close and never read green. On the same 48 test images of the real stickers (pink and green; close to far; sharp and blurred; dark green):
  - **Tesseract:** almost nothing right, and **wrong numbers at high confidence** (2037781 → 2037787 at 84%).
  - **PaddleOCR (PP-OCRv4): 41 right, 0 wrong, 7 no-read** (only the farthest or blurriest).
  - **Harsha's own phone frames:** the green sticker read 2037781 at 100%; the half-out-of-box pink read only "592" and was ignored (no guess).
  - **In the app with a fake camera:** pink 1592345, tilted half-cut pink 1592357, green 2037781 and dark green all read in about 3 s. Empty on an open bottle → "Is this the TITO'S VODKA 1L from Suite 120?" → Yes → emptied. A number that isn't an open bottle has no Yes button.
  - **Safety unchanged:** 3 matching reads at ≥ 80% confidence, on a sticker roll, only one number in the box (two different numbers in view are ignored), open-bottle check, manager's Yes.
- **Speed and size:** the reader ships inside the app (`/ocr/`, ~30 MB: PP-OCRv4 det/rec models from `@gutenye/ocr-models`, onnxruntime-web wasm, a 100 KB bundle of `ppu-paddle-ocr`; sources in `tools/ocr-build/`). It is **not loaded until 🔢 Read number is tapped** (tested: opening the app and Bottle Tracker downloaded 0 reader files). The first time it downloads once (~25 MB, a few seconds on Wi-Fi). The service worker keeps it on the phone (cache `stadium-ops-ocr-v1`, tested: one download, then served from the phone). Starts in ~1–2 s, ~0.1–0.7 s per read on a laptop (phones slower). `_headers`: long cache + correct types for `/ocr/`. Nothing else in the app changes speed.

## 2026-11-06-fix-137
- **🍾 Bottle Tracker: colour check removed — only the number counts** (Harsha's call). A camera read still needs 3 matching reads at ≥ 65% confidence on a known roll, the open-bottle check and the manager's Yes. Look up now names the "♻️ Restored to open" and "🎞️ Sticker rolls changed" entries.
- **Live data:** Nestor's Grey Goose **3000027** (DFA Courtside), voided by mistake during testing on 11/6 at 00:43 (reason "tt"), is **open** again. A `restored` entry with the reason was added to its history.

## 2026-11-06-fix-136
- **🍾 Bottle Tracker: fixes from Harsha's phone test (11/6, 00:43–00:45).**
  - **Barcode scan: no more "20377 is not on any of your sticker rolls".** 2037781 had saved fine (00:44:57). With the label still in the box, the phone's scanner then reported broken part-reads ("20", "20377") in other barcode formats. Now: (1) only the formats we print are looked for (Code 39 / Code 128 — the bottle's own UPC/EAN isn't looked for at all); (2) a code must come out the same in 2 frames in a row before anything happens; (3) a read shorter than our sticker numbers is ignored quietly.
  - **"Empty" tab showed the tag.** The "Done on this phone" list showed every action on every tab, so a 🏷️ tag showed under Empty and looked like an empty. Now Tag lists "Tagged on this phone" and Empty lists "Marked empty on this phone".
  - **🔢 Read number stopped reading pink.** The 80% rule from fix-134 was too strict for a real phone camera pointed at a screen. It's now 65%: the wrong dark-green read was 52%, so it's still refused. To make up for the lower bar there's a new **colour check**: a pink-roll number must be on a pink sticker, a green one on green. The screen also shows what the camera is seeing ("Reading 1592345 ●●○ hold still" / "Seeing 1592… not sure yet, hold closer").
  - **Void is harder to do by accident.** Voiding a bottle someone else tagged asks first ("tagged by Hernandez, Nestor — void it anyway?"), and the reason must be at least 3 letters. In the test, Nestor's real Grey Goose 3000027 was voided with reason "tt".
  - Tested: pink 1592345 and clear green 2037781 read; dark green and a half-cut pink don't read (no wrong number); the colour check tells pink from green; tabs list only their own actions; two labels in view still saves only the one in the box. All earlier tests pass.

## 2026-11-06-fix-135
- **🍾 Bottle Tracker: sticker rolls are editable, so it's ready for new tapes.** The app tracks the **number**; the colour is only a name. New **⚙️ Setup → ③ Sticker rolls**: add a roll with a colour, an optional roll # and its first and last number. It works right away for Tag, Empty, Look up, typing the last 3 digits, 🔢 Read number and Dymo labels. A used-up roll can be **switched off**: no new tags with it, but its bottles still go empty, still show in the lists and still have a chip on Empty. Checks on adding: digits only, 4–10 digits, first and last the same length, last ≥ first, at most 100,000 stickers, no overlap with another roll (including the app-printed 3000001+ labels), confirm before saving. Every change is written to the history (`rolls_changed`). Stored in app_settings `liquor_sticker_rolls`, which already held pink #48 and green #075.
  - Everything that had pink/green written into it now uses the roll list: number checks, camera reads (number length taken from the rolls), the Dymo "Next unused" chips, label text, the confirm-screen colour and the Tag/Empty chips.
  - Tested: added Blue 4100001–4101000 and a 6-digit Yellow 500001–501000. Refused an overlap with pink and a mismatched length. Tagged 4100345 (saved as Blue) and 500123. Typing 777 on "Any" offered all 4 rolls. Switched Green off: a new green tag was refused, emptying an open green bottle still worked. "Next unused" on Blue gave 4100346–4100350. Bottle barcodes and typos are still refused. All earlier tests still pass (camera reads, scan only in the box, offline, Try again, paper-list empties).

## 2026-11-06-fix-134
- **🍾 Bottle Tracker: fixes from Harsha's live test.**
  - **Barcode scan reads only the label inside the green box.** With the test sheet, Tag → Scan saw the pink label ③ (refused: "already on an open bottle… mark that one empty first") and then the green label ④ next to it, which it saved by itself 4 s later (live history 23:11:12 → 23:11:16). Nothing was marked empty. The reader now looks only inside the green box, which is a bit taller. Tested: two labels in view saves only the one in the box (both ways round), and a label outside the box saves nothing. A label that stays in the box after saving is ignored quietly instead of showing a red "just tagged" warning.
  - **🔢 Read number: a read must be ≥ 80% sure.** On a darker, blurrier green sticker (like a phone camera pointed at a screen) the reader got 2037781 as **2037777** three times at 52% confidence. Correct reads were 82–96%. Unsure reads are now ignored, so a dark green sticker isn't read at all rather than read wrong. After 10 s without a read it says "Can't read this one — type the last 3 digits". Clear green (2037781) and pink (1592345) still read. A contrast boost was tried and dropped: it stopped pink from reading.
  - **Undo asks first:** "Undo EMPTY on 1592345 (…)? The bottle goes back to OPEN at …" with **No, keep it / Yes, undo** (same for tags and paper-list empties).

## 2026-11-06-fix-133
- **🍾 Bottle Tracker moved into 🧰 Manager Tools** (first item), instead of a separate button on manager home. Shown to Admin and to the Premium-team managers (Harshavardhan, Yadzia). Other managers don't see it. The list refreshes once Premium-team access has loaded. Premium managers (Nestor, Natasha) still open it from the Premium screen. Tested: admin and a Premium-team manager see it, another manager doesn't, and tapping it opens the tracker.

## 2026-11-06-fix-132
- **🍾 "Liquor bottles" is now "Bottle Tracker",** and on manager home the button moved to the **top**, right under Game-Day Feedback. Before, it sat halfway down under "Supervisor — All Stands" and was easy to miss. Shown to Admin, the Premium managers and the Premium-team managers. Same name on the Premium screen and in the tool's title.

## 2026-11-06-fix-131
- **🍾 Liquor bottles: break-test fixes.** A fake database enforcing the real rules was used to try to break it. Four breaks were found and fixed:
  1. **The bottle's own barcode was saved as a sticker.** Scanning the UPC/EAN on the liquor bottle while tagging saved "080480280024" as a bottle. Now only our numbers are accepted: 7 digits on the pink, green or app-printed range. Anything else gets "not one of our stickers — that looks like the bottle's own barcode".
  2. **Typos were saved.** A typed 1529345 (not on any roll) or an 8-digit number was saved as a bottle. Now refused with "check the number".
  3. **Paper-list bottles couldn't be emptied.** A bottle that went out on the paper list before the app was refused "never tagged" with no way forward. Empty now offers "➕ Record as emptied" (pick bottle + location); it's saved with a note. Undo on it voids it.
  4. **"Needs attention" filled with things already shown.** Refusals the manager sees on screen straight away ("already open", "already empty") are written to the history instead of piling up there. Refusals that happen later, after no signal, stay there with a new **🔁 Try again**: e.g. an Empty that reached the server before another phone's Tag. Tested: Try again worked once the other phone synced.
  - Held up: the same sticker on two open bottles was refused, two managers emptying the same bottle was refused, and an offline Tag then Empty sent correctly once signal returned.
- **Database guard (sql/liquor_bottles_guard.sql), waiting for approval:** a trigger so the database itself refuses deletes, changes to a bottle's number/name/location/roll/who-tagged after tagging, reopening a voided bottle, and reopening an emptied one after 15 minutes.

## 2026-11-06-fix-130
- **🍾 Liquor bottles: Dymo labels now use the pink/green sticker numbers.** Setup ② prints a Dymo barcode carrying the **same number** as a pink (1592001–1593000) or green (2037001–2038000) sticker, so the bottle can be scanned; no new 3000xxx numbers. Pick Pink #48 / Green #075 + how many + **Next unused** (fills the next numbers after the highest one tagged or printed; the last printed number per roll is kept in app_settings `liquor_roll_printed`), or "All bottles already out on pink/green stickers", or type numbers/ranges. Test 1 label prints only the first number. The 3000001–3000027 labels already printed by Natasha and Nestor (3000027 is on a Grey Goose at DFA Courtside) keep working as the "Printed" roll.
- **CSV bottle upload reads Excel files correctly.** Excel's Windows encoding turned ’ and É into "�" (e.g. "TITO�S HANDMADE VODKA"). The upload now falls back to Windows-1252 when the file isn't UTF-8, and names are cleaned (curly ’ → ', ®/™ removed). **Live data:** the 8 garbled names on the bottle list were repaired (ANGEL'S ENVY, CHARLES & CHARLES ROSÉ, CRUZAN COCONUT RUM, HENDRICK'S, JACK DANIEL'S, MAKER'S MARK, TITO'S, LA CREMA). The old list is backed up as app_settings `liquor_items_backup_20261106`. No tagged bottle used those names.

## 2026-11-06-fix-129
- **🍾 Liquor bottles, small fixes:** 🔎 Look up now shows plain names for "📷 Number read by camera — confirmed", "🖨️ Barcode label printed for old sticker" and "🖨️ Labels printed" (they showed raw codes). "Reprint labels that got jammed or torn" is back under ② Print labels (fix-128 had moved it under ③).

## 2026-11-06-fix-128
- **🍾 Liquor bottles: old pink/green stickers can be scanned too — two ways.**
  - **⚙️ Setup ③ Barcode labels for old pink/green stickers:** prints a Dymo barcode label carrying the **same number** as the pink/green sticker (e.g. 1592345), to stick next to it. The bottle keeps its number and scans from then on. Type numbers or ranges (`1592345, 1592350-1592360`), or tap "Fill in all open bottles on pink/green stickers". Anything not on the pink (1592001–1593000) or green (2037001–2038000) roll is skipped and listed; up to 200 at a time; each print is written to the bottle history (`old_labels_printed`). Uses the label size from ②.
  - **🔢 Read number (Tag, Empty, Look up):** the camera reads the printed digits, but **a read is never saved by itself**. The camera can misread these stickers (tests: 1592345 read as 1592342 / 1592349 / 1502345), so a read must (1) come out the same 3 times in a row, (2) be on the pink or green roll, (3) pass the open-bottle check: on **Empty** it must be an open bottle, and the screen shows "Is this the TITO'S VODKA 1L from Suite 120?"; on **Tag** it must not already be on an open bottle. Then (4) the manager taps "✅ Yes, the sticker says 1592345" on a big preview with the last 3 digits highlighted. Otherwise: Read again / Type it instead. A camera-read tag is marked "Number read by camera, checked and confirmed by …", and a `camera_read_confirmed` event is logged.
  - Tested with a fake camera playing the real sticker photos: pink 1592345 and green 2037781 read correctly and saved only after Yes. A wrong read (1502345, 1502343) was rejected as not on a roll. A read that wasn't an open bottle had no Yes button. A very tilted, half-cut sticker (1592357) didn't read at all; it never gave a wrong number, so type it. Old-number labels: 5 printed and all 5 scanned back as exactly the same number; 3000002 / 159234 / 1600000 were refused.

## 2026-11-06-fix-127
- **🍾 Liquor bottles: the Dymo label size is remembered.** The size picked under ② Print labels (e.g. 30336) is saved on that computer, so it doesn't have to be picked again each time. Tested: picked 30252, reloaded, still 30252.

## 2026-11-06-fix-126
- **🍾 Liquor bottles: ⚙️ Setup is easier and harder to get wrong.**
  - **"Set up in 3 steps"** at the top (① Bottle list → ② Print labels → ③ Test label), with a green tick as each step is done. The bottle count updates live.
  - **Near-duplicate check:** names are compared after normalizing sizes and punctuation (LITER/LTR → L, MILLILITER → ML, apostrophes and spaces ignored). Adding "TITOS VODKA 1 LITER" when "TITO'S VODKA 1L" exists asks "Same bottle?" first. Naming tip shown: BRAND + KIND + SIZE.
  - **CSV upload previews before saving:** "✅ X new · Y already on the list · ⚠️ Z look like a bottle you already have". Nothing is saved until **Save** is tapped; look-alikes are skipped unless the box is ticked.
  - **Labels:** a preview of the label, a **Test 1 label** button, and a confirm before printing more than 50. The print window opens right on the tap (no pop-up block), then reserves the numbers.
  - Tested against a fake database: the CSV preview saved nothing before Save, the duplicate and look-alike rows were caught, the test label printed 3000001 and the batch printed 3000002–3000004, and the app's scanner read a printed label back.

## 2026-11-05-fix-125
- **🍾 Liquor bottles: ⚙️ Setup tab (Premium managers, the Premium-team managers and Admin).**
  - **Bottle list, set up once:** add a bottle by hand, or upload a CSV (one bottle per row, first column; a header row is skipped). Names are saved in capitals and duplicates are skipped ("3 new · 1 already on the list"). Download the list as CSV; Remove takes a bottle off the list but keeps bottles already tagged with it. Stored in app_settings `liquor_items`.
  - **Tag** has a **bottle drop-down** from that list, plus "➕ Other — type a name".
  - **🖨️ Print barcode labels (Dymo):** pick the label size (Dymo 30336 1"×2-1/8", 30334 2-1/4"×1-1/4", 30252 1-1/8"×3-1/2") and how many. One label per page: a Code 39 barcode, the number in large print, and "ARAMARK PREMIUM". Numbers come from a shared counter (app_settings `liquor_label_next`, starting at 3000001), which is re-read right before reserving, so a number is never printed twice; each print is written to the bottle history. "Reprint" redoes jammed labels from numbers already used. Printed labels count as a **Printed** roll, so typing the last 3 digits works for them too.
  - Tested against a fake database: adding and CSV upload, the drop-down, printing 3 labels (counter moved 3000001 → 3000004), the app's scanner reading the printed label back as 3000001, and typing "002" on the Printed roll saving 3000002.

## 2026-11-05-fix-124
- **Yellow Dog PDF upload keeps transferred stock.** A stand's own expected counts (app data) now win over the PDF when the stand has done a Count Out **or** had any stock moved in through the app (stand-to-stand transfer, delivery or restock). Before, only a Count Out counted, so 11/5 Softball Stadium, stocked by Steven's Soccer → Softball transfer with no Count Out yet, would have had its numbers replaced by Yellow Dog's. A brand-new stand with no app history still takes the PDF's numbers.

## 2026-11-05-fix-123
- **🍾 Liquor bottles: Dymo barcodes read reliably; the camera no longer reads printed numbers.**
  - **Barcode reading:** the reader now also tries tighter crops around the green box. An all-number Code 128 (the Dymo default) went from 7/14 to 13/14 reads on test labels, and Code 39 reads 7/7. A miss means "didn't read yet", never a wrong number. Dymo labels must keep their white margins.
  - **Printed digits removed:** reading the printed number on the old pink/green stickers was removed from the camera. On the real stickers it read 1592345 as **1592342** and **1592349**. The second happened with the whole number in view and after every safety check: two-angle and two-frame agreement, digit-edge and digit-width checks. Per-digit confidence on the wrong digit was 95–96. A camera misread can't be made safe, so only exact sources can write a sticker number: a barcode, or the typed number. Old stickers: pick Pink/Green and type the last 3 digits.
  - Re-tested: the save logic (no duplicates, nothing lost), barcode labels through the camera (saved in about 5 seconds), and number-only stickers through the camera (nothing saved).

## 2026-11-05-fix-122
- **🍾 Liquor bottles: barcode stickers, nothing lost, nothing changed.**
  - **Continuous barcode scan:** with Nestor's printed labels (number + barcode), 📷 Scan reads the barcode exactly and saves right away with a beep, and the camera stays open for the next bottle. Tag uses the picked bottle and location; Empty marks it empty. The phone's own barcode reader is used when it has one (Android Chrome), otherwise ZXing (iPhone). In tests on generated labels: QR 7/7, EAN-8 7/7, Code 39 6/7, numbers-only Code 128 7/14. **QR is the recommended label.** A fake-camera test saved a QR and a Code 128 label in about 5 seconds.
  - **Old number-only rolls (pink/green):** type the last 3–4 digits, or let the camera read the printed digits. A digit read is never saved without the manager checking it.
  - **Nothing changes after the fact:** a tag or empty can be undone only within 5 minutes, from the same phone. After that, a mistake is a Void with a reason. The database allows no deletes on bottles.
  - **Full history:** every tag, empty, undo, void and rejected scan is written to `liquor_bottle_events`, which can only be added to. 🔎 Look up shows a sticker's whole history.
  - **Never lost:** each scan is first saved on the phone (bottle outbox), then sent. With no signal it waits and retries every 20 seconds and when signal returns, with a banner showing how many are waiting. Client ids (`client_uuid`, `empty_uuid`) mean a retry or a lost reply is counted once. A rejected scan, like a sticker already on an open bottle from another phone, stays as "needs attention" until a manager checks it.
  - Tests against a fake Supabase passed all of these: normal scans, the same sticker twice, a second phone, no signal then send, a lost reply, undo, a never-tagged sticker, and look-up.
- Table setup: sql/liquor_bottles.sql (adds `empty_uuid` and the history table).

## 2026-11-05-fix-121
- **🍾 Liquor bottles (Premium).** Replaces the paper sticker list. Only Premium managers (Nestor, Natasha), the premium_team_access managers (Harshavardhan, Yadzia) and Admin can use it. It opens from the Premium screen, from manager home, and from the ⭐ Premium team view.
  - **🏷️ Tag:** pick the location and the bottle, then scan or type the sticker number. Location and bottle stay picked for the next sticker. Bottle names are remembered, and Undo is right there.
  - **🍾 Empty:** scan or type the number on the empty bottle. It shows which bottle and where from, marks it empty, says to peel the sticker, and has Undo. Already-empty and never-tagged numbers are flagged.
  - **📋 Bottles:** open and emptied-today counts by location and bottle, bottles still open from earlier events in orange, Void with a reason, and a CSV download.
  - **Typing:** the stickers have no barcode, only a 7-digit number, so typing the last 3–4 digits is enough. With the **Pink / Green** roll switch, "345" means 1592345. The rolls are pink #48 (1592001–1593000) and green #075 (2037001–2038000), kept in app_settings `liquor_sticker_rolls`. A number off those rolls is warned.
  - **📷 Camera:** reads the printed number with a digits-only reader. The clean-up (brightest colour channel plus a local threshold, a few tilt angles, the number line only) was tuned on photos of the real pink and green stickers. A number counts only when read the same twice and on a known roll. It is never saved straight from the camera: the manager checks it and taps Save.
  - One sticker can't be on two open bottles at once. Table: liquor_bottles.sql.

## 2026-11-05-fix-120
- **ReadyOn schedule upload understands DFA names.** When Site is DFA, ReadyOn names are matched to the app's stands; sport words are ignored:
  - "DFA 111 Womans Basketball" → DFA 111, and the same for 143/161/191
  - "DFA GRILL" or "DFA Market" → MKT Game Day Burger
  - "DFA Fan Fav" → MKT Fan Favs; "DFA Loaded" → MKT Loaded; "DFA BEV MKT …" → BEV MKT
  - "Venezia's Pizza" → Venezia; "DFA Club Chill" / "Club 116" → DFA Club 116 Bar
  - Courtside, Beverage Portable, the 104P/113P Beer Portables and Chick-fil-A 1/2 also match.
  Before, these went in as new locations that matched no stand, so nobody could sign in to a real stand. The four Market stands (Grill, Fan Favs, Loaded, BEV MKT) share the crew name "DFA Market", so the Market leads see the whole Market crew in My Team. Stadium uploads are unchanged.
- Data: today's (11/5) 32-person schedule was moved onto the real stands. Deonte Lang and KrishJigar Shah (DFA Market leads) are at MKT Game Day Burger with the Market crew. Backup: schedule_backup_20261105.

## 2026-11-05-fix-119
- **Only DFA restocks update the next game's expected count.** DFA plays game after game, so a warehouse delivery or QR restock at a DFA stand on any day after its latest Count Out now goes onto the next game's expected count. Before, it had to be the same day. During a game (after Count In) nothing changes, because the Count Out includes it. Football and other venues never change expected counts from a restock; their restocks are only listed. A typed restock name that isn't a real item anywhere ("napkin rill") is never added to a stand's list.
- Data: the 11/3–11/4 football restocks at 140, 142 and 442 (Ebony) were added on the first pass of this fix, then put back to their Count Out numbers. Football counts stay as counted.

## 2026-11-04-fix-118
- **Stand QR stickers work at Desert Financial Arena.** Scanning a sticker (`?standId=<id>` or `?scan=<name>`) used to look up only Mountain America Stadium stands, so a DFA sticker opened nothing. It now matches active stands at both venues. Stand names are unique across the two; turned-off stands ("… - Inactive") still don't open. Force Restock, Quick Drop and the delivery scan-confirm all use the same lookup. Laminated sheets for the 16 DFA stands were printed in the same 3.375 × 2.125 in layout as the stadium stickers, horizontal and vertical. DFA Warehouse has no sticker.

## 2026-11-04-fix-117
- **Items added at a stand stay on its list for every game after, Yellow Dog or not.** Before this, "＋ Add this item to today's count" added the item to that day's count only, so it was gone next game.
  - **Added while counting:** saving the count now also puts the item on the stand's list. After Count Out, its count becomes next game's expected, like every other item.
  - **Missed by the automatic roll-forward:** a Count Out item that isn't on the list is now added to the list, not skipped.
  - **Yellow Dog PDF upload:** every item already on a stand that the PDF doesn't list is kept at the end of the list with its counts. Before, only items flagged as added in the app were kept.
  - **App counts win:** for a stand that has counted out in the app, items in both the PDF and the app keep the app's expected count (last Count Out + restocks and transfers since). Yellow Dog's numbers are used only for new items and new stands. Free-text "Other: …" notes and retired items are never added.
- Data: 20 items that were counted at a stand's last Count Out but had dropped off its list are back, with that Count Out as expected (e.g. 207 Sno Blast 12, 221P Pepsi Zero/Starry BIB and Diet Mtn Dew, Devil's Halo IPA at 207P/217P/219/229P, Venezia Devils Halo Amber 44, MKT Game Day Burger Mike & Ike 14, 113P Peanuts 7, ICE - BAG at 204P/212P/215B/216M/220B). Backup: stand_sheets_backup_addons_20261104.

## 2026-11-03-fix-116
- **App QR is just the QR now.** In 🏪 Sign-in help & QR, the 📱 App QR shows a big QR with the link under it, so a lead or manager can hold up their phone instead of sharing the link. The extra popup, the sign-in instructions and the separate "App QR code" tile are removed. It still decodes to https://asu-aramark.netlify.app/ and is visible to the same people as before.

## 2026-11-03-fix-115
- **The App QR now sits right in the app as a reference.** It sits at the top of 🏪 **Sign-in help & QR** (formerly "Subcontractor logins"), next to the subcontractor login list, with the link and how each group signs in. Tap it to show it full size. The QR picture is built into the app instead of coming from an outside QR website, so it shows even on a slow or blocked connection. It was test-scanned and decodes to https://asu-aramark.netlify.app/. Same people as fix-114: Stand Leads, NPO Leads, Supervisors, Support Managers, Managers and Admin. In the contacts popup it starts folded so it doesn't take over the call list.

## 2026-11-03-fix-114
- **📱 App QR code.** Stand Leads, NPO Leads, Supervisors, Support Managers, Managers and Admin get one QR that opens the app (asu-aramark.netlify.app) on the sign-in screen. Show it to NPO members, subcontractor crews or new staff, they scan it with the phone camera, and then they sign in as usual. It's under 🏪 Subcontractor logins (manager tiles, the contacts popup and the chat chip), and Supervisor — All Stands has its own **App QR code** tile. The popup lists how each group signs in. Workers and NPO members don't see it. The per-stand subcontractor QR from fix-113 is unchanged.

## 2026-11-03 data only
- **Club Chill and DFA Club 116 Bar are one bar, so it's one inventory now.** The Club Chill crew (Amy Larson, Saideep Karode, Ayushmann Sinha, Desiray Kobel, Adam Felicetta) is scheduled at **DFA Club 116 Bar**, and Premium check-in uses the same name. The stand is labelled "Premium · Club Chill". The extra "DFA Club Chill" stand is turned off (venue "Desert Financial Arena - Inactive") but not deleted. It had no counts, transfers, waste or moves. Backups: schedule_backup_clubchill_20261103, premium_schedule_backup_clubchill_20261103, stands_backup_clubchill_20261103. Amy signs in with 48921 + Larson as Supervisor.

## 2026-11-03-fix-113
- **Subcontractor sign-in QR.** In 🏪 Subcontractor logins, Supervisors, Managers and Admin get a **📱 QR** button next to each stand. It shows a big QR for that stand; the crew scans it with the phone camera and the app opens already signed in to their stand (the same as ID 50000 + login word). The popup also shows the typed login as a fallback. A phone already signed in as staff or an employee isn't switched over; it asks them to sign out first. Stand Leads still see the list but not the QR.

## 2026-11-02-fix-112
- **⭐ Premium in the manager Team tab.** Next to All stands / Workers / NPO, managers on app_settings `premium_team_access` (plus Admin) see today's Premium staff by location with Check in / Absent / Undo, the same check-in Nestor and Natasha use. No separate Premium login needed. Turned on for Harshavardhan (00890000) and Yadzia (00190000).
- Data (11/2 Basketball): schedule loaded for DFA 111/143/191, Market (Grill = MKT Game Day Burger, Loaded, Fan Favs, BEV MKT; Maharshi leads all Market stands as one crew), Beerport split one person each to 104P and 113P Beer Portable. New premium stands DFA Courtside and DFA Club Chill (Aramark, item list from DFA Club 116 Bar). Their staff are on the normal schedule, so they sign in with last name + ID like everyone else and do inventory and requests at their stand. They are also on Premium check-in. Extra premium_manager logins 370000/470000 made earlier were turned off.

## 2026-10-31-fix-111
- **Warehouse deliveries after Count Out go onto the next expected count.** A warehouse delivery or QR restock logged after the stand has saved today's Count Out now adds to its Exp Start / On-Hand, and removing one subtracts. Before Count Out nothing changes, because Count Out already counts it. A retried log isn't counted twice. On 10/30, DFA 143 and 191 were restocked at 9:23/9:34 PM, after counting out, and that stock was missing from the next game's expected count.
- Data: those two 10/30 restocks applied (DFA 143: 11 items, e.g. Coors Light 8 → 28; DFA 191: Coors Light, Life Water, Devils Halo Amber). Schedules loaded for 10/31 Wrestling (DFA 143) and 11/01 Volleyball (DFA 111, 143, 191, BEV MKT).

## 2026-10-30-fix-110
- **"Counted in cases?" check on Count In / Count Out.** Some items are counted by the CASE in Yellow Dog (pretzel bags 400/case, employee water 40/case). When a big number goes on such a line (20+ and at least a quarter of a case's worth), a yellow note shows under it, e.g. "counted in CASES (400 per case). 200 singles = 0.5 cases [Use 0.5]". Submit asks once more: Convert to cases / Keep my numbers. On 10/15 DFA 111 entered 200 pretzel bags as cases; it rolled into the next expected count, and 438 then expected 465 cases.
- Data: pretzel-bag expected counts converted to cases at 438 Huss Hideout (465 → 1.16), 334 San Tan (80 → 0.2), DFA 161 (200 → 0.5) and DFA 111 (200 → 0.5).

## 2026-10-30-fix-109
- **Transfers update the expected count.** When the receiving stand confirms a Give Stock transfer, the qty is added to that stand's Exp Start / On-Hand and taken off the sending stand's, so the next Count In expects it. Before, only Count Out changed these, so stock moved between games (Steven's 10/26–10/29 DFA and Soccer transfers) was missing from the next expected count. Warehouse lists aren't counted, so only the receiving side moves for a warehouse send. A transfer during a game is replaced by that stand's Count Out, as before. If the item isn't on the receiving stand's sheet, it is added.
- **Give Stock searches every item.** The search box covers the stand's own items plus every item on any stand sheet, and tolerates typos ("chese" finds CUP CHEESE DIP). If nothing matches, "➕ Add new item" lets you type it with a unit. An item sent from the catalog, or newly added, is saved to the sending stand's list, so next time it's already there. MAS/DFA Warehouse only had 23 items.
- Data: "POPCORN - BAG ASU 85OZ" on the warehouse lists, and in the 10/28–10/29 transfers and ledger, renamed to the Yellow Dog name "POPCORN - BAG ASU 850Z". Steven's 87 confirmed transfers since 10/26 applied to expected counts; DFA 161, MKT Fan Favs and MKT Loaded start from his 10/26 Count In. Backups: `stand_sheets_backup_xfer_20261030`, `stand_transfers_backup_20261030`.

## 2026-10-26-fix-108
- **Time sheet: one line per person.** A worker moved between stands is listed once, under the stand they ended at, with full hours, and Notes shows "Moved: 220B Draft House → 203P Beer Portable → 220B Draft House". Before, each stand they passed through kept its own "still on" line: on 10/24 Ali McFadden (moved 220B → 203P at 9:52 by Harshavardhan, back to 220B at 10:43 by Yadzia) showed as a 3rd bartender at 203P.

## 2026-10-26 data only (no new build)
- **DFA FY27 P1 INVENTORY (10/26).** New DFA stands from the Yellow Dog sheet: DFA Market split into **MKT Game Day Burger**, **MKT Fan Favs** and **MKT Loaded**, plus **DFA 161**. Their item lists and expected numbers come from Yellow Dog because they have no app history. DFA Market turned off (venue "Desert Financial Arena - Inactive"); its data is kept.
- BEV MKT, DFA 111/143/191, DFA Chic Fil A 1/2 and Venezia: expected Count In set to their last Count Out (10/15), per the Count Out to expected Count In rule. The Yellow Dog numbers did not match (negatives such as Topo Chico -38 show that the 10/15 counts never reached Yellow Dog). Backup: `stand_sheets_backup_dfa_20261026`.
- Steven Skinner's (32282630) 10/26 schedule row was renamed to "DFA FY27 P1 INVENTORY", and all 11 DFA stands were added to his assignment.

## 2026-10-24-fix-107
- **Auto-update.** An open app checks the site every 2 minutes (and whenever it comes back on screen); when a newer version is up it reloads by itself and shows "✅ App updated". If the person is typing, has a popup open, or is on a count sheet / stock / food / IT / refund form, it shows "🔄 New version — tap to update" instead and tries again every 20 seconds.
- sw.js CACHE_VERSION v3 — a changed worker makes apps still running an older build reload once. **Deploy the full zip** (index.html + sw.js + manifest + icons + _headers + _redirects), not only index.html.

## 2026-10-24-fix-106
- **Subcontractor logins easier to find** (leaders said they couldn't see them — the list was folded at the bottom of 📞 Call): a **🏪 Subcontractor logins** button in Supervisor — All Stands (Supervisors/Managers) and a **🏪 Subcontractor logins** tab in Chat (Supervisors, Managers, Stand Leads). Opens the full list straight away.

## 2026-10-24-fix-105
- Inventory opened from the Checkout & Inventory Tracker returns to the tracker after Save (it went to the home screen).

## 2026-10-24-fix-104
- **Checkout & Inventory Tracker for named non-managers.** Besides Managers/Admin, anyone whose employee ID is in app_settings `inv_tracker_access` (comma list) can open it; IT techs on that list get the button on their IT screen. DB: Krishil Patel (IT, 31210079 / 32310079) added.

## 2026-10-24-fix-103
- **Subcontractor logins for Supervisors, Managers and Stand Leads.** The 📞 call list now has a "🏪 Subcontractor logins" section (tap to open) listing every subcontractor stand that is on with what to type: Employee ID 50000 + stand number / login word. Before, only Admin → Stands showed this. Stand crews don't see it.

## 2026-10-24-fix-102
- **Premium check-in: ⭐ feedback on each person.** Tap ⭐ next to a name → 👍 Good / 👎 Needs work + optional note → Save. The button then shows 👍/👎. Saved with the other worker feedback (stand = "Premium · <location>"), so it appears in Manager → Reports → Feedback and its CSV/PDF.
- DB (10/24): concession runners Adnan Alzahrani (East), Advik Aryan and Hetansh Patel (North 215–221) given stands — they had none, so they didn't show.

## 2026-10-24-fix-101
- **Warehouse pass-along waits 20 minutes (was 10).** An order nobody picks up now moves to the next person covering the stand / the backups after 20 minutes. Food runners stay at 10. The area-wide "open to everyone" step is unchanged (30 min).
- DB (10/24): warehouse coverage updated — Raymond 204 side, Robert 210 + Upper West, Darrell 210, Larry 229 + Upper East, Michael 210 (backup Upper West); SE Gate-144 turned off.

## 2026-10-24-fix-100
- **Stock requests only go to warehouse people who are signed in today.** A request goes to the people covering the stand who have opened the app today; if none of them have, to that stand's backups who have; if nobody, it stays open for everyone and every signed-in warehouse phone is alerted. The 10-minute pass-along also skips people who aren't signed in. Matched by ID or name (warehouse staff often have two accounts).
- DB (10/24): Anup Madake and Adit Raut moved to Concession Runner — logins changed to food runner (same ID/PIN), today's schedule moved to Concession Runner, warehouse stands cleared (still covered by Gilmer / Rodriquez / Selle / Derico / Bentley). Runner stands: Anup = West (same as Shivam Gaikwad), Adit = East (same as Abdulrahman Bahri).

## 2026-10-24-fix-99
- **"Two people match that ID and name" for one person (Donal Pradeep, 10/24).** Old 9/5 and 9/27 schedule rows had him under a short ID ("70498", last 5 digits), so his sign-in found two IDs. Sign-in now decides using today's schedule rows first, and a short ID that is the end of the full ID with the same name counts as the same person.
- DB: short IDs replaced with the full ID in schedule, attendance and check-ins for Donal Pradeep, Joel Thangirala, Mansi Nayak, Vedang Verma and Janhavi Mane; the short-ID copies in the people directory switched off. No other short/full ID pairs left.

## 2026-10-24-fix-98
- **People search finds "First Last".** Walk-in, team "Add person", warehouse temp and Premium walk-in searches now match every typed word in any order ("Deonte Lang" finds "Lang, Deonte"); digits search the employee ID.
- DB: ReadyOn people list (ASU Athletics, 563 rows) loaded into the people directory: 488 with an employee ID (75 new, the rest already there and kept as they were; nobody removed). Skipped: 72 rows with no employee ID (mostly "Review by manager") and 3 with an ID that isn't a number (Amorette Ysea, joszett whitford, Andy Torres). Anup Madake / Adit Raut added with their temporary IDs.

## 2026-10-24-fix-97
- **Admin → Access search finds names in any order.** Names are stored "Last, First", so searching "Anup Madake" found nothing; now every typed word just has to appear ("Anup Madake", "madake", "8816…" all find Madake, Anup).

## 2026-10-24-fix-96
- **One floating button.** 💬 Chat now holds both chat and calling: inside chat, the **📞 Call · emergency numbers** tab opens the call list. The separate floating 📞 no longer shows next to it (it only appears on the few screens where the Chat button is hidden, e.g. golf cart). People without chat get one 📞 Contacts button, as before.

## 2026-10-24-fix-95
- **New chat: 👔 Supervisors & Managers.** A private conversation for Supervisors and Managers only (stand crews, leads, warehouse and food never see it). It is at the top of the chat list; Supervisors on today's schedule and Managers who have opened the app today get the alert.
- **Chat screen:** the floating 📞 is hidden inside chat (it covered the message box). (Call list moved into the chat button in fix-96.)
- **IT ticket sent many times by fast taps (10/15 DFA: 14 copies in one second).** The Send button now locks on the first tap, and the same stand + same text within 2 minutes is saved once. DB: the 13 copies closed as duplicates of #102.
- **COHO trailers sign in like subcontractors:** 50000 + 219 BBQ / 221 BBQ. A bare stand number shared by several stands ("219", "404") now shows the choice instead of picking one.
- DB (10/24 game): warehouse crew assigned the same stands as 10/10 (Anup Madake ← Soorya's stands, Adit Raut ← Kartik's, Simran Sharma ← Satwik's, Cassidy Cole ← Dean Vasquez's), 205P → 206P Bar S Sausage, off stands removed, 224P Bahama Bucks added; Rajesh Patti added as Warehouse Supervisor (monitor/assign). Logins created for Rajesh, Anup (88160000), Adit (88260000); all three added to today's schedule and warehouse roster with the missing crew (Campoy, Harris, Seay, Cole, Nguyen and the 5 students). Supervisors' stand coverage copied from 10/10.

## 2026-10-24-fix-94
- **Soccer: supervisor saw the inventory but no people, Stand Lead saw people but no inventory (10/22).** ReadyOn put the crew at Area "Soccer"; the stand (and its item list) is "Sun Devil Soccer Stadium". "Soccer" / "Soccer Stadium" / "Softball" are now the same stand as Sun Devil Soccer Stadium / Softball Stadium, and team/roster, notifications and crew lookups find schedule rows under any of a stand's names. DB: 10/22 schedule, attendance and sessions moved from "Soccer" to "Sun Devil Soccer Stadium".
- **Expected Count In = last Count Out.** Saving a Count Out now rolls each counted item into the stand's Exp Start / On-Hand, so the next game's "expected" is that Count Out. Before, only the admin Roll button or a Yellow Dog PDF changed it — soccer on 10/22 showed the 9/18 Count Out as expected. A Yellow Dog PDF uploaded after the Count Out still replaces the numbers (Yellow Dog's own expected start). DB: soccer rolled forward from its 10/22 Count Out (old values in `stand_sheets_backup_1024`).

## 2026-10-23-fix-93
- **Yellow Dog PDF upload — only real stands:** the app-stand list is now just the switched-on stands under their official names. Old spellings left in the item-list table ("207 Sun Devil Burger & Tenders", "210 Fan Fuel Nachos", "205P Bar S Sausage", "438 Nacho HUSS"…) and stands that are turned off are no longer offered. On 10/23 three lists were saved under those old spellings and the counting screens never saw them (fixed in the DB: moved to 207 Sun Devil Burgers & Tenders, 210 Fan Fuel Nacho, 206P Bar S Sausage; replaced lists kept in `stand_sheets_backup_1024`).
- **Stands working the next game come first:** 📅 marks stands with people scheduled for the next game, and matching prefers them. A yellow box lists every scheduled stand that got **no** sheet from the PDF, with a picker to copy a PDF sheet into it (suggested when Yellow Dog uses the same number, or the neighbour number for the same kind of stand, e.g. YD 202P Beer Portable → 203P Beer Portable).
- **Turning a stand off now works for every stand:** before, only stands created in Admin were hidden; built-in stands (208P BarS Sausage, 216P SunDeck Grill) kept showing. Admin → Stands also has a "turn off a stand" picker for any Mountain America stand and lists every stand that is off, with Turn on.
- "210/232 Fan Fuel Nachos" recognised as 210/232 Fan Fuel Nacho.
- DB (10/23): stands working 10/24 that got no sheet from the Yellow Dog PDF were given a copy of a fresh one — 203P/210P/226P Beer Portable ← 208P Beer Portable; 209P/218P/229P Fan Fuel Beverage MKT ← 207P Fan Fuel Beverage MKT. Each stand keeps its own on-hand/restock/exp-start numbers where the item was already on its list. Old lists kept in `stand_sheets_backup_1024`.
- DB (10/23): 231P BarS Sausage ← fresh 229P BarS Sausage list (31 items); 404P Bahamas Buck SC got the employee water line it was missing (now gloves + water like the other Bahama Bucks). Every switched-on stand — Aramark, NPO and subcontractor — has an item list.

## 2026-10-23-fix-92
- **205P Bar S Sausage is now 206P Bar S Sausage** (correct stand number). Renamed in the app and in the database, history included (34 inventory lines, 7 attendance, 5 check-ins, 3 counts, NPO group Global Medical Brigades). Old name still recognised; its QR code (same stand id) keeps working.
- **New stand: 224P Bahama Bucks** (Subcontractor), with the 234P Bahama Bucks item list.
- DB: 10/24 Premium roster loaded (88 people incl. Anurag Singh added to Founders, same locations as 10/10).
- DB: **NPO rosters for 10/24** updated for 10 groups (same stands as 10/10). Members not on the new lists are switched off, not deleted, so past attendance stays linked; returning members keep their record; 15 new members added; contacts/phones updated. Beggars Gate renamed **The Well** (PIN unchanged). Global Medical Brigades → 206P Bar S Sausage only, lead Abigail Lim.
- DB: **208P BarS Sausage** and **216P - SunDeck Grill** turned off (hidden from pickers/schedule; counts and history kept; can be turned back on in Admin → Stands).
- DB: Premium locations renamed to the official names, past check-ins (9/24–10/10) and 10/24 roster included: West Club Coaches → Coaches Club Bar, West Clubs Founders → Founders Club Bar, West Clubs Legends → Legends Club Bar, North Terrace → North Terrace Club Bar, South Loge → South Loge Club Bar, Field Box → Field Boxes Bar, Stadium Club → Stadium Club Bar (stays off; Stadium Club staff are under "Suites 200 — Stadium Club"). Added Suite level Bar 1st Floor, Suite level Bar 2nd Floor, South Loge Club N/A Bev.

## 2026-10-23-fix-91
- **Stand name spellings from the roster:** "207 Sun Devil Burger & Tenders", "229 Sun Devil Burgers & Tenders", "207 Fan Fuel Beverage", "229 Fan Fuel Beverage", "204/209 Fan Fuel Beverage MKT" are now recognised as the same stands everywhere (schedule upload, login, pickers). No stand was renamed; inventory history is untouched.
- DB: 10/24 ASU vs Kansas State schedule loaded (125 people).

## 2026-10-22-fix-90
- **Force Restock (QR scan):** every item's quantity box used to start pre-filled with 1, so it looked like the scan restocked 1 of everything. Boxes now start empty (0); nothing is added until a quantity is typed (or + tapped) and Add is pressed. The box clears after each add. Help text says so.

## 2026-10-21-fix-89
- **IT "Other games" tab:** IT tickets left open from earlier games (soccer, DFA, softball — nobody is signed in after those) stay in their own tab until a tech taps **✓ Mark fixed** (with what fixed it).
- DB (live now): **6:05 AM auto-close** (pg_cron `stadium-morning-cleanup`) — stock requests, food requests and warehouse deliveries left open from the previous day are closed with "Auto-closed: left open after the game"; open IT tickets at Mountain America Stadium stands are closed; IT tickets from other venues and maintenance reports stay open. First run closed 93 stock, 14 food, 10 deliveries, 2 MAS IT tickets.

## 2026-10-21-fix-88
Stand-to-stand transfers:
- **Unconfirmed transfers no longer vanish at 6 AM** — Incoming (and its badge) shows pending transfers from the last 3 days, marked "still not confirmed" (10/3: 96 Life Water sent to 203P was never confirmed and disappeared).
- **"Sent from <stand>" list** on Give Stock: each transfer shows ⏳ waiting or ✅ received by whom; a pending one can be **cancelled** (wrong stand / wrong number).
- **Managers/Supervisors signed in with a staff account can send** (Send used state.user.name and broke for them).
- **Double-tap Send** no longer creates two transfers.
- Confirm uses the real signed-in name.
Yellow Dog download:
- New columns **In-Event Restocks**, **S to S Tran In**, **S to S Tran Out** (Chargeables), split from the ledger, so Yellow Dog reconciliation gets transfers too.

## 2026-10-21-fix-87
Chat + refunds:
- Chat **💵 Refund** button now opens the refund form (customer, phone, card last 4, amount, item, reason) with the stand filled in; when sent, it posts back into the stand chat as a Refund request card with all the details and alerts the Supervisor (or Managers if none).
- Supervisor/Manager **✅ Done** on a chat refund closes the refund record and asks for the POS receipt / reference # — the manager Refunds list and download are complete.
- If a Stand Lead / NPO Lead types an item from their stand sheet in chat ("Pretzel bags pls"), the app offers to send it as a Stock Request (chat never reached the warehouse).
- Manager Refunds download now covers the whole season, not just today.

## 2026-10-21-fix-86
Fixes from the 10/10 football and 10/15 volleyball audit:
- **Stand close-out:** when a Stand Lead / NPO Lead leaves at end of night, the app lists everyone still clocked in at that stand and offers to clock them all out (10/10: 157 people, 73 NPO, were never clocked out).
- **NPO walk-ins:** NPO Leads can add a member who is not on the roster ("➕ Add a member who is not on the list"), then mark them Present (10/10: two Gillilands at 408).
- **Warehouse take-over:** a runner who delivers an order someone else claimed can take it over and mark it delivered (10/10: 222M stuck as "someone on the way").
- **Yellow Dog download:** if the phone's saved Yellow Dog PDF doesn't match what the stand counted (most counted items missing), the download uses the app's sheet order instead of scrambling it (10/15: DFA Market matched to an old 18-item "BEV MKT").
- **Yellow Dog PDF upload:** warns when a stand in the upload already did Count In today (10/15: Coke lines added after counts).
- **Reports:** stand-transfer report query used a column that doesn't exist (created_at → ts) and failed silently.
- DB (live now): attendance writes were doubled on every check-in/break/clock-out; a trigger now keeps one row and merges the note.

## 2026-10-15-fix-85
- Runners scheduled at a real stand today (e.g. DFA volleyball: Hetansh at BEV MKT) now sign in to that stand from the schedule instead of the Food Runner / Warehouse Runner screen. On football days, when they're scheduled as "Concession Runner" / "Warehouse Runner" / "Kitchen Runner", they still get the runner screen.
- BEV MKT (DFA) set to lead access for all, so its scheduled workers get Count In / Count Out and requests (no Stand Lead there).

## 2026-10-15-fix-84
- Admin → new "🏪 Stands" tile:
  - **Create a stand** at any venue (Mountain America Stadium, Desert Financial Arena, Sun Devil Soccer Stadium…): name, who runs it (Aramark / NPO / Subcontractor / COHO / Mixed), main stand or portable, note, and its inventory — copy another stand's item list now, or load it from the Yellow Dog PDF (button goes straight to the PDF upload, and the new stand is in the PDF's stand picker).
  - **Subcontractor logins**: every subcontractor stand with its sign-in (ID 50000 + stand number, or a login word Admin sets). Give any existing stand a subcontractor login, change its login word, or take it away. Stands with no 3-digit number (or a shared number) need a login word; words must be unique.
  - **Stands created in the app**: turn a stand off (hidden from pickers, history kept) or back on.
- Stored in the `stands` table (new columns operator, description, sc_login, created_by) and merged over the built-in stand list at start-up and before every 50000 sign-in.

## 2026-10-13-fix-83
- Refund form fixed. Every "Request Supervisor" submission was failing ("Could not send — try again") because the app sent a customer-phone column the table didn't have, and the fallback checked the wrong error field. The DB now has customer_phone, requested_by_id, card_last4, completed_by_id, completed_at and refund_reference, and the fallback reads the real error text (and keeps phone/last 4 in the reason if a column is ever missing).
- New "Card last 4 digits" field on the refund form (blank = cash/other). Phone and last 4 show on the Supervisor's Pending Refunds card, the manager Refunds tab and the refunds CSV.

## 2026-10-10-fix-82
- Warehouse workers get "➕ Request Stock" on their To Deliver screen (next to Quick Drop): pick a stand, choose items from its sheet, and — same as the Warehouse Manager — type an item that is not on the sheet + how many (plus the Other / Notes boxes). Stand staff and supervisors unchanged.

## 2026-10-10-fix-81
- Request Stock: Managers (Warehouse Manager via Warehouse → New Request, plus Manager / Support Manager / Admin) can type an item that is not on the stand's sheet + how many, any stand. Typed lines go into the order with their quantity and show on the delivery checklist. Supervisors keep the free-text "Other" box.
- Fix: switching stands on Request Stock no longer carries the previous stand's quantities over.
- Sheet (live): 219P Venezia gets Pepsi 20oz, Gatorade Blue Zero, Gatorade Red (Aquafina already on it).

## 2026-10-10-fix-80
- Warehouse backup layer: new column game_day_assignments.backup_stands. A new order goes to the stand's MAIN person first; if not taken in 10 min it passes to the next main person, then to backups (one at a time), then to everyone on that stand. A stand with no main person goes straight to a backup.
- 10/10 setup: full-timers now cover their home stand + nearby portables (Gilmer 204, Dean 207, Rodriquez/Selle 210 + Upper West, Paul 226, Harris/Purcell 229 + Upper East, Robles 232). Backups stay on their side: West people back up West + Upper West (Bentley/Derico back up Upper West); East people back up East + Upper East.

## 2026-10-10-fix-79
- Stand Requests cards now show what people typed: the IT problem description (e.g. "Self check out no power 222m"), the note on stock/food orders, and the IT fix note once resolved.
- Warehouse split ON: an order nobody claims within 10 min now passes to the next least-busy person covering that stand (same area only), with a push. After everyone in the area has had it, it opens to the whole area. Visibility safety net moved to 30 min. Split OFF unchanged: everyone in the area sees only their area's orders.
- split_wh turned back ON (live setting).

## 2026-10-10-fix-78
- Subcontractor stand logins (50000 + stand) now get the same request tools as an NPO stand: Stock · Food · IT order, Give Stock / Incoming Transfers, Refund and Maintenance. Force Restock stays off for this shared, PIN-less login.

## 2026-10-10-fix-77
- 218T StreetEats is now a subcontractor stand with its own login: ID 50000 + `218` (Count In/Out + Requests). Stand hint on the tracker now reads "218T" instead of "218 T".

## 2026-10-10-fix-76
- Stand-to-stand transfer now works NPO ↔ Aramark: NPO Leads and NPO members can "Give Stock to Another Stand" and confirm "Incoming Transfers", same as Stand Leads. Anyone running a stand (including temp lead access at a portable) can confirm incoming stock.
- Both transfer buttons moved out of "More request tools" onto the main Requests screen, with a red count on Incoming Transfers when something is waiting.
- Sheets (live data): 217P, 221P, 219T, 219P Venezia, 227P Chick-Fil-A, Kathy's Cookies and 218T StreetEats now use a matching 10/10 sheet.

## 2026-10-10-fix-75
- Fixed: scanning a stand QR (e.g. at 210) on a phone that still had an old saved sign-in (9/5 Morgan State) brought that old session back with the old game, date and stand. Saved sign-ins now carry the game day they were made on; one from an earlier game day is dropped and the person signs in fresh. Applies to QR scans and normal app opens, NPO sessions included.
- 205P Bar S Sausage sheet now matches the 10/10 BarS Sausage sheet exactly (34 lines; the second pork line renamed back to "PORK - PULLED SMOKED"). All Beer Portable sheets confirmed present and matching the 10/10 file.

## 2026-10-10-fix-74
- Global Medical Brigades moved to **205P Bar S Sausage** (was the mistaken 206P BarS Sausage). Their 2 check-ins today moved to 205P.
- Removed the 206P BarS Sausage stand added in fix-73 (stand row, 25 copied sheet lines, coverage entries); no counts or orders were on it.
- 401P BarS Sausage is now NPO (Infinity Booster), not Subcontractor, so it is no longer treated as an unstaffed subcontractor stand.
- Stand descriptions updated to today's NPO groups (205P, 203P/211P/217P, 210/221P, 219, 225P, 231P/233P/408/401P, 232, 414, 204/226).

## 2026-10-10-fix-73
- **206P BarS Sausage added** (Global Medical Brigades, 10/10). It is now in the stand list. Its inventory sheet is copied from 208P BarS Sausage (25 lines), because the 10/10 Yellow Dog file has no 206 Bar S.
- Data:
  - Global Medical Brigades moved from 208P to 206P, and their 2 check-ins moved with them.
  - 206P is added to the West warehouse/supervisor areas and the West food runners.
  - Inactive groups (Desert Oasis, Lofton, St Matthew's) no longer list old stands.

## 2026-10-10-fix-72
- **IT requests blocked by old tickets**: the "already reported" check on Report IT Issue looked at every unresolved ticket ever, so tickets left open from 9/5, 10/3 and 10/8 blocked new ones. It now only looks at today. Data: 43 old open/claimed IT tickets closed, with "[Auto-closed 10/10: left open from a previous game]". Today's tickets were not touched.
- **NPO members at main stands**: members can now sign in at any assigned stand where Admin's self-login switch is ON, main stands included. Before, Infinity members could not pick or check in at 408 Cold Beer Cheeseburgers. Stands with the switch OFF (210, 140, 142, 204, 226, 232) stay NPO-Lead-only, with a clearer message.
- Data: Martha Tovar added to Infinity Booster.

## 2026-10-10-fix-71
- **No more "ASU vs Morgan State"**: the game-day banner and the Game Day Info screen used to start with hard-coded 9/5 Morgan State text, which stayed on any screen that hadn't loaded today's info. They now start as "Game Day" and fill in from Admin → Game Day Info ("ASU vs.Hawaii · Oct 10, 2026"). The built-in fallback game info, and the photo label, are updated to the Hawaii 10/10 game.
- **NPO sign-in only uses today's schedule**: when looking up a stand's event, it used to pick any test schedule row for that stand, whatever its date. It now only uses today's rows.

## 2026-10-10-fix-70
- **3rd-quarter switch: Admin and Yadzia only.** Other Managers, Support Managers and the Food Manager no longer see the "3rd quarter started — close food & alcohol" button or "Reopen ordering". When it's closed, food staff still see the 🔒 notice.

## 2026-10-10-fix-69
- **Warehouse runners get chat**: every warehouse login (runners too, not only Managers/Supervisors) now has 💬 Chat → **🏭 Warehouse Team**. Before, warehouse runners had no chat, only 📞 contacts.
- **Both runner teams can reach Supervisors and Managers**: in Warehouse Team and Food Team, SEND TO has three choices:
  - the Team;
  - 🧭 Supervisor of a stand: that stand's Supervisor plus the team leaders;
  - 👔 Managers: Managers signed in today (Admin, Yadzia…) plus the team leaders.
- **Managers and Supervisors see the team chats**: both team chats are in the chat inbox. Messages sent to Managers show as 🔴 New for Managers, and messages sent to the Supervisor show as new for that stand's Supervisor. A reply goes to the whole team.
- Data (10/10): split orders for Warehouse is ON (one person per order, the whole area after 10 min). West full-timers also cover Upper West, and East full-timers also cover Upper East. SE and SW Gate are added to the Inferno warehouse pair (Bentley, Derico) and to food runner Mohammed. Gary Mason is the 438 Stand Lead. Food runners: 8 people across 5 areas.

## 2026-10-10-fix-68
- **Stand sheets back to exactly the 10/10 Yellow Dog file**: the 80 duplicate lines removed in fix-67 are restored in their original positions. All 66 stands match the file row for row (2,771 lines). The 3 lines added to DFA Market were taken off, so it has its 17 lines again. Duplicates stay on the sheet so the Yellow Dog copy-paste row count is right.
- **Yellow Dog copy follows the sheet row by row**: Chargeables and Non-Chargeables & Supplies now list every sheet line in order, including a name listed twice. For example, PORK - PULLED SMOKED is on both tabs. Before, same-name lines were merged, so a tab could come out a row short. A sheet line that is repeated as an add-on no longer drops out of the copy.
- **Count screen shows each item once**: when the sheet lists a name twice, staff get one box, because counts are saved by item name and two boxes would overwrite each other. Both Yellow Dog rows get that number.

## 2026-10-10-fix-67
- **Count Out names match Count In**: Count Out now also lists every item counted at Count In that isn't on the stand's sheet, plus anything delivered today that isn't on the sheet. These lines are marked "➕ Counted in today / Delivered today — not on the sheet". (10/9 DFA Market: Gatorade Red and Devils Halo Amber were counted in, then missing at Count Out.)
- **Stand sheets cleaned** (undone in fix-68): removed 80 duplicate lines where the same item was listed twice in one stand ("PORK - PULLED SMOKED" as both Chargeable and Non-Chargeable, and add-on copies of sheet lines). Counts are saved by item name, so the two lines overwrote each other. No stand has a duplicate now. DFA Market sheet now has Gatorade Red, Devils Halo Amber and Huss IPA.
- **My Stand Order made easier**:
  - A blue "How it works" box at the top with 3 numbered steps.
  - One big search box for everything, food included. Every word must match, in any order. Category words like "beer", "soda" and "candy" also work. If nothing matches, it says who to ask.
  - Order on the screen: Warehouse, Food, IT.
  - Groups are gray tap bars.

## 2026-10-10-fix-66
- **Napkins for every stand**: Supervisors and Managers see NAPKINS in 🧰 Supplies at every stand, even when the stand's sheet doesn't list them.
- **Clear supplies notes in My Stand Order**:
  - Stand staff: "Need napkins, gloves, towels or other supplies? Your Supervisor orders those for your stand — tell them in Chat."
  - Supervisors: "Supplies … you order them for this stand."
- Data (10/10): warehouse plan loaded (24 people; old rows backed up in `gda_backup_1010_wh`).
  - West Concourse is split into 204 / 207 / 210 + nearby portables.
  - East Concourse is split into 226 / 229 / 232 + nearby portables.
  - North is split into Northwest (215–218) and Northeast (219–221).
  - Bentley and Derico cover Inferno + all of West.
  - Dahlgren and Rathod are in the Warehouse; Alex Harvey is on Premium.
  - Rahul Birhade moved to food runner (North 215–221).
  - Simran Sharma added to the warehouse schedule.
  - New warehouse logins: Campoy, Nguyen, Harvey, Seay.
  - New on the schedule: 3 concession workers and 4 premium workers.

## 2026-10-10-fix-65
- **My Stand Order**:
  - The 🧰 **Supplies** group (gloves, napkins, towels, condiment bags, wipes…) now shows only for Supervisors and Managers. Stand staff no longer see supply lines, even in ⭐ Most needed.
  - **IT ("Something broken?") moved to the bottom** for everyone, and it has a new **🛒 Self Checkout** button.
  - The **Food "not on the list" box** is now for Supervisors, Managers and real Stand Leads only. Bartenders, students, NPOs and workers standing in as the stand's lead don't get it. The Warehouse box and the note stay Supervisors/Managers only.

## 2026-10-10-fix-64
- **No free typing for stand staff**: the "Not on the list? Type it" boxes in My Stand Order now show only for Supervisors (including limited-area supervisors) and Managers. Stand staff kept mixing food and warehouse items in free text.
- **Supervisor note**: Supervisors and Managers also get a 📝 note line. It goes with both the Warehouse and the Kitchen part of the order.
- **Request Food Delivery button removed** from the Requests menu for everyone. Food is ordered in My Stand Order. Supervisors still keep Request Stock and Report IT Issue.
- Data (10/10 NPO stands):
  - Infinity Booster: added 233P Game Day and 231P BarS Sausage.
  - Global Dental: 231P removed.
  - Az Omega: added 310P and 316P Beer Portable.
  - Beggars Gate / The Well: moved to 219 Cold Beer Cheeseburgers SC.
  - Global Medical Brigades: 208P BarS Sausage. The sheet said "206 Bar S", but there is no 206 Bar S stand.
  - Mujeres Latinas: no stand.
  - The rest are unchanged. Member lists already matched the rosters.

## 2026-10-10-fix-63
- **One screen for stand orders**: the Requests menu now leads with one big **🛒 My Stand Order** button (renamed from "Order for my stand"). It covers Stock (Warehouse), Food (Kitchen) and IT in one place. The old single forms (Request Stock / Request Food Delivery / Report IT Issue) are now shown only to Supervisors (including limited-area supervisors) and Managers.
- **Gaps filled in My Stand Order**:
  - a **🧰 Supplies** group (gloves, napkins, lids, cleaning, condiments) that was hidden before;
  - **✏️ "Not on the list? Type it"** boxes with a quantity, one for the Warehouse and one for Food. Typed lines go with that part of the order and follow the 3rd-quarter rule.
- **Easier ordering**: only ⭐ Most needed starts open; tap a group to open it (search opens all), and each group shows its count. The Send bar lists what you picked.
- **Easier counting**:
  - Count In / Transfer / Count Out sit side by side;
  - new **🙈 Only blank** button hides lines already counted (never the one you are typing in);
  - shorter instructions.
- **Warehouse on 10/10 runs like 10/3**: stand requests + Force Stock only, no planned transfers and no manager sign-off (10/10 added to WH_REQUESTS_ONLY_DATES and WH_SKIP_VERIFY_DATES).
- 📞 and 💬 float above the Submit / Send bars instead of covering them.
- **10/10 inventory**:
  - Yellow Dog file loaded: 2,771 lines on 66 stands.
  - 19 stands added to the stand list: 18 new from the file, plus 216P SunDeck Grill, which is visible again.
  - Scheduled stands missing from the file were filled from the nearest stand of the same kind.
  - The new stands were added to the 10/10 warehouse, supervisor and food-runner areas by section number.
  - Backup: `stand_sheets_backup_1010`.

## 2026-10-09-fix-62
- **Late games**: "today" in every screen is now the GAME day, which runs until 6 AM. Before, most screens switched to the next calendar date at 12 AM, so after midnight a Supervisor's team list, attendance, clock-outs and counts looked at tomorrow's (empty) schedule. Now a 10/10 game keeps working until 6 AM on 10/11 — Supervisors can still see and clock out their whole team. (calendarISODate() keeps the plain calendar date; localISODate() = stadiumDay().)

## 2026-10-09-fix-61
- **Admin → People → Runners**: two buttons, **🍽️ Open Food Manager** and **📦 Open Warehouse Manager**, open those screens with their full tools (assign runners, change areas, decline, 3rd-quarter switch, warehouse team/plan…). A black bar at the top says "Admin viewing as…" with **← Back to Admin**; Sign out or reloading also returns to Admin.
- **🔀 Split orders inside an area** (Admin, separate switches for Food and Warehouse, stored in app_settings split_food / split_wh, default OFF): when 2+ people cover a stand, each new order goes to ONE person — the least busy (people signed in today first). Warehouse: only that person sees/hears it; if nobody takes it in 10 min it opens to the whole area. Food: the order is assigned to the least-busy runner on the area. OFF = old way.
- **IT limit**: 3 open IT tickets at a main stand, 1 at portables / markets / bars / carts (P, M, T, B stands).

## 2026-10-09-fix-60
- **Order limits**: every stand can have up to **5 open Stock** and **5 open Food** orders at once (was 3 for portables / 3 food). IT stays 1. An order left open over 45 min stops counting.
- **No duplicate items**: an item already on an open order from the stand (waiting or on the way) can't be ordered again until it arrives. Order for my stand takes it off and offers to send the rest; Request Stock refuses it.
- **📞 Emergency numbers for everyone**: a 📞 button sits above Chat on every screen for every login (stand staff, Food, Warehouse, Managers). Contacts now load for staff logins too (before: only schedule logins, and Chat hid them).
- **Admin → People → 🏃 Runners — Food ↔ Warehouse**: list of food and warehouse runners; one tap moves a runner between teams (login role, sign-in method and area move with them); pick an area per runner; add a new runner with ID + team + area.
- Data (10/10): supervisor areas — Estelle Teo 2 Infernos, Esther Teo Upper West, David Powers East Concourse, Kijana Gaines North (215–221), Steven Skinner West Concourse; Krish Shah West Portables; Estelle + Kijana added to the 10/10 schedule; 21 warehouse people assigned (10/3 plan + Rathod, Nayak, Boleneti, Vijayakumar, Nariya); Nariya warehouse login created; food runners Mohammed + Inferno, Patel + Draft Houses.

## 2026-10-09-fix-59
- Premium: inside each location people are grouped by role — **Bartenders first**, then Supervisors, Expo Captains, Suite Attendants, Catering Workers, Runners, Student Workers — never mixed. Same order on the check-in screen (with role headings), the CSV and the PDF (pink role heading rows).

## 2026-10-09-fix-58
- 3rd-quarter lock is **manual only** (no automatic close from kickoff time). Admin / Manager / Food Manager taps "🏈 3rd quarter started — close food & alcohol" on their home screen.
- On tap: phone alert to workers, Stand Leads and Supervisors on duty; open apps show a banner within a minute and Order for my stand updates by itself.
- Rewritten notice in Order for my stand: "🔒 3rd QUARTER — Food & alcohol ordering is closed. The game is close to the end. Food and alcohol ordered now would go to waste. Need food or alcohol? Ask your Supervisor or Stand Lead — they can still order for your stand. You can still order ice, water, cups and snacks, and report IT problems below."
- Supervisors, Stand Leads, NPO Leads and Managers keep ordering as normal (small reminder only).

## 2026-10-09-fix-57
- **Food Manager screen rebuilt**: one tab bar (🍽️ Orders · 🏃 Runners · 💬 Chat), the 3rd-quarter switch on top, then Right Now counts. Each order is one clean card: stand + time left, items, who has it. The runner picker (+ "🙋 Me") shows only when nobody has it; Change runner / Mark delivered / Move to Warehouse / Decline sit behind **More ▾**.
- **Runners tab** is a live board: each runner's area, jobs now (and how many on the way), delivered today. Tap to change their area.
- **Runners see only their area** (like the warehouse): "📍 YOUR AREA" card, Available lists only their stands, "Show all" removed. A runner with no area sees every stand and is told to ask the Food Manager. Orders from a stand no runner covers alert only the Food Manager and runners without an area.
- **💬 Food Team chat**: Food Manager + runners in one group. A runner can send to the Food Team or to "Supervisor of a stand" (pick the stand → that stand's Supervisor + Food Manager get the alert). Supervisors and Managers see Food Team in their chat inbox. Uses the existing chat table (no database change).
- **3rd quarter — food & alcohol ordering closes** when an Admin / Manager / Food Manager taps "🏈 3rd quarter started" (manual only — no automatic close). Workers, Stand Leads and Supervisors on duty get a phone alert; open apps show a banner within a minute. After that workers see a big notice ("No more food or alcohol orders — ask your Supervisor") on Order for my stand and Requests; food and beer/seltzer/wine lines are hidden and stripped at Send; Request Stock refuses alcohol. Supervisors, Stand Leads, NPO Leads and Managers can still order (with a reminder). Ice, water, cups and IT still work. A Manager can reopen. Every game day starts open.
- Order for my stand: **🔧 Something broken?** IT buttons moved to the top; **Popcorn** and **Souvenir cups** added for main / Nacho / Pizza stands, **Water** for every stand (only when not already on the sheet).
- Floating chat bubble hidden on the Food screen (it has its own Chat tab).
- Data: DFA Market added as a Desert Financial Arena stand (needs its inventory sheet uploaded before Count In/Out).

## 2026-10-09-fix-56
- One-tap lines for things stands kept typing by hand (shown only for the stand types that asked; if the stand's sheet already has the item, that real line is used instead):
  - Ice (bags) — every stand
  - Huss Devil's Halo IPA, Margarita can Mango, Margarita can Lime — main, Nacho, Pizza, beer portables, Beverage MKTs, Game Day, BarS
  - Sun Devil Lager — beer portables, Game Day, Beverage MKTs
  - Gatorade (assorted) — main, Nacho, Pizza, BarS, Beverage MKTs, subcontractors (when not already on the sheet)
  - Cooler cups 24oz — main, Nacho, Pizza
  - 🧰 Stand needs: Thermometer, Sanitizer (dish / red buckets) — main, Nacho, Pizza
- Sent wording follows the unit: "1 bag × Ice", "2 cases × Margarita…", "1 × Thermometer".

## 2026-10-09-fix-55
- "Order for my stand" top list is now **⭐ Most needed**: what this stand ordered before, plus fixed "usually needed" starters for its type (from 120 days of requests, including typed ones), plus what similar stands order — up to 10. Main stands: Ice, loyalty cups, water, popcorn, CO2, Gatorade/Powerade, chips. Beer portables: Topo Chico, Coors Light, Devils Halo, Miller Lite, Dos Equis, water, Ice, wine. Draft Houses: Ice, draft cups, Churchill cups, CO2, peanuts. Etc.
- **Ice for every stand** — the #1 thing typed by hand ("3 bags of ice") is now a line on every order screen, sent as bags.
- **🔧 Something broken?** on the same screen: POS Handheld / POS Menu / POS Tablet / TV / Other opens the IT report already set to this stand and problem.

## 2026-10-09-fix-54
- "Order for my stand": removed the Note box — just tap + and Send.

## 2026-10-09-fix-53
- **Force Restock is locked to the right people.** QR scan, the in-app scanner and "Add Stock Myself" now work only for Warehouse staff, Managers (Support Manager / Manager / Admin), Supervisors (any stand), and real Stand Leads / NPO Leads (their own stand). Regular workers, NPO members, staff who only have portable "lead access for all", and subcontractor stand logins are told "Force Restock is for Warehouse, Stand Leads, Supervisors and Managers — ask your Stand Lead". "Add Stock Myself" is hidden for them.
- A signed-in person who is not allowed is no longer sent to the sign-in screen (people were signing in again there and ending up on another stand, e.g. 401P BarS). A Stand Lead scanning another stand's QR is told it is not their stand.
- Found while checking: NPO group "Infinity Booster" is set up with "408 Cold Beer Cheeseburgers SC" and "401P BarS Sausage", and 401P is still an active stand with "lead access for all" ON — data to clean up in Admin.

## 2026-10-09-fix-52
Game-day trial run of Food (Food Manager + 2 runners) and Warehouse (2 workers + Warehouse Manager) with a shared test database, trying to break it. Bugs found and fixed:
- **Food — stale runner screen**: after the Food Manager moved an order to another runner, the first runner could still tap "On my way" and take it back. "On my way" / "Delivered" now only work if the order is still theirs and still open; otherwise: "The Food Manager moved this order to Jay — no need to bring it".
- **Food — double delivery**: "Delivered" and the manager's "Mark delivered" now do nothing on an order that is already delivered or cancelled.
- **Warehouse — On my way race**: when two workers tapped On my way at the same moment, the one who lost still got a delivery screen and a second delivery was started. Now: "Larry already took this — it's on the way", back to the job list.
- **Warehouse — order changed while on the way**: if a lead changed the order (e.g. 5 → 2 cases) after the worker left, the delivery still logged 5. At Delivered the app now re-reads the order: changed amounts are used (unless the worker typed a number), removed items and declined orders drop out, and the worker sees what changed.
- **Warehouse — declining someone else's run**: a warehouse employee could Can't-fill / change an order another worker was already carrying. Now blocked ("Larry is already bringing this — ask a Warehouse lead"); leads still can.

## 2026-10-08-fix-51
- **Coke → Pepsi: Coke products are hidden in the app, kept in downloads.** Any sheet item named COKE or SPRITE (Bottled 20oz Coke / Diet Coke / Coke Zero / Sprite, and the BIB Coke / Diet Coke / Coke Zero / Sprite boxes) no longer shows on Count In / Count Out / Transfers, Request Stock, Order for my stand, Force Restock, warehouse screens or item search.
  - Downloads (inventory CSV, printable view, **Yellow Dog copy-paste**) keep those rows in their exact sheet position with **0** for Count In and Count Out, so copy-paste rows still line up.
  - Works for every future game automatically — matched by name, so a new Yellow Dog PDF upload still keeps the rows in place for downloads and hidden in the app.
  - Line numbers on the count screen stay the Yellow Dog numbers (e.g. 1, 2, 7, 8…) so staff can still match the paper sheet. The manager's View counts lists them greyed "not sold · 0" and never flags them as missing.

## 2026-10-08-fix-50
- **"🛒 Order for my stand" is now visible to everyone** on the Requests menu (it was only shown when the site was opened with `?test=1`, so it was invisible in the installed app). `?test=1` now only switches on TEST mode (orders marked [TEST], no notifications).
- **⭐ Most ordered here** at the top of the Warehouse list: items this stand ordered before (×3 weight) plus what stands of the same type order — Beer Portables, Game Day, BarS, Beverage MKTs, Draft Houses, Nacho, Pizza, main stands, subcontractors (last 120 days of stock requests, recalculated automatically). Each shows "ordered here 2×" or "popular at beer portables".
- New group **🧊 Ice · CO2 · draft & souvenir cups** — loyalty/souvenir/Churchill cups, buckets, draft beer cups and CO2 tanks were among the most-ordered items (loyalty cups #1 at main stands) but had been hidden as "supplies". Gloves, soap, napkins, plain plastic cups, BIB, deposits stay with the Supervisor.

## 2026-10-08-fix-49
- **Stop "type 0 everywhere" counts** (10/3: 51% of Count In and 58% of Count Out lines were 0 once every line was required — 204 + 225 of them on lines where stock was expected):
  - Removed the "0 / none" quick button added in fix-48.
  - Each line knows what to expect: **Exp Start** at Count In; **Count In + deliveries** at Count Out (shown under the box: "Count In was 12 + 6 delivered").
  - Typing 0 on a line with stock expected turns the row **orange**: "Expected about 13 — is it really 0? Go look."
  - On Submit, every such line opens in a **"Check these zeros"** sheet: type the real number or tap **Really 0** per line; Save stays locked until each is done. Confirmed zeros are saved with the line (`zeroConfirmed`, `expected`) and noted on the entry.
  - If 60%+ of lines are 0 (8+ lines), a final "Mostly zeros" confirm; the note records "22 of 28 lines were 0".
  - Zeros on lines with nothing expected (items the stand doesn't carry) are still just typed — no extra steps.
- **Manager Inventory Tracker** shows "⚠ N zeros to check · mostly 0s" per stand; the counts view highlights those lines.
- **Admin Control** is now a home of 5 tiles — Game day · People & logins · Who covers what · Warehouse crew · Uploads — each opening only its sections, with "← All admin tools". Nothing removed: every section and permission is still there. Yellow Dog PDF upload now comes before the CSV (marked "older way"); Roll forward marked "multi-day events only". The "Food Delivery Access" card (only a link into Access Center) is retired; Access Center's Food Runner/Manager filter does the same, and links into it open the People group.
- **Manager Tools**: restored **🔨 Maintenance** (open facility issues) — it was only on the old hidden Manage grid, so managers could not reach it. "Inventory" renamed "Inventory reports".

## 2026-10-08-fix-48
- **Checks is now the shift in 3 steps** (all stands, all roles that open Checks): **1 Opening** (Opening Checklist + Count In) → **2 During the game** (During-Event Check; Transfers and Log Wastage marked "only if needed") → **3 Closing** (Count Out + Closing Checklist). Top line says "2 of 5 done · Next: Count Out"; finished tasks turn green, the current step and next task are outlined. Count In / Transfers / Count Out open straight on that phase, and Back returns to Checks. Home tile reads "Opening · Count In · During · Count Out · Closing".
- **Counting on a phone**: one compact row per item (number, name, pack/Exp start on the left; a big box with the **unit under it — BOTTLE / CASE / EACH** — on the right), a **0 / none** button that fills 0 and jumps to the next empty box, **Enter / Next on the keyboard moves to the next item**, and tapping a filled box selects it so typing replaces it.
- **Count Out** shows "Count In was 12 bottle" under each item, so cases-vs-cans mistakes are visible while typing; **Waste** only appears on chargeables (Yellow Dog counts non-chargeables & supplies at Count Out only). Transfers use the same compact rows.
- Fixed: a complete count was shown as "28 of 32 — partial" because optional add-on items were counted in the total.

## 2026-10-08-fix-47
- **Subcontractor stands can now log in** (they had sheets but no schedule, so 0 counts were ever entered): ID **50000** + the stand number (e.g. `205`; `206 stinger` / `219 chick` where a number is shared — the app lists the choices, and a one-letter typo in the name is OK). The app then asks their first name, so counts show "Maria · Subcontractor".
  - Their home has just two things: **Inventory — Count In / Count Out** (with today's status) and **Requests** (Warehouse stock, IT, Refund — no Food).
  - Supervisors/Managers see these stands grouped under "🏪 Subcontractor stands" in every stand picker, so they can count or request for them from their own login.
  - Printable card with every stand's login: `Subcontractor_Stand_Logins.pdf`.
- **Inventory screen focuses on finishing every line**: sections follow Yellow Dog (💲 Chargeables / 🧾 Non-Chargeables / 📦 Supplies / ➕ Add-ons optional), every line numbered like the sheet, a sticky bar "Count In: 10 / 28 counted" with what is left per section and **Next blank ↓**, finished lines turn green, and the button says "Submit Count In (18 left)". Submitting with blanks is still blocked.
- **Manager Inventory Tracker**: subcontractor stands are listed on game days ("Subcontractor — stand login 50000 + 205P"). Tapping **Count In ✓** or **Count Out ✓** opens that count in the exact Yellow Dog sheet order (numbered, with section headers, every sheet line shown, red — for lines not counted, and a "N lines not counted" warning), with tabs for Count In / Count Out / All columns. The order now comes from the same sheet lookup the count screen uses, so stands whose saved name differs from the sheet name no longer come out scrambled.

## 2026-10-08-fix-46
- **New 🛒 "Order for my stand" — one screen, one Send, two departments** (only visible with `?test=1` for now):
  - **📦 Warehouse part**: just the stand's drinks, popcorn, candy, snacks and ice from its own sheet, grouped as Beer · seltzer · wine / Soda · water · sports drinks / Popcorn · candy · snacks / Ice, with + / − in cases. Supplies (gloves, soap, napkins, cups, lids, CO2, BIB, janitorial…) and kitchen food are left out; the screen says to ask a Supervisor for supplies.
  - **🍔 Food part**: fixed list only: Chicken Tenders, Fries, Burgers, Burger Buns, Cheese for burgers, Hot Dogs, Brats, Hot Dog Buns, Pretzels, Vegan burgers.
  - Send creates the stock request (routed to the stand's warehouse person, same as Request Stock) and the food request (auto-assigned runner, same as Request Food) at the same time. The one-open-request limit is checked per department; if one is blocked you can send the other part alone. A part that fails stays on screen to resend.
  - Result sheet shows each department got it, and who it went to.
- **Test access**: open the site with `?test=1` (kept for that browser tab; `?test=0` turns it off). Orders from the new screen are then marked `[TEST]` in the note and `test:true` in items_json, nobody is notified, and food is left unassigned. The old Request Stock / Request Food screens are unchanged.

## 2026-10-08-fix-45
- **Warehouse — every warehouse role can now change or decline an order** (not just the Warehouse Manager/Supervisor):
  - **✏️ Short / change**: big − / + per item, an **Out** button for anything gone, one-tap reasons (Out of stock · Short — sending what we have · Too much · Swapped for a similar item · Stand asked to change it) and an optional message. Save is disabled until a number changes and a reason is picked.
  - **✖ Can't fill**: full-width reasons (Out of stock · Already delivered / duplicate · Not a warehouse item — ask Food · Wrong stand · Stand cancelled it) + optional message.
  - Buttons are on the order screen a runner sees before "On my way", on their job card once they're on the way, and on the full request list.
  - The stand lead / requester gets a push and sees exactly what changed and who changed it ("Topo Chico 4→2, Coors Light 1→none — Short — sending what we have — Vasquez, Dean"); the warehouse job card shows it too. Every change is kept in the request's edit history (who, when, reason, before → after).
  - Declined orders show the reason once on the stand's screen (it used to repeat three times).
- **Food form**: if the request is really a Warehouse item (ice, cups, beer, water, soda, candy, chips, peanuts, popcorn, gloves, CO2…), it asks "Send to Warehouse instead?" before sending. Tested on every 10/3 food request: catches all 7 that were cancelled as warehouse items, no false alarms on real food ("cheese cups" stays Food).
- **Count Out check**: before saving Count Out, items that are clearly higher than Count In + deliveries are listed ("Buckets: started 2, counted 128 now — did someone count cases at Count In and singles now?"). "Fix counts" highlights them; "They're right — save" saves anyway. Never blocks.

## 2026-10-07-fix-44 (warehouse screens still exactly as fix-34)
- Premium → Check-ins → ⬇️ CSV now includes **Employee ID** (kept exactly — no lost leading zeros in Excel), plus **Checked In** and **Checked Out** times (Phoenix time). The 🖨️ PDF also shows an Emp ID column.

## 2026-10-05-fix-43 (warehouse screens still exactly as fix-34)
- **Admin → 📄 Upload Yellow Dog stand sheet PDF.** Upload the Yellow Dog "Stand Sheet Pre-Event (All Items)" PDF directly (no CSV, no SQL). The app reads every stand (verified on the Oct 3 football PDF and the Oct 4 volleyball PDF: 2,640 item rows — name, unit, pack, On-Hand, Restock, Exp Start, type — all exact), shows Yellow Dog stand → app stand with a picker per stand, then replaces each stand's item list in the PDF's exact order. Items added in the app that Yellow Dog doesn't list (e.g. Sno Blast) are kept after the sheet. If saving a stand fails, its old list is put back.
  - Matching prefers the stand name staff actually counted under (★ = counted in the last 60 days), only guesses a neighbouring number when it's exactly one apart (e.g. Yellow Dog 202P Beer Portable → app 203P Beer Portable), and warns when staff used a different name for the same stand number (e.g. 334 San Tan Favorites).
  - Saving also loads the PDF into the Yellow Dog copy-paste screen on that device.
- **Inventory Tracker → 👁 View counts** now lists items in the stand sheet's order (it was following the order the database stores counts in).
- Manager inventory download/print/copy-paste match old and new spellings of the same item when ordering rows.

## 2026-10-05-fix-42 (warehouse screens still exactly as fix-34)
- Yellow Dog copy-paste matches items whose names differ between the app and Yellow Dog (e.g. "CANDY MIKE N IKE MEGA" = "CANDY - MIKE AND IKE MEGA MIX", Swedish Fish, Sour Spaghetti, Gold Bears, Nitrile small gloves, Popcorn 85OZ/850Z). Items staff added by hand (Gatorade, Aquafina, Life Water, Archer Roose…) now land on their Yellow Dog row instead of "enter by hand". Verified on DFA 143 volleyball: all 86 Yellow Dog rows line up.

## 2026-10-04-fix-41 (warehouse screens still exactly as fix-34)
- Yellow Dog copy-paste now follows **Yellow Dog's own order**: tap **📄 Load Yellow Dog stand sheet PDF** once per event (the "Stand Sheet Pre-Event (All Items)" PDF). The app reads every stand's list from it (handles 2-line stand names, items numbered 100+, and stands with a second list) and copies Chargeables (Count In · Waste · Count Out) and Non-Chargeables & Supplies (Count Out) in exactly that order — including Yellow Dog items nobody counted (0) — so the paste lines up row for row.
- Each app stand is matched to its Yellow Dog stand (same name, else same number + kind, else same kind with the nearest number — e.g. app 203P Beer Portable → Yellow Dog 202P Beer Portable). A picker lets you change it; the choice is remembered on that device. Stands with no match are flagged red.
- Counted items that aren't on that stand's Yellow Dog list are shown separately to enter by hand. The all-stands download now includes a "Yellow Dog Stand" column.

## 2026-10-04-fix-40 (warehouse screens still exactly as fix-34)
- **Fixed scrambled item order in the inventory Download CSV / Printable view.** All stands' sheets were fetched in one request, which the server caps at 1000 rows — on a 43-stand day each stand only got its first ~24 items in sheet order and the rest came out in random order (e.g. gloves XL/MED/LARGE). Each stand's sheet is now fetched on its own, so every row follows the stand sheet.
- New **📋 Yellow Dog copy-paste (sheet order)** in Manager → Inventory (the existing CSV and print are unchanged). Per stand, in sheet order: **Chargeables** with Count In · Waste · Count Out, and **Non-Chargeables & Supplies** with Count Out only. One tap copies just the numbers to paste into Yellow Dog's grid; Prev/Next stand; "Download all stands (Yellow Dog order)" CSV. Items added in the app (not on the sheet) are listed separately to enter by hand, so the pasted column lines up.
- Optional **Match Yellow Dog order** per stand/tab: paste Yellow Dog's Description list once (saved on that device) and the copy follows it exactly, including items Yellow Dog lists that weren't counted (0).

## 2026-10-04-fix-39 (warehouse screens still exactly as fix-34)
- Checkout & Inventory Tracker: every stand with a count has **👁 View counts** — item by item: Count In, transfers in/out, waste, Count Out and Used (In + transfers − waste − Out; negative shown red = count likely wrong), plus who submitted Count In / Count Out and when.

## 2026-10-04-fix-38 (warehouse screens still exactly as fix-34)
- Supervisors (and multi-stand leads like Kijana) can check themselves out — no more "Ask your Stand Lead to check you out". They are not held by a stand's Count In/Out lock (that stays the Stand Lead's job); a manager checking a supervisor out isn't blocked either.

## 2026-10-04-fix-37 (warehouse screens still exactly as fix-34)
- Managers / Support Managers / Admin can send Food requests again, with **GIVE TO RUNNER** (pick a runner, or Auto = the runner who covers the stand).
- Food request form shows a clear **FOOD ONLY** banner: cups, ice, lids, napkins, candy, drinks, utensils and supplies go to Request Stock (Warehouse).

## 2026-10-04-fix-36 (built on fix-34 — warehouse screens exactly as fix-34)
- fix-35's warehouse "Assign & On the way" / one-tap Delivered is **not** included (reverted while the game is running).
- Kept from fix-35: IT tickets (managers) ✅ Mark fixed / ↪ Move to Warehouse / ↪ Move to Food; "What is the issue? *" with a short sentence required.
- Manager check-in now lists **Warehouse Runner** people (own group) so they can be checked in or moved to a stand.
- Food Manager (Jeremy) on each open order: 🙋 I'll deliver it / 🏃 On my way / ✅ Delivered (his own), **✅ Mark delivered**, **↪ Move to Warehouse**, ✖ Decline.

## 2026-10-04-fix-35
- Warehouse leader dispatch: every open request has **🚚 Assign & On the way** — pick the worker, the request is marked On the way with them (stand notified, worker gets "Take this to …"). The worker's My Jobs card then shows one big **✅ Delivered** button (confirm → delivered, stand notified). "Reassign (they tap On my way)" is still there.
- IT tickets (managers): **✅ Mark fixed**, **↪ Move to Warehouse**, **↪ Move to Food** (Decline removed). Moving creates the new request for the same stand and closes the ticket as "Moved to …".
- Report IT Issue: the box is now "What is the issue? *" and needs a short sentence (10+ characters).

## 2026-10-04-fix-34
- Move history: every move is logged (new `worker_moves` table: who, from stand, to stand, moved by, time). Manager check-in screen has **📍 Moves** (today's list + CSV). Today's earlier moves were recovered from check-in notes (7 moves).
- Walk-in for someone already on today's schedule (e.g. a Warehouse Runner now working a stand) no longer fails with "already on today's schedule": if the ID **and** name match, they are moved to the chosen stand (logged), and keep the same login.

## 2026-10-04-fix-33
- Stands no longer get locked out by orders nobody closed: only Stock/Food requests from the last 45 min (IT tickets: 60 min) count toward the per-stand open-request limit (Food 3, Stock 3 portables / 5 stands, IT 1).
- Managers / Support Managers / Admin can close anything that's stuck: Food cards get **✅ Mark delivered** (plus Move to Warehouse / Decline); IT tickets get **✅ Mark fixed** and **❌ Decline** (reason shown to the stand's leads/supervisors). Stock already had Mark delivered / Move to Food / Deny.

## 2026-10-04-fix-32
- Managers / Support Managers / Admin on every open request card (All Requests, manager board, support view):
  - Food: **↪ Move to Warehouse** (becomes a Stock request for the same stand, routed to that area's warehouse people; food order cancelled with "Moved to Warehouse") and **❌ Decline** (same reply sheet as the Food Manager).
  - Stock: **↪ Move to Food** (becomes a Food request, auto-assigned to that stand's runner; stock request closed as "Moved to Food Delivery"), plus ✅ Mark delivered / ❌ Deny.
- Food Manager (Jeremy): **🙋 I'll deliver it** on any open order assigns it to himself, then **🏃 On my way** → **✅ Delivered** on the same card.

## 2026-10-04-fix-31
- Report IT Issue: new category **🛒 Self Checkout** (Mashgin / self-checkout kiosks), alongside POS Handheld, POS Tablet, POS Menu, TV / Menu Board, Other.
- Manager check-in grid: full names now show (no more "Alcorn, …"); the name and role take the full row and the ✓ / Check out / ✕ / ↔ / ⭐ buttons sit on the line below.

## 2026-10-04-fix-30
- Managers / Support Managers / Admin (and Warehouse Manager/Supervisor) get **✅ Mark delivered** next to **❌ Deny wrong request** on every open stock request card (All Requests, manager board, support view). Confirms first; closes the request as delivered (by the manager if nobody claimed it), notifies the requester.

## 2026-10-04-fix-29
- Managers, Support Managers and Admin can deny wrong warehouse (stock) requests: "❌ Deny wrong request" on every open Stock card in All Requests / Stand Requests, the manager request board and the support-manager view. Same Deny sheet as the Warehouse Manager (pick/type reason → stand, its leads/supervisors notified; request leaves waiting/overdue).

## 2026-10-04-fix-28
- Moved people follow their new stand live: a signed-in worker/lead re-checks today's schedule every 30 s, on returning to the app, and right before any Stock / Food / IT request is opened or sent. If a manager moved them, the phone switches to the new stand ("📍 You were moved to …") and requests go there — plain workers/leads can only request for their current stand. (Steve LNU was moved 207P → 310P but his phone still requested for 207P.) Multi-stand leads keep their assigned area; NPO unchanged.
- Data: request #1012 (Steve, wine + peanuts) moved from 207P to 310P and re-routed to Upper East (Martin, Robles, Vasquez). 310P / 316P people given their own crew names (Steve had 207P's, Patil had 222M's).

## 2026-10-04-fix-27
- Manager check-in grid: stand badge (e.g. 207 "19/19") and the totals line now count checked-in = working or on break, computed from the rows on screen, so they match My Team and update the instant ✓ / ✕ / Check out is tapped. With fix-25 an Absent person (e.g. Alla at 207) shows ✕ and is not counted (207 = 18/19).

## 2026-10-04-fix-26
- Requests menu: Stand Leads and Supervisors now get the requests list button too ("My Stand · Requests today" / "All My Stands · Requests today" for multi-stand leads) — Stock, Food and IT for their stand(s) with live status. Managers keep "All Requests · today".

## 2026-10-04-fix-25
- Check-in counts: Team Control / bedcheck counted people marked **Absent** as "here" (334 San Tan showed 10 with 8 working + 2 absent); the manager live view also counted them. Absent now counts as absent everywhere (same rule as My Team), with an ABSENT group in the support view.
- Move worker: moving someone who is not on today's concession schedule (warehouse crew, roster-only walk-in) changed nothing but still said "moved". It now adds them to the destination stand for today (and still carries a checked-in status over).
- Food delivery requests: only real Stand Leads and Supervisors (incl. multi-stand leads). Workers, portable/temporary stand access, managers, support managers and admin no longer see "Request Food Delivery" / "+ Food" (viewing Food requests is unchanged).

## 2026-10-04-fix-24
- 310P and 316P Beer Portable moved from Upper West to **Upper East** (with 334, 348, 438, 442) everywhere areas are used: warehouse Assign & Team, request routing, Food Manager runner areas, Admin area buttons. Upper West = 401–414.
- Data: saved warehouse assignments updated — Selle, Gilmer, Rodriquez no longer cover 310P/316P; Martin, Robles, Vasquez (Upper East) now do.

## 2026-10-04-fix-23
- Check-in sync: Stand Lead / Supervisor My Team now reads each person's latest check-in by PERSON (plus the stand's own rows for NPO), the same as the manager screen — a check-in made by a manager, a supervisor at another stand, or before a move no longer shows "Not arrived" in My Team.
- Moving a checked-in worker carries their status to the new stand (attendance row "Moved from X by Y"), so the manager live view and both Stand Leads agree immediately.
- Sign-in / app reopen use one shared rule: today's real shift first (current shift if two), a test row only when there is no real shift today, never a future game for workers. App reopen now only uses rows with the person's exact ID (or last-5 + same name) — a different person sharing the last 5 digits, an old test row or a future game could send portable workers to another stand. Reopen keeps a Supervisor's Multi-Stand Coverage limit (it was dropped on reopen).

## 2026-10-04-fix-22
- Move worker / walk-in: the destination crew is now the crew most of that stand's own (non-supervisor) team uses, matching the full stand code (229P ≠ 229). Before, moving to 229P Fan Fuel put people in the 229 Sun Devil Burger crew, and generic "Concession Stand (…)" walk-ins belonged to no Stand Lead's team. Move uses the stadium day (still right after midnight).
- Data (10/3): fixed 7 schedule rows — Venkatesh & Sakthivel (229 → 229P crew), Dewan (229P), Lavang (207), Rollins (210P), Tammie & Liyada (438) moved from the generic crew into their stand's crew.

## 2026-10-03-fix-21
- Multi-stand leads/supervisors open Stand Requests on **📋 All my stands** (every request across their assigned stands, each card labelled with its stand), with two big buttons to flip between All my stands and the stand they are working.

## 2026-10-03-fix-20
- Multi-stand leads/supervisors: Stand Requests now sends new Stock/Food/IT requests to the stand picked in "View requests" or the stand they switched to on Home (it was stuck on the first stand they opened, e.g. 203). Header says "📍 New requests go to …". Area leads' "All my stands" shows only their assigned stands, not the whole stadium. The Stock/Food/IT forms keep their own stand picker.

## 2026-10-03-fix-19
- Warehouse leaders' My Jobs shows the ← back arrow (to Manager tools) as well as the Manager tools button.

## 2026-10-03-fix-18
- Warehouse My Jobs: tapping a waiting stand now shows the full order (every request, items, who asked, ETA) with a big **🚚 On my way** button and ← Back — nothing is claimed until they tap On my way. Requests list button renamed "On my way".
- Data: closed old request #992 (229, Manas, 2 cases water) as "Closed by admin — old request".

## 2026-10-03-fix-17
- Warehouse Manager/Supervisor can **❌ Deny** (pick/type a reason; stand + stand leads/supervisors get a push; shows "Denied — reason" on the stand) or **✏️ Edit** (change quantities, 0 removes an item, edit the note; requester gets a push) any open or on-the-way stand request. Denied requests sit in the Done tab and never count as waiting/overdue.
- Back buttons: Manager tools menu has ← back to My Jobs; Deny/Edit/Reassign sheets have ← Back and close with the phone back gesture.

## 2026-10-03-fix-16
- Warehouse Manager/Supervisor can hand any open or on-the-way stand request to anyone: **👤 Reassign** on each request (red **Overdue — give to someone else** when past ETA). Picker shows the whole warehouse crew, people in the app today first. The request goes back to waiting, routed only to that person (in their My Jobs with Start delivery), and they get a push.

## 2026-10-03-fix-15
- Warehouse workers only see/hear about requests for their own area: the in-app "New warehouse request" banner used to pop for every request on every warehouse phone (e.g. Selle saw 229, routed only to Martin/Robles). Banner, My Jobs and Requests → My Stands now share one rule (routed to me, or unrouted and inside my area).
- A worker's area refreshes every minute, so an assignment made mid-shift applies without signing out.

## 2026-10-03-fix-14
- Warehouse leaders' RIGHT NOW: Waiting / Overdue open **Requests → Open**, On the way opens **Requests → In Progress** (was opening All Transfers). Leaders' Requests list shows every stand by default.
- Game day 10/3 is requests + Force Stock only: Create Transfer, All Transfers, Approvals and the "To verify" chip are hidden; Manager tools leads with **Stand Requests** and has a **Force Stock** button.

## 2026-10-03-fix-13
- Admin "Multi-Stand Coverage" now lists Supervisors as well as Stand Leads (Supervisors first, labelled). Saving limits that person to only the checked stands, with Stand Lead tools and a stand picker. "Remove temporary access" gives a Supervisor back their full view.
- One-tap area buttons (Inferno, West Concourse, North/Draft Houses 215–221, East Concourse, Upper West, Upper East) add a whole area's stands.

## 2026-10-03-fix-12
- Supervisor limited to an area (staff_stand_access `supervisor_limited`) now works for scheduled Supervisors too: Stand Lead tools + a picker of only those stands. Kijana Gaines → North concourse (215–221) for 10/3.
- Warehouse Manager/Supervisor land on **My Jobs** (same list as every warehouse person, Quick Drop on top); everything else is behind one **🛠️ Manager tools** button (red count when deliveries wait for sign-off). Phone back: Manager tools → My Jobs.
- Quick Drop moved to the top of the job list for everyone.
- Admin: **🏭 Warehouse walk-in & check-in** card — add walk-ins or new hires (ID + name, even if not in the employee list) and check the crew in/out. New hires sign in with 60000 + last name.

## 2026-10-03-fix-11
- Premium Managers can sign in with the last 5 of their ID + last name (same as Managers). Nestor Hernandez added as Premium Manager under his real ID 20532480.

## 2026-10-03-fix-10
- Only the Food Manager can decline a food order (runners never see Decline, and the save itself refuses anyone else).
- Food Manager's "Delivered" tab now shows today's history in two parts: ✅ Delivered and ❌ Declined (with the reply). Neither appears in the normal order list.

## 2026-10-03-fix-9
- **Food Manager → Assign Runners uses the same 6 groups as the warehouse** (Inferno · West Concourse · Draft Houses · East Concourse · Upper West · Upper East). Orders from a stand go straight to the runner(s) of that group; runners see their group name at the top.
- **Decline with a reply:** Food Manager can ✖ Decline an order with one tap reasons (Not available right now · Kitchen can't make it right now · Sold out · Duplicate order) or a typed reply. The stand gets an alert with the reason and sees it in red on the food form; the runner already assigned is told not to deliver. Stored in `kitchen_requests.declined_reason / declined_by`.
- Delivered and declined orders leave the Food Manager's and runners' lists (the Food Manager can still open the "Delivered" count).
- Removed old QA log files (`QA_PROGRESS.md`, `tests.json`) from the repo.

## 2026-10-03-fix-8
- **Warehouse duplicates:** a person who had a temp walk-in account (…60000) and a real-ID account showed twice. Lists now show each person once (the roster / real-ID account wins); the three unused walk-in duplicates (Birhade, Vijayakumar, Chaudhari) were set inactive. The warehouse roster list also shows each person once.
- **Food targets:** Normal 30 min, Urgent 15 min. A food order only counts as LATE 10 minutes after its target — until then it shows "due now". The Food Manager's late alert, red overdue labels and the managers' overdue counts all use the same 10-minute grace.

## 2026-10-03-fix-7
- **Checkout & Inventory Tracker (Managers / Admin only):** the Inventory Tracker now also tracks the end-of-game boxes at the exit table. Each stand shows Count In / Count Out and its box (kit list + inventory sheets + POS for portables). "📦 Receive box" opens a checklist — untick anything missing and confirm. Filters: Box not received · Missing Count Out · Missing Count In · Received · All, plus search. "Who is missing what" lists every box that came back short. Undo is available. Kit lists live in `checkout_kits` (61 stands); receipts in `checkout_receipts`.
- Supervisors and Support Managers no longer see the tracker.
- **IT Tech:** sign in with last 5 + last name (PIN still works); claim / resolve messages use the app's own dialog; a claimed ticket can be released back to Available.
- **Food requests:** default target 15 minutes (Soon 12, URGENT 10).
- **Chat requests:** Refund / Customer complaint / Comp / SOS send even with nothing typed; anything typed rides along ("Refund — $12 hot dog"). The chat box hint shows an example.
- **Back button:** page headers stay pinned at the top while scrolling (My Team, long lists), and the phone's swipe-back now does exactly what the screen's ← Back does.

## 2026-10-03-fix-6
- **Runners split:** the old "Kitchen Runner" list is now **Concession Runner** (the 5 Food Runners) and **Warehouse Runner** (9 people, added to the Oct 3 warehouse roster). Warehouse Runners can sign in with 60000 + last name or their own last 5 + last name, and land in Warehouse. Runner groups no longer show up as "stands" in Stand Status, and Warehouse Runners are not in the concession Team list.
- **Warehouse groups (Assign & Team):** 1 Inferno (140, 142) · 2 West Concourse (203–214) · 3 Draft Houses (215–221) · 4 East Concourse (222–234) · 5 Upper West (310, 316, 401–414) · 6 Upper East (334, 348, 438, 442). Stock requests alert only the people assigned to that stand's group; an unassigned manager transfer now alerts that group too. Warehouse leaders' chat name shows their group (e.g. "Warehouse Supervisor · West Concourse").
- **Inventory counts:** Count In / Count Out boxes start empty (no grey 0). Every item must have a real number (0 only if there are none); blanks and negative numbers are refused.
- **No inventory override:** a Stand Lead — or the last person at a stand with no Stand Lead — cannot be checked out by anyone (lead, supervisor, manager, admin) until Count In and Count Out are complete. The block offers "Open Count Out" so whoever is checking them out can finish it. The lead's own Leave button re-checks too.

## 2026-10-03-fix-5
- **All Requests (managers / Support Managers / supervisors):** the "View requests" picker is now a stand drop-down — **All stands** first, then NPO stands, then every other stand. Pick one to see only that stand's Stock / Food / IT requests.

## 2026-10-03-fix-4
- **Manager / Support Manager requests:** back to the original **Stand Requests** screen (Back at the top, "Working stand / All stands", the 📦 Stock / 🍔 Food / 🔧 IT boxes). Only the "All" box is removed, so one type shows at a time (Stock first). No "New request" button on it. Opened from Requests → All Requests · today.
- **NPO sign-in is forgiving:** after picking the group and PIN, the name can be first name only, last name only, either order, a short start ("Sean L") or have small typos. If more than one member fits (e.g. two "Lopez"), they tap their name from a short list. Unknown names are still refused.
- Fixed a missing helper (`npoFuzzyFind`) used when the NPO group list can't load.

## 2026-10-03-fix-3
- **Why yesterday's chat / requests / "23 stands" still showed:** before 6 AM Arizona the app counted the night as the previous game day, so at 2–5 AM on Oct 3 it was still showing Oct 2 test data. Oct 3 is now the first game day: nothing before it is ever "today", and Oct 3 lists start at midnight.
- **Manager requests list:** back to the plain list (OPEN NOW, then RECENTLY FINISHED). The open / in-progress / overdue tiles and the search are gone; only the "All" filter was removed (Stock · Food · IT stay). It now has a Back button.
- **iPhone Back button:** page headers now leave room for the iPhone's top status area, so Back is no longer hidden under it.
- **Stand Status and Inventory Tracker** list every scheduled stand plus every NPO stand.
- **Requests hub:** Refund Assistance sits right after Report IT Issue.
- **Manager home:** Stand Transfer Record removed.
- **Add walk-in** (manager, support, supervisor, stand lead): descriptions removed.
- **Notifications switch (Admin):** a card on the Admin home turns staff notifications ON (live) or OFF (testing). When OFF nobody gets a push except the admin who switched it off. Stored in the `app_settings` table.

## 2026-10-03-fix-2
- **Manager "All Requests" was blank:** a style rule hid the whole panel when opened from the manager home. Fixed. The monitor now has an **All stands / one stand** picker and **Stock · Food · IT** filters only (no "All"), today's requests only.
- **Old requests / chat everywhere:** refund, maintenance and pending stand-transfer lists are now today-only too (requests, IT, food and chat already were).
- **Manager home:** no "Hi …", no repeated Working stand text, no "All-stand operations…" line — compact card like the Supervisor's.
- **IT form:** the IT-only reminder now sits next to the Details box, not as a banner on top.
- **Stock request:** only Supervisors and Managers/Admin can type a custom ("Other") request or notes; everyone else picks from the list and asks their Supervisor. Same for the Force Restock manual-add box.
- **Chat:** managers are no longer alerted for a stand chat until an Admin assigns them in Chat routing.
- **Inventory Tracker:** counts every stand an active NPO group is assigned to (scheduled stands + NPO stands), even before anyone checks in.

## 2026-10-03-fix-1
- **Manager portal:** the game-day banner (ASU vs Baylor) is now the first card on the home screen, same look as the Supervisor's. Under "All Stands" the **Inventory Tracker** is first and the duplicate "All Requests" button is gone.
- **Team (manager / admin):** three clickable options only — **All stands · Workers · NPO**. The "Working stand", "Live now", the Fully staffed / Partial / None / Checked-in chips and the filter buttons are removed. Every worker row (in All stands, Workers and NPO) has ✓ check-in, **Check out** (once checked in), ✕ absent, ↔ move and ⭐ feedback.
- **Requests:** "See Existing Requests" and "My IT Tickets" are removed for Stand Leads, workers and Supervisors, and the Supervisor's "All Requests" button is gone. Managers / Support Managers / Admin keep ONE "All Requests · today" monitor inside the Requests tile. Request lists show today only (6 AM rollover) and delivered / resolved Food requests no longer show to stands.
- **IT form:** clear red notice — IT ONLY, not for food, stock, refunds. If the details read like food/stock and not a tech problem it asks before sending.
- **Food form:** one box ("Food order — type the food and how many"). No menu suggestions, no separate quantity or notes boxes. Saved exactly as typed.
- **Chat:** Refund, Customer complaint and Comp / price must include the item and price/detail before they send (SOS unchanged). All times in the app show in Arizona time (MST), chat times say MST.
- **Force Restock** (and Quick Drop) only offers Chargeable items. The full sheet (including Non-Chargeable and Supplies) stays for counts and the end-of-game download.
- **Inventory:** Count In and Count Out must be complete — every item needs a number (type 0 if none); blank items are highlighted and the count will not save. Add-on items stay optional.
- **Check-out rules:** regular workers can no longer check themselves out — only their Stand Lead (or a Supervisor / Manager) can. A Stand Lead cannot check out until Count In **and** Count Out are complete (a half-filled count does not unlock it), and if the app cannot verify inventory (no signal) it refuses instead of letting them leave. Supervisors / Managers can still override with a recorded reason.
- **Data (live database):** 6 new people scheduled (Shaik, Mansi Nayak at 229P Fan Fuel; Chasiti Thomas at 438); Saragadam moved to 334 San Tan; Krish Shah moved to 203P Beer Portable (to be assigned); inventory for all Stinger stands = Lemonade list; 219T BBQ Trailer and 221P Taco Bar = Fork 'Em BBQ list.

## 2026-10-02-grp-2
- **Open-request limits per stand** (replaces the one-at-a-time rule from grp-1): **IT 1**, **Food 3**, **Stock 3** for portables and small kiosks (P / M / T / B stands) and **5** for the big stands. The moment a request is delivered or resolved its slot frees up and the stand can send the next. The old 10-minute Food hold is gone (the limit replaces it).
- **Fresh game: no old requests anywhere.** Stock, Food and IT lists (stand screens, manager/support views, warehouse queue, "My IT tickets") only show requests from the current game day (the day rolls over at 6 AM). Chat already only showed the current day.
- Live database: 9/30 practice data removed (test accounts, schedule, kitchen runner assignment, practice chat, on-duty log, and practice stock requests / transfers after the Sep 5–6 game). Warehouse logins created for Cassidy Cole and Shawn Harris (60000 + last name).

## 2026-10-02-grp-1
- **One open request per stand — Stock, Food and IT.** If a stand already has an open request of that type (not yet delivered / resolved), a second one is refused with who sent it and when. Checked live against the database at the moment of sending, so two phones can't both slip one through; only the last 18 hours count so an old row can't lock a stand. Other stands, and other request types, are unaffected. Once the request is delivered or resolved, the stand can send a new one.
- **Temp warehouse workers (walk-ins).** Warehouse Manager / Supervisor → Roster → **➕ Add temp warehouse worker**: search the name (or employee ID) in the ASU employee list, tap the person, confirm. They get a warehouse login with their real employee ID, sign in with **60000 + last name**, and are added to today's roster so they show in check-in and in Assign & Team.
- **Assign & Team is now by Group.** Six groups by stand number — 1 Gates & Inferno, 2 West 203–210, 3 West 211–221, 4 East 222–234, 5 300s, 6 400s. Tap a person → tap their group(s). **☑ Select several** lets you tick many people and put them all in a group with one tap. Top of the screen shows how many people are in each group. Individual stands are still available under "Need one single stand instead?". Coverage is still stored as plain stands, so request routing and "My Stands" work as before.
- **No verification or e-signature on Oct 2 and Oct 3.** A warehouse delivery is final when the worker taps Delivered — even for manager-planned transfers — and inventory is still logged. Other dates are unchanged (`WH_SKIP_VERIFY_DATES`).

## 2026-10-02-wh-1
- **Warehouse screens show "First Last".** Warehouse staff sign in with 60000 + last name as before, and the database keeps "Last, First", so nothing about sign-in or matching changed. What changed is how names are displayed on warehouse screens:
  - the check-in / My Team roster (search finds "eli qaw" as well as "qawhemp"), Assign & Team, and the "assign to" list in Create Transfer;
  - the deliveries list, All Transfers, Approvals, and the delivery / verify screen ("Delivered by Eli Qawhemp", "Verified by …", "Assigned to: … by …");
  - golf cart drivers, duty and flagged-cart lists;
  - warehouse alerts ("approved by Wanda Qawhmgr", "Delivered by …").
  Warehouse chat already did this. Stand, manager and supervisor screens are unchanged.

## 2026-10-02-inv-1
- **Stand Leads and Supervisors can sign in on a day they aren't scheduled.** They land on their most recent stand (or their next one if they've never worked). The home screen says "📅 Not scheduled today · last shift Sep 27". Regular workers still need today's schedule.
- **Premium gets the game-day card** concessions already had: event, date, gates, kickoff, meals and reminders (from Admin → Game Day Information). Tapping it opens the full details screen.
- **Admin → Upload inventory now matches the file to the app's stands before saving.**
  - **Matching:** exact name, a known rename, or the nearest stand (same number and same kind, e.g. "207 Sun Devil Burger & Tenders" → "207 Sun Devil Burgers & Tenders", "204P Fan Fuel Bev Market" → "204P Fan Fuel Beverage MKT").
  - **Family fill:** a stand the file doesn't cover gets the list of the same kind of stand — Beer Portables, Fan Fuel Beverage markets (incl. Mashgin/S4), Chick-fil-A, Stinger, Bahama Bucks, Bar S Sausage, Someburros, Game Day, Draft House, Sun Devil Burgers & Tenders, Pitchfork, Nacho, Venezia, Huss Hideout, Cold Beer Cheeseburgers, Gate Dogs. A P stand prefers a P stand, an M stand an M stand.
  - **Review first:** a match report (✅ exact · 🔎 nearest · 🧬 filled from same kind · ⚠️ no list · 📄 in file but not an app stand) shows before anything is replaced, and again after the upload.
  - **Order kept:** each stand keeps the file's item order (`sort_order`), plus Category / Vendor / SKU when the file has them. Count In / Count Out and the end-of-day report follow that order.
- **Fixed: inventory upload failed when On Hand, Restock or Exp Start was blank or missing.** The database rejects empty text in number columns ("Failed after 0 rows"). Blanks are now saved as empty.

## 2026-10-01-ui-2
- **Sign-in accepts a name that's mostly right.** The ID digits are still required. The name can now be:
  - a few letters off, scaled to its length: 1 for 4–5 letters, 2 for 6–8, 3 for 9+ ("bntley", "flenrd", "herandez", "vangamplr");
  - any 4+ letters from inside it ("entley");
  - the first name alone if it's unique.
  
  The closest match wins, so "qawhsupp" signs in Qawhsup, not Qawhemp. Two people with the same last name still get asked for the full name, and one or two letters alone are still rejected.
- **No more zooming while entering stock.** The page header now stops the phone from zooming into input boxes, and a style stops the double-tap zoom when tapping + / − quickly. This applies to every screen.
- **Group alerts only reach people signed in today.** These used to go to every active account in the group:
  - new stock request at a stand with no warehouse person assigned (all ~40 warehouse accounts);
  - new IT ticket (every tech);
  - food order with no runner (every runner and Food Manager);
  - warehouse sign-offs, "ready to verify", golf-cart flags (every warehouse leader);
  - late stock with nobody covering the stand (every warehouse manager);
  - late food (every Food Manager).
- **One alert per event.**
  - When the warehouse claims or delivers a stock request, the requester gets one alert. The stand's other Stand Lead(s) get one only if they didn't ask (before, the requester got both "Stock is on the way" and "Warehouse on the way").
  - Stand supervisors are no longer buzzed for every routine delivery or IT update; Stand Leads still are.
  - Titles: "🚚 Stock on the way · stand", "✅ Stock delivered · stand", "🔧 New IT ticket · stand", "📦 Ready to verify · stand".

## 2026-10-01-ui-1
- **Warehouse Manager / Supervisor home redesigned.** It now has:
  - **"Hi Will 👋"** greeting and role in place of the name card;
  - a slim alerts chip;
  - **Right Now** cut to 4 numbers: Waiting · On the way · Overdue · To verify;
  - **two big cards for the jobs that need a person** — ✅ Approvals (now also counts deliveries waiting for a signature, and opens the right list) and 📦 Deliveries. Each turns maroon when something is waiting;
  - every other tool in a compact 3-across **Tools** grid: Create Transfer, All Transfers, Assign & Team, My Team, Golf Cart, Stand Report, Requests.
  The "First game" explainer box is gone.
- **Warehouse employee home:** "Hi Eli 👋 · 1 stand waiting", deliveries first, then two small side-by-side buttons (📷 Quick Drop · 🛺 Golf Cart) instead of two full-width bars above the list. No explainer box. Leaders don't get the duplicate Golf Cart button (it's in Tools).
- **Food Runner:** the "My coverage" box is now one line ("📍 My stands · 2 stands · Show all"), and the "1️⃣ Get the food…" hint line is removed. The button says what to do.
- **Alerts banner everywhere** is a slim chip ("🔕 Alerts blocked · Fix ›"). The green "alerts ON" banner is gone.
- **Golf Cart and Stand Transfer Report panes:** their explanation boxes are now one short muted line.
- **Manager / Support Manager / Supervisor:** the duplicate **Stand Chat** button is removed. The floating 💬 Chat button does the same thing and shows the unread count. Nothing else on those screens changed.

## 2026-10-01-chat-4
- **Chat request buttons cut to 4: 💵 Refund · 😠 Customer complaint · 🏷️ Comp / price · 🆘 SOS**, under "NEED A SUPERVISOR FOR…". Anything else, people just type. The stand side's quick-message row ("Need a Supervisor at the stand", etc.) is gone.
- **Requests show as cards:** a colored header ("💵 REFUND REQUEST"), who asked and their role, 📍 the stand, the typed detail, and the status (⏳ Waiting for a reply → 🏃 Sue is on the way → ✅ Handled by Sue). Supervisors and Managers get **🏃 On my way** / **✅ Done** buttons right on the card, which reply to the person who asked. Replies show as "↩ Re: Refund request".
- **Chat layout:** received messages on the left with the sender's initials (colored by role), name and role; yours on the right; consecutive messages grouped; small times; a "Today" divider.
- **Warehouse Leaders group:** the member/alert box and alert line are gone. Every message needs a stand: "📍 Which stand? (required)" with a searchable list ("229" finds 229 Sun Devil Burger & Tenders). The stand shows as a tag on the message and in the alert ("🏭 Warehouse · 229 Sun Devil…").
- **My Team cards:** initials circle, name, role and shift, a status pill (Working / On break / Not arrived / Absent / Checked out) with a matching colored edge, "🟢 In 4:02 PM · ⏹ Out —", one large main button (✓ Check in / ⏹ Check out / ✓ Back from break), and smaller buttons for Absent, Break, Move and Feedback.

## 2026-10-01-alerts-2
- **Managers are only alerted for things that need a manager, and only on days they've signed in.** A new `on_duty` table records who opened the app each game day (it cleans itself up after 30 days). "Managers" in alerts now means managers signed in today, so a test on a weekday no longer buzzes every manager's phone.
  - **No longer alerts managers:**
    - every new stock request ("Stock request in your coverage");
    - every new IT ticket;
    - every new stock request to warehouse leaders when the stand already has an assigned warehouse person;
    - every late food order (that was all managers and admins);
    - golf-cart flags (warehouse leaders still get them);
    - every new food order to Food Managers when a runner already took it (they're alerted only when no runner covers the stand).
  - **Still alerts managers (on-duty ones):** a chat message sent to Managers, an unanswered request escalated to Managers, a refund at a stand with no supervisor, an inventory reminder for a stand with no lead or supervisor, and late orders for a manager's own coverage area.
  - **Refund alerts bug:** the alert looked up supervisors using a schedule column that doesn't exist, so it always alerted every manager. It now goes to the stand's Supervisor (same rules as chat, including Admin pins).
  - **Late-order alerts sent once:** each open manager, supervisor or warehouse phone used to send the same late-order alert. Now only one phone sends it.
  - **Clearer alert titles:** `⏰ LATE · Stock · 207…`, `⏰ LATE · Food · …`, `💵 REFUND · stand`, `🙋 REFUND · stand` (chat request), `💬 Message · stand`, `🏭 Warehouse Leaders`.
- **Chat:**
  - **Clearer "Send to":** the choices show the person ("🧭 Sue (Supervisor)", "👔 Mia (Manager)"), with a line under them saying exactly who will be alerted ("🔔 Only Sue Qasuper will get an alert", or "🔕 No manager has signed in today").
  - **Quick requests** for things only a Supervisor or Manager can do: 💵 Refund, ❌ Void / wrong order, 💰 Cash drop / change, 🏷️ Comp / price, 😠 Guest complaint, 🔑 Manager override, 🧹 Spill / cleanup, 🆘 Supervisor now. One tap sends a highlighted "🙋 REQUEST" to the Supervisor (or the Managers if there's none). If nobody answers in 3 minutes, a **⬆ No answer yet — send to Managers** button appears.
  - Supervisors and managers get a "✅ Done" quick reply; managers also get "Approved".
  - The "Manager" line in each stand shows who is on duty. The 14-day footer is gone.
- **🏭 Warehouse Leaders group chat** for Warehouse Managers and Warehouse Supervisors, opened from the floating 💬 button. It shows who is signed in (🟢), and a message alerts the other leaders who are signed in today. Stand managers don't see it.
- **My Team check in / check out.** Each person shows "🟢 In 4:02 PM · still here" or "· ⏹ Out 10:15 PM". The bare icons are now labelled buttons: ✓ Check in, ⏹ Check out, ☕ Break, ✓ Back from break, ↩ Back on shift, ✕ Absent, ↩ Undo absent, ↔ Move, ⭐ Feedback. Check out is pre-filled with "End of shift", so it's one tap and OK.

## 2026-09-30-chat-3
- **Admin → "💬 Chat — who answers each stand".** Every stand at every venue is listed with who answers it today: ⭐ Stand Lead, 🧭 Supervisor, 👔 Manager.
  - **Automatic by default**, worked out from the schedule: the stand's lead, or the lead scheduled at its area such as "West Portables"; the supervisor scheduled at the stand or its area; all managers. A Stand Lead given multi-stand coverage in "Temporary Stand Lead → Multi-Stand Coverage" also counts as lead for those stands.
  - **Pin a person:** tap a stand to pick a Stand Lead (today's scheduled Stand Leads), Supervisor (today's scheduled supervisors) or Manager, or leave it "Automatic". "Use for every stand in this area" applies the pick to the whole area. A pinned person replaces the automatic people for that level, so only they get that stand's messages. A pin on one stand beats a pin on its area. "📌 set by Admin" shows in the stand's chat.
  - **Pinned Stand Leads:** a lead pinned to other stands gets those stands in their chat list. A worker pinned as Stand Lead gets chat as a lead.
  - **Storage:** pins are saved in `game_day_assignments` (team `stand_lead`, or `support` with role supervisor/manager). Managers placed on areas in the Coverage Plan now count as that stand's Manager, not its Supervisor. No database change.

## 2026-09-30-chat-2
- **"Who has alerts on" is Admin only.** It's gone from the Manager, Support Manager and Supervisor screens, and the screen itself refuses anyone but Admin.
- **Chat follows the chain of command.** There is still one conversation per stand per game day, so the stand name is always the thread title and leads every alert ("💬 205P Bar S Sausage"). Four levels:
  - **Stand crew:** people running a portable with no Stand Lead there, and NPO members.
  - **Stand Lead:** the stand's lead or NPO Lead, or the lead scheduled at an area like "West Portables", who covers every stand in that area.
  - **Supervisor:** coverage, scheduled at the stand, or scheduled at its area.
  - **Manager:** Managers and Admin.
- **One level gets each alert.** Every message has a **TO** choice: crew → Stand Lead / Supervisor; Stand Lead → crew / Supervisor / Manager; Supervisor → crew / Stand Lead / Manager; Manager → any. Only the chosen level is alerted (one lead over 5–6 portables gets only their portables' messages). The default is the next level, and replies go back to whoever wrote last. If nobody is on at the chosen level, the message moves up one level and the sender is told.
- **Who is on this stand:** each conversation shows the crew, Stand Lead (and their area) and Supervisor for that stand. Every bubble shows who sent it and who it was for ("Pam Qaport · Stand crew → Stand Lead").
- **Lists:**
  - A lead over several portables gets a list of their stands, with 🔴 New for you on top.
  - Supervisors and Managers see today's conversations plus "Message any stand".
  - Unread counts only include messages sent to your level.
- **Floating 💬 Chat button:**
  - Now shows for crew, leads, supervisors and managers. The Manager home no longer hides it, and it's hidden on the chat screen itself.
  - The unread count pulses.
  - A new message while the app is open shows a banner naming the stand, and tapping it opens that conversation.
  - Opening the app runs a check straight away.
- Names show as "First Last".
- DB: `stand_chat.sender_level` and `stand_chat.to_level` added (migration `stand_chat_levels`, optional columns — older builds keep working).

## 2026-09-30-team-2
- **Every stand at every venue** in Chat → "Message a stand" and in Assign & Team: all Mountain America stands, plus DFA 111/143/191 and Sun Devil Soccer Stadium, grouped by venue (DFA Warehouse and inactive stands are left out). Before, both lists only showed stands on today's schedule. In Chat, stands with a lead on today are listed first and marked "lead on today".
- **DFA and Soccer requests reach the right warehouse person.** Stock-request routing only looked at assignments saved under the stand's own venue, but Assign & Team saves everything on one row, so a DFA stand assigned in Assign & Team never routed. Routing now checks every venue and compares stand names consistently.
- Warehouse coverage uses the game day, not the calendar day, so assignments keep working after midnight.

## 2026-09-30-team-1
- **Sign-in forgives sloppy names.** The ID digits are still required, but the name only has to be recognisably the person: any capitals or spacing, accents, "First Last" or "Last, First", the first 3+ letters of the last name ("Bent", "Gaona"), one word of a two-word last name ("Cazares", "Gampler"), one typo ("Bently"), or the first name alone when that's the only match. One or two letters are still rejected, and if two people match it asks for the full last name. This covers workers, warehouse (60000), managers (90000), premium (70000) and food staff.
- **Warehouse Supervisor has every Warehouse Manager power** and still shows **WAREHOUSE SUPERVISOR** in the header. Two leftover manager-only checks were fixed: revoking or restoring golf-cart drivers and uploading the warehouse roster (the button was showing, but the action said "Not authorized").
- **Assign & Team rebuilt for a big crew.**
  - Top row: No stands / Assigned / Working today.
  - A search box, then everyone as a card, grouped as "Working today — no stands yet" first, then assigned. People not on today's roster are tucked behind a button.
  - Tapping a person opens their areas and stands right under their card; area chips show how many people already cover that area.
  - **📋 Copy last game's plan** gives everyone the same areas and stands as the last game in one tap.
- **Every stadium stand is listed** in Assign & Team. It used to list only stands on today's schedule, so a small schedule showed 2 stands.
- Create Transfer → Assign to: people on today's roster are listed first.

## 2026-09-30-food-2
- **Food orders now run by themselves, like the warehouse.** The Food Manager gives each runner their stands once, and every order from those stands goes straight to that runner. The manager doesn't have to press anything per order.
  - **Food Manager** has two tabs: **🍽️ Orders** and **👥 Assign Runners**.
    - Orders is watch-only. Right Now shows *No runner / Waiting / On the way / Late / Delivered*, and tapping a number filters the list.
    - The list is grouped into 🔴 No runner — pick one, ⚠️ Slow (a runner hasn't left after 10 min), ⏳ Waiting for the runner, and 🏃 On the way.
    - The only action is **↔ Change runner**. The old runner gets an "Order moved" alert, the new one gets the order.
    - The Start cooking / Food ready buttons are gone.
  - **Assign Runners** lists every runner with their stands (or "No stands yet"). Tap one to edit their areas or stands, **Save stands**, or **Take this runner off all stands**.
  - **Food Runner** opens on **My Jobs**. Each order has one button at a time: **🏃 On my way** (the stand is told), then **✅ Delivered to Stand** (the stand is told and the manager sees it under Delivered). Runners no longer wait for the manager to mark food ready. The runner stats box is gone; the tab counts show the same thing.
  - The food screens only show orders from the current game (last 18 h). Seven orders left open since the Sept 6 game no longer clutter the list.

## 2026-09-30-food-1
- **Food Manager screen redesigned — one clean list, nothing in the way.** Removed the profile card, the single "Orders" tab bar, the coverage banner and the long runner explainers.
  - **Right Now** strip at the top: Need runner / To cook / Ready / On the way / Late. Tap a number to show only those orders; tap it again (or "show all") to see everything. **👥 Runner Areas** sits next to it.
  - Orders are grouped in the order the manager acts on them: 🔴 Needs a runner → 👨‍🍳 To cook → ✅ Ready for pickup → 🏃 On the way.
  - Each card shows the stand, time left (red when late), items, the runner and status, and **one** button ("👨‍🍳 Start cooking" or "✅ Food ready — tell the runner"). The runner dropdown is hidden behind "Change runner" and only opens by itself when nobody is assigned.
- Food Runner screen unchanged apart from the shorter coverage card.

## 2026-09-30-alerts-1
- **Game-day alerts screen.** Phones only show the "Allow notifications" prompt after a real tap — the old automatic request 1.5 s after sign-in was ignored or silently blocked by iPhone and newer Android Chrome. After sign-in, leaders, supervisors, warehouse, food, IT and managers (not regular workers) now get one screen per day until alerts are on:
  - not asked yet → one big **🔔 Turn on alerts** button (a real tap, so the phone's Allow prompt appears);
  - blocked → step-by-step unblock instructions for iPhone / Android / computer, then "check again";
  - iPhone in Safari → **Add to Home Screen** steps (iPhone only delivers alerts to the Home Screen app);
  - on → **📲 Send me a test alert** to prove it end to end.
  The 🔕 bell and every "Notifications blocked" banner now open the same screen.
- **"Who has alerts on"** for Managers and Supervisors: today's Stand Leads, NPO Leads, people running portable stands, supervisors, warehouse, food, IT and managers, with ❌ / ✅ from `push_subscriptions`, so someone can walk over and fix it before gates open.
- **Supervisors scheduled at an area** ("West Portables") now start on a real stand in that area, with "Your area: West Portables (14 stands). Pick the stand you are at." The area's stands also count as their My Stands (Stand Status, chat).
- **IT tells the stand:** the Stand Lead / NPO Lead / people running the stand get "🔧 IT is on the way" when a tech claims the ticket and "✅ IT issue fixed" when it's resolved.
- Long overdue times read in hours ("3h 21m overdue" instead of "201m").

## 2026-09-30-warehouse-2
- **Warehouse Supervisor now has the Warehouse Manager's full access** and the same home screen: Right Now strip, Approvals, Deliveries, All Transfers, Create Transfer, Assign & Team, My Team, Golf Cart (driver approvals + "needs review" + Mark repaired), Stand Transfer Report, roster upload, and request history.
- **Sign-off is one step: "Verify & approve".** Any leader who could sign could also approve right after, so the second tap added no second person. The old separate Approve button still works for anything already verified. A leader may sign off their own delivery; the screen says so and every other leader gets a push ("… signed off their own delivery"). Every sign-off notifies the other leaders.
- **Golf cart: "🔧 Report a cart problem"** on the key board for every warehouse role (employee, supervisor, manager — same buttons). Pick the cart, say what's wrong; an available cart goes out of service at once, managers and supervisors get a push, and it appears under "needs review" until a leader taps "Mark repaired & back in service".
- **NPO Group Sign-in is a full-size button** right under the main Sign in (was a small text link at the bottom).
- Warehouse refresh back to every **10 s** (the shared download from warehouse-1 keeps it at 12 requests/min, down from 18).

## 2026-09-30-warehouse-1
Warehouse Manager / Supervisor / Employee — faster, simpler screens.
- **Less than half the network traffic.** Each warehouse phone made 18 requests a minute (up to 150 transfers downloaded twice every 10 s, plus a separate stock-request query for the manager list). Now one shared download per refresh (`whOpenTransfers`, cleared on any write so lists never go stale), only the list on screen is rebuilt, refresh every 15 s, and no refresh while the phone is locked: **8 requests a minute** for all three roles.
- **"Right now" strip** on Manager and Supervisor home: Waiting · On the way · Overdue · To verify · To approve (+ Unassigned for the manager). Each number opens the right list. Built from data already loaded — no extra requests.
- **Supervisor home:** *Deliveries* (the same stand-by-stand list employees use, all stands, delivery work only) and *Sign-offs* (only what waits on their signature/approval) replace the old Transfers / Requests tiles, which showed the same work twice. Request history and "new request for a stand" are one tap below. Tiles show live counts ("1 to sign", "2 requested · 1 transfer").
- **Manager home:** tiles in order of use — Approvals (turns red when something waits), All Transfers ("1 to sign" etc.), Create Transfer, Assign & Team, My Team, Golf Cart, Stand Transfer Report. The All Transfers list takes today's stand requests from data already loaded instead of a second query.
- **Employee cards** show what to bring (the requested items) and an **ASSIGNED TO YOU** tag on transfers the manager assigned to them; assigned work sorts to the top. Finished stands leave the list immediately.
- Leaders' "Deliveries" list no longer includes finished or waiting-for-signature transfers.
- First-game tips updated to the new tiles; header shows "Auto-refresh 15s".

## 2026-09-30-qa-fixes-1
Fixes from the simulated game-day QA run (report: "Stadium Ops Game-Day QA Report").
- **Stock requests save on the first try again, with their ETA.** The `client_uuid` unique indexes were *partial* (`WHERE client_uuid IS NOT NULL`), which Postgres/PostgREST cannot use for `on_conflict`, so every stock request failed twice and only saved through a fallback that fired because the regex `/eta/` matched the word "d**eta**ils" in the error JSON — and that fallback stripped `eta_deadline`/`eta_minutes`. Migration `qa_fixes_client_uuid_active_sessions_roster_phone` replaces them with plain unique constraints on `stock_requests`, `kitchen_requests`, `transfers` and `stock_ledger` (NULLs still allowed). Fallbacks now test `sbErrText(r)` (the error's message/details/hint) instead of the raw response body. Food requests and ledger writes now upsert on `client_uuid`, so a weak-WiFi retry returns the row already saved instead of a duplicate.
- **"Already being counted by X" warning works for the first time.** `active_sessions` had row security on with no policy, so every read and write was refused silently (0 rows ever). Added the same open policy the other tables use.
- **Warehouse roster phone numbers removed.** They were never shown in the app but were readable with the public key. Existing numbers cleared, uploads no longer store them, row security turned on.
- **Login is stricter.**
  - Workers must type their full last name (letters only compared, so "Van Gampler" / "vangampler" both work); it used to accept any prefix — ID + one letter signed in.
  - Only today's schedule (or last night's game before 6 AM) can sign in. It used to fall back to the person's most recent schedule, so someone not working today landed on an old stand.
  - Warehouse (60000), Premium (70000), Manager/Support Manager and Food last-name logins no longer accept the first 3 letters of a last name.
- **Stands without a Stand Lead are covered.**
  - Inventory lock: at portable stands (and temporary / NPO self-access), whoever leaves **last** must finish Count Out; earlier leavers see "N others still working here — whoever leaves last must finish Count Out".
  - Stand Chat is open to anyone running a stand with lead tools (shown as "Stand staff").
  - Inventory Tracker / reminders / chat pushes now include the people running stands with no Stand Lead; a reminder that would reach nobody goes to managers. Tracker label: "No Stand Lead — Supervisor responsible".

## 2026-09-30-inventory-chat-1
- **Stand Leads can't leave the stand until inventory is done.** "Leave this stand" for a Stand Lead or NPO Lead is locked until that stand's **Count In and Count Out** are both submitted today; the message offers a button straight into the missing count. Regular workers, students, bartenders with temporary lead access and NPO members are not affected. Stands with no stand sheet are never locked. Pay clock-out is still the Kronos clock — this is the "done at my stand" step.
  - **Override:** a Supervisor or Manager can still clock a lead out (sick, emergency) after a warning; the attendance note records `[INVENTORY OVERRIDE — missing …]` under their name. A Stand Lead cannot clock out another Stand Lead while inventory is missing.
  - If the app can't reach the server, the lead can still leave after a warning — the Manager tracker shows the gap.
- **Inventory Tracker** (Manager + Supervisor home): Count In X/Y and Count Out X/Y for today's stands, "Missing Count Out / Missing Count In / All" filters, the Stand Lead / NPO Lead name per stand, **🔔 Remind** per stand and **Remind every stand shown** (push to the leads and the stand's Supervisors), a shortcut to open the missing count, and a list of lead overrides.
- **Stand Chat** replaces phone calls between Stand Leads / NPO Leads and Supervisors. One conversation per stand per game day. The stand side sends to the Supervisors assigned to that stand (Admin Coverage + scheduled supervisors); if none, to Managers. Managers see and reply to every stand, and can download a day's chat as CSV. Push notification on every message, unread badge on the floating button, quick-message buttons, messages checked every 5 s only while a conversation is open (no Realtime connections). Messages delete automatically after 14 days (pg_cron job). The floating 📞 button becomes 💬 Chat for these roles; emergency numbers stay inside it. Everyone else keeps 📞 Contacts.
- DB: new table `stand_chat`, view `stand_sheet_stands`, cron job `stand_chat_cleanup_14d` (migration `stand_chat_and_inventory_tracker`).

## 2026-09-29-food-stands-1
- **Food Manager → Runner Areas now also works by individual stand.** Pick whole areas (tap again to remove all of them), or tap single stands using the new filter box. Area buttons light up only when every stand in the area is selected; a "N selected" count shows the total. "Today's Food coverage" lists full areas plus any extra individual stands. Data is unchanged (`kitchen_runner_assignments.stands`), so existing assignments load as-is.

## 2026-09-29-cart-questions-1
- **Golf cart safety questions, rebuilt to the managers' actual rule.** Every take and every return is now checked with real questions, answered one by one (OK or Issue) — no all-good shortcut buttons (I had added two by mistake, "✓ All good" and "Mark all 12 OK"; both removed):
  - **First person on a cart each day, taking it:** the full **12 questions** (unchanged).
  - **Every later person taking that same cart that day:** **4 questions** — Brakes work · Tires & steering good · No new damage or fluid leaks · Lights, horn & seatbelt work.
  - **Returning a key (everyone):** the same **4 questions**, required. "Return Key N" opens them; the button stays until all 4 are answered, and a description is required if anything is an Issue.
  - Any Issue (at take or return) takes the cart out of service, logs it for the Manager's "needs review" list (cleared with "Mark repaired & back in service") and notifies managers. At pick-up the key is not handed over.
- Every check is recorded (who, when, each answer, type: full / quick / return). Only a clean **full** inspection counts as "first use done" for the day — quick and return records don't, so the first driver of the day always gets the 12.
- The key board says "First use today · 12 questions" or "✓ Inspected today · 4 questions". After taking or returning a key you're sent straight back to your home screen with a notice.
- Tested end to end in a headless browser (18 checks).

## 2026-09-29-cart-return-ui-1
Found by the user testing the previous golf cart build on a phone.
- **"Check out" is gone from the golf cart flow — it read like attendance's Check out.** The cart now says **take** and **return**: "✓ All good — take Key 1", "Submit inspection & take the key", "🟡 You have this — tap to return", "🔴 In use", "Key 1 is yours — collect it from your Manager or the Warehouse Manager".
- **The return buttons now look and work like buttons.** They were outlined/notice-style (read as text, and the options appeared off-screen below the keys, so tapping "Return Key" seemed to do nothing). The return block now sits **above** the keys with solid colored buttons: 🔑 Return Key N (red), ✓ No problems — return key (green), ⚠️ Report an issue (orange), and it scrolls the options into view.
- **Tapping the tile of the key you're holding now starts the return** (it looked tappable but did nothing). Other people's keys say "In use" and are visibly not tappable.
- **Returning always asks first**, with "return" wording (not "drop key"): "Return Key N? — Hand the key back to your Manager or the Warehouse Manager. [Not yet] [Yes, return key]"; reporting an issue asks "Report the issue and return Key N?". After it goes through you're taken back to your home screen with a "✅ Key N returned — thank you!" notice.
- **The full first-of-the-day inspection is no longer 12 separate taps:** a green **✓ Mark all 12 OK** button at the top ticks everything, then tap Issue on anything that isn't right.
- Tested in a headless browser (18 new checks + the earlier 17 + 14 + 8, all passing).

## 2026-09-29-cart-no-hold-1
- **Golf cart: nobody is held on the cart page anymore, per direct request — drivers have warehouse work to do.** Checking out a key (from either the quick check or the full inspection) now sends the person straight back to their own home screen (the warehouse page for warehouse staff) the instant the key is checked out. The "collect your key from your Manager or the Warehouse Manager" reminder stays up for 8 seconds as a notice on the home screen instead of a separate confirmation page. (It used to show a confirmation page for ~3.5 s first.) Returning a key already went straight back and still does. Only a reported problem keeps you on the key board, since you then need to pick a different cart.

## 2026-09-29-cart-quick-check-1
- **Golf cart: every pick-up now gets checked, without a big form, per the managers' request.** A cart can be fine at 8am and broken by 2pm, so once-a-day wasn't enough — but making everyone do 12 items every time means nobody does it properly. Now: the **first driver on a cart each day** does the full 12-item inspection (unchanged); **every driver after that** gets a **quick check** — the cart number, who returned it last and when, three chips (🛑 Brakes · 🛞 Tires & steering · 🔧 No damage or leaks), one big **✓ All good — check out** button and a red **⚠️ Something's wrong**. "Something's wrong" asks what (tap Brakes / Tires-steering / Damage-leaks / Other) and requires a description.
- **Reporting a problem now really takes the cart out of service.** A quick-check issue, and a failed full inspection, mark the key **out of service** and log it in the Manager's "needs review" list, so the Manager can clear it with **Mark repaired & back in service**. (Before, a failed full inspection only blocked the cart for the rest of the day with no way to clear it.) Managers are notified.
- **Every pick-up is recorded** (who, when, all-good or issue) in the same inspections table. The key board says "✓ Inspected today · 5-sec check" or "First use today · full inspection".
- **Returning a key is one tap:** "No issues — drop key, done" no longer asks a second confirm; reporting an issue still asks first. Returns already ask "any issues?", so the driver who just used the cart is the second safety net.
- Tested in a headless browser: first use → full form; later driver → quick check; All good → recorded + key checked out; Something's wrong → blocked until something is picked and described, then flags the cart and logs it for review; key-board badges; one-tap return.

## 2026-09-29-wh-checkin-checkout-1
- **Warehouse My Team (Supervisor + Manager) now has real Check in and Check out, not present/absent, per direct correction.** Each person has two labeled buttons — **✓ Check in** and **⏹ Check out** — plus ⭐ feedback, instead of the bare ✓ / ✕ icons. The row shows the actual times in Phoenix time: "Checked in 8:05 AM", then "Checked out 1:00 PM · in 8:10 AM", with the scheduled shift on its own line. Check out is greyed until the person is checked in (and tapping it early says to check them in first); checking in again after a check-out starts a new session. The counter reads "N checked in · N checked out · N scheduled". The ✕ Absent button is gone. Tested with sample attendance data.

## 2026-09-29-wh-audit-cart-dialogs-1
Found by a full warehouse-department recheck (code audit + live database checks + a headless-browser smoke test of the new code, 14 checks passing).
- **Golf cart: popups fixed.** The dark native browser popups ("asu-aramark.netlify.app says…") are replaced with the app's own readable dialog. Inspection is now one action — the safety acknowledgement is printed above the button and **"Submit inspection & check out"** does both, so there is no second popup sitting on top of a "Saving…" button. The Comments box is bigger (16px text, solid border), scrolls itself into view when tapped, and turns red and jumps into view the moment any item is marked Issue. Flagged-cart and return popups are readable too.
- **Golf cart: automatic trip home.** After a key is checked out or returned, the app takes the person to their own home screen once, by itself (checkout shows the confirmation for ~3.5 s first). The button is still there ("Back to home now") but nobody has to keep tapping.
- **Golf cart rules, confirmed from the code:** the pre-use inspection is once per cart per day (later drivers that day just confirm); the license/policy verification is once per driver per season.
- **Real bug: Manager could not assign a transfer to the Supervisor at all.** The Assign-to picker reads `warehouse_employee_directory`, a view that only listed `warehouse_employee`. The view now includes `warehouse_supervisor` (picker labels them "(Supervisor)").
- **Real bug: push notifications never re-linked a phone to a new login.** A device's subscription was only saved the moment permission was first granted, under whoever was logged in then. Live data: the active Warehouse Manager, the Warehouse Supervisor and every current warehouse login had zero subscriptions. Every login now re-links the device to the person signed in (`syncPushSubscriptionIdentity`). People must open the app once after this deploy for it to take effect.
- **Supervisor transfers, no longer one mixed list:** the Transfers list now groups by what needs *you*: "Needs your signature", "Assigned to you — deliver these", "Signed — ready for your approval", then everything else. The tile says the same in words ("1 to sign · 1 for you · 1 to approve").
- **Separation of duties:** a Supervisor can no longer sign off or approve a delivery he made himself (he could deliver, verify and approve his own transfer with nobody else looking). Those go to the Warehouse Manager; the "ready to verify" alert skips him and falls back to the Manager. Manager's one-tap self-handled shortcut is unchanged.
- **Notification gaps closed:** a new stock request now also alerts the Supervisor and Warehouse Manager when the stand has coverage (before, only the routed people heard); "signed — ready for approval" now also alerts Supervisors, not just Managers.
- **Pane switching hardened:** opening any warehouse tile no longer depends on a hidden tab element existing (that dependency caused the wrong pane to show under "My Team" and "Golf Cart" titles).
- Supervisor's My Team always reads today's date fresh (a phone left open overnight no longer shows yesterday). "Send back" now uses a readable in-app text box instead of the native prompt, and is gated in the function itself; feedback save and two confirm popups (remove item, confirm transfer received) use the readable dialog.

## 2026-09-29-myteam-date-fix-cart-id-1
- **Real bug fix, found by screenshot: the scheduled shift time was getting silently cut off ("Scheduled 08:00 AM–...")** — the status and schedule text were sharing one `.prem-row-meta` line, and that class is nowrap+ellipsis everywhere else in the app. Split onto two separate lines so neither truncates.
- **Real change, per direct correction: Supervisor's My Team no longer has a date picker at all — always today, no way to accidentally land on the wrong day.** Manager keeps the date picker unchanged (useful for prepping a future day's roster ahead of time). Today is still resolved via `localISODate()`, which already correctly uses America/Phoenix rather than the browser's own timezone or raw UTC.
- **Real, structural discovery while setting up test data for Golf Cart: a warehouse person's daily roster CSV "ID" and their actual login ID (`staff_accounts.employee_id`) are two completely different numbers in this org's data.** Confirmed directly: Bentley, Flenard's roster CSV ID is `32278100`; his real staff login ID is `87360000`. The Golf Cart driver-approval form asks for "Employee ID (last 5 digits)" — if a Manager reads that ID off the daily roster export instead of the person's actual login ID, the approval silently never matches when that person tries to check out a key (found exactly this: a leftover driver record used the roster ID and could never have worked). Fixed for this test case (activated the correct login-ID record, removed the incorrect roster-ID one) — worth deciding whether the driver-approval form should say "the ID they log into the app with" more explicitly, since roster ID and login ID being different numbers isn't obvious at a glance.

## 2026-09-29-sup-cart-simplify-1
- **Real simplification, per direct correction: Supervisor's Golf Cart access stripped down to exactly what he needs.** He's an approved driver like anyone else on the list — not an admin over it. His tile now goes straight to the checkout/return-a-key screen; the driver list, "Cart Duty — Today," self-service request, and flagged-cart review are all gone from his side, Manager-only. Removed the now-dead self-service functions (`whCartSelfServiceRender`, `whSupSelfApproveCart`) and simplified `adminLoadDrivers`/`adminToggleDriver`/`whBuildCartPane` back to a single Manager-only path instead of branching per role.

## 2026-09-29-sup-cart-checkout-transfer-fix-1
- **Real gap fixed, per direct question: "if Warehouse Supervisor wants to use the golf cart himself, how does he?" — he couldn't.** Supervisor's Golf Cart tile only ever opened the monitor/admin pane (driver list, cart duty, self-approve his own driver record) — the actual physical key checkout screen only had an entry point on Employee's own delivery screen. Added the same "Check out / return a key yourself" button to Supervisor's (and Manager's) Golf Cart pane — same destination, same existing approved-driver gate, so anyone not on the list still gets blocked there exactly as before.
- **Real gap fixed, per direct question: "if Manager assigns a transfer to Supervisor, how does he check and complete it?"** He could already tap into it and complete the whole thing — that part worked — but the row just showed a plain "✓ Assigned to you" text label with no visible way to act, easy to read as "someone else is handling this." Still-in-progress rows assigned to you now show an actual "▶ Continue delivery" button.
- **Real inconsistency found while checking that: the list-view "✅ Approve" button (`whConfirmTask`) was never updated when Supervisor got final-approval authority — it was still Manager-only, and the function itself had zero role check at all**, unlike `whFinalApprove()` (the transfer-detail screen's identical action), which got both the access change and the gate. Fixed to match: Supervisor can approve from either screen now, both are gated in the function itself, and the Manager gets the same "approved without you" notification either way.
- **Removed Stand Transfer Report from Supervisor, per direct correction — Manager only, no exceptions.** (Previously reasoned as low-risk since it's read-only; overridden by direct instruction.)

## 2026-09-29-myteam-tab-fix-mgr-only-upload-1
- **Real bug fix, found by a live screenshot: tapping "My Team" showed the Requests screen underneath a "My Team" title.** `whMgrOpenPane('roster')` looks up a hidden tab-bar element (`wh-tab-`+mode) to hand off to `whMode()`, the function that actually switches which pane is visible — Inventory and Golf Cart both had one of these (hidden, tile-only access), but My Team never got one when it was added. That silently skipped the whMode() call entirely, so the title bar updated correctly but the pane content stayed whatever was open before — Requests, in the reported case. Added the missing `wh-tab-roster` element; opening My Team now actually shows My Team.
- **Real change, per direct request: Supervisor's My Team no longer has an upload card at all — upload is Manager (and Admin, from its own screen) only.** Supervisor still gets the full check-in/absent/feedback list, just no way to upload or replace the roster CSV. The upload function itself checks this now too, not just the missing button.

## 2026-09-29-sup-final-approval-1
- **Real change, per direct request: a verified transfer used to sit stuck waiting for final approval whenever the Warehouse Manager wasn't around to do it — no toggle, no away-state, just give Supervisor the authority to finish it themself.** Supervisor now sees the same "✅ Approve" step Manager always had, once sign-off is done — and the Warehouse Manager gets a push notification every time Supervisor completes one without him ("Supervisor approved a transfer — [name] approved [stand] without you"), so he stays aware even for approvals he didn't personally make. Manager's own approval is unchanged and silent (no need to notify himself).
- **Notification pipeline checked, not just assumed working:** the `send-push` edge function is deployed and active, with a real CORS fix already in its history (documented in its own source — the reason nothing worked from inside the app while a manual curl test worked fine). 54 of 71 staff-tier accounts (Manager/Warehouse/Food/IT/Admin — not the 400+ regular workers, who don't use push) currently hold a live push subscription, and dead subscriptions clean themselves up automatically on every send. Could not pull today's actual delivery success/failure logs from this session (log query backend errored) — that still needs a live phone test to confirm real-time delivery, not just that the pipe itself is correctly built.

## 2026-09-29-wh-myteam-permission-gates-1
- **Real fix, found auditing the last two builds' new functions against this app's own hard-won rule ("hiding a button isn't the same as blocking the action"):** `adminToggleDriver` (approve/revoke a cart driver), `whSupSelfApproveCart` (Supervisor's self-service cart request), `whRosterCheckIn`/`whRosterMarkAbsent` (My Team check-in), and `adminUploadWarehouseRoster` all had zero role check in the function itself — only the button calling them was hidden from the wrong role. Any signed-in warehouse session could have called them directly (e.g. from devtools) regardless of role, the same class of gap `whFinalApprove` had before it was fixed. All five now check the caller's actual role before doing anything: Warehouse Employee is locked out of all of them; Supervisor can toggle only their own cart-driver record, never someone else's; Manager/plain Admin keep full authority.

## 2026-09-29-wh-myteam-rename-admin-upload-1
- **Real fix, per direct report: "I'm not seeing Warehouse Supervisor's My Team — no one" — it existed, it just wasn't called that.** The tile shipped last build as "Warehouse Roster"; renamed to "My Team" everywhere (tile label, pane title) to match Stand Lead/Supervisor's own screen naming, and moved up to sit right after Requests (Supervisor) / All Transfers (Manager) instead of at the end of the grid — same "near the top, not buried" spot every other role's own team screen gets.
- **Real feature, per direct request: each person's row now shows "Scheduled 08:00 AM–04:00 PM"** straight from the uploaded roster's Start Time/End Time columns, next to their check-in status — the whole reason Manager/Supervisor need this screen is to know who's actually supposed to be there and when, not just a name list.
- **New: Admin can also upload the warehouse roster CSV**, per direct request — same upload, same `warehouse_roster` table, new card on the Admin screen (next to the existing ReadyOn schedule upload) so it's not only reachable from inside Warehouse Manager/Supervisor's own screen.
- Confirmed already correct, no change needed: Warehouse Manager already had the exact same upload/check-in access as Supervisor — same shared pane, nothing Supervisor-only about it.

## 2026-09-29-wh-roster-cart-monitor-1
- **New: Warehouse Roster check-in/out, per direct request.** With 400+ warehouse staff, Supervisor/Manager can't clock people in one at a time by hunting down individual employee IDs. New "👥 Warehouse Roster" tile (Manager + Supervisor) uploads the daily warehouse roster CSV export (same "Date: MM/DD/YYYY / Department: Warehouse" format used for scheduling) into a new `warehouse_roster` table, scoped strictly to warehouse staff for that date — never the full building roster. Uploading again for the same date replaces it, it never piles on top. The check-in list itself is the same "leader checks their own people in, not self-report" pattern as My Team/Team Control: instant ✓ check-in / ✕ mark-absent per person, a progress count, search by name, and inline ⭐ feedback — reusing the existing `attendance` and `worker_feedback` tables, no new ones needed for that part.
- **Golf Cart access split, per direct correction: Supervisor was given the exact same approve/revoke authority as Manager — that was wrong.** Supervisor's cart pane is now monitor-only: sees the full driver list and who currently holds a key, but can't approve or revoke anyone else's access. The one exception is their own record — Supervisor can request and self-approve their own cart access (and give it up again), with the Warehouse Manager notified either way so nobody's driving without the Manager knowing. Manager keeps full authority over every driver, unchanged, plus everything Supervisor now has.
- Confirmed already correct, no change needed: Golf Cart checkout already blocks anyone not on the approved-driver list (`cart_drivers`) from actually using a key — the gate was already in the checkout flow itself (`gc-blocked-section`), not just the button that opens it.
- Confirmed already correct, no change needed: the Supervisor's name shown under a stand's delivery screen ("Bentley, Flenard" style) is just "who's currently operating this screen," not an assignee or e-sign field — reported as looking wrong mid-testing, traced to `ts-sub.textContent` showing the logged-in user's own name, same as it does for every role doing a delivery.
- Real, latent gap fixed in passing: opening the Golf Cart pane never actually loaded the flagged-returns list or today's Cart Duty log — only a driver-approval action did, after the fact. Both now load the moment the pane opens, like every other pane in this app already does.

## 2026-09-29-zonestands-coverage-fix-1
- **Real, live bug found by a full-codebase audit for the exact "two disconnected structures, one real-world fact" pattern that had already caused three other incidents this app (warehouse coverage tables, requests/transfers, back-button vs. swipe gesture).** `getMyZoneStandsCached()` — which powers the "My Stands vs. All Stands" toggle on the Stand Status and Transfer Record screens (Manager/Supervisor) — still read only the legacy `zone_assignments` table. Nothing writes to that table anymore (its admin form was removed when Assign & Team's unified coverage tool replaced it), so the toggle had been silently, permanently hidden for every Manager/Supervisor since that removal — even people with a real coverage assignment set through the current Admin Coverage tool had no way to see it, and no one would know unless they specifically went looking for a toggle that's supposed to be there.
- Fixed the same way the equivalent warehouse-side bug was already fixed: now checks `game_day_assignments` (team `support`, the key Admin Coverage's "Support / Managers" option writes) first, falling back to the legacy table only if nothing was ever migrated there. No behavior change for anyone without a coverage assignment — the toggle still stays hidden exactly as before.
- Full audit also re-verified the three previously-fixed instances of this pattern are still correctly fixed (warehouse coverage, Requests/Transfers merge for both Manager and Supervisor, the `BACK_MAP` typo) — no regressions found. One additional item flagged but left as-is: Golf Cart has no entry point on the Manager's own dashboard (`mgr-carts`), but unlike the original Golf Cart incident this is a clearly self-documented deliberate omission, not a silent orphan — worth a decision, not an automatic fix.

## 2026-09-29-cart-icon-duty-audit-1
- **Real bug fix:** every Golf Cart icon was 🛺 (auto rickshaw/tuk-tuk), not a golf cart. Replaced everywhere with the app's own existing custom golf-cart SVG icon (was already defined, just underused), or ⛳ where only plain text is possible (e.g. the pane back-bar title).
- **New: Cart Duty — Today**, per direct request. Warehouse Supervisor/Manager mark each approved driver in/out of cart duty themselves — same pattern as My Team's attendance (a Stand Lead/Supervisor marks their workers; workers don't self-report) — not a self-service action by the employee. Deliberately today-only, no date picker, so it can't become a retroactive record edited after the fact. Separate from the physical key checkout/return flow, which stays self-service for whoever's actually driving.
- **Access audit, grounded in real data where the data actually supports it:** checked actual transfer/assignment history in the live database — found only 1-2 real records exist total, nowhere near enough to learn real behavioral patterns from yet. Instead did a full structural audit of every place Manager/Supervisor permissions diverge in code. Confirmed the final-approval gate (Manager-only after Supervisor's own verify) is a deliberate, already-correct two-step accountability chain — left unchanged. Extended Stand Transfer Report (a pure read/export report, no approval authority) to Supervisor, same as Golf Cart — no real risk in it. Create Transfer and Assign & Team remain Manager-only for now — those are real planning-authority decisions, not simplifications, so flagging them for confirmation rather than changing unilaterally.

## 2026-09-28-golfcart-reenable-1
- **Golf Cart re-enabled, per direct request.** The full system — authorized-driver whitelist, license/policy verification, key checkout with a race-condition guard, return with issue-flagging, and repair-confirmation before a flagged cart goes back into service — was already fully built and had real production data in it (30 approved drivers, 4 keys), but had been switched off with no entry point. It's back:
  - Warehouse Manager and Warehouse Supervisor both now have a "🛺 Golf Cart" tile — driver approval and the flagged/needs-review list, exactly the same for both roles (was Manager-only).
  - Warehouse Employee gets a "🛺 Golf Cart — check out / return a key" button on their delivery screen — they had no way to reach the driver-facing checkout flow at all before this.
  - The flagged-issue return, which already takes a cart out of service and requires a manager/supervisor to mark it repaired before it's usable again, **is** the maintenance report — no separate system needed, it was just unreachable.
  - Cart notifications (a flagged return) now reach Warehouse Supervisor too, not just Warehouse Manager and the stand Manager.
  - The repair-confirmation log now records the real person who confirmed it, not a hardcoded placeholder — matters now that Supervisor can confirm it too, not just Manager.
  - Both tiles show a live "🚫 N flagged — needs review" badge, same at-a-glance pattern as the Approvals tile, so nobody has to open the pane just to check.

## 2026-09-28-merge-requests-transfers-1
- **Merged Requests into All Transfers for Warehouse Manager, per direct request.** A stand's stock request and a manager-created transfer are the same thing to deal with once work is moving (a fulfilled request literally becomes a transfers row) — the only real gap was the window before that happens, when a Pending/Claimed request has no transfer row yet and was invisible in All Transfers. That gap is closed: open requests now show as their own cards (📥 Stand requested, amber-flagged) right in the same All Transfers list, using their existing Start Delivery/Deliver Items actions — once a stand's real transfer exists, its card takes over and the request card steps aside instead of showing the same stand twice.
- The separate Requests tile is gone from the Warehouse Manager's screen — one list to check instead of two. Warehouse Employee and Supervisor keep their own Requests tab unchanged, since they use it differently (to find and claim their own work).

## 2026-09-28-coverage-owner-deterministic-1
- **Real fix, per direct instruction:** when 2+ people are assigned to cover the same stand, the auto-picked "route owner" for a new transfer used to be whichever row the database happened to return first — arbitrary, not something a manager could predict. Now it's deterministic: whoever was assigned to that stand first stays the consistent pick. Round-robin between multiple covering people is planned as a follow-up (deliberately not built yet), not an oversight — marked with a TODO in the code.

## 2026-09-28-food-autoroute-simplify-1
- **Real workflow fix, found by direct report: Food Manager was manually assigning a runner from a dropdown for every single order, all game, and stopped using the app because of it.** Root cause: a runner already assigned to cover a stand's area was only ever sent an informational "heads up" push — the actual assignment step was always left for the Food Manager to do by hand, no matter what. New food requests now auto-assign directly to that covering runner at submission (straight into their My Jobs, no claim step needed); the Food Manager still sees every order and can reassign any of them, but only needs to act on the ones genuinely unclaimed (no runner covers that stand yet).
- Food Manager's queue card replaced the always-visible runner dropdown with a compact status (🏃 Assigned: name, or 🔴 Unclaimed) plus a small ↔ reassign toggle that opens the dropdown only when tapped. Unclaimed orders now sort to the top so they're the first thing seen.

## 2026-09-28-myteam-buttons-polish-1
- **My Team's UI (Manager/Support Manager/Supervisor/Stand Lead all share this screen) restyled to match Team Control's polish**, per direct request that it looked "cheap" next to the new screen. Wordy full-width pill buttons ("✅ Mark present", "❌ Mark absent", "☕ Start break"...) are now the same round icon buttons (✓ ✕ ☕ ⏹ ↔ ⭐) as Team Control, with the same colored-left-border row style. No behavior changed — every existing rule for who can do what to whom is untouched, only the visual presentation.

## 2026-09-28-transfer-dedupe-fix-1
- **Real bug fix, found by live user report:** the `transfers` table had no duplicate-submission protection at all — unlike Stock and Kitchen requests, which both already use a stable per-form client id plus a database-level unique constraint. Repeated taps or a slow-network retry on Create Transfer could silently create multiple near-identical transfers for the same stand, which is exactly what was cluttering Approvals/All Transfers/the Stand Transfer Report with old, incomplete-looking entries. Added the same protection: a `client_uuid` column + unique index on `transfers`, and the Create Transfer form now generates one stable id per form-open, reused across retries, cleared only after a real success.
- Cleaned up the accumulated test transfers from today's testing (6 rows across 4 stands, all confirmed test/demo activity, not real game data) — Approvals and All Transfers are correctly empty again.

## 2026-09-28-teamcontrol-premium-1
- **Team Control's "All Stands" screen rebuilt to match Premium's Check-ins interface**, per direct request: individual worker rows with inline ✓ Present / ✕ Absent right in the list — no more tapping into a stand just to mark someone — collapsible per-stand groups, and CSV + PDF export (same clean printable style as every other export in this app).
- **Employee Stands and NPO Stands are now two clearly separate sections**, not mixed together. Employee rows keep the fuller action set (↔ Move, ⭐ Feedback, inline expand — no modals). NPO rows are intentionally simpler — Present/Absent only, since NPO placement is controlled by the group assignment, not this screen.
- All actions here are instant and optimistic, same pattern as My Team's recent update — tap it, see it update, syncs in the background.
- The old stand-summary-card view (tap through to My Team) is gone from this screen; My Team itself is unchanged and still reachable for anyone who wants the fuller single-stand view.

## 2026-09-28-backnav-noschedule-fix-1
- **Real bug fix, found by live user report:** swiping back (phone's native gesture) from My Team, after a Manager/Support Manager opened it from Team Control, landed on a random/wrong page instead of back on Team Control. The in-app ← button already knew to reopen Team Control (`reqScreenBack()`), but the phone gesture goes through a completely separate handler (`handleAppBack()`, via `popstate`) that never got the same fix — and a leftover typo in `BACK_MAP` (`screen-myteam` instead of the real `screen-my-team`) made the fallback route even less predictable. Both are fixed now: the gesture handler matches the in-app button's behavior, and the typo'd map entry is corrected so Stand Lead/Supervisor sessions reaching My Team from their own Team menu get routed properly too.
- **Real, if confusing-looking, data issue clarified:** a report of "I'm only seeing NPO and soccer/DFA stands, not the real Manager view" turned out to be the actual Manager Team Control screen working correctly on top of missing data — with zero schedule rows uploaded for today, the only stands with any data at all are the ones tied to an NPO group, so the screen looked like an "NPO-only" screen. Root cause is the still-missing schedule upload for today's game (flagged separately, needs the ReadyOn import), not a code bug — but the screen now says so plainly with a banner instead of silently looking broken.
- Added status filter chips (All / Fully staffed / Partial / None here) to the Team Control "All stands" list, matching Premium's Check-ins filter chips.

## 2026-09-27-walkin-search-dupe-flag-1
- My Team's inline Add Walk-in search already auto-searches as you type (no need to type the full name) — confirmed matching Premium's search behavior, no change needed there.
- **New:** search results now flag anyone already on today's schedule elsewhere ("⚠️ Already on today's schedule at <stand>") right in the result list, using the same duplicate-detection rule the save step already enforces. With several similarly-named people in a big directory, this is what actually lets a manager tell them apart before tapping Add — "this John Smith is free, that one's already at 214" — instead of only finding out from a rejection message after picking the wrong one.

## 2026-09-27-team-checkin-refresh-1
- **My Team (Concession attendance) brought up to Premium's Check-in quality.** Concession has both regular employees and NPO members in one roster — both are handled correctly throughout:
  - Added a search box + status filter chips (Working / On break / Not arrived / Absent), matching Premium's Check-ins screen — filters instantly against the already-loaded roster, no re-fetch per keystroke.
  - Added a live present/working progress bar at the top, same as Premium.
  - Check In, Mark Absent, Clear Absent, Start Break, and End Break are now instant and optimistic (tap it, see it update immediately, syncs in the background) instead of a confirm() popup followed by a full network reload before anything visibly changes — the same responsiveness Premium's check-in taps already had. Any failure rolls the row back and shows why. Clock Out and Resume were left as-is (reason-required prompt / explicit confirm) since those are more consequential actions.
  - Add Walk-in, when opened from inside My Team, now slides open as an inline panel right there on the roster — search-as-you-type against the employee directory, fill, save, done — instead of navigating to a separate screen and back. Since My Team already knows which stand you're looking at, there's no location picker to fill in at all (one less field than Premium's own walk-in form needs). The standalone walk-in screen still exists unchanged for its other two entry points (Home screen, Team Control overview).

## 2026-09-27-crew-ambiguity-fix-1
- **Real bug fix, found by QA stress-testing a synthetic duplicate schedule (not live data):** Move Worker and Add Walk-in both resolve the destination stand's crew/event_name by matching a "207 Stand"-style pattern. If a stand ever has two differently-named crews at the same physical location and neither name matches that pattern, the code used to silently pick whichever crew name came back first — meaning a moved or walked-in worker could land in the wrong Stand Lead's roster with zero indication anything went wrong. Reproduced concretely against a synthetic dataset (safe test date, cleaned up after — never touched real schedule data). Now: if the crew can't be resolved unambiguously, the worker is not silently misassigned — Move Worker leaves their crew grouping unset (still visible in the Team Control overview by location) and Add Walk-in gives them their own walk-in crew group (same fallback already used when a stand has no crew at all) — and the acting manager gets an explicit warning toast either way instead of nothing.

## 2026-09-27-notify-audit-1
- **Real bug fix, notification gap:** when a warehouse employee marks a delivery "Delivered," the "ready to verify" push only ever went to Warehouse Supervisor accounts — if no supervisor is actually working that game (smaller events sometimes run with just a manager + employees), nobody got notified at all. Now falls back to the Warehouse Manager when no supervisor is active.

## 2026-09-27-stock-fallback-notify-1
- **Real bug fix, notification gap:** when a Stock request comes in for a stand with no warehouse coverage assignment set for the day, the fallback push only went to Warehouse Employee accounts — the Warehouse Manager and Warehouse Supervisor got nothing until they happened to open the app. Found while auditing notification routing ahead of tonight's game. Fallback now pushes to all three warehouse roles, matching how Food requests already always alert the Food Manager.

## 2026-09-27-transfers-date-filter-1
- **Real bug fix:** the manager's name showed twice on the Warehouse screen — once in the header, once again right below in the role card, word for word. The header now just shows "Auto-refresh 10s"; the role card already has the name.
- **Real bug fix, the big one:** a transfer the warehouse manager had already approved (wh_confirmed_at set) could still sit in "All Transfers" and every open-count, because its literal `status` column only reaches `verified` until a completely different person — the receiving concession stand's own regular Manager — does their own separate final receipt confirm. So the same row would show "✓ Confirmed" on its own line while still counting as "Open" above it. Every warehouse-side list/count now treats wh_confirmed_at as done, regardless of what the stand's own confirm step still says.
- Replaced the "Today's venue / Last 2 days / All open" three-button filter on Transfers with an actual date picker + one "All open" toggle — pick the exact day directly instead of guessing which preset bucket it falls into.
- Removed the "Download CSV" button from the Transfers pane — it duplicated the Stand Transfer Report (same underlying data, but grouped by stand and including waste), which is now the one place to export transfers.

## 2026-09-27-supervisor-tiles-1
- Warehouse Supervisor now gets the same tile menu as the Manager instead of the old text tab-bar — two big tiles, 🚚 Transfers (red, since verifying deliveries is their main job) and 📥 Requests, each showing a live open-count the same tab-bar badges always tracked. Employee's single-list screen was left as is — one list plus one full-width Quick Drop button is already the simplest shape for a screen with exactly one job; a tile menu would only add a navigation step for no benefit there.

## 2026-09-27-employee-supervisor-declutter-1
Reviewed Warehouse Employee and Warehouse Supervisor's own screens the same way the manager's screen was — Supervisor's tab-bar (Transfers + Requests) was already fine, two real destinations. Two real things found for Employee/Force Restock:
- Warehouse Employee's tab-bar only ever showed one visible tab — "Available Jobs" — since every other tab is manager/supervisor-only. A tab strip with a single option is pure decoration, so it's hidden for Employee too now, same as the manager cleanup; the list just shows directly.
- Force Restock / Quick Drop / self-service delivery showed two ways to add the same item at once: the big-button item picker/menu, and a plain "Add extra item" text box, both wide open on screen doing the same job. The text box is now tucked under a collapsed "➕ Add extra item" you tap open only if what you need genuinely isn't on the picker's list — still there as the escape hatch, just not competing with the main way to add something. Stays open by default on a plain assigned delivery, where there's no picker and it's the only way to add something extra.

## 2026-09-27-self-transfer-one-tap-1
- A true self-transfer (Warehouse Manager assigned it to himself and is the one physically delivering it) used to still require three separate taps — Mark Delivered, then Verify & e-sign (typing his own name), then Approve — for something one person did entirely themselves. "Mark Delivered" now detects this case and does all three in one tap: the same inventory ledger write verification would have made, the verify stamp, and the approval stamp, landing on `verified` (or straight to `confirmed` for a warehouse↔warehouse hub transfer, per the hub fix above) instead of sitting at `delivered` waiting on steps nobody else needs to do. A stand delivery someone else picks up, or one a supervisor/different person verifies, is completely unaffected — the full sign-off chain still applies whenever a different person is actually meant to check the work.

## 2026-09-27-hub-transfer-confirm-fix-1
Found by tracing the full self-assign lifecycle end to end as each warehouse role (network policy blocks this sandbox from reaching the live site/Supabase directly, so this was a careful code trace rather than clicking through the deployed app).
- **Real bug, biggest one found:** the Warehouse Manager's own approval (`whFinalApprove`/`whConfirmTask`) only ever set `wh_confirmed_at` — the transfer's actual `status` only ever became the literal `'confirmed'` through `mtConfirmTransfer()`, a screen that belongs to a concession stand's own regular Manager. A warehouse↔warehouse hub transfer (MAS/DFA) has no stand and no such manager attached to it at all, so it could never reach real `'confirmed'` status — it would sit in every "Open" count forever, permanently accumulating over a season. Fixed: for a hub transfer specifically, the Warehouse Manager's own approval now sets `status:'confirmed'` directly, since there's no separate stand-side receipt to wait for. Stand deliveries are unaffected — they still wait on the stand's own Manager for the final confirm, which is a real, separate check.
- **Real bug:** opening a specific transfer by id (tapping it from a list) skipped resetting the item-picker panel — a stale picker left open from an earlier QR/self/force-restock session in the same browser tab could still be showing on top of an unrelated, manager-assigned transfer for a different stand. Now resets unconditionally on every open.

## 2026-09-27-picklist-delivery-record-1
- Removed Stock Report (warehouse counts) entirely — confirmed nobody counts stock mid-game, so it was dead weight. The "Stock Report" tile/pane is now dedicated solely to Stand Transfer Report, which is what was actually useful in that pane.
- The 🖨️ print button on a transfer is no longer limited to before pickup — it's available at every stage. Before pickup it prints a Picklist (empty box to tick off while pulling, same as the Yellow Dog picklist this replaces). Once delivered/verified/confirmed, the same button prints a Delivery Record instead, showing the actual delivered quantities with a checkmark — the document meant to be entered into Yellow Dog's Purchasing/Worksheet Transfers.
- Restyled both to match the app's own Inventory Stand Sheet print (bordered header box, plain table) instead of a separate custom design, so every printed document in the app looks like one consistent system.

## 2026-09-27-warehouse-mgr-polish-1
- **Real bug fix:** every back button on the manager's tile screens read "← Back Back" — the page-header component already appends "Back" via CSS after the arrow, and the new back bar was also putting the word "Back" in as literal text, doubling it. Now just the arrow, matching every other back button in the app.
- **Real bug fix:** the "Today at a glance" stat boxes on Approvals (Open/Unassigned/Awaiting supervisor/Needs your approval/Partial-short) were styled exactly like other tappable stat tiles elsewhere in the app but did nothing when tapped. They're now real: "Needs your approval"/"Partial or short" scroll down to the list right below (they're already in it); "Open"/"Unassigned"/"Awaiting supervisor" jump to All Transfers, since those transfers aren't listed on this screen at all.
- **Real bug fix:** switching into the Requests pane was the one mode that didn't refresh anything — every other pane (Transfers, Stock Report, etc.) re-fetched the moment you opened it, but Requests just showed whatever the background 10-second cycle had last rendered, which could be stale or from before the pane was even opened. Reported as "still old version, old details." Now refreshes immediately like every other pane.
- **Real bug fix:** picking "MAS → DFA" (or any Warehouse↔Warehouse transfer) and then switching to Self Transfer without finishing left the previous stand/items sitting in the form underneath — and separately, Self Transfer's own "assigned to you" pick was getting silently overwritten back to the stand's auto-routed owner the moment its items loaded. Both fixed: every entry into Create Transfer now starts from a clean form, and a self/hub transfer's assignee is no longer auto-overwritten once you've explicitly chosen yourself.
- Confirmed working as intended, no changes needed: the Assign & Team coverage tool (area + specific-stand assignment, one save).

## 2026-09-27-print-picklist-1
- New: **Print Picklist** — a 🖨️ button on each not-yet-picked-up transfer in the Warehouse Manager's/Supervisor's Transfers list, modeled on the Yellow Dog Inventory paper picklist this replaces day-to-day (stand, item/pack, a big QTY box, and a checkbox column to tick off while physically pulling stock) — for handing to someone pulling stock without a phone, or keeping a paper backup.
- Stand Transfer Report now takes an optional stand filter (leave blank for every stand) alongside the date, matching how Yellow Dog's own Transfers screen is filtered before a post-game download.

## 2026-09-27-standtransfer-report-eta-fix-1
- Verified against the described workflow and confirmed already correct, no changes needed: manager pre-game transfer assignment + self-transfer, warehouse-manager self-verify/self-confirm on any transfer (not just self-delivered — a manager can already open any employee's delivered transfer from the Transfers list and sign off himself, so a busy warehouse supervisor is never a blocker), Force Restock's single QR scan covering multiple item adds with no re-scan, and stock-request delivery offering both a QR scan and a no-scan "Finish delivery" choice.
- **New: Stand Transfer Report** (Warehouse Manager → Stock Report pane) — one report split by stand for a chosen date, each stand showing everything transferred to it plus any waste that stand's supervisor/lead logged that same day, previously only visible on two separate, unconnected screens. Available as one CSV (grouped by stand) or a PDF with one printed page per stand.
- **Real bug fix — ETA misuse:** picking URGENT on a stock request was auto-setting a 10-minute delivery deadline — not achievable for an actual warehouse delivery, and the direct cause of nearly every urgent request going "overdue" within minutes of being sent. Removed the 10m chip entirely and raised URGENT's default to 15m.
- **Real bug fix — overdue notification spam:** every overdue stock request pushed an alert to *every* manager, admin, and warehouse manager stadium-wide, regardless of whether they had anything to do with that stand — combined with the ETA bug above, this meant managers were getting flooded. Overdue alerts now route through the same unified coverage data Assign & Team writes to, reaching only the people actually covering that stand, falling back to warehouse managers only (not a stadium-wide blast) when nobody has been assigned there yet.

## 2026-09-27-warehouse-coverage-unify-1
- Removed the redundant guidance notices repeated inside the Available Jobs and Transfers panes (Warehouse Employee/Supervisor) — the same "tap a stand, deliver, done" message was already shown right above the tab-bar in the dismissible first-game tip, so it was appearing twice on screen and eating space. Kept the one dismissible copy.
- **Real architecture bug, fixed:** warehouse assignment was split across two disconnected systems — the "Assign & Team" screen wrote area/group assignments into `game_day_assignments`, while a completely separate, now-orphaned "Zone Assignments" tool was the only thing that ever wrote a specific-stand assignment, into a different table (`zone_assignments`) — and that tool's HTML form had already been removed, leaving stand-based assignment with no working UI at all. This is exactly the "sometimes by group, sometimes by stands" behavior reported.
  - "Assign & Team" now has ONE form for both: pick an area (a group of stands) and/or specific stand(s) from today's game directly, saved together on the same row.
  - Added a "Remove this person's coverage" button (previously only reachable through the dead tool).
  - The "My Stands" filter and new-stock-request push notifications now both resolve through this same unified coverage data (area or direct stand, today's game specifically — the old table had no date, so a stale assignment from a past game could silently carry forward forever), falling back to the legacy table only if nothing was ever set there, and to "notify everyone" only if the stand truly has no one assigned — same safe default as before.
  - Deleted the dead "Zone Assignments" JS (zaLoadPeople/zaSaveAssignment/etc.) — fully unreachable code left over from when its form was removed.

## 2026-09-24-warehouse-mgr-fixes-2
- **Real bug fix:** the manager's tile grid was rendering as a vertical stack instead of the intended 2-column grid — an inline `display:block` set in JS was overriding the `.action-tiles` class's `display:grid`. Removed the override.
- Golf Cart hidden from all access for now — removed from the Warehouse Manager tile grid, the login screen's "Golf Cart Key" button, the Manager's Records tab and quick-tools grid, and the Admin "Golf cart drivers" card (hidden, not deleted, to avoid breaking `adminLoadDrivers()` which still targets those element ids on every Admin tab open). All underlying screens/functions are left intact — this is reversible by restoring the removed buttons/entries.
- The manager's "← Back to menu" button looked different from the arrow back-button used everywhere else in the app (Create Transfer, Approvals, etc.), which read as inconsistent/confusing. It now reuses the exact same `page-header`/`back-btn` component, with the pane's name shown next to it (e.g. "📊 Stock Report").
- **Real bug fix — transfer sign-off:** a transfer the Warehouse Manager delivered himself could only be verified by a Warehouse Supervisor — the manager, despite outranking supervisor, saw "waiting for a warehouse supervisor" on his own delivery with no way to move it forward himself. Verification is now open to warehouse_manager too (in addition to warehouse_supervisor), so a manager can verify and then give final approval on his own deliveries without needing a supervisor to sign first.
- The "🔔 Game-Day Alerts ON" banner and the "First game" tip were both showing at full size on every visit to the Warehouse screen (employee and manager alike), eating a large chunk of a phone screen for information that's either already shown elsewhere (the header's own 🔔 bell already reflects alert status) or only useful once. The alerts-on banner is gone now that permission is granted (the header bell already covers it); the first-game tip gets a dismiss (✕) that's remembered per person so it doesn't come back.
- **Real bug fix — stock requests:** opening the Request Stock screen for a stand showed a "✅ This request already went through — it's in the queue" banner sourced from *any* open request at that stand from *anyone*, worded as if it were the current person's own submission — reported as showing up at 142 Inferno for an item the person had never requested. Removed that proactive banner; the actual duplicate check (a confirm prompt when someone's own submission genuinely overlaps an existing open request) is untouched and still runs at submit time.

## 2026-09-24-warehouse-mgr-tiles-only-1
- Fixed the tile restructure being incomplete: the manager was seeing the old tab-bar slider (Transfers/Requests/Stock Report/Golf Cart) *and* the new tile grid at the same time, stacked on top of each other. The tab-bar is now hidden entirely for Warehouse Manager — tiles only. Employee/Supervisor are unaffected; they still get the original tab-bar exactly as before.
- Expanded the manager's tile grid from 4 to 7: **Create Transfer**, **All Transfers**, **Approvals**, **Requests**, **Stock Report**, **Golf Cart**, **Assign & Team** — nothing that used to live under the old tabs was dropped.
- All Transfers / Requests / Stock Report / Golf Cart now open the exact same underlying panes Employee/Supervisor use (no duplicated markup or data-loading logic), just with a "← Back to menu" button above them — the thing that was completely missing before ("i dont have that back option at all"). Phone/hardware back does the same thing while one of these is open.
- Create Transfer: replaced the two separate "MAS → DFA" / "DFA → MAS" buttons with a single "Warehouse ↔ Warehouse" tile that reveals one dropdown (From → To) and one "Start transfer" button.
- Create Transfer: removed the separate "Upload CSV" tile — it just scrolled to the CSV card already sitting on the same screen, which read as the same thing twice. The CSV card itself is unchanged and still reachable by scrolling.
- Approvals: removed the "Download all transfers (CSV)" button — it was a duplicate of the Download CSV button that already lives in the Transfers pane, and had no distinct purpose.
- Stock Report: added a "🖨️ Download as PDF" button next to the existing CSV export, using the same print-to-PDF pattern (browser Print dialog → Save as PDF) as Premium's check-ins export — no new library needed.

## 2026-09-24-warehouse-stock-report-1
- Renamed "Inventory" to "📊 Stock Report" (tab, tile, and its own notice text) — the naming right next to "Transfers" made it sound like a second task you create/assign, when it's actually just a read-only summary of what completed Transfers already delivered. No self/assign concept needed there because there's nothing to do — it's derived automatically.

## 2026-09-24-warehouse-mgr-restructure-1
- Properly restructured the Warehouse Manager's tools, instead of the previous quick patch — everything used to be crammed onto one page (stat cards, quick-action buttons, a coverage form, and a collapsed drawer holding Create Transfer + Upload CSV + a deprecated Stand Assignments form all stacked together). That's gone.
- New pattern: the same tile-then-dedicated-screen structure the worker home screen already uses for Checks/Requests/Team (a square icon tile that opens one focused screen, not everything visible at once). Four tiles: **🚚 Create Transfer** (Self Transfer, DFA↔MAS, manual build, and CSV upload all live inside this one screen, reached via their own mini tiles), **✅ Approvals** (a live badge shows how many need him before he even taps in; the screen itself only lists what's actually actionable — verified deliveries and partial/short ones — not the full open-transfers list), **📦 Inventory** (shortcut into the existing tab, no duplicate screen needed), **👥 Assign & Team** (the warehouse coverage tool, on its own).
- Dropped the deprecated "Stand assignments" (`za-*`) form entirely — it had already been superseded by the coverage tool and was hidden via `display:none`, just taking up dead space in the old drawer.
- Fixed a real bug found while moving this: `wh-coverage-card` used to be recreated fresh on every render; making it static HTML meant the old cleanup code would have deleted it permanently on the very next render if left in place — caught and fixed before shipping.

## 2026-09-24-warehouse-mgr-overhaul-1
- Removed "Assign people to locations" from Premium — the Check-ins roster already covers who's where; the old "who's assigned where" card only still shows for a Premium Employee session checking their own spot.
- Warehouse Manager: added himself as a selectable "🙋 Myself" option in every transfer's Assign-to dropdown — he could never actually assign a transfer to himself before, only to a warehouse_employee.
- Fixed a real bug in the manager's stats: "awaiting your approval" was checking the wrong transfer status (`delivered` instead of `verified`) and never matched what the Transfers tab actually let him approve. Rebuilt as clear stat chips: Open / Unassigned / Awaiting supervisor / Needs your approval / Partial-short.
- Added partial/short-delivery detection — a transfer where any item came in under the requested quantity now shows a "⚠️ Partial" flag right in the list, instead of only being discoverable by opening it and checking every item.
- Added a 2-column "Needs Your Attention" action grid (same layout as the Manager home's Supervisor tools): Self Transfer (any stand, pre-assigned to himself), Needs Approval (jumps to Transfers, switched to All so nothing's hidden by the venue filter), DFA↔MAS quick transfer (now also pre-assigns to himself, since that's the common case), and Download CSV.

## 2026-09-24-premium-polish-2
- Removed "Stock filled at a location" — not needed for Premium, cut entirely (UI, backend, and the `premium_stock` table).
- Added a pulse animation on a row and a bounce on the status button when you mark someone present/absent, plus real press feedback on every check-in button (Present/Absent/Move) — the screen felt flat before, this makes every tap register visually, not just after a network round trip.
- Added ⬇️ CSV and 🖨️ PDF export for today's check-ins, grouped by location with a present/total header — the PDF is the same "styled page → browser Print → Save as PDF" trick already used elsewhere in this app (Stand Sheet, timesheets), not a new dependency.
- Walk-in search now also checks a new `premium_positions` table (seeded from today's real roster — Catering Services Supervisor, Expo Captain, Suite Attendant, Bartender, etc.) before falling back to the generic employee directory, so Role auto-fills correctly for anyone already in today's game instead of needing to be typed by hand.

## 2026-09-24-premium-walkin-redesign-1
- Rebuilt Add Walk-in for Premium, taking inspiration from the Supervisor/Manager "Add Walk-in Worker" flow: same live search-as-you-type against the employee directory (tap a result to fill name + real ID instantly), the same 8-digit employee ID field with a 5-digit fallback, and a big colorful trigger tile instead of a plain "Add walk-in" text button.
- The panel itself got a real design pass — gradient header, icon badge, and a smooth open/close transition instead of a flat gray box that just appeared.
- Backend now upserts on (date, employee ID) instead of a bare insert, so picking someone from the directory who's already on today's roster elsewhere updates their row instead of erroring out.

## 2026-09-24-premium-checkins-redesign-1
- Rebuilt the Premium Check-ins card for real gameday use on a phone with 80+ people to manage: a progress bar + live present/total count, a search box to jump straight to a name instead of scrolling, and filter chips (All / Not checked in / Present / Absent) to see who's still missing across every location at once.
- Rows are now compact and color-coded by status (green/red left border + tint) instead of a text label — readable at a glance. Present/Absent are big square icon buttons (✓/✕) sized for a thumb; Move collapsed behind a small toggle instead of a full-width dropdown on every single row, so the list doesn't run twice as long as it needs to.
- Location headers are sticky while scrolling and collapsed by default (tap to open your location) — auto-expand when searching/filtering so results are never hidden inside a closed group.
- Present/Absent/Move now update the screen instantly (optimistic UI) instead of waiting on a round trip before showing the change, with an automatic revert + error toast if the save actually fails.

## 2026-09-24-warehouse-big-buttons-1
- Added big, one-tap shortcuts for warehouse-to-warehouse transfers ("DFA Warehouse → MAS Warehouse" / "MAS Warehouse → DFA Warehouse") using the same large tappable-row style as the Supervisor's "All Stands Live" menu — no more digging through a collapsed drawer's plain stand dropdown to find them. Tapping one opens the tools drawer, pre-selects the destination, and loads its items.
- Fixed a real bug: the default "Today's venue" filter on the Transfers tab could silently hide a warehouse-to-warehouse transfer if today's scheduled game was at the OTHER venue — it only ever checked one venue. Warehouse hub transfers now always show under that filter regardless.
- Added a big "Download all transfers" shortcut next to the two transfer buttons (same CSV export already on the Transfers tab, available to every warehouse role, not manager-only).

## (data-only) Premium roster completed, all 4 managers on shared login
- `sql/25_premium_roster_complete_today.sql`: added the 4 roster rows that were missing from today's schedule (Pouessel, Larson, Brooks, Renguso — the last 3 had no Area in the source CSV, bucketed under a new "Premium — Floating" location). Normalized Larson's and Pouessel's manager logins onto the shared `70000` + last name scheme, so all 4 Premium Managers (Hernandez, Crnjac, Larson, Pouessel) work identically. No app code changed — data/SQL only, no new BUILD_TAG.

## 2026-09-24-premium-common-login-1
- Added a Premium shared-ID login (`70000` + last name), same convenience as Warehouse's shared `60000` ID — no per-person ID to memorize.
- Granted Premium Manager access to Hernandez, Nestor (`170000` / PIN `7001`) and Crnjac, Natasha (`270000` / PIN `7002`), both usable via the shared 70000 ID.
- Added a date picker to the Check-ins card — it was hardcoded to today with no way to look back. Now defaults to today but can view any date, including the new yesterday demo seed.
- Seeded yesterday's Premium roster (`sql/23_premium_schedule_yesterday.sql`) — same people/locations as today's seed, shift times normalized to a clean 12:00 PM–10:00 PM block.

## 2026-09-24-warehouse-transfer-hubs-2
- Fixed a real defect in the warehouse item catalog seed: it used the concession sheet's Chargeable/Non-Chargeable/Supplies categories, but Create Transfer's item list only groups by ALCOHOL/BEVERAGE/FOOD/SUPPLIES — every item would have silently landed in a catch-all "OTHER" bucket instead of grouping properly. Recategorized correctly, and added "CUP SOUVENIR SODA 32OZ CHURCHIL" (32oz souvenir cup) to the catalog.
- Polished Create Transfer's item picker: each item is now its own card with a shadow, a highlighted border once you've set a quantity, and a deeper +/− stepper, instead of flat divider-separated rows.

## 2026-09-24-warehouse-transfer-hubs-1
- Added "DFA Warehouse" and "MAS Warehouse" as Warehouse transfer endpoints — both now selectable in Create Transfer regardless of the concession-only stand filter, so Warehouse can move common bulk items (water, beer, chips, buns, gloves, CO2, etc. — 22 exact items, matched to names already used elsewhere in the app) between the two venue warehouses.
- Added a "⬇️ Download CSV" button on the Transfers tab — exports every open transfer with its items (stand, status, item, qty requested/delivered) so a transfer can be handed off or kept as a record outside the app.
- Run `sql/22_warehouse_transfer_hubs.sql` in Supabase to create the two stand rows and seed their shared item catalog.

## 2026-09-23-premium-checkins-1
- Added Premium's own day-of-game roster/check-ins: "✅ Today's check-ins" on the Premium Manager screen — Present/Absent per person, move someone between Premium locations, and add a walk-in. Own table (`premium_schedule`), never touches concession's `schedule`.
- Seeded 2 demo Premium Manager logins and today's roster (~75 people matched from the 09/05 game CSV against the 13 Premium locations) — `sql/20_premium_schedule.sql` (schema) then `sql/21_premium_demo_seed.sql` (data).
- Added visual depth across the whole app: buttons now have a subtle colored shadow and lift on hover/press instead of sitting flat, and cards got a slightly deeper shadow — same CSS, so Premium and every existing screen (Manager, Warehouse, etc.) all picked it up together.

## 2026-09-22-premium-department-2
- Redesigned the Premium Manager screen: the roster is now what you see first, and Locations / Assign People / Stock all collapse into one "🧰 Premium Tools" drawer (same pattern as Warehouse Manager's tools drawer) so setup work doesn't crowd the overview.
- Assigning people to locations now has a search box, a live "N selected" count, and a Clear button — the checklist was getting hard to track while assigning against a long location list.
- Added "Stock filled at a location" — item + quantity + notes + filled-by, one row per location representing what's there right now (not a running ledger). Own `premium_stock` table, never touches concession's `inventory_entries`. Includes a clean landscape print-out per location for handing out or posting.

## 2026-09-22-premium-department-1
- Added a new Premium department, isolated the same way Warehouse/NPO are: its own `premium_locations` + `premium_assignments` tables, own `premium_employee`/`premium_manager` login roles, and its own screen. A Premium Manager creates location names and assigns people to them; a Premium Employee sees only their own assigned location(s). Neither can see concession/warehouse/NPO/food data. Requires running `sql/18_premium_department.sql` in Supabase.

## 2026-09-20-food-runner-area-notify-1
- Food Runners now get an immediate, separate push notification for a new request in their own assigned area (Food Manager → Runner Areas), instead of waiting for a Food Manager to notice the queue and manually assign it. Doesn't change the manager's own manual assignment step — this is an extra heads-up, not an auto-claim.

## 2026-09-20-it-duplicate-ticket-fix-1
- Fixed the "you already reported this" duplicate-ticket warning on Report IT Issue — it referenced a database column that doesn't exist (`requested_by` instead of the real `reported_by`), so every check has silently failed since it was built and the warning never actually showed. This is the real cause behind repeated POS tickets flooding in with no warning.
- The check now also catches a ticket that's been claimed but not yet resolved, not just an untouched one — previously the warning disappeared the moment a tech tapped "On the way," even if the problem wasn't actually fixed yet.

## 2026-09-20-gameday-request-flow-improvements-1
- Request Stock: added tap +/- buttons next to each item's quantity, matching Force Restock's stepper — no more opening a number keyboard to request 1 or 2 cases of something.
- Warehouse "To Deliver": an urgent stock request now shows an unmistakable red "URGENT" badge with a tinted card background, instead of only a thin colored line on the edge.

## 2026-09-20-mobile-a11y-improvements-1
- Restored pinch-to-zoom (was disabled app-wide — a real accessibility problem for anyone needing to zoom in).
- Enlarged touch targets on the checklist Done/Issue/N/A buttons.
- Every tappable card in the app (not just real buttons) now works with a keyboard and is announced properly to screen readers — added automatically, app-wide.
- The inventory-reconciliation and break-time-sheet reports now show as stacked, labeled cards on a phone instead of a shrunk, unreadable multi-column table; unchanged on tablet/desktop.

## 2026-09-20-branded-dialogs-1
- Replaced the browser's native gray confirm popup with one that matches the app for the highest-stakes actions: log out, leave stand, start a new game (wipes attendance/stock/IT data), replace the entire inventory sheet, delete all check-ins.

## 2026-09-20-duplicate-submit-protection-1
- "Other" stock requests and adding a walk-in worker are now protected against accidental double-tap submissions, the same way every other submit button in the app already is.
- Removed the old "Request Worker Move" approval flow and the Supervisor "Moves" tab — dead since the working My Team → Move Stand flow replaced it; the tab could never show anything and its Approve/Deny buttons were unreachable.

## 2026-09-20-security-hardening-1
- Closed 9 places (including creating/editing staff logins, replacing the whole inventory sheet, and the warehouse delivery sign-off chain) where a menu hid the button from the wrong role, but the action itself had no check of its own and stayed reachable directly. Most severe: a non-Admin manager-tier session could previously grant itself or anyone else Admin/Warehouse-Manager access.
- Fixed 14 places where one person's typed text (a request note, a warehouse message, a worker's name) was shown to a *different* role's screen unescaped — could break the layout, or worse, run injected content in that other person's browser.

## 2026-09-11-feedback-pdf-export-1
- Worker Feedback now exports as a clean, branded PDF (alongside the existing CSV) — 👍/👎 totals, one row per feedback entry.

## 2026-09-11-support-mgr-team-back-fix-1
- Fixed Support Manager "My Team": tapping a stand then pressing Back now returns to the Team Control stand list instead of landing on the wrong screen.

## 2026-09-11-force-restock-qty-and-remove-1
- Force Restock: add a typed quantity in one action (stepper + Add button) instead of tapping +1 repeatedly — e.g. 30 cases is one action, not 30 taps.
- Force Restock: added items now have a Remove button. Removing a force-logged item posts a compensating stock movement so the stand's counted stock isn't left inflated.

## 2026-09-11-leadership-ui-cleanup-batch1-1
- Removed the redundant "All-Stadium Request Monitor" tile (duplicated "See Existing Requests").
- Removed duplicate Team Control + Add Walk-in tiles for Support Manager / Manager (the main My Team tile already covers both).
- Support Manager: hid the Game-Day Feedback button (not their role).
- Manager: "Coverage Today" bar now shows only on the Home tab, not on every tab.

## 2026-09-11-team-control-phone-card-redesign-1
- Redesigned Team Control stand cards for phone use: color-coded left edge, big headcount, plain-word status chips ("Fully staffed" / "Partial" / "None here", "☕ 2 on break", "❌ 1 absent").

## 2026-09-11-warehouse-transfer-venue-filter-1
- Warehouse Transfers screen: added a Today's venue / Last 2 days / All open toggle so old open transfers from other events don't clutter tonight's queue.

## 2026-09-11-explicit-sort-order-column-1
- Added a `sort_order` column to `stand_sheets` so inventory display order matches each stand's real paper form, independent of database insertion order.
- Corrected Sun Devil Soccer Stadium's item order and repaired items lost during reordering.

## 2026-09-11-view-continue-partial-inventory-1
- A phase that shows "already completed" now shows how many items are recorded and, if partial, a way back in to fill the rest — resubmitting updates the same entry instead of colliding with duplicate-protection.

## 2026-09-11-admin-roll-countout-button-1
- Admin dashboard: "Roll Count Out → next Exp Start" button for multi-day events. Deliberate, admin-pressed — the safe version of the removed auto carry-forward.

## 2026-09-11-remove-carryforward-onhand-1
- Removed the automatic Count Out → On-Hand carry-forward that was making a stand's own closing count appear as that same night's opening. Reset affected values.

## 2026-09-10-dfa-standard-names-1
- Desert Financial Arena stands standardized to "DFA 111 / 143 / 191".
- Schedule upload now maps ReadyOn's per-sport DFA event names to the sport-neutral stand name automatically.
- Fixed a date-strip bug that only handled September dates.

## Earlier
Earlier work (game-day fixes, NPO restore, request category filters,
PWA update-reload, duplicate-request-flood fix, walk-in search, DFA
stand creation, and more) predates this changelog. See git history once
the repo is initialized.
