# UI decision log

Why the spec says what it says: who decided, when, which renders were compared and what was rejected. The rules
themselves live only in `ui-spec.md` and `behavior-spec.md`; this file never overrides them. Render names refer to
generator outputs (not in Git). Newest decisions are added under their area.

## Foundation (ui-spec Part A)

- **Font** (owner 12-02): Inter. Compared on real pages and rejected: Figtree (no Greek, Cyrillic or Vietnamese,
  9 % smaller lowercase), Manrope (harder to read), plus 15 other open fonts checked for coverage.
- **Badge font** (owner 12-03): Plus Jakarta Sans, the web client's badge font, for badge text on artwork only.
- **Edge fade** (owner 12-02, made symmetric and seamless 12-03). Rejected: hard cut at the screen edge (chops
  titles), cut at the safe line (no hint), and the first build's per-card 50 % → 0 fade starting at the safe line
  (left side vanished, a visible line mid-scroll).
- **Card badges** (owner 12-03: "no reason the badges should deviate from what I see on the Web"): drawn exactly as
  the server's card-overlays settings and the web client say. The live picks of 12-03 (5 epx, 1 epx gap, Pill 0.3 em)
  were made against Bale's non-matching rendering and were superseded by that rule; wide cards use the reference
  size (owner 12-03 picked the same live). Caps centring fixed in the app 12-04 (0f4d214a) and in the renders 12-04
  (09e07dde), after the renders were found still drawing the old badge.
- **Small text** (12-01, concern 1): tvOS sizes over Microsoft's minimum (D10).

## Hero and rows (ui-spec B.1)

- **12-02:** Home's button band stays empty (option A: hero identical to Detail, nothing moves). Posters 8 across
  (at 9 the badges cover too much); this lifts the first-row line to 314.5 so the hero synopsis is 2 lines (every
  synopsis opens in full) and the logo slot stays 66 tall (render v10-p8-pages). Labels stay in mixed case.
- **Details line** (owner 12-02): one plain line replaces the VERSION/AUDIO/SUBTITLES strip and the TMDB pill.
- **Rating boxes** (owner 12-08): scores in small boxes in each source's true colours with a contrast outline, so
  sources stay distinguishable without the TMDB pill's width. Rejected: coloured star or number only (B, C; ambiguous with
  several sources), short names in brand boxes (E; too close to the brands' logos, which Silo avoids).
- **Text on artwork shadow** (owner 12-08): 25 % (compared 0–55 %); one shared token for all text on artwork or video.
- **Resume progress** (owner 12-03, "Tint"): replaces the progress bar band under the button.
- **Detail action row** (owner 12-06, option C): fully labelled buttons (A) overflowed in long languages (Ukrainian
  labels ~74 % wider than English, Inter measured; the row ran into the art and pushed "…" off screen). B (every
  button collapsed like the nav bar) hid Resume's time left and progress once focus moved; C keeps Play/Resume
  labelled and collapses the rest. An adaptive variant (labels when they fit) was offered and not taken: the page
  would look different per language. Checked on a series page in English and Ukrainian before approval.
  Worst case over all 44 upstream languages (Bulgarian, Start Over focused: 640 of 852 epx, the row reaching about
  three-quarters of the screen, collapsed circles over the backdrop) rendered and accepted by the owner 12-06.

## Pages (ui-spec B.2)

- **Leave confirmation** (owner 12-08, render o-leave): Back on Home asks "Leave Bale?" (Stay / Leave, Stay
  first, Back = Stay). A deliberate deviation: no official app confirms; stray Backs from a remote or a gamepad
  closed the app too easily. Rejected: "Press Back again" notice (two quick Backs still quit).
- **Top bar** everywhere the landing's bar, so it never moves between pages (12-04).
- **Grid pages** (owner 12-04, option G1, render g1-aligned): replaces the bottom-anchored grid (v12-grids).
  Fade under the header instead of content behind it: owner-approved direction 12-04.
- **Empty states** centred on the screen, not in the box under the header (owner 12-04).
- **A–Z**: no side strip at rest, so grids keep the rail size; "Jump to letter" control (v12). Chooser as a
  right-edge column (owner 12-04, with input from people using the other clients: keep it on the right). Concepts
  compared 12-04: A edge column, B letter row in the header, C side sheet, D letter wheel, E column in the last grid
  slot; picked A+D "magnified column" (render x-library-az); final OK 12-04 after the re-render on the cleaned spec
  (chosen letter in derived accent text, bold). Rejected: a large preview letter beside the column (busier), top
  letter row (B), side sheet (C), wheel (D: 7 letters visible, no overview), the last grid slot (E). Header above
  the scrim with "Jump to letter" selected: proposed with the re-render, taken with the OK.
  All as the grid glyph (owner 12-04, after the console check): the word in the one-letter chip "doesn't line up,
  it's not clean". Compared: All at 8u in the same chip, the glyph, All as a fixed pill above #–Z. Glyph picked; a
  6u size floor for the glyph (and for #) rejected: with the highlight away from the top, today's sizes read cleanest.
  All takes the accent when no letter is set (owner 12-05: All is the default, and the accent marks the current
  position); the console had marked only a chosen letter.
- **Calendar** (owner 12-02, option A, render v14-calendar-A): agenda. Rejected: day tiles (v12), stretched tiles
  with thumbnails (v13), one poster row (v14-B). Owner 12-04 kept it over the hero/aligned options C1/C2.
- **Calendar header and day strip** (owner 12-05, renders in the 12-05 session: t-closed, e-open, the worst-case
  sheets p-bg / p-cs / p-ar / x-sheet, picker levels r-sheet2). Path:
  - Day pills: weekday over number (two lines, 52 × 36) after measuring all 39 languages. Rejected: "Wed 30" on one
    line (CLDR Vietnamese "Thứ 4, ngày 30" made the strip 858.5 epx, wider than the content), numbers only (the
    weekday is the useful part), narrow pills sized for English. Indicator options A/B/C compared; the release dot
    gave way to accent numbers (below).
  - Week arrows (bold chevrons, 12-05 morning) and the "This Week" title replaced by a sliding strip (owner idea):
    the selected day stays in the middle, outer pills fade. It removed the chevrons, which is what let the Bulgarian
    filter keep its label + ▾ (side space 168 → 204 epx). Weeks no longer page Monday–Sunday: a deviation.
  - Caption under the strip ("Calendar · This Week · December 2026", then relative words) dropped: the tab, the
    first row's heading and the month button say it all. The header block is centred between the bar and the rows.
  - Today pill beside the month button rejected: it doesn't fit in other languages; Today lives in the picker only.
  - Month button: month only, the shorter of CLDR LLL/MMM, the year only outside the current year; numbers ("12/26")
    not chosen (the owner preferred the name). Worst case in the shortest form: Arabic "أغسطس" 42.5 epx; Vietnamese gets "thg 10".
  - Picker: only the weeks the month needs (owner: it's a popup, resizing is fine) instead of a fixed 6 rows
    (superseded 12-11: one fixed size, always six weeks, so the title and Today never move; the title became two
    buttons, month and year, each opening its own level, as in mobale; as two separate pills they looked off to the
    owner, so they became one split bar as wide as Today, the focused half ringed in its own shape); title
    as a pill with a white label (reads pressable); Today with a white label; months and years levels with unlimited
    paging (bound 1900–2100). Marks: first drafts showed today, the selected day and the current year at once (the
    owner asked why two years were highlighted) → one mark per meaning: today on the days level, a faint "came
    from" band on the months and years levels.
  - Release days: the dot became accent-coloured numbers (owner 12-05), a named exception to "no accent labels on
    pills", because the rows carry the same information without colour.
  - Data: one request per calendar month (server window ≤ 31 days); about three months in memory.
  - Filter: one menu pill with upstream strings (Following, Trending, All); icon fallback not needed.
  - Reaching the month button and filter from the sliding strip: shortcuts (View/Menu), a "grab" mode on the strip
    and bumpers were considered; the owner chose two header lines (buttons above the strip, 12.5 epx gaps, render
    f-full with the safe lines; rows unchanged), so Up from the strip reaches them.
  - Selectable days: first only release days and today; then every day (owner 12-05, later: the strip slides
    through every day, so each one loads, and an empty day shows the empty state). Empty state: centred icon + line
    (option B) over a single line where the cards start (A, read as a failed load).
    Text: the web's per-day line "Nothing scheduled for {date}." for every filter (owner 12-05), over per-filter
    lines (Android's say "this week"; two would have been new Bale strings); the web's filter buttons left out.
  - Week jump on LB/RB, gamepad only: TV remotes have no bumpers (owner 12-05).
  - Rows: the agenda (selected day, then the following days, as the official apps list a week) gave way to a day
    view (owner 12-05, renders e-busy / e-few): only the selected day's releases as a top-anchored grid, no day
    heading, a white today bar in the strip. Bottom-anchored grids (d-head-busy, d-nohead-busy) left the header
    floating. Kept as **provisional** while the page shape is compared with the first-party apps (they show one week per page).
    A 12-05 note that the Android phone app lacks the All filter was wrong: it came from the demo account; the
    calendar works the same on Android mobile.
  - Day grid cards (owner 12-05): 4 per row, the standard wide card (renders w4-busy, g-grid). Compared: 5 per
    row (the agenda's 72u card; left a blank band once the day heading went), 7 per row for three full rows
    (r3-7: cut-off titles, tiny art), titles grouped by exact time (t-rails: sparse rows, most titles have no
    time) and by quarters of the day with rows of 5 (g-quarters: needs five new strings; on most days only
    Evening + no time). The grid already reads in time order (server order). Checked afterwards on the owner's
    server (Oct–Nov 2026): almost every title has a time (14 of 610 without), a median day has 10 titles (max 25)
    across 3–4 quarters, but 479 times are wall-clock only and can't be placed in the viewer's zone. Owner kept the
    grid (12-05): 10 titles fit about one screen of the grid, quarter rows would be sparse, and quarters can't be
    placed reliably without the zone.
  - Month button: month and year always (owner 12-05), CLDR yMMM; before, the year showed only outside the current
    year (the shorter of LLL/MMM otherwise).
  - No library filter (owner 12-05): the web client can narrow the calendar to one library (the server takes
    `library_id`); the Android apps can't. Bale keeps the single Following / Trending / All menu, which is cleaner.
  - RTL checked for size only (mirroring changes no sizes); the app-wide RTL pass is later.
- **Person** (owner 12-02, option 2, render v15-person-options): plain background, no title backdrop.
- **Search** (12-04): single header line; the People rail is a lead-in that scrolls away; result rows then rest on
  the grid pages' lines.

## Overlays (ui-spec B.3)

- Render v16-overlays. Long lists capped with a half-row hint (owner 12-02, render v18-long-list); two-line rows with
  details (owner 12-03, option C). Card menu "Details" entry (owner 12-02, concern 16).

## Components and memory (ui-spec B.4, B.5)

- Loading state, caption scroll (as tvOS) and decoded artwork in menus: owner 12-03. Top-bar menu settled and
  console-checked 0.2.878 (tvOS dropdowns).
- **Icon top bar** (owner 12-05): text pills gave way to Lucide icons in circles, the focused tab expanding into a
  labelled pill, Search first, the group centred. Text tabs at equal widths failed in 7 languages; natural widths
  fitted (Russian 51.5 spare) but crowded the bar once Search moved in. Current-page marks compared: accent bar,
  accent icon, accent dot; the bar chosen, under the icon and moving under the label on focus. This replaces the
  12-04 "no accent in the bar" rule. Icon set: Lucide (ISC), compared at stroke 1.5 / 2 / 2.5 → 2.
- **Back bar** (owner 12-05): pushed pages had no bar, so Back was only the controller key. For consistency they
  now keep the wordmark and get a Back button in the profile button's place, built like a top-bar tab. Icons
  compared: arrow-left, chevron-left, undo-2, corner-up-left, corner-down-left (reads as Enter), reply,
  circle-arrow-left, arrow-left-to-line → `undo-2`; then undo-2 at stroke 1.5 / 2 / 2.5 and sizes 16 / 18 / 20 →
  the top bar's own 8u and stroke 2, for consistency (stroke 2.5 looked heavier than the label).
- **Calendar card fallbacks** (owner 12-05): after the still and the wide art, a title's logo over its own blurred
  poster (owner: "works SO well", the direction to take), then the logo alone on the card fill, then the whole
  poster over its own edge colours (variant D), then the empty card. Compared first: the cropped poster (cut titles
  off), the whole poster over a blurred copy, blur strengths A–D, the logo on the art (rows of uneven text), the
  logo on a plain fill vs over its poster (hybrid chosen).
- **Wide card art elsewhere** (owner 12-06): the Calendar order replaces the cropped portrait poster on Home's
  progress rows (the crop kept a zoomed middle strip and lost the title). For episodes without a still the series'
  wide art alone was rejected: it repeats the page's own backdrop and reads like a real still; the series' logo
  over that art, blurred and dimmed, reads as "no picture" and matches the Calendar's logo cards.
  With title art off (owner 12-12): the same blurred, dimmed wide art without the logo, chosen over the empty
  card (too bare) and the plain wide art both apps drew (the rejection above).
- **Accent override** (owner 12-05): after the Calendar numbers and the accent bar, a study of server accents that
  read badly (grey, white, navy, purple, pastels, muted; sheets acc-sheet2, acc3/new-s). Explored and not chosen:
  a chroma fallback to the default blue (per colour mixed two accents on one screen; whole-accent broke "match the
  server"), OKLCH lightening instead of mixing toward white (navy and purple still washed out), a saturation floor.
  Chosen: keep the server accent as is and add a per-profile override in Settings (owner: "the easiest way
  forward"). Xbox colour filters cover colour blindness; a games-style colour-blind preset was not needed.

- **Sign-in pages, profile menu, sign-out, accent gradient** (owner 12-10): first v2 design of the sign-in pages,
  approved from renders. The password page's "Use your phone" help panel became the live code. Accent gradient:
  asked for pages without a backdrop; compared on Settings and Watch History with blue, red and amber accents;
  first chosen for the mostly empty pages only, because posters bring their own colour; extended the same day to
  the poster pages with no backdrop, because Watch History looked plain next to Settings (it fades out by the
  second row of posters). Signing out of a server's only
  account forgets the server: Apple TV does (one warning, two buttons); Android TV keeps it behind a separate
  "Sign out and remove", which was Bale's three-button dialog.
- **Profile and account pages** (owner 12-10): first v2 design, approved from renders. Deleting a profile moved from a
  small link under each picture into the editor; choosing a picture became its own page so the form fits one screen;
  Back replaced Cancel; the PIN and Kids badges came off the pictures (the PIN is a lock by the name).
  Change account's rows (owner 12-11): the pane-wide two-line rows became one line, as wide as the widest account
  needs. Also drawn: the rows at the right edge, and the text right-aligned in the row.
- **Separators in a line** (owner 12-11, ui-tokens §2.3 rule 8): the owner saw the rating boxes sit almost against
  their dot on the console (Rust and XAML landings: about one space before the dot, almost none after it) and asked
  for a formula so the spacing is always even. The approved renders already drew two spaces on each side of every
  dot, boxes included; the rule now says so: 2 × the font's space advance, measured to a box's outline.
- **Grid Down onto a short last row** (owner 12-11, behavior-spec PM-Grid-2): stays put. The official clients
  move to the short row's last card, and the spec said so since 12-02, but Bale's grids always stayed put (the rule
  that a vertical key never moves focus sideways). The owner kept staying put when the Rust grid raised the conflict.
- **Season tabs** (owner 12-06): the "8 episodes" caption after the tabs existed only in the generator (never in
  the app or the spec) and scrolled out of sight on long series. Compared: a counter pinned to the row's right end
  ("10 episodes" / "2 / 10"), the count in the focused episode's caption, a position bar under the rail, and the
  focused tab expanding with its count; the owner chose the expanding tab, with "left" for a started season and the
  total otherwise. For progress the owner rejected a light fill on watched parts (finished seasons looked selected),
  a line inside every pill (row of underlines) and a check mark on finished seasons; chose a darker shade on the
  unwatched part of a started season only. Checked over five backdrops: the row sits under the backdrop's bottom
  scrim, so art barely shows behind it.

- **Loading look** (owner 12-07). The console showed the platform's old dot ring in six hand-set sizes and
  colours. From nine ideas (arc, breathing arc, dots, bale bands, card trace, level bars, player start screen, page
  skeleton, app start) the owner chose: page skeletons for pages, the player start screen, the app start screen, and
  the bale bands as the one symbol for everything else. Rejected: rings and dots (generic), card trace (owner
  preferred the bands). Renders: `ui-layout-loading.py` (home, detail, grid, player, start, marks).
  Approved 12-07 after animated renders of each use. A lone mark under a heading looked sparse, so a section whose
  shape is known (Person works) uses a skeleton too (owner). Player buffering left as is until the owner reviews it.
  Console 0.2.980: the start screen waited for the spinner's 500 ms show delay (from Android TV's
  PlayerSpinnerVisibility), so starts opened on black first. Owner 12-07: drop the delay for the start screen only;
  buffering keeps it.
  The start screen keeps the title art (owner 12-07): removing it was tried, but the second logo seen on the console
  was the Detail page fading out, not the backdrop.

## Open items and ideas

Keep this list current: add an item when it comes up, remove it when it is decided (the decision goes above, the
rule into the spec).

**Pending decisions**

- Accent (draft in ui-spec §2.2, owner 12-04 "not final but for now yes"; maintainer 12-04: "Accent color's should
  just be based on whatever the server/user has set"). Focus and the primary button stay white for now. Where the
  first-party apps use the server accent: web primary buttons, focus ring, sidebar, progress bars, the player's
  timeline and selected row; tvOS and Android TV only the sign-in/profile backdrop tint; Roku none. Still to decide,
  ideas that no first-party app has: (1) selected-but-unfocused pills and tabs in accent tint + accent text (decided
  12-04: no, B.4 Pills), (2) Settings toggles and picker on-states, (3) loading indicators (decided 12-07: accent bands in the Bale mark, B.4 Loading),
  (4) the current top-bar tab while focus is in the page (decided 12-04: no accent; superseded 12-05 by the
  accent bar, Components below). Render: accent sheet (four
  accents).
  Owner 12-04: no non-neutral colour behind text (a server may pick an accent that breaks readability), so accent
  fills under labels (tint, accent primary button) are out; accent may be text, a line, a dot, an outline or a glow
  on neutral fills. Owner 12-04 (later): no accent-coloured labels on tabs and pills either; accent text stays
  where it marks a single item, such as the chosen A–Z letter. Bar under the label dropped (owner 12-04). Remaining
  Filter pills decided 12-04 (ui-spec B.4 Pills): the top bar's language on the page: white 10 % pills with 60 %
  labels, selected or active = 20 % pill + white label, focus = white outline cursor; no fill, bold or accent.
  Renders: Favorites, Calendar day pills (the release dot keeps its accent in every state, where the white fill
  forced it dark), grid header with A–Z open. Owner: "for consistency"; to be reviewed again on the console.
  Top bar decided 12-04 (ui-spec B.4 Top bar), after renders over the Moana backdrop, a pale sky, busy bright
  posters, flat mid-grey and the Movies grid: see-through pills, current page = firmer pill (45 % / 90 % vs
  35 % / 70 %) and white label (others 35 % at rest), focus = white outline cursor; no fill, no bold, no accent.
  Path and why: white focus fill clashed with white artwork (owner); grey focus fills (#B4B8C0 with dark text,
  #8A8F98 / #7C818A with white text) were either hard to read or close to the resting pills, and "something about
  the fill" still didn't work (owner) → outline cursor; bold current label rejected (owner: "bold doesn't work for
  me"); current label at 45 % vs others 35 % was too small a step → the step moved to the pill. Rejected earlier:
  accent tint, bar, glow, accent outline, dot (vanishes when dimmed), dim text without pills, collapsing the bar to
  the current page, current-page outline (white, then grey).
  First-party comparison (silo-apple TVTopMenuBar.swift, silo-android TvTopMenuBar.kt, silo-roku TopBar, all at
  12-04 heads): clear tabs with 62 % labels, current = white 14 % pill + 10 % hairline, focused = white fill,
  whole bar dimmed to 70 % at rest, no band behind it. Android TV added a shell-owned top scrim on 07-08 after QA
  found the tabs unreadable over posters (21c7a6925) and removed it on 07-13 to match tvOS "without a heavy
  top-edge shadow" (f8003f2ed). Over bright art their unfocused tabs fade into the image; Bale's pills are the
  answer to that QA finding without a band.
- Calendar logo cards (ui-spec B.2 day grid, steps 3–4): a dark logo can vanish on both backgrounds; proposal (not
  decided): skip a logo whose ink is too dark and fall through to the poster.
- Accent override (ui-spec B.2 item 8): list plus Custom decided (owner 12-05); palette = Silo's eight admin
  presets (owner 12-05, replacing the default-blue + Okabe-Ito proposal; found late: the admin picker should have
  been checked before the accent study); Custom = a colour picker (owner 12-05, not hex entry); 12-07, render approved: a 36-swatch panel (12 Tailwind hues × 400/500/600,
  no greys; chosen over all 18 hues with greys), like the preset grid a TV browser shows for the server's `<input type="color">`.
- Settings value rows (behavior-spec PM-Settings-2..5, owner 12-07): on/off flips in place, panels preview inside
  and apply on Select, locked rows dimmed but focusable (all as tvOS). Choice rows: panel (PM-Settings-6),
  picked over inline cycling (renders x-settings-choice-panel / -cycle): long lists, every step would apply,
  Left already returns to the rail.
- Settings categories and rows (ui-pages B.2 item 8, owner 12-07): tvOS panes + Bale v1; Audio split out, General
  becomes Appearance, Diagnostics under About; unbuilt features hidden, not dimmed.
- Settings labels and descriptions (owner 12-07): clear labels over tvOS wording (renames in ui-pages item 8);
  every row gets a description line for the focused row, chosen over an info button (extra press per row, or a
  gamepad-only key). Locked rows 40/55 %, destructive rows red, description on the bottom edge: approved with
  the renders.
- Concerns 2, 3, 5, 6, 14 (table below).

**Known gaps** (spec decided, not done or not checked)

- Grid load-error panel still uses the v1 style (B.2 item 4).
- Not yet checked on the console on v2: History (concern 13), Collection, Home empty state, the series episode gap
  (concern 11).
- Unused `calendar_wide` card tokens: only `ui-layout-gen.py` still names them; remove both together.
- RTL (ar, iw) app-wide pass (ui-spec B.7).
- Information architecture map (B.7) to fill in.
- §2.5: Microsoft's GDK safe area (50 / 20 epx) vs the UWP 48 / 27 epx Bale uses; confirm which applies.

**Ideas, not planned**

- Y shortcut with an on-screen hint for the card "Details" reader (concern 16).
- Display-resolution matching toggle in Settings (0.2.x).
- Present the v2 layout system to Silo's UI/UX lead once it is final.
- Glows behind cards (owner 12-04: after the first release). The whole UI is drawn in Rust since 12-28, so they need no
  layer of their own over the page any more. Until then a glow, if chosen, is limited to pills and tabs (it must fade
  within the S gap; rows clip at the focus reach).

- **Neat geometry** (owner 12-05, §1 principle 1): strict geometry gave way to "neat" geometry after the Calendar
  menu triangle: centred on its box it read high, on its flat side low; centred on its centroid (moved down 1/6 of
  its height) it read centred. Optical corrections are named rules, never per-screen numbers.
- **Calendar controls** (owner 12-05): filter as one menu pill "Following ▾" with a larger triangle, optically
  centred. Six-day strip to fit three filter pills rejected (a week must show seven days). Week arrows (bold-line
  chevrons, style 4 of 6 compared) were chosen, then dropped with the sliding strip (Pages above).

## Owner's design concerns (from v1; review)

Add each concern as the owner raises it. Once decided, put the rule in the spec and mark it here.

| # | Date | Screen | Concern | Decision | Moved to |
|---|---|---|---|---|---|
| 1 | 12-01 | All | Small text: tvOS sizes vs Microsoft's minimum (D10) | tvOS sizes | §2 |
| 2 | 12-01 | Home vs Detail | Title case differs between screens (upstream inconsistency) | Fixed by the shared title block; console-checked 12-10 | B.1 |
| 3 | 12-01 | Settings | "Ghost" focus marker left on General when moving to a profile | Superseded by Settings v2 (selected category = 20 % pill); console-checked 12-10 | B.2 |
| 4 | 12-01 | Top-bar library menu | Section column's top edge sits lower than the library column's | Match tvOS for now (owner 12-01): tvOS aligns the first section row with the focused library row (`TVCascadeSelector.swift:156-213`), not the panel tops; may revisit (same padding and header size in both panels) | §B.4 Top-bar menu |
| 5 | 12-01 | Sign Out dialog | Third button truncated "Sign Out & Remove Se…" at tvOS's 130 epx buttons (the three-button form looks Android-TV-derived; check tvOS) | Owner 12-10: two buttons, as Apple TV | B.4 |
| 6 | 12-01 | Sign-in (password) | Right-hand "Use your phone" panel is a tall mostly empty box | Owner 12-10: the panel is the live sign-in code | B.2 item 9 |
| 7 | 12-01 | Profile picker via Switch Profile | Back quits the app; tvOS reopens the previous profile on the page it was on | Fixed ad0065e8, console-checked 0.2.880 (Settings card, profile menu) | behavior-spec |
| 8 | 12-01 | All rails (Calendar first) | Safe zone is a boundary for critical info; rails should rest on a fixed, symmetric slot grid and scroll in whole slots. Measured 0.2.880 Calendar (130 epx cards, 20 gap): start = cards 48..928 epx (6th 16 epx past the right line); focus on card 6 jumps to the end; end = 12..892 (first 36 epx past the left line, last 68 from the edge). 6 cards = 880 epx > 864 epx between the 48 lines (tvOS fits at its 40 inset) | Done c624644c, console-checked 0.2.881; replaced by the v2 tokens | §1, §2 |
| 9 | 12-01 | Detail (owner reference screenshots, demo title) | Top area is an empty void: no wordmark, top bar or avatar | Owner 12-02: no bar; superseded by the v2 hero (B.1) | B.1 |
| 10 | 12-01 | Landing marquee vs Detail hero | Title block looks different per page | Superseded by the shared v2 info box (B.1) | B.1 |
| 11 | 12-01 | Detail rails | Rails start on the 48 line and end off-grid; series episode Detail shows a tall empty gap | v2 rows (B.1, §2.3); gap gone, console-checked 12-10 | |
| 12 | 12-02 | Search | When the results are scrolled, the People header and photo draw over the top bar (console 0.2.885) | Fixed by the grid mask's header stop (B.2, 12-04) | B.2 |
| 13 | 12-02 | History | "YOUR LIBRARY / Watch History" header sits lower than other pushed-page titles | G1 header (B.2, 12-04); console-checked 12-10 (its background was pure black instead of the page background; being fixed) | |
| 14 | 12-02 | Detail cast rail (movie) | At rest the cast rail's role line falls below the bottom safe line | Fixed by the v2 rows; console-checked 12-10 | §2.3 |
| 15 | 12-02 | Parity process | D8 copied a tvOS removal that upstream made only as a side fix for touch-remote stray Up (silo-apple 89c015ca) | Rule: read the upstream commit before copying a removal (ui-spec §0) | §0 |
| 16 | 12-02 | Home and library cards | No way to read a title's full details without opening its page | Owner 12-02: "Details" entry in the card menu opening the synopsis reader. A Y shortcut is a possible later step | B.3 |
| 17 | 12-07 | Library Collections (console 0.2.988) | No page header, tvOS's six larger posters, and the first card's focus ring cut off at the left edge | Owner 12-07 chose option A of renders x-collections-a/b: grid-page rules with the header "<library> · N collections" | B.2 |
| 18 | 12-08 | Library Collections shelves (console 0.2.1007) | Shelf headings vanished into the top fade, unshelved collections continued on the last shelf's row, and headings on their own line broke the two-full-rows grid rule | Owner 12-08 chose render (d): Browse grid rules, the focused shelf's name right-aligned on the title line in Inter eyebrow style, other shelves dimmed | B.2 |
| 19 | 12-11 | Rust card progress bar | Track style and colour while porting | Owner 12-11: see-through track as specified (accent fill on white 30 %); the fill follows the user's accent setting, never a fixed blue | §2.3 |
| 20 | 12-11 | Text on artwork (Rust port) | Rust drew only the soft layer; spec had soft + contact (two layers per line) | Owner 12-11 chose one tighter, darker layer (black 45 %, 0.5u down, 1.5u blur) from render review-shadow-2 | §2 tokens |
| 21 | 12-11 | Landing pages (Rust port) | Below the focused row: nothing, or a peek of the next row under a fade | Owner 12-11: no peek (Trueline counts a bottom peek as cut off; no extra artwork or fade layer) | behavior as drawn |
| 22 | 12-11 | Card progress bar | Trueline: bar 16 px from the card's sides but 13 px from its bottom (renders placed its top edge at the inset) | Owner 12-11: the inset is the same on all three sides, measured to the bar's outer edge | §2.3 |
| 23 | 12-11 | All (Bale and Mobale) | Default accent when the server sets none was blue #2BB3E8 | Owner 12-11 (via Mobale): Bale gold #E3B54B, the wordmark colour; server accent and the profile override still win. Derived: text/mark #E3B54B, ink #141417, backdrop #896E31 | ui-tokens accent |
| 24 | 12-12 | Landings and Detail | How rows stack when scrolling (Detail sliced the row above under the back bar) | PROVISIONAL, owner 12-12: rails swap in place under a fixed info box; only large non-rail blocks scroll the page (B.1 "Rails swap in place"); to confirm on the console | B.1 |
| 25 | 12-12 | Detail action row (Rust port) | Play icon outline (Rust) vs filled (C#) | Owner 12-12: filled play triangle on Play/Resume; other actions stay outline (review-play-icon) | B.1 |
| 26 | 12-12 | Detail cast cards (Rust port) | Names regular (Rust) vs semibold (C#) | Owner 12-12: name semibold, role regular (review-cast-weight) | B.1 |
| 27 | 12-12 | Details line (Rust port) | Long credit pushed "Subtitles…" off the line | Owner 12-12: audio, subtitles and quality always whole; the credit is cut with "…" to make room. Total width still open | B.1 Details line |
| 28 | 12-12 | Detail Details section | Where to read the full cast once the details line cuts the credit | Owner 12-12: a Starring row in the Details section (after Written by); the synopsis view stays as it is. Section look written down from the Rust port (tokens, hairline #1FFFFFFF) | B.1 Details section |
| 29 | 12-14 | Top bar menus | Entering a tab's menu collapsed the tab to its icon (the group re-centred under the menu), and Up from the menu's first row closed it | Owner 12-14: the menu's tab stays expanded with its label, without the focus outline, while focus is in its menu; Up from the first row returns to the tab and leaves the menu open as a preview (tvOS closes it: a deliberate deviation); Back still returns to the tab and closes | behavior-spec TB-5, TB-8; ui-components Top-bar menu |
| 30 | 12-15 | Backdrop fade (Home, landings, Detail) | The horizontal and vertical scrims meet in a square corner; the owner found the fade "more square" than before | Owner 12-15: tried render D (one oval fade from the backdrop's top-right corner, clear inside 30 %, smoothstep to opaque) on the console, then reverted the same day: it hides too much of the backdrop. Back to the two straight scrims; to be reviewed later. Compared: A today, B same reach eased, C wider eased and taller art, D oval, E larger oval and taller art | B.1 |
| 31 | 12-15 | Grid pages' Sort and Filter panels | The library panel (from the XAML app) was its own style: centred, "FILTER BY" eyebrow, title and divider, one-line rows with the value on the right; nothing in the spec described it | Owner 12-15 chose render B over A: they are plain §B.3 menus (128u, two-line rows with the value as details, ✓/›, count, "‹ Title" drill-ins), hanging below the header pill that opened them, right edge on the content edge. A fits one more row; B matches every other menu and keeps most of the grid visible | ui-components B.3 item 3 |
| 32 | 12-15 | Episode rail on touch (Mobale) | A phone has no focus: which episode Play and the synopsis follow, and how to play another one | Owner 12-15 (approved for the phone, proposed by the Mobale thread): tap chooses (accent outline and play disc on the chosen card), tap on the chosen card plays, press and hold opens the episode menu; as Silo's phone apps. Touch only; TV focus unchanged | behavior-spec PM-Series-8, §12 |
| 33 | 12-16 | Player Options card | The top-centre card (A) covered the middle of the picture and looked loose; the B.3 drill-in menu (B) and a hybrid (C) took more room | Owner 12-16 chose D, a bottom shelf with tabs above the timeline and one row of pills or thumbnails per tab, over B and over E (one sectioned menu) and F (a slim top band); Stats pages through its readout nine values at a time with unnamed pages and dots (option 2) rather than named group pills (option 1, one row taller) or a single summary page | ui-components B.3 item 5 |
| 34 | 12-16 | Request Detail | The XAML page was its own layout: status strip with a stage track, Requested and Quality fields, labelled buttons in a column, and a recommendations row that scrolled the title under the BALE wordmark | Owner 12-16 ("build it as rendered"): the movie Detail layout; the status goes in the details line and as an unfocusable status pill in the primary place; Cancel and Notify are always-labelled second actions (Detail's are circles until focused); the rail never scrolls the page | ui-pages B.2 item 11; behavior-spec PM-Req |
| 35 | 12-16 | Requests page | The XAML page (ported to Rust as it was) had its own look: text title low on the page, a "Discover" eyebrow over the first discover row, its own quarter-aligned art with a tint wash, a year line under each poster and its own margins; the owner saw it did not match Home and Movies | Owner 12-16 approved the landing layout as rendered (x-requests-new, -pending): landing backdrop and info box, request facts in the details line, poster rails with plain headings |
| 36 | 12-17 | Hairline, swatch check, touch swatches (via Mobale) | No divider token (Mobale grouped phone Settings rows with its own 7 % line); the swatch check was drawn white (Bale) or in ink against the derived mark (Mobale: 4.1:1 on #2563EB); 320-wide phones can't fit the swatch row at touch size | One hairline token, white 12 % 1 physical px (the Details rows' existing value), between rows on one surface; TV Settings rows stay separate pills. Swatch ink = white or #141417 by contrast with the swatch's own colour. Touch screens: tab-height swatches spaced by the touch gap, each with a 44-point touch area | ui-tokens colours + accent table; ui-pages Accent colour |
| 37 | 12-17 | Toasts | Never designed: each came with its first build (the Requests box at bottom left over card captions, the Android TV-style blue box in the player, a blue pill at bottom centre for exit and version) | Owner 12-17 chose idea 5 of eight renders (panel card with an accent stripe), and asked for the top right or anywhere not busy; under the bar collided with grid and Search pills, so it sits in the top bar's own row, right side, left of the avatar or Back | ui-components B.3 item 6 |
| 38 | 12-17 | Detail "…" file picker | Labelled "Quality", while Silo uses Quality only for the player's conversion quality, so one word named two things | Owner 12-17 (via Mobale): "Version", as Silo's web (VersionDropdown) and Android apps; Edition stays its own row and comes first (owner 12-17, as the web app: an edition holds its versions, the Version list is scoped to it) | ui-pages B.1 item 2 |
| 39 | 12-17 | Phone player (Mobale) | The phone player had no chapter or episode navigation and dimmed the whole picture under menus | Owner 12-17 (via Mobale, option 2): chapter cuts and name on the timeline, a Chapters list in More, previous/next episode buttons, menus over a side shade like the TV Options shelf. Touch only; TV open (§14) | ui-components B.3 item 5 |
| 40 | 12-17 | Collections on phones, Detail collections row (via Mobale) | Shelves were named only on the TV title line with the other shelves dimmed (a focus rule phones lack); the phone Collection page was a bare grid; the Detail collections row Bale built from Android TV was not in the spec | Owner 12-17 (via Mobale, mockups getbale/mobale a42189b): phone shelves get headings, the rest under "More collections"; phone Collection page opens with Silo web's hero (eyebrow, name, 3-line description, "N titles"), no Shuffle yet; the Detail collections row (one collection → its other titles under its name; several → "Also in") written into ui-pages B.1 for every client | ui-pages B.2 item 2, B.1 (Collections row on Detail) |
| 41 | 12-17 | Audiobooks: coming soon | Audiobook playback was never finished: Play/Resume opened the player, which stopped after a second (XAML and Rust Detail alike, console 12-17 on the demo server) | Owner 12-17 chose a white "Audiobooks coming soon" pill in Play's place (option 1 of 3, over a page-wide notice or a coming-soon Audiobooks tab); Start Over, the playback rows in "…" and the card menus' Play rows leave out | ui-pages B.1 (action row) |
| 42 | 12-17 | One Detail page for every type | The C# Detail page stayed only for titles opened without a type and for types the Rust page didn't route (video, music, books, unknown), so two Detail pages had to be kept in step | Owner 12-17 ("do the Detail page"): the C# page goes; untyped titles load behind the skeleton and take their type's layout, every type other than series/season/episode lays out as a movie with C#'s per-type offers | ui-pages B.1 (Other item types) |
| 43 | 12-17 | A dialog that can't draw | With the C# dialogs deleted there is no fallback when the Rust dialog fails to open, and ST-6 covered pages only | Owner 12-17 ("start the dialogs"); parent's rule: the safe answer is taken at once (as Back), a "This couldn't open" toast, logged; never a destructive or account-changing default | behavior-spec ST-6a |
| 44 | 12-18 | Player controls that can't draw | With the C# player controls deleted there is no fallback when the Rust layer fails to open, and stopping the video for a drawing failure would lose the viewer's place | Owner 12-18 ("Codex is back", player port); parent's rule: playback goes on untouched, a "This couldn't open" toast, logged, Back still leaves; the next press retries | behavior-spec ST-6b |
| 45 | 12-18 | Player skip feedback written down | The chip + timeline shown for a skip with the controls hidden had no spec entry; the Rust port needs one to draw it | Parent at the player port: the shipped look written down as it is (no redesign), the same timeline as the controls | ui-components B.3 item 7 |
| 46 | 12-18 | Player Audio and Subtitles buttons | The buttons opened a track menu of their own, first a player-only list and then (merged 12-18) the shared B.3 menu, which covered the right-hand buttons; neither matched the Options shelf the owner chose on 12-16, so the player had three looks for one choice | Owner 12-18 (from console renders over the real shelf): the buttons open the Options shelf on their own tab, a shortcut to the same section; the opener is the lit button and Back returns to it; the separate track menu goes | ui-components B.3 item 5 |
| 47 | 12-22 | Detail: watched episodes, trailer cards | The Rust title page (12-17) had lost the check mark on watched episodes and the play sign on trailers; the approved series render drew a dark check, the old page darkened the still as well, posters show a green check | Owner 12-22, from one render of six cards (A dark mark, B the posters' green mark, C and D the same over a darker still; E no sign, F the play sign): B and F | ui-components B.4 "Watched mark", "Play sign" |
| 48 | 12-22 | Detail: a slow logo | The Rust title page (12-17) left the title slot empty until the logo arrived or failed; the page before it showed the title as text after 0.7 s. The owner's "no text first, then a swap" (12-08) was about the player's start screen, whose logo is usually cached from the page just left | Owner 12-22 (question 3, "yes"): the title as text after 700 ms, replaced by the logo when it comes; the player's start screen unchanged | ui-pages B.1 "Title slot on Detail", behavior-spec TM-18 |
| 49 | 12-22 | Detail: a failed action's message | ui-pages B.2 item 4 gave the place on Request Detail (last in the details line) but not on a title page. There the playback parts always show whole (decision 27) and leave 149 to 251 of the line's 426 epx, while the messages need 179 to 319: most would end in "…" | Parent while putting the messages back (lost with the 12-17 rewrite): the message takes the whole line until the next action; Request Detail unchanged, its facts are short | ui-pages B.2 item 4 |
| 50 | 12-23 | Detail: rules the C# page had | The Rust title page (12-17) lost what a picked season shows while it loads, when it is empty and when its read fails, what "Show Series Info" goes back to, and the one-page chain of similar titles; none of them was written down, so nothing noticed | Parent while moving the page's logic to Rust (step 4b): written down as the C# page and Silo's TV apps have them, before the code; no new look | behavior-spec PM-Movie-4, PM-Series-9, PM-Series-10 |
| 51 | 12-23 | Detail: what stands in the episodes' place | The page skeleton of a series named its episode tiles but not the season tabs above them, and a season without episodes had a text but no look | Parent, renders x-loading-detail-series and x-loading-season-empty: one pill for the tabs (only known shapes); the text as Silo's TV apps have it. Shown to the owner 12-23 | ui-components B.4 Loading, Season tabs |
| 52 | 12-23 | A title read while its card has focus | Only Home and the library landings read titles ahead. From Browse, Search, the saved lists, History, Collections and Person a page first waited for the server: 165–200 ms to its data and about 200 ms to its first drawing on the console, against 0 and 35 ms for a title read before | Parent, from the measurements of 12-23: the rest Home uses (TM-5), one title per card; no new look | behavior-spec PM-Grid-4 |
| 53 | 12-23 | Leaving the app during a film | A trip to the Xbox Home ended on "Playback failed. Please try again." with Retry, though nothing had failed; no rule said what a return shows | Parent, after a console check, as both official apps do it (tvOS closes the player when the app leaves the foreground, Android TV when the app is no longer visible): the viewer is back on the page the player was opened from, with Resume | behavior-spec PL-8 |
| 54 | 12-23 | Subtitles while the controls are up | The whole subtitle layer moved up by the controls' height, so a line at the top of the picture left it: whoever paused to read one lost it. No rule said what subtitles do | Parent, after a console check with signs at every edge: only what the controls cover moves. tvOS leaves positioned lines, ASS and image subtitles where they are, also behind the controls; Android TV shrinks the whole layer | behavior-spec PL-9 |
| 55 | 12-23 | Where a resumed film starts | Windows shows no picture before the exact place it was sent to: it decodes the film from the last keyframe on and throws it away. On the console a 4K film on a line of 50 Mbit/s took 2.0 to 3.1 s to its picture at places 0.5 to 1.5 s behind a keyframe, and 1.6 to 1.7 s when it began on a keyframe; many films have one only every 10 s | Parent, after console measurements: the 7 s before the stop are a courtesy to the viewer, not a promise, so the start may lie 4 to 12 s before it. Shown to the owner 12-23 | behavior-spec PL-10 |
| 56 | 12-23 | The hero of a page opened on an episode | A page opened from the Calendar or by "Go to Season" showed the series first and the episode only after the viewer had moved; the rule didn't say what such a page shows | Parent while moving the page's logic to Rust (step 4b): the episode or season the viewer chose, from the start, as Play already names it. Shown to the owner 12-23 | behavior-spec PM-Series-10 |
| 57 | 12-24 | Titles and their library | A film kept in two libraries ("Movies", "Movies 4K") opened from one of them with the versions of both, also on servers whose administrator asked for one library's only; and a library's Continue Watching had neither Resume nor Remove in its card menu | Owner 12-24 ("Go ahead with the five Silo features"), as both official TV apps do it; no new look | behavior-spec PM-Home-4, PM-Home-5 |
| 58 | 12-24 | Next episode | Silo has a third choice for an episode's end: no prompt, and the player closes. Bale had an on/off "Auto-play next" and "Next up" for the time of the prompt, with no place for it. A: one row, Next episode, with Auto-play / Ask / Off (Android TV); B: both rows stay and Off joins the times under Next up (tvOS) | Owner 12-24, from renders: A. All three choices stand together under a name that says what they do; in B an Off among times would also have switched off the row above. Next up becomes "Next up prompt" and locks while Next episode is Off | ui-pages B.2 item 8, behavior-spec PL-11 |
| 59 | 12-24 | Original language | Without a language of their own, Silo plays titles in the language they were made in and offers that as a choice; Bale's Audio language had no such entry, and what was chosen was kept in the app only, so nothing followed it | Owner 12-24, from a render: the entry second, after Profile setting and before the languages. Parent, after console checks: the choice is stored on the server for this device | ui-pages B.2 item 8, behavior-spec PM-Settings-7 |
| 60 | 12-25 | Page fade | Every page change faded over Android TV's 500 ms, and input is dropped while it runs: half a second in which a press does nothing, after the page itself is ready | Owner 12-25: 300 ms, the same curve. A page that comes back still waits up to 500 ms for its pictures before the fade begins | behavior-spec TM-6 |
| 61 | 12-25 | Upcoming and missing episodes | The episode rail showed only what is in the library, so nothing told when the next episode airs or that some are missing; Silo names both (`unavailable-episodes`), and its TV apps show them. A: the picture a little darker with a pill at its foot ("Airs Jan 1"); B: large date words in the middle of a dark picture; upcoming only, or missing too | Owner 12-25, from renders: B, both. B can't be taken for an episode that plays. Requesting a missing season from its card, as Silo's apps offer, is left out for now | behavior-spec PM-Series-11, ui-components B.4 |
| 62 | 12-26 | Skip buttons | Only Skip Intro could be pressed at once; Skip Recap and Skip Credits stood there without focus or a time, and took Up, Up, Select. Both official TV apps now give all three the same rule and ten seconds instead of five | Owner 12-26 ("Go ahead with the four fixes"): as the official apps, the look unchanged. Bale keeps Left and Right for the controls while a button has focus (Android TV seeks with them) | behavior-spec PL-12, PL-1, PL-6 |
| 63 | 12-28 | Player Subtitles tab | A title without subtitles still has the Subtitles button, which opens the shelf on that tab with Off alone; opened by Options, the same shelf left the tab out, so it came and went with the button that was pressed | Owner 12-28: the tab is there whenever the button is | ui-components B.3 item 5 |
| 64 | 12-28 | Keyboard on the way from Username to Password | Enter on the on-screen keyboard moved to Password and closed it, so the viewer had to press Select again for the second field | Owner 12-28: it stays up if the controller opened it for Username; opened with a real keyboard's Enter, it closes, because who has one goes on typing there | behavior-spec TI-3 |
| 65 | 12-28 | Four looks where the app and the spec differed | Compared with the spec once the app was Rust alone: menus had a smaller shadow of their own than dialogs, card titles were a neutral grey instead of the bluish tertiary, the line between a menu's groups was white 10 % instead of 12 %, and the unwatched part of a card's progress bar was in no table | Owner 12-28, from pictures: the app takes the spec's shadow on all menus, the libraries' too, and its 12 % line; the spec takes the app's grey (white 78 %) and names the progress track (white 30 %) | ui-tokens §2.2 Colours |
| 66 | 12-28 | Requests on phones (via Mobale) | The TV pages show a request's status in the hero of the focused card and put two labelled buttons side by side; a phone has no focused card, and two labelled buttons don't fit its width | Owner 12-28 (via Mobale, mockups getbale/mobale 86e32af): no hero, the page opens like History; the status under the title of your own requests, Declined in red (Failed too, owner 12-29); the request facts as the last line of the hold menu; Request Detail's two buttons stacked at full width. Touch only, TV unchanged | ui-pages B.2 items 11, 12 |
| 67 | 12-29 | Phones: leaving the player, a series page's first episode, the player's toast (via Mobale) | Three rules written for the TV said nothing about phones: PL-8 ends the film when the app is left, PM-Series-10 opens on the series, and a toast's corner is taken by buttons in the phone's player | Parent, writing down what Mobale does: the film goes on as in Silo's phone apps; the page opens with the next episode chosen, as in the mockup the owner approved 12-15 (decision 32); the toast sits under the player's top bar, by its own rule that it covers no control. Touch only, TV unchanged | behavior-spec PL-8, PM-Series-10; ui-components B.3 item 6 |
| 68 | 12-29 | Episode settings: Skip intros (via Mobale) | Next episode and Skip credits say when they follow the profile, Skip intros didn't; and the phone player's Skip intros was kept in the app, apart from the one in Settings | Owner 12-29 (via Mobale, mockup getbale/mobale `settings-episodes.png`): all three read "Profile setting · <value>", and the phone player's menu changes the same device setting; then the TV row too ("yes, tell Bale to change Skip intros on the TV") | ui-pages B.2 item 8, ui-components B.3 item 5 |
| 69 | 12-29 | Search: titles to request | The Requests page's empty state sends the viewer to Search, but Search found only what the library has. Silo's Android TV and tvOS apps put a row under the results, which common words push far down (40 and more results for one word); its Roku app has a filter instead | Owner 12-29, from renders: both, the row "Available to request" under the results and the filter "Request"; a clock on what the viewer has requested. Parent: the clock takes the watched mark's place, one gap M from the corner. Phones (owner 12-29 via Mobale): the message at the top, above the keyboard, and the count beside the heading | ui-pages B.2 item 5, behavior-spec PM-Search-2, PM-Search-3 |
| 70 | 12-29 | Screen readers | On the console Narrator said the first card after a move down and nothing for the cards after it, and never which row it was in; a series page said its name twice as Play got its episode; no rule said what is to be heard | Owner 12-29 ("Yes, add the row name and position to Narrator"), after listening: the row's name on the way into it, then each card with its place. Parent: an episode's row is its season, and a grid counts with the server's total | behavior-spec §17 (SR-1 to SR-4) |
| 71 | 12-29 | Small oddities from the port | The port to Rust kept some of the old app's behaviour that no rule asks for or that breaks one: a pill that offers an action nobody can reach, Left that leaves a submenu in one menu and not in another, a next episode that starts after Back, "+0s" on the skip chip, a server that is removed while its accounts stay signed in there | Owner 12-29 ("do the recommended ones"): all as listed to them. Parent, from what was recommended: Home's tries after 1, 2 and 4 s as its quiet reads; at most 5 s of waiting for a next episode that isn't known yet | behavior-spec TI-2, OV-4, RT-4, ST-2, ST-7, PM-Req-3, PM-ReqList-2, PL-5, PL-11, PL-13; ui-components B.3 items 3, 7, 8; ui-pages B.2 items 5, 8, 9 |
| 72 | 12-29 | The offline pill's place | It stood in the middle of the screen 92 epx down, over Home's and a title's picture, where a wide logo reached under it. Compared as pictures: as it was; A in the top bar's row beside the wordmark; B in that row beside the profile button, where the toasts appear too | Owner 12-29: B ("looks more natural"). Parent: the pill steps aside while a toast shows, since both have the same place. Phones, owner 12-29 (via Mobale, from pictures: A in the top bar, B above the menu as Silo's phone app has it): A, with a tap that asks the server at once, and the icon alone where the words don't fit | ui-components B.3 item 8 |
| 73 | 12-29 | Failed pages load by themselves | A page that showed an error stayed that way until somebody pressed Retry, also long after the server was back; only Home tried again by itself, three times. Mobale asked the owner for phones first | Owner 12-29: yes on phones, then yes on the TV too: once each time the server answers again or the app comes back; what the server refused stays. Parent: not the player's error, as a film must not start by itself (changed the same day for a lost connection: decision 74); and a short gap that is over before anybody noticed counts as a return, at most once a minute | behavior-spec ST-2 |
| 74 | 12-29 | A film after a lost connection | On the TV a film that stopped because the connection was gone showed its error until somebody pressed Retry, while Mobale has gone on by itself since 12-17 | Owner 12-29: the TV does the same, but only when the connection is back within about five minutes, so that no film starts in an empty room later. Parent: a paused film stays paused; three tries at most until the film has come a minute further | behavior-spec ST-2a, TM-19 |
| 75 | 12-29 | The link sheets' text and code | The sentence of Privacy policy, Licences and a trailer stood left-aligned over a centred code and touched its white frame. Compared as pictures: as it was; centred with a gap | Owner 12-29: centred with a gap. Parent: 10 epx, as between the code and the address | ui-pages Settings › About, ui-components B.3 |
| 76 | 12-31 | The name to sign in with | The field said "Username" though the server takes an email too, and an email pasted with a space around it was refused. Both of Silo's TV apps remove the blanks, and the Android ones now say "Username or email" | Owner 12-31 ("Yes"): the same here. Parent: a name that is missing is asked for with their sentence, "Enter your username or email." | ui-pages B.2 item 9, behavior-spec TI-3 |
