# Bale behaviour specification

Status: **approved by the owner 2026-12-03.** It replaces §6 (Focus and input) and §7 (Motion) of `ui-spec.md`,
which keep their numbers as pointers here.

This file says **what happens** on a TV surface: which input does what, where focus goes, what Back does, how a
page comes back, and how long things take. `ui-spec.md` says **what it looks like**: tokens, formulas, layout and
look. Both are platform-neutral: no rule here names a toolkit, a language or a class. How Bale builds a rule goes
in `docs/rust-port.md` or the code; platform differences go in §12.

## 0. How to use this file

- **Rule IDs.** Every rule has an ID (`FR-3`, `PM-Detail-4`). An ID is never reused or renumbered; a removed rule
  stays with "(removed, date, reason)". Tests that check a rule cite its ID in their name or a comment, so a
  failing test names the rule it guards and a rule with no test is easy to find.
- **Testable first.** A rule is written so a pure model (no UI) can check it: given a page map, the focused place
  and an input, the result is a place, "stop", or a named action. Rules that only a device can check say so.
- **Sources.** tvOS is the reference (owner rule): `silo-apple/docs/tvos-focus.md`, then Roku's client spec
  (`silo-roku/docs/spec.md` §5, which copies tvOS and lists its own differences), then Android TV
  (`silo-android` focus hardening design 2026-08-04 and `tv/ui/focus/`). A rule from an owner decision carries
  its date. Before copying something an official app removed, read the upstream commit and note why.
- **Resource classes (owner 12-03).** Every rule that costs memory, network or CPU beyond the plain page carries
  a class, so a platform knows what it must check before adopting it:
  - **[core]** (low risk): costs nothing extra; the same on every platform. Untagged rules are core.
  - **[scaled]** (low risk): the same behaviour everywhere, with a value each platform sets from what its hardware
    affords (a dwell, a window size, a prefetch depth): see the per-platform columns in §11.
  - **[variant]** (high risk on constrained devices): the rule names a full form (high-risk route) and a lighter
    fallback form (low-risk route). Which one a client takes is its developer's design choice, guided by the
    platform's tier (§16) and recorded there. A platform takes the fallback only when even the smallest scaled
    value of the full form doesn't fit; shrinking the value comes first.
  An official app's choice may reflect its device's limits rather than design (Roku's 300 ms season dwell and its
  3-season window are sized for 512 MB devices), so read it as "what that device needed", not a rule.
- **Deviations** from the official apps are marked **Deviation** with the owner's date and reason, and listed
  in §13.
- **Changes** follow the UI workflow (`docs/ui/AGENTS.md`): this file first, approved by the owner, then code.
  Written by the main thread only.

## 1. Concepts

- **Place:** where focus is: a zone and an item in it (`zone`, `item`). Items are named by identity (§7), never by
  screen position.
- **Zone:** a band of the page that takes focus as one unit: top bar, Detail actions, season tabs, a rail, a grid,
  a pill row, a dialog. Zones are stacked top to bottom in page order.
- **Entry rule:** where focus lands when a zone is entered: `remembered` (the zone's last item), `selected` (the
  selected tab, pill, day or season), `first`, or a named item (Play).
- **Edge:** what a zone does at each of its four edges: `stop`, `next zone` (Up/Down only), `zone <name>` (a named
  neighbour), or `action <name>` (the page does something instead of moving focus, e.g. step the season).
- **Page map:** a page's zones in order, with their entry rules and edges (§6). Every page that takes input has one.
- **Overlay:** a dialog, picker, popover or opened menu above the page. While one is open it is the only zone that
  can take focus.
- **Focus owner:** the one thing that decides where focus goes for a zone. Each zone has exactly one; nothing else
  moves focus in it.

## 2. Inputs

Pages react to abstract inputs. Each platform maps its keys to them (§12).

| ID | Input | Meaning |
|---|---|---|
| IN-1 | Left, Right, Up, Down | move focus (§3) |
| IN-2 | Select | activate the focused item |
| IN-3 | Back | §5 |
| IN-4 | Shoulder left/right, trigger left/right, page up/down | player only (§10); never page a scroller elsewhere |
| IN-5 | Menu / Options | the focused card's menu (where the page has one) |

- **IN-6 Every action is reachable with the directional keys, Select and Back alone.** No pointer, no Tab.
- **IN-7 Holds are timed from press and release,** never by counting key repeats (Roku §5.7). A held direction
  repeats at the pace of §11 (TM-3); a repeat is a move like any other but may be dropped when the page is not
  ready for it (FR-9).

## 3. Focus rules (every page; a page may not override them except where its map names an exception)

- **FR-1 Vertical never horizontal.** Up/Down move between zones, or between grid rows in the same column; they
  never move focus sideways. (owner)
- **FR-2 Horizontal stays in the zone.** Left/Right move within a zone and stop at its ends. They leave the zone
  only through a named edge in the page map (`zone`/`action`).
- **FR-3 No wrap.** Rows, grids, tabs and menus stop at their ends. (owner 12-02: "Left from the first card: stop")
- **FR-4 Entering a zone uses its entry rule,** never the geometrically nearest item.
- **FR-5 No traps.** Every zone has a way out by a direction or Back. A zone with nothing focusable is skipped.
- **FR-6 Focus never moves without input,** except: the focused item disappears (it goes to its neighbour, FR-7),
  a page or overlay opens, or an overlay closes (it returns to its opener, OV-3).
- **FR-7 Item removed:** focus goes to the item now at the same index (the one after it), else the one before;
  an emptied zone hands focus to the next zone below, else above. (tvOS; Roku l.1229)
- **FR-8 Scrolling follows focus.** A page scrolls only to keep the focused zone on its anchor line; a rail moves
  in whole slots (`ui-spec.md` §2.3). Nothing scrolls by itself.
- **FR-9 Input during a page transition is dropped,** Back included, so a key never acts on a page that is
  leaving or not yet shown, and an accidental double press never goes two pages back. (owner 12-03)
- **FR-10 A move the viewer makes wins** over any focus the app still meant to restore (a late restore after the
  viewer pressed a key is cancelled). (Roku l.541; Android D l.29)
- **FR-11 Late content never takes focus,** except the page's entry before the viewer's first key (PM-Home-2).
- **FR-12 Disabled items are skipped** by moves and are never an entry target. (Android D §4)

**Text fields** (12-17, from the Rust port R5; the XAML app's behaviour written down). Fields: the server address,
Username, Password (sign-in), the profile name, the Search query.
- **TI-1** Focus on a field makes it the one that types: keys typed (a keyboard, the on-screen keyboard) edit it.
  The page opens with its first field active when focus starts there.
- **TI-2** Select (A, Enter) on a field opens the on-screen keyboard (input scope: URL for the address, name for
  the profile name, a user name's for Username, which starts in lower case (owner 12-29), password for Password, search
  for Search). A busy page (connecting, signing in, saving) doesn't open it.
- **TI-3** Enter while the keyboard is up: address → Connect; Username → Password; Password → sign in; profile
  name → the keyboard closes, the name stays as typed; Search → nothing (results already follow typing; §14).
  From Username to Password the on-screen keyboard stays up if the controller opened it, and closes if it was opened
  any other way, such as with the Enter key of a real keyboard: who has one goes on typing there (owner 12-28).
  Signing in sends the username without the blanks and line breaks around it, which a pasted email may bring; the field
  keeps what was typed, and a password is sent as it is (owner 12-31).
- **TI-4** Back while the keyboard is up closes only the keyboard; a second Back within 400 ms is dropped.
- **TI-5** While the keyboard is up it owns the gamepad; the page moves no focus.
- **TI-6** Caret: Search always shows it; sign-in fields and the profile name show it only while the keyboard is up.
  Left/Right move the caret only while the keyboard is up (in right-to-left text they swap, except in Password);
  otherwise they move focus on the page.
- **TI-7** Backspace and Delete remove a character, Home and End jump to the ends.
- **TI-8** A field's change reaches the page as the text box's did (Search re-runs the query, Connect enables).
- **TI-9** Password shows dots, and its text is never written to logs or debug output.
- **TI-10** When focus leaves the field's page (the top bar, a dialog, a panel) no field types, and the keyboard
  closes.

## 4. Top bar and menus (landing pages)

- **TB-1** The bar shows on root pages (Home, libraries, For You and its Watchlist and Favorites, Calendar, Search;
  `ui-spec.md` B.7). Every pushed page (Detail, Person, History, a section's See all, a collection, Request Detail,
  Settings) shows the back bar instead (TB-9, owner 12-05); the player and other overlays show neither.
- **TB-2 Up from the first content zone goes to the selected tab,** not the tab above the focused card. (tvOS l.181)
- **TB-3 Down from a tab** returns to the page's remembered zone and item (§7), or opens the tab's menu where it
  has one (TB-4).
- **TB-4 Menu states:** `closed` → `preview` (opened by resting on a tab for TM-4; the bar keeps focus) →
  `entered` (Down or Select; the menu owns focus, the rest of the bar is inert). Moving to another tab closes a
  preview. (tvOS "Top Menu Ownership")
- **TB-5** In an entered menu: Up past the first item returns to its tab and leaves the menu open as a preview
  (TB-4; owner 12-14, decisions #29: tvOS closes it here); Down past the last closes it and enters the page
  content; Select closes it and focuses the destination; Back returns focus to the tab, then closes.
  Focus moves before the menu closes, so nothing is ever left focused on a closed menu. (tvOS l.238–256)
- **TB-6 Choosing a page** from the bar or a menu enters it at its entry place (PM-*-1), scrolled to the top.
- **TB-7 Bar state** (owner 12-04): the bar is *focused* while focus is on a bar element (tab, Search, profile) or
  a menu of the bar is open (preview or entered), and *at rest* otherwise. Every switch between the two fades over
  TM-13; the look of each state is `ui-spec.md` B.4 Top bar. The current page is the bar's selected tab in both
  states. (tvOS dims the bar the same way: `isMenuFocused || openPanel != nil`.)
- **TB-8 Icon bar** (owner 12-05): Left/Right move through the tab group in order (Search, Home, library tabs, For
  You, Calendar), then the profile button; only the focused tab shows its label (`ui-spec.md` B.4 Top bar), and
  the tab whose menu is open (preview or entered) keeps its label while focus is in that menu (owner 12-14,
  decisions #29), drawn without the focus outline, so the group does not re-centre under the open menu. The
  expand and collapse use the focus change's TM-1, together with the group's re-centring. Search is a tab like the
  others: Select opens the Search page.
- **TB-9 Back bar** (owner 12-05): the wordmark plus one Back button where the profile button sits (`ui-spec.md`
  B.4 Back bar). Up from the page's first zone goes to Back (as TB-2); Down returns to the remembered zone and item;
  Left and Right stay put. Select on Back does what the Back key does on that page (BK-*); the Back key itself is
  unchanged and never needs the button. It has no menu and no preview.

## 5. Back

**BK-1 Order, first match wins:**
1. close the topmost overlay (focus returns to its opener, OV-3);
2. focus in the top bar or an opened menu → return focus to the page content (remembered place);
3. on a pushed page (Detail, grid, Search, Settings, person) → pop to the previous page, which comes back as §7 says;
4. on a landing page other than Home → Home (owner 12-02);
5. on Home → the **Leave Bale?** confirmation (owner 12-08, deviation: no official app confirms; render o-leave):
   the standard dialog, title "Leave Bale?", message "Are you sure you want to leave the app?", buttons Stay
   (focused first) and Leave (not destructive: nothing is lost). Back in the dialog = Stay, so repeated Backs never
   quit. Leave closes the app. The same dialog stands in front of every other place where Back closes the app
   (the profile picker and the account picker at start). The system's own exits (Xbox button, Guide) are untouched.

- **BK-2 One press, one step.** Back never acts twice on one press, and a Back that arrives during a transition
  is dropped (FR-9).
- **BK-3** The profile picker opened by Switch profile returns to the previous profile on Back.
- **BK-4** Search: Back from anywhere below the field (filters, People, results, Retry) goes to the search field;
  the next Back leaves Search. (Roku l.1276)
- **BK-5** Settings: Back from content goes to the category rail; the next Back leaves Settings. (tvOS l.176)
- **BK-6** Player: §10 (PL-6).

## 6. Page maps

Zones top to bottom. Entry rule in brackets. Edges not listed are `stop` (Left/Right) and `next zone` (Up/Down).

### Home and library landings
- **PM-Home-1** top bar [selected tab] → rows [remembered]. Page entry: the first card of the first row, whatever
  its shape (owner 12-03).
- **PM-Home-2** Until the viewer's first key press, a row that arrives above the focused one takes entry focus;
  after it, late rows never take focus (FR-11).
- **PM-Home-3** Each row ends with Explore all (when the row has more); Select opens the row's grid; Back from
  that grid returns to the Explore all card. Continue Watching and In Progress drop it only when they already show
  their whole list; Next Up and every other row keep it (tvOS `SectionRow.swift` showsWholeSection; owner 2026-12-04).
- **PM-Home-4** A card has the same card menu on Home and on a library's landing: Play or Resume on Continue Watching,
  Remove on the progress rows (Continue Watching, In Progress, Next Up), then the usual entries. A removed title leaves
  every progress row of the page. The rows are read again after a change that moves other cards (watched, removed) and on
  each return from a title's page or the player; focus stays on the card or takes its nearest neighbour. (Android TV
  `tvSectionCardActions`)
- **PM-Home-5 A title opens in the library it was picked from:** any card of a library's landing, Browse, collections or
  Explore all, and any card of a Home row that is about one library (the server names it). The page then shows what the
  server has for that library: its language and, where the administrator chose so, only its versions. The series and
  seasons reached from the page, Play and the next episode stay in it. A title without a file in that library shows every
  version it has. Search, For You, Calendar, Person, the saved lists and More like this belong to no library.

### Detail (movie)
- **PM-Movie-1** synopsis [when it has text] → actions [remembered, else Play] → sections in order: Cast,
  Trailers, Box set, Related, Details. Page entry: Play (or Resume).
- **PM-Movie-2** Up from the actions goes to the synopsis whenever it has text; Select on it opens the reader;
  Back closes the reader onto the synopsis; Down returns to the remembered action. No synopsis: Up stops.
  (owner 12-02, twice)
- **PM-Movie-3** The Details table is one focus stop. Placeholders and sections still loading take no focus.
- **PM-Movie-4 A chain of similar titles adds one page** (every Detail page). A title chosen in More like this opens on
  top of the page; one chosen there on a page that was itself opened that way takes that page's place. Back from any of
  them returns to the title the chain started on, with focus on the card first chosen there. Choosing that starting
  title again goes back to it instead of opening it a second time. Titles of the collections row always open on top.
  (tvOS `AppRouter.openRelatedTitle`, Android TV `navigateToTvRelatedItemDetail`)
- **PM-Detail-Scroll Sections rest at the bottom** (all Detail pages, movie and series; owner 12-08, animation
  `detail-scroll` compared with tvOS centring). Moving down from the actions, the focused section's top (its heading)
  rests on the first-row line, the slot the first section takes on page entry; the page slides up (SC-1, TM-2) and the
  sections above leave the top. A section taller than the space from that line to the safe bottom rests with its
  bottom on the safe bottom instead (its heading may then sit higher, never above the top safe line). The page keeps
  enough room below its last section for that section to reach the line. Up back to the actions returns the page to
  its entry position. Never centred.

### Detail (series, season, episode)
- **PM-Series-1** synopsis → actions → season tabs [selected] → episodes [remembered, else the next-up episode]
  → sections as PM-Movie-1. Page entry: Play (Resume when started) takes focus, also on an episode route
  (owner 12-08; was: the episode took focus). An episode route still selects that episode's season, places the episode in
  the rail as the remembered one, and Play acts on it.
- **PM-Series-2 [scaled] Season tabs:** resting on a tab for TM-10 selects its season and loads its episodes; passing over
  a tab faster loads nothing (owner 12-03: match tvOS). Specials come first; a series opens on a numbered season.
  The focused tab's count (`ui-spec.md` B.4 Season tabs) shows at once, without waiting for the dwell.
- **PM-Series-3 [variant] One continuous episode rail** (full form) holds the episodes of the loaded seasons back to back, in season
  order (Specials first). Left/Right move across a season boundary like any other card; the rail stops only at the
  series' first and last episode. (owner 12-03: match tvOS; Roku l.1613)
- **PM-Series-4** The selected season tab follows focus across a boundary (moving focus along the rail does not
  load anything by itself beyond PM-Series-6). Selecting a season tab (PM-Series-2) moves the rail to that season's
  first episode, in the same rail.
- **PM-Series-6 [scaled] Loaded window:** the rail keeps the seasons nearest the one shown and reads the ones either side in
  the background, so a boundary is never a wait. How many is a platform value (TM-11). A boundary reached before
  its season has loaded shows skeleton cards there, which cannot take focus; focus stays on the last real card
  (FR-11). The arriving episodes replace the skeletons in place without moving focus or the offset, and the next
  direction press moves onto them. Before 12-03 Bale held one season and stepped at the edge;
  that step broke silently once (no rule recorded it), which is why this rule names its tests.
- **PM-Series-3-lite (fallback form of PM-Series-3):** the rail holds one season. Left on its first episode →
  `action previous season` (that season's last episode takes focus); Right on its last → `action next season` (its
  first episode); stop at the series' ends; repeats while a season loads are ignored. For a platform that cannot
  keep even one neighbouring season loaded (§16).
- **PM-Series-7 Season tab row:** Left/Right move tab by tab and stop at the first and last season (never wrap,
  never leave the row); the row scrolls only to keep the focused tab whole inside the content edges (owner 12-06).
- **PM-Series-9 A season that is still loading, empty or failed:** Select on a tab picks its season at once, without
  the dwell. A picked season that isn't loaded shows its skeleton cards at once (its episode count, at most the visible
  slots); the hero and Play keep their episode until its episodes are here. If the read fails, the selection goes back to the season
  shown before, and Select on the failed season's tab reads it again. A season without episodes shows "No episodes available" in the
  rail's place, at the rail's height, and Play keeps its episode. A neighbour season (PM-Series-6) that fails shows no skeletons
  and doesn't hold up the one on the other side; another press at that end of the rail reads it again.
- **PM-Series-10 Whom the hero shows:** the series, until a season is picked or an episode takes focus; from then on
  that season's remembered episode. A page opened on an episode (the Calendar) or on a season ("Go to Season") shows that
  episode, or the season's, from the start: it is what the viewer chose (12-23). "Show Series Info" in "…" brings the
  series back, and with it the season, the rail's place and Play's episode the page would open with; focus stays on "…".
  (Android TV)
  **Touch screens** (via Mobale 12-29, as in PM-Series-8's mockup, panel 1): the page opens with the episode Play names
  already chosen (PM-Series-8), so Play, the synopsis and the details line are that episode's from the start; the title
  and the metadata line stay the series'. "…" has no "Show Series Info" there.
- **PM-Series-11 Upcoming and missing episodes** (owner 12-25; look: `ui-components.md` B.4). Where the server names a
  season's episodes that have no file, the rail shows them among the season's own, each at its number's place. One
  that airs today or later is upcoming, one that aired before today is missing, by the date where the viewer is; an
  episode without an air date isn't shown, nor one the rail has already. More than three missing with nothing between
  them are one card ("6 missing"); Select on it puts its episodes in its place, the first of them with focus, and they
  stay until the page is opened again. These cards take focus like any other, and the season tab follows them
  (PM-Series-4), but Select on an episode that isn't here does nothing, none of them has a card menu, and Play keeps
  its episode. The hero shows an upcoming or missing episode only while it has focus, so that it says what Play plays
  wherever Play is in reach; for a "6 missing" card it shows Play's episode. A season picked by its tab starts with
  its missing episodes on screen. Everything else knows only the episodes that are here: the tabs' counts, the episode
  a page opens on, what plays next, and a season without any (PM-Series-9). They are read with the season's episodes,
  so a season arrives whole; a read that fails, or a server that doesn't name them, leaves the season as it is without
  them.
- **PM-Detail-Actions** (movie and series): Left/Right move along the action row and stop at its ends; a secondary
  action expands when it takes focus and collapses when focus leaves, the row re-laid from Play (`ui-spec.md` B.1
  Action row). The remembered action (PM-Movie-1) is restored expanded. (owner 12-06)
- **PM-Series-5 After an episode finishes,** Back from the player focuses the next episode, crossing into the next
  season when it was the season's last; Specials never come next. A partly watched episode keeps focus. It is finished
  once its credits or its end were reached, or when playback stopped past 90 % of its length, where the server counts it
  as watched by default. (owner 12-03; Roku l.1797; tvOS `reachesWatched`)
- **PM-Series-8 Episode rail on touch** (touch screens only; the focus rules above are unchanged; owner 12-15 via Mobale,
  as Silo's iOS and Android phone apps do). A tap on an episode chooses it: Play, the synopsis ("N. Title" and the
  episode's overview) and More's "Play from the start" (shown only when the episode is started) follow the chosen episode. A tap on the chosen episode plays
  it. The chosen card shows a 2 px accent outline (offset 3) and a play disc in the middle of its still (diameter:
  pill height + S); only the chosen card has the disc. Press and hold an episode opens its menu: Resume or Play,
  Play from the start (when started), watchlist, watched. (Mockup: getbale/mobale `docs/mockups/episode-tap.png`.)

### Request Detail (owner 12-16; `ui-pages.md` B.2 item 11)
- **PM-Req-1** synopsis [when it has text] → actions → More like this. Page entry: the first focusable action
  (Request, Request Again, Open in Library, Cancel request, Notify me); when the row has none (status pill only), the
  first rail card; with no rail either, the synopsis; with nothing focusable, the back bar.
- **PM-Req-2** Up from the actions goes to the synopsis (reader as PM-Movie-2). Left/Right move along the focusable
  actions and stop at the row's ends; the status pill is skipped. Down from the actions goes to the rail's remembered
  card, else its first; Up from the rail returns to the remembered action, else the entry action.
- **PM-Req-3** Select on Request sends one request (one at a time); the button reads Requesting… and ignores
  input until the server answers, then the row is rebuilt from the answer and focus stays in its place (the status
  pill being unfocusable, focus moves to the next focusable action, else the rail, as PM-Req-1). Cancel and Notify
  act at once, without a dialog (as tvOS `RequestDetailView`); a failure leaves the row unchanged and shows its message (B.2
  item 11) until the next action. An answer moves focus only within the row: where the viewer has gone elsewhere
  meanwhile (the back bar, the synopsis, the rail), focus stays there. (owner 12-29)
- **PM-Req-4** Select on a rail card opens that title: its Detail page when it is in the library, else its Request
  Detail (pushed; Back returns to the card). The rail never scrolls the page (B.2 item 11).

### Requests (owner 12-16; `ui-pages.md` B.2 item 12)
- **PM-ReqList-1** As a library landing (PM-Home-1, PM-Home-2): top bar → rows [remembered]; entry on the first card of
  the first row. The rows carry no Explore all card. The hero follows the focused card after the landing dwell.
- **PM-ReqList-2** Select on a card opens it: its Detail page when the title is in the library, else its Request Detail
  (pushed; Back returns to the card). Hold Select (500 ms) or Menu opens the card's request actions (the standard
  action dialog). An answer to an action moves focus only while the page has it: a viewer who has gone to the top bar
  meanwhile stays there, and Down enters the page beside the card that went (RT-4). (owner 12-29) Back goes to Home
  (BK-1).

### Calendar (day view; sliding strip and picker, owner 12-05; provisional, see `ui-spec.md` B.2 item 6)
Layout: `ui-spec.md` B.2 item 6.
- **PM-Cal-1** top bar → button line [month button] → day strip [selected day] → day grid [first card]
  (owner 12-05: two header lines). Down from the bar enters the strip (it is the page's entry place); Up from the
  strip goes to the month button, Left/Right on the button line move between the month button and the filter, Down
  returns to the strip, and Up from the button line goes to the top bar (TB-2).
- **PM-Cal-2** Every day can be selected (owner 12-05: the strip slides through every day, so each one it stops on
  loads; an empty day shows the empty state). On the strip, Left/Right move the selection one day; the strip
  slides and the selected day stays in the middle slot. The strip slides at once; the day's grid loads only once the
  selection has rested TM-14 (owner 12-07), so moving across several days loads only the last one. Until then the
  previous day's grid stays. Down or Select on the strip during the dwell loads the selected day at once, then
  enters its grid (PM-Cal-3). [variant] Week jump where the platform has shoulder
  buttons (Xbox LB/RB): the selection moves 7 days. TV remotes without them have no week jump; the picker covers
  long jumps (owner 12-05).
- **PM-Cal-3** Down from the strip, or Select on it, focuses the first card of the day grid; inside it the grid
  pages' rules apply, and Up from its first row returns to the strip. Changing the day replaces the grid and
  scrolls it to the top. An empty day has no grid: Down from the strip does nothing. Back from the grid returns
  to the strip, then BK-1.
- **PM-Cal-4** Today is selected when the page opens (TB-6) and after the picker's Today, with or without releases;
  it is not kept across visits (the official apps open on the current week too). Any day without releases under the
  current filter shows the empty state (`ui-spec.md` B.2 item 6).
- **PM-Cal-5 Data** (Deviation, owner 12-05: no Monday–Sunday week pages). One `/api/v2/calendar` request per
  calendar month (`start` = the 1st, `end` = the last day, `timezone` and `filter` as the official apps send them; the server caps a window at 31 days, silo-server `cdf344f9d`
  `internal/apiv2/home.go`), for the current filter. Load the selected day's month; when any of the strip's seven
  days falls in the previous or next month, load that month too. Keep about three months (the selected day's and
  its neighbours) and drop the farthest. Selectable range 1900-01-01 to 2100-12-31: past either end the move does nothing. A
  failed month shows the error state in the grid's place (ST-2) and keeps the strip usable.
- **PM-Cal-6 Picker** (opens on Select on the month button; ST/overlay rules of §8 apply).
  - Opens on the days level of the selected day's month, focus on the selected day.
  - Directions move between cells; Up from the first row reaches the title: the button on that half of the
    grid when there are two (the middle column takes the first), nothing on the years level. Left and Right move
    between the title's buttons and do not page there. Down from the last row reaches the Today button. Moving past a grid's left or right end, or the shoulder buttons where the platform has them, pages: a
    month on the days level, a year on the
    months level, a decade on the years level (bounded by 1900–2100). Focus keeps its column when it pages.
  - Select on the title's month opens the months level, on its year the years level. Select on a month or a year
    returns straight to the days level with it (owner 12-11).
  - Select on a day selects it (empty or not); the picker closes and focus returns to the strip.
  - Today selects today and closes, from any level.
  - B returns to the level this one was opened from; on the days level it closes the picker without a change and
    focus returns to the month button.
- **PM-Cal-7 Filter** menu (B.3 item 3): Select on a choice reloads the loaded months for it and keeps the
  selected day.

### Grids (Library Browse, History, Watchlist, Favorites, Collections, Section, Person)
- **PM-Grid-1** header controls [first, Sort on Browse] → grid [remembered].
- **PM-Grid-2** Down from a card with nothing directly below stays put: it never moves sideways onto a short last
  row (owner 12-11; deviation: the official clients land on that row's last card). Down on the last row stops,
  except onto a shown "load more" Retry below the grid. In Collections with shelves (sections start new rows) a
  section's short last row works the same way: Down from a card with nothing directly below in the next section
  stays put. (owner 12-02, 12-11; shelves owner 12-08)
- **PM-Grid-3** Library Browse: Right from the last card of a row (its last occupied column, so a short last row
  counts) → the A–Z column, the same one "Jump to letter" opens (ui-spec B.2, A–Z column);
  Left or Back from the column returns to that card or button (named exception to FR-2). The chosen entry is the
  grid's current letter; with no letter set it is All, the default filter (owner 12-05). A–Z entry: the chosen
  entry (Roku; tvOS picks the nearest by position). Up/Down move one entry without wrapping (held keys
  repeat); Right does nothing. A applies the letter and closes: the grid reloads at that letter, and focus goes to
  its first card when the column was opened from a card, or back to "Jump to letter" when opened from it. The grid
  changes only on A, never while the highlight moves (one server request per pick). (owner 12-04)
- **PM-Grid-4** [scaled] A title's card that has held focus for TM-5 has its title read ahead (an episode's or a season's
  also its series), so that Select opens the page with its data; Search's results too. Home and the library landings read
  two cards to each side of focus as well. Nothing is read while focus is on the top bar or a button, and never more than
  the page itself reads first. A platform short of memory or bandwidth may leave it out. (12-23)

### Search
- **PM-Search-1** field → filters → People rail → results grid. Empty results: focus stays in the field; a failed
  search focuses Retry, except while focus is in the field (typing never loses focus).
- **PM-Search-2 Titles to request** (owner 12-29; `ui-pages.md` B.2 item 5): the results grid → the rail "Available to
  request" [remembered, first at the start]. Down from the last row of results goes to it, also where no card is right
  above it; Up goes back to the result that had focus, without results to the People rail, else to the filters.
  Left/Right as on any rail. Select opens the title: its Request Detail, or its Detail page when the library has it by
  then (as PM-ReqList-2); Back returns to the card (RT-5), whose clock mark shows what was done there. Hold Select and
  Menu do nothing on these cards.
- **PM-Search-3 When it comes:** the request search starts with the library's, from two characters on, once per pause
  in typing. The rail appears when the last page of results is there, so nothing on screen moves for it. While it is
  read, and when it fails or finds nothing, there is no rail and no message: the library's results are the page's
  answer. Only with no results in the library the page waits for both before it says "No matches". The filter
  "Request" reads its own pages and says it when that fails.

### Settings
- **PM-Settings-1** category rail [selected] ↔ content rows: Right enters the content, Left returns to the rail
  (named exception to FR-2).
- **PM-Settings-6** A row with several values opens a panel over the dialog scrim: title, one hint line, the values as
  a list; the current value carries the check and focus enters on it. Up/Down move (no wrap), Select stores and
  closes, Back closes. A list longer than the panel scrolls with focus. (owner 12-07, render
  x-settings-choice-panel; inline cycling rejected)
- **PM-Settings-2** An on/off row flips on Select; its value reads On or Off. No panel. (owner 12-07, tvOS
  TVSettingsToggleRow)
- **PM-Settings-3** A panel applies nothing until Select; Back closes it with nothing changed. Where a value's look
  matters (subtitle appearance, accent), the panel shows a sample that follows focus. (owner 12-07, tvOS picker sheet)
- **PM-Settings-4** Rows that only matter when another setting allows them stay visible and focusable, dimmed;
  their description (ui-pages B.2 item 8) says why and names the setting that unlocks them; Select does nothing. They never appear or vanish. (owner
  12-07, tvOS TVSettingsNestedGroup; Bale v1 hid them)
- **PM-Settings-5** When a panel or confirm dialog closes, focus returns to the row that opened it (RT-1). An action
  row (speed test, reset) shows its result under the row; a destructive one confirms first, focus on Cancel
  (PM-Overlay-1).
- **PM-Settings-7** A setting the server decides by (the audio language: the server names each file's track) is stored on
  the server, for this device or for the profile, never only in the app; otherwise it has no effect. A change of it drops the
  titles read before, so that the next page shows the new choice. (12-24)

### Overlays
- **PM-Overlay-1** One zone [first safe action; a destructive dialog defaults to Cancel]. Directions never leave it.

## 7. Returns and focus memory

What comes back when the viewer returns to a page (Back, end of playback, closing an overlay).

- **RT-1 One store, written as focus moves,** never read from the screen when the page leaves. Each page entry on
  the back stack keeps its focused zone and, per zone, its remembered item. (owner 12-03, after ~25 fixes that read
  position back from the screen)
- **RT-2 Keys are identities:** zone = the row's server id; item = the content id. A grid uses the content id; a
  profile list the profile id; Calendar day + content id. Index and on-screen slot are kept only as hints for an
  item that is gone. (Android D §3)
- **RT-3 Position is computed, never saved:** on return, find the item by id (else the index hint, FR-7), put it in
  its remembered slot where the row allows, and lay the page out at those offsets before its first frame.
- **RT-4 Changed data:** item moved in its row → follow the id, keep its slot where possible; item gone → its
  neighbour at the old index; row gone → the nearest row below, else above; rows added above → the remembered row
  keeps the anchor line. An item is never followed into a different row.
  History, Watchlist, Favorites and For You's rows (owner 12-29) are read again on every return, behind the cards
  already shown: only a changed list is drawn again. (Android TV refreshes them on every resume; 12-23)
- **RT-5 Return targets:** from Detail → the card that opened it; from a row's grid → Explore all; from a person
  page → the cast card; from the player → the page that started playback, on the same item, with its data re-read
  (Continue Watching updated; Deviation: Home re-reads its rows during playback, owner 11-29).
- **RT-6 Lifetime:** a page entry's memory lives while the entry is on the back stack; Home's survives tab switches
  and playback. Ids and small numbers only.
- **RT-7** The return shows the focus visual and does not animate the scroll (the page appears in place).

### Scrolling (owner 12-08, after console 0.2.999–0.2.1002)

- **SC-1 Focus scrolling always slides.** In every row, grid and list a focus move that scrolls animates (TM-2 timing).
  The only jumps are a page's first frame and RT-7 returns. No other rule (a fade band, a focus-ring margin) may turn
  the animation off; such a rule changes the target instead.
- **SC-2 One owner per scroll.** A focus move issues exactly one scroll target for its container, from the code that
  moved focus. Focus events, the platform's bring-into-view and other handlers must not start a second scroll.
- **SC-3 Targets from destinations.** A new target is computed from the previous target (where a running slide will
  end), never from the offset sampled mid-slide; a new move retargets the running slide without a jump.

## 8. Overlays

- **OV-1 Opening** an overlay remembers its opener, makes everything behind it unfocusable, and focuses its entry
  item (PM-Overlay-1).
- **OV-2** While open, it is the only zone (FR-2 and FR-5 apply inside it).
- **OV-4 Levels of a menu:** Left goes back one level like Back, in every menu with levels ("…" on a title page, Filter);
  on the first level Left does nothing, unless the menu opened beside its button, which it closes onto. (owner 12-29)
- **OV-3 Closing** (Back, a choice, or Cancel) returns focus to the opener; if the opener is gone, FR-7 applies on
  the page. (Android D §2; tvOS l.174)

## 9. Loading, empty and error states

- **ST-1 Every page has a focus owner from its first frame.** While content loads, focus sits on something that can
  hold it (the bar, a placeholder or the page's first control); Up from there reaches the bar on landing pages.
- **ST-2** An empty page or zone offers an action (Refresh, Back); an error offers Retry. Focus goes to that action.
  Home, where the app starts, also reads again by itself 1, 2 and 4 s after a failed first load, behind the error, when
  the failure can pass (no answer, a busy server or its own fault); content that comes takes its place, another failure
  changes nothing on screen. A Retry that fails starts the tries anew. (owner 12-29)
  **Failed pages load by themselves** (owner 12-29, phones via Mobale and the TV). When the server answers again after it
  didn't, or the app comes back on the screen, the page on screen reads again what failed for a reason that can pass, as
  if Retry were pressed, once each time, so that a page that keeps failing isn't asked without end. So do Home's rows
  kept from before when their read failed, and parts missing on a page or in a long list on screen. A page that is
  returned to does the same with what it lacks. What the server refused stays as it is. Focus stays in the top bar or in a
  text field when it is there; else it goes where Retry leads.
  A load that got no answer asks at once whether the server is there, so the offline pill comes with the error. When the
  server is there after all, that counts as its return, at most once a minute and three times in a row; what failed again
  within the minute has its turn after it (parent, for the TV; phones may).
- **ST-2a A film goes on by itself after a lost connection** (owner 12-29 for the TV; 12-17 for phones, via Mobale). A film
  that stopped because the server or the network was gone goes on where it stopped once the server answers again, and stays
  paused if the viewer had paused it. So does one that couldn't start for that reason. Every other player error waits for
  Retry. **TV:** only within TM-19 of the error, so that no film starts in an empty room later, and at most three times
  until the film has come a minute further, so that one that keeps failing comes to rest (parent). **Phones:** not before
  the player can be seen, so that nothing starts on a locked phone (Mobale).
- **ST-3** A row that fails to load is left out; the other rows stay usable.
- **ST-4** Loading spinners never take focus and never trap it.
- **ST-5 A placeholder is seen or not shown.** A page skeleton or loading card appears on the first frame the page is
  visible (never only while the page is still transparent or off screen) and stays until real content replaces it in
  place. Content already in memory shows at once with no placeholder. An interim image of another shape never stands
  in for a placeholder (owner 12-08: Calendar showed posters in wide cards; Collections built its skeleton unseen).
- **ST-6 A page that can't draw shows the error state.** When a page's drawing layer fails to open (a Rust page on
  Bale), the page shows the error state of ui-pages B.2 item 4 in the platform's plain controls: heading "This page
  couldn't open", Retry (focused), which opens the page again; Back works as on the page. No second copy of the page
  is kept as a fallback (owner 12-17, C# page deletion). The shell bar does the same on its own: it tries again on
  the next page or resume.
- **ST-6a A dialog that can't draw takes its safe answer** (owner 12-17, C# dialog deletion). When a dialog's drawing
  layer fails to open (sign-out, leave, connection, account and request confirmations, the PIN pad, the link dialog),
  the dialog counts as answered with its safe choice at once, as Back would answer it (Cancel, Stay, close); nothing
  destructive or account-changing happens. A toast "This couldn't open" shows where toasts can, and the failure is
  logged. No second copy of the dialog is kept as a fallback; the next opening tries again.
- **ST-6b The player keeps playing when its controls can't draw** (owner 12-18, C# player deletion). When the
  player's drawing layer fails to open (the start and buffering screens, the on-screen controls, the pills, Up Next,
  the Options shelf, the stats pane), the video, audio and subtitles go on as they are: nothing pauses, stops or
  seeks because of it. The press that called for the layer does nothing else, a toast "This couldn't open" shows and
  the failure is logged; Back still leaves the player and saves progress as usual. The next press that would show
  the layer tries again. A start that fails for a playback reason still shows the player's error state. No second
  copy of the controls is kept as a fallback.
- **ST-7 A press always has an answer:** when what it opens can't be found (a cast member the server has no page for),
  the toast "This couldn't open" says so and focus stays where it is. (owner 12-29)

## 10. Player

The player keeps its own input handling; only Back and overlay rules come from this file. (owner map, Deviation
from Roku/tvOS where Left/Right skip with hidden controls)

- **PL-1** Controls hidden: any direction or Select reveals the controls with Play/Pause focused; Select never
  pauses or resumes on its own (owner 12-08), so pausing is a second Select on Play/Pause. Exception: while a timed skip button
  shows (PL-12), Select presses it. Media Play/Pause keys, and Space on clean playback, still toggle at once.
- **PL-2** Triggers: tap = 10 s back / 30 s forward, applied on release; hold longer than TM-8 = steady
  rewind/fast-forward.
- **PL-3** Shoulders: previous/next chapter.
- **PL-4** Controls hide after TM-9 without input.
- **PL-5** Media-remote keys keep the platform's standard mapping. A remote's Select acts as Select on every part of the
  player, however the platform names the key (on Xbox also "navigation accept"). (owner 12-29)
- **PL-6 Back order:** close an open panel or menu → take down a timed skip button (PL-12) → hide the controls → stop and
  leave (RT-5).
- **PL-7 Start screen** (owner 12-08): until the first frame plays, only Back (or the media Stop key) acts; no
  controls, transport or Options open. While the title's logo loads, the logo slot stays empty (no
  title text first, then a swap; owner 12-08: the logo is usually cached from the page just left); the title text shows
  only when the title has no logo or the logo fails to load. The start screen keeps the art it first showed until it
  fades out; its logo is not released by the playback memory teardown.
- **PL-8 Leaving the app** (the platform's Home, or another app in front) ends the viewing, as on Apple TV and
  Android TV: the position is saved, the session ends and the player closes. Back in the app the viewer is on the page
  the player was opened from, which comes back as after Back (RT-5); never on an error, and nothing plays by itself.
  What only lies over the app (the Xbox Guide) changes nothing: the film plays on. (12-23)
  **Phones** (via Mobale 12-29): leaving the app doesn't end the viewing. The film goes on in picture in picture or in
  the background, as in Silo's phone apps.
- **PL-9 Subtitles and the controls:** while the controls are up, the lines they would cover stand above them, and
  return as the controls go (160 ms each way). A line with its place elsewhere, at the top of the picture or over a
  sign in it, stays; it makes room only where a raised line would touch it, and no line leaves the picture. This holds
  for every kind of subtitle. Under the Options shelf and on the start screen no subtitles show. (12-23)
- **PL-10 [scaled] Resume:** a title resumes a little before where the viewer stopped, so that they find back into the
  story: 7 s before (one stopped within its first 30 s goes on exactly there). Where a picture can only come at once from a
  keyframe, the player starts on the last keyframe between 12 and 4 s before the stop when the title has one there; any
  other place has to be decoded from the keyframe before it first. Without one it starts 7 s before. Start Over, a place
  chosen in the app and a jump while playing land exactly (AV1, which the Xbox app decodes itself: on the keyframe before
  the place). A play left before its first picture changes nothing: the title stays where the viewer had stopped.
  (Deviation, 12-23)
- **PL-11 Next episode** (Settings, owner 12-24): *Auto-play* opens the Next up prompt before the end and starts the next
  episode when its countdown is over; *Ask* opens it without a countdown and waits; *Off* opens nothing by itself, and the
  player closes at the end as after Back (PM-Series-5). With Off, the player's own Next Up button still opens the prompt,
  without a countdown; the player closes at the end all the same. "Auto-play next" in the Options shelf reads Off with
  both Ask and Off; Select there turns auto-play on, and from auto-play goes to Ask.
  **Back while the next episode is on its way** (chosen, or its countdown over, and not on screen yet) stops it, as Hide
  does: nothing starts, and this episode plays on; when it has ended, the player closes. In the last moment, when this
  episode is already closing for the next one, it can't play on: Back then closes the player, as when the episode has
  ended. **An episode that ends before the next one is known** (Auto-play and Ask) stays on its last picture with the
  waiting mark for at most 5 s, asking again when the first question failed; then the prompt comes as at any end, or the
  player closes when there is none. Back closes it at once. (owner 12-29; Android TV also asks again at the end)
- **PL-12 Skip buttons** (owner 12-26): Skip Intro, Skip Recap and Skip Credits each show for 10 s once playback runs into
  their part, and so does Watch Intro after an intro that was skipped by itself. The button has focus as it appears, so one
  Select skips; Back takes it down for good. A pause holds its time. When the time runs out nothing is decided: going back
  into the part shows it again, and while the controls are up it is there without a time, reached by Up from the bar. One
  button at a time: the intro's before the others, and Next up before Skip Recap and Skip Credits. "Skip intros" set to
  Never or Always says nothing about recaps and credits, which always ask, unless "Skip credits" is on.
- **PL-13 Subtitles that can't be loaded** are asked for once more after 10 s, text and picture subtitles alike, while
  the same track is still chosen. (owner 12-29)

## 11. Timing

| ID | What | Value | Sources and notes |
|---|---|---|---|
| TM-1 | Focus visual change | 120 ms | |
| TM-2 | Rail scroll animation | 250 ms, ease-out cubic | Bale; owner to feel-test |
| TM-3 | Held-direction pace in rails | 250 ms default, adapts 80–600 ms to how long a move takes to draw | Bale; no official value |
| TM-4 | Menu preview dwell on a tab | 250 ms | tvOS/Roku |
| TM-5 | Hero and prefetch settle (focus rest before the hero changes art / prefetch plans) | 150 ms | Roku l.848 |
| TM-6 | Page transition (input dropped, FR-9) | the page fade: 300 ms, both pages crossfading, cubic-bezier (0.4, 0, 0.2, 1) | owner 12-25 (decision 60); was Android TV's 500 ms |
| TM-7 | Caption marquee start delay / rest at end | 1 s / 1 s | |
| TM-8 | Player trigger hold → steady seek | 250 ms | owner map; Roku 300 ms |
| TM-9 | Player controls auto-hide | 5 s | |
| TM-10 | [scaled] Season tab dwell before switching | per platform: Xbox 70 ms | Xbox has the headroom for tvOS's 70 ms (owner 12-03); Roku uses 300 ms, likely for its weaker hardware; a low-end platform picks a longer dwell |
| TM-11 | [scaled] Seasons kept loaded on the episode rail (PM-Series-6) | per platform: Xbox 5, neighbours read in the background | tvOS keeps 5 (owner 12-03: match tvOS on Xbox); Roku keeps 3 and reads a neighbour 2 cards before the end, sized for 512 MB devices (Roku spec §5.9) |
| TM-12 | Menu open fade | ~120 ms | from the v1 ui-spec (draft); check against tvOS |
| TM-13 | Top-bar rest ↔ focused fade (TB-7) | 150 ms | owner 12-04; tvOS uses its 200 ms normal duration, ease-in-out |
| TM-14 | [scaled] Calendar day dwell before the grid loads (PM-Cal-2) | per platform: Xbox 150 ms | owner 12-07; same as TM-5 |
| TM-15 | Loading animations (B.4 Loading) | skeleton sweep 1.6 s per pass; Bale mark 1.5 s per cycle, bands 180 ms apart; player start bar 1.4 s; all stop with system animations off | owner 12-07 chose the look; values Bale's |
| TM-16 | [scaled] Grid prefetch depth | per platform: Xbox ask for the next page when the rows left past the focused or last visible row are ≤ max(4, rows focus covers in 1.5 s), capped at one page of rows; one request at a time; the Bale mark shows only while focus sits on the last loaded row | 1.5 s covers a remote page read (~0.5–1 s, estimate) plus the idle slowdown; owner 12-08 (fast browse stalled) |
| TM-17 | Toast (ui-components B.3 item 6) | shown 4 s; fade in and out 150 ms | 12-17; 4 s is what the Requests toast used |
| TM-18 | Wait for a slow logo on Detail before the title shows as text (ui-pages B.1 "Title slot on Detail") | 700 ms | owner 12-22; the page's value before 12-17 |
| TM-19 | How long after its error a film may still go on by itself (ST-2a, TV) | 5 min | owner 12-29 |

## 12. Platform input maps

| Input | Xbox (gamepad / media remote) | Keyboard | Notes |
|---|---|---|---|
| directions | D-pad, left stick | arrows | |
| Select | A | Enter, Space | |
| Back | B (system Back) | Escape, Backspace | Backspace edits text while a text field has focus |
| Menu/Options | Menu | | |
| shoulders / triggers | LB/RB, LT/RT | Page Up/Down | player (IN-4); Calendar week jump and picker paging (PM-Cal-2, PM-Cal-6). TV remotes have none: rules that use them must work without them |
| player stats | View | I | debug readout |
| tap / press and hold (touch screens) | | | tap = Select on that spot; press and hold = Menu/Options on it: the card menu on any card (`ui-components.md` B.3 item 4), the episode menu on the rail (PM-Series-8) |

(Other platforms add their column when they need one: tvOS Siri Remote, Roku remote.)

## 13. Deviations from the official apps

| Rule | Ours | Theirs | Owner |
|---|---|---|---|
| PM-Cal-* | day view: the strip selects one day, the grid shows only its releases; focus enters on the selected day | a week of day rows; the strip scrolls to a day; tvOS focus geometric | 12-02, 12-05 |
| Detail action row | only Play/Resume is always labelled; Restart, Trailer, Watchlist show their label only while focused | every action labelled | 12-06 |
| PM-Detail-Scroll | the focused section rests in the first section's entry slot near the bottom; the page slides up | tvOS centres the focused section (TVDetailFocusScroll) | 12-08 |
| Season tabs | the focused tab expands with "N left" or "N episodes"; a started season's unwatched share is shaded; new Bale string `detail_episodesLeft` | plain season tabs; Android TV shows "N episodes" at the right of the Episodes header | 12-06 |
| Wide card art | missing wide art falls back to logo over blurred poster, logo, or the whole poster over its edge colours; still-less episodes show the series logo over blurred series art | not checked in the official apps (Bale before: cropped portrait poster; still-less episodes empty) | 12-06 |
| Calendar order | a "00:00" wall-clock entry sorts with the untimed entries at the end of the day, by title | kept in the server's order (first, as midnight), shown without a time | 12-05 |
| Calendar card art | a hidden (spoiler) episode still is replaced by the series' wide art | the still is shown blurred (24 px) | 12-05 |
| Spoiler art on Home and landings | a hidden (spoiler) episode still is never shown: a progress card's art is reselected at once when Mark watched/unwatched changes it; the landing marquee uses the series' wide art, or no backdrop when the series has none | not checked in the official apps | 12-07 |
| PM-Cal-2, PM-Cal-5 | sliding day strip, selected day in the middle; month requests | Monday–Sunday week pages with previous/next week | 12-05 |
| PM-Cal-6 | month/year picker from the month button, with Today | none (week arrows only) | 12-05 |
| ui-spec §2.2 | per-profile accent override in Settings | server accent only | 12-05 |
| PM-Movie-2 | synopsis reader on Up (any text) | tvOS dropped its reader | 12-02 |
| PL-1, PL-2 | directions reveal controls; triggers skip | Left/Right skip with hidden controls | owner player map |
| PL-10 | a resume starts on a keyframe 4 to 12 s before the stop, else 7 s before it | always 7 s before, adjustable ("Rewind on resume") | proposed 12-23 |
| RT-5 | Home re-reads its rows during playback | re-read after return | 11-29 |
| BK-1.4 | Back from a landing page goes to Home | same as Roku (tab content → tab → Home) | 12-02 |

## 14. Open questions for the owner

- Player on TV: should it get previous/next episode buttons and the chapter cuts plus current chapter name on the
  timeline, as the phone player now has (ui-components B.3 item 5, touch screens)? Today the TV jumps chapters with
  the shoulders (PL-3) and lists them in the Options shelf. Owner 12-17: revisit after the Rust port is finished.
- Search: should Enter on the on-screen keyboard do something (close the keyboard and move focus to the first
  result)? Today it does nothing (TI-3), as in the XAML app.

## 15. Not covered yet

Long-press menus on non-touch remotes (touch: §12, PM-Series-8); focus when the focused item is removed while an overlay is open.

## 16. Platform tiers

Which form each **[variant]** rule takes, and where the **[scaled]** values come from. A platform joins this table
when a client for it is planned; its tier is set from measured limits, never guessed.

| Platform | Tier | Measured limits | Variant choices |
|---|---|---|---|
| Xbox Series X\|S, One (Bale) | full | app memory 3328 MiB, GPU budget 2857 MiB (Series X, measured 11-20) | PM-Series-3 full (owner 12-03: minimal risk on Xbox) |
| Roku (official app, for reference) | constrained | 512 MB devices (Roku spec, implementation plan §4.8) | PM-Series-3 full with a 3-season window: it shrinks the window rather than falling back |

Roku shows the order to follow: shrink the **[scaled]** value first; take a fallback form only when the smallest
window still doesn't fit.

## 17. Screen readers

For the TV and console apps. The phone app has none planned (owner 12-29, via Mobale).

- **SR-1 Every move is heard** (owner 12-29). Whatever takes the focus is said by its name, once for each move, also when
  the same title stands in two rows, or something else takes the place of what had the focus. Nothing is said while the
  focus rests and only what is around it changes.
- **SR-2 First where, then what** (owner 12-29). When a move leads into another row, page, bar, menu or dialog, its name
  comes first and what has the focus after it; a move inside it says only what has the focus. A row is called by its
  heading, a rail of episodes by the season of the card, a page without rows and everything outside a row by the page's
  name.
- **SR-3 A card says its place** (owner 12-29): "Continue Watching, Big Buck Bunny, 1 of 16". A card counts within
  its row (Explore all counts as one), an episode within its season, a card of a grid among all titles of the list as
  soon as the server has said how many there are, else among those that are loaded.
- **SR-4 A page that opens is heard once** (owner 12-29, after a series page said its name twice). Its name is said together
  with the first thing that has the focus, not before. Play on a series is called by its episode ("Play S01E01"): while
  that is still being read, the page waits up to 1 s with what it says, and then goes by "Play". A move of the viewer's
  ends the wait.
