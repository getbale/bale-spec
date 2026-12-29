# Bale UI specification: overlays and components

Part of the UI specification; start at `ui-spec.md` (the index: how to change the UI, principles, status,
migration). This file holds Part B's B.3 Overlays and B.4 Components. Section IDs are the same as before the split (2026-12-07), so
references such as "B.2 item 7" or "§2.3 rule 4" still name the same text.

## B.3 Overlays

Generator: `docs/ui/ui-layout-overlays.py`.

1. While an overlay is open, the page behind shows no focus ring.
2. **Dialogs** (reader, confirmations): 62% scrim, card half the content width, centred on the safe area, padding L,
   corner 8u, title 10u on a 12u line, body text left-aligned for long text (centred over a QR code, decision 75); buttons split the inner width (a single
   button is half of it, centred) (Xbox: inner width 426 − 2L = 378, so one button is 189 epx; two are (378 − M) / 2 = 181), the safe choice focused first, destructive text red. Reader = title, facts line,
   tagline (italic, when Silo has one, as Android TV shows it), full synopsis, Close. The synopsis gets the height left
   in the safe area after both L pads, the title, facts line, tagline and the action row with its L gap; longer text
   scrolls (12-07; replaces the v1 fixed text cap). Dialog title and message use the inner width.
3. **Menus and pickers** ("…",
   audio, subtitles, quality): a panel 128u wide, right-anchored on the content edge, as tall as its rows, bottom level with the button
   that opened it; capped so it never rises past the safe top from there (long lists must not take the screen), showing whole rows plus a faded half row as the more-above/below hint; the header shows the count;
   focus scrolls the list row by row, rows 24u in two lines, the choice on top (body) and its details below (caption, tertiary colour, never cut off unless longer than the row) or one line 20u when a row has no details, with › or ✓ on the right; a focused row's corner radius is half its height, like every pill, drill-in with a "‹ Title" header, 40% scrim.
   The scrim covers the whole screen, the top bar too (written down 12-29).
   A menu opened from a header pill (the grid pages' Sort and Filter, the Calendar's filter) hangs below it instead:
   right edge on the content edge, top one S under the pill line, capped at the safe bottom the same way (owner 12-15,
   decision 31: the grid pages' Sort and Filter panels are plain menus; no centred library panel, eyebrow or one-line values).
4. **Card menu** (Menu on a card): the same panel, anchored to the focused card instead of a button: its left
   edge one M gap right of the card (or its right edge one M gap left of the card when that side has no room inside
   the content edges), its top level with the card's top, moved up only as far as needed to end on the safe bottom,
   and capped like any menu. Reader facts use the hero's metadata formatter; parts the card lacks (e.g. season
   count) come from the item detail when the reader loaded it. A choice shows on the card at once (Watched: its tick),
   while focus, scroll and picture stay; when the server refuses it, the card goes back to what it showed (12-23).
   On touch screens press and hold on a card opens it (a tap opens the item), with Play or Resume, Play from the
   start (when started) and Go to movie/series above the usual rows. The watchlist is title-level (as Silo's web app,
   `MediaItemMenu.tsx` canAddToPersonalLists): an episode offers no "Add to watchlist"; an episode already on the list
   (added by another app) keeps "Remove from watchlist". An episode's menu heading is the episode, "14. Title", as on
   the series page's hold menu (owner 12-16 via Mobale; getbale/mobale e5f62c0, mockup `docs/mockups/episode-menu.png`).
5. **Player Options shelf** (owner 12-16, decision 33): Options (its button or Menu) opens a shelf along the bottom of
   the picture instead of a card. The timeline and the button row stay where they are, with the Options disc
   focused while the shelf is open; the shelf takes the title block's place above the timeline, over a shade from
   clear to 82 % black that starts about half-way up the picture. The shelf uses the player controls' side edges (the
   timeline's), not the page content edges. Bottom-up: the tab's content ends one M above the timeline; the tab line
   (caption size, capitals, tracked; the open tab white with a 1u underline, the others tertiary) ends with its
   underline one M above the content's top, plus the focus ring's reach when the content's items have a ring (found in the
   console check 12-16 on .165: a closer line touched the chapter ring). Tabs Info · Stats · Video · Audio · Subtitles · Chapters, empty ones hidden.
   Subtitles is there whenever the Subtitles button is, with Off alone when the title has none (owner 12-28, decision 63).
   - **Info:** the title block itself (eyebrow, title), then one facts line (length · resolution · route · codecs ·
     audio · subtitles) and "Ends at" in caption tertiary.
   - **Stats:** a three-column label/value grid, three rows of 12u (label tertiary, value right-aligned with tabular
     figures), nine values a page. The readout is split into pages of nine in a fixed order (stream: route, container,
     codecs, size, frame rate, range, audio, subtitles; health: status, rate, throughput, bitrate, buffering, dropped,
     missed, stalls; display: mode, HDR output, tone map, backend, engine, decoder, late frames, time); pages carry no
     names. At the right end of the tab line "‹ n / N ›" and one dot per page (the current one white). Down from the
     tab lands on the grid; Left/Right on the grid flips pages and stops at the ends; Up returns to the tab. Values
     refresh once a second.
   - **Video, Audio, Subtitles:** one row of pills (§B.4 Pills), the playing track (or the setting's value) selected;
     the row scrolls sideways with focus and fades at the right content edge when more follow. Video's pill shows its
     value ("Auto-play next · On"; "Off" for Ask and Off, behavior-spec PL-11; Select toggles it) with a one-line caption
     hint beside it.
   - **Chapters:** one row of 16:9 thumbnails 56u wide (Silo's chapter images; a plain tile without one), number and
     start time on a bottom gradient of the art, focus ring as on cards; Select seeks and closes the shelf.
   Keys as before: Left/Right walk the tabs and stop at the ends, Down from a tab lands on the selected item, Up from
   the content returns to its tab, Back closes the shelf and focus returns to the Options disc. The subtitle layer
   stays hidden while the shelf is open.
   - **Audio and Subtitles buttons** (owner 12-18, decision 46): they open this same shelf, not a menu, straight on
     their own tab with focus on the playing track (as Down from that tab would land). The button that opened it is
     the lit one, with its label, in the Options disc's place in the rules above; the tabs all still work, and Back
     closes the shelf with focus back on that button. Options (button or Menu) opens it on Info as before. The player
     has no separate track menu.
   - **Touch screens** (phone player; owner 12-17 via Mobale, getbale/mobale a0bad3f, mockups
     `docs/mockups/chapters.png` and `player-menu-options.png` option 2; the TV player above is unchanged):
     - Chapters: the seek track is cut (a 1u gap) at each chapter start; the current chapter's name follows the
       elapsed time and shows in the scrub preview. "Chapters" is the first row of the player's More menu and opens
       a list: a 16:9 picture 40u wide (the chapter number when the file has no pictures), title and start time; the
       playing chapter is ringed in accent mark with "Now playing". A tap seeks.
     - Previous / next episode: Lucide `skip-back` / `skip-forward`, filled, outside the 10 s / 30 s skips. A missing
       one keeps its slot so Play stays centred; none for movies. Order crosses seasons and skips specials (as
       PM-Series-5).
     - Menus: no card and no dimming of the whole picture: a shade from clear on the picture side to 82 % black (the
       Options shelf's value), touch size + 2·L wide in landscape, touch size + L in portrait; the controls and
       subtitles hide while a menu is open.
     - "Auto-play next" and "Skip intros" in the More menu change this device's setting, the one Settings shows (owner
       12-29 via Mobale, mockup `docs/mockups/settings-episodes.png`).

6. **Toasts** (owner 12-17, decision 37): a short message that needs no answer (request sent, a trailer
   that can't open, "Press Back again to exit", the new-version notice, buffering notices). One style everywhere: a
   card in surface.panel, corner radius 2u, the floating-surface shadow, a 1u accent-mark stripe down its left edge,
   padding S × M; inside, an icon one body size tall in accent mark (`check` for done, `info` otherwise), gap S+1u,
   then one bold body line (white) and an optional caption line (white 70 %). Place: in the top bar's row, vertically
   centred on the bar, its right edge gap M left of the bar's rightmost control (the avatar, or Back on title pages);
   it may stand out above and below the bar. On pages without a top bar (the player, sign-in and profile pages) the
   same card's top-right corner sits on the content edges' top-right corner. It never takes focus, never covers a
   focusable control, and is never the only place an error is told: a failed action keeps its caption line under the
   control (B.2 item 4); a toast only adds to it. Width: as needed up to the space between the last tab (title pages:
   the wordmark) and that control, measured from the control at its focused width; without a top bar, up to half the
   content width; the first line always shows whole (it wraps to a second line if it must), the caption line ends in "…".
   Shows 4 s, fades in and out over 150 ms (behavior-spec TM-17); a new toast replaces the one showing. Narrator
   reads it once as a polite live region. The old styles (the blue pill at the bottom centre, the dark box at the
   bottom left, the player's blue box at top left from Android TV) go.
   - **Touch screens** (phone player; via Mobale 12-29): the player's top bar has buttons in the top-right corner, and a
     toast never covers a control, so the card's top edge sits S below that bar, its right edge on the content edge.
7. **Player skip feedback** (12-18, decision 45; written down from the shipped look at the Rust port): passive
   feedback for a skip, chapter jump or steady scan (behavior-spec PL-2, PL-3) while the on-screen controls are hidden;
   never focusable, never shown while the controls are up (their own timeline shows the position). Along the bottom:
   a shade 270 epx tall (black, 0 % at its top → 55 % at 56 % of its height → 86 % at the bottom edge); over it, on the
   content edges with its bottom 87 epx above the screen bottom: a chip centred over the timeline, 40 epx tall, full
   radius, padding 14 × 8 epx, black 42 %, holding the change ("+30s", "−10s", or the chapter's or scan's label) in
   white black-weight 18.92 epx and, 9 epx after it, the landing time in white 75 % semibold 13.76 epx, both tabular
   figures; 8 epx under the chip the controls' resting timeline (rail and played part, 28 epx row) at the target
   position; under that the elapsed clock left and "−remaining · Ends {local time}" right as on the controls
   (the "Ends" part left out when nothing remains). Shows for 1.2 s after the last press; taps in a row merge into
   one change and keep it up. After a scan the chip keeps its label ("Fast-forward", "Rewind") until it goes, never a
   change of nothing ("+0s"; owner 12-29). Narrator: silent (the position is read on the controls).
8. **Offline pill** (owner 12-29, decision 72): while the server doesn't answer, on the pages with the top bar (a title
   page says itself what it couldn't load): Lucide `cloud-off` (B.4 Icons) and "Offline mode" in the top bar's row, as high
   as a tab and centred on the bar, its right edge gap M left of the profile button. Inside: the icon 5u from the left
   edge at a tab's icon size, 3u gap, the words (body, semibold, on their optical centre like a button's label), 6u
   right padding; all white on #3A1F22 at 94 %, full radius, a 1 epx outline of white 16 %. It never reaches nearer than
   gap M to the last tab at its widest; words that don't fit end in "…". It fades in and out over 150 ms
   (behavior-spec TM-17), never takes focus and offers no action: the app looks for the server again by itself, and the
   pill goes when it answers. A toast (item 6) has the same place: the pill is away while one shows and comes back after
   it.
   - **Phones** (owner 12-29, via Mobale; picture `offline.png`, A, in getbale/mobale's docs/mockups): its right edge
     stands gap M left of the bar's own buttons (Search and the profile), where a phone's toasts are too. A tap on it asks
     the server at once, as in Silo's phone app; when there is still no answer, the toast "Can't reach the server." takes
     its place, and then the pill comes back. Where the words don't fit whole (phones narrower than about 354 epx), the
     icon stands alone in a circle as high as a tab, instead of words that end in "…".

## B.4 Components

Shared components: a fix in one place fixes every screen (§1 rule 5). Code: `native/bale-ui/src`; the
player's controls are described in Bale's `docs/player-controls.md`.

- **Wide card art** (owner 12-06; renders: Continue Watching before/after, a series' episode rail with three
  still-less episodes, today vs the series' wide art vs its logo over that art). Every wide card that shows a title
  (Home's and the libraries' progress rows such as Continue Watching and Next Up; History and the See all grids
  stay poster grids) picks its art in the Calendar card's order (B.2 item 6, steps 1–6, the same logo box, blur, dim and
  `ui.title_art` rule) instead of cropping the portrait poster. The episode rail on Detail: (1) the episode's still;
  (2) the series' logo centred over the series' wide art, filling the card blurred 16 px and dimmed to 40 %; (3) the
  logo over the series' blurred poster (Calendar step 3); (4) the logo on the card's rest fill; (5) the empty card.
  A still hidden by the profile's spoiler setting counts as no still. With `ui.title_art` off, step 2 draws
  without the logo (the series' wide art alone, still blurred 16 px and dimmed to 40 %, so it never reads as a
  still or repeats the backdrop sharp; owner 12-12, render ep-art C) and 3–4 are skipped.
  Trailer and extras rows keep their own stills.
- **Upcoming and missing episodes** (owner 12-25, decision 61; renders of two styles, option B; which and when:
  behavior-spec PM-Series-11). In the rail on Detail, an episode card with its date in the middle of a darkened
  picture. Picture: the episode's own still at 33 % brightness; without one, or hidden by the profile's spoiler
  setting, the series' wide art (else its poster) blurred 2u (a Gaussian's standard deviation) and at 50 %, without
  the logo; neither: the card's rest fill. A missing episode's picture is gray. Over it, centred, two lines 1u apart:
  a heading in white and a body line in the secondary ink. Upcoming: "Today", "Tomorrow" or "In 7 days" over "Fri, Jan
  1" (with the year from a year ahead on). Missing: "Missing" over "Aired Oct 4, 2024". A run: "6 missing" over "Oct
  18 – Nov 22, 2024", on its first episode's picture. A line that doesn't fit ends in "…". The caption is every
  episode's ("5  The Last Dance"); a run's is "4–9  Show all". No watched mark and no progress bar. In the hero such
  an episode has "Airs Jan 1, 2027 · In 7 days", or "Aired Oct 4, 2024 · Missing", for its metadata line, without
  scores, and "Title · overview" for its synopsis.
- **Watched mark** (owner 12-22, decision 47; render of four marks, option B). A watched poster shows a green circle
  (#00BC7D, a white 35 % outline 0.5u wide inside it) with a white Lucide `check` in its top-right corner; a watched
  episode in the rail on Detail shows the same green mark: `watch_badge_size` across, its edges one gap M from the
  card's top and right, the check at body size. The still keeps its brightness. A watched episode shows no progress bar,
  also when a position is saved. Wide cards elsewhere (the progress rows on Home and the libraries) carry no mark.
- **Play sign** (owner 12-22, decision 47; option F, as the page had it before 12-17). Every card of Detail's Trailers &
  More row carries it in the middle of its picture: a circle 15u across, black 55 %, with the Lucide `play` in it, 7u,
  filled white. It looks the same with and without focus, and stands on the card's rest fill when there is no picture.
- **Card loading state:** before its image arrives a card is its final shape and size, from the row's card
  shape (wide rows wide, poster rows poster), at its corner radius, filled flat with the panel surface (#1C1E23);
  rows keep their final height from the first frame, and nothing changes size or position when the image arrives.
  Never a placeholder of another shape, never a row built as posters and re-laid as wide cards.
- **Loading** (Approved 12-07, renders `ui-layout-loading.py`). Replaces the platform's
  progress ring everywhere. When a loading state shows, and for how long, stays as behavior-spec says (ST-1–ST-4
  and the player's spinner timing); this entry only sets its look.
  - **Page skeleton.** A page whose content hasn't arrived draws its final layout at once, as placeholders: the
    top bar or Back bar is real; the info box shows the logo slot, the metadata line, the synopsis lines, the
    details line and the action row as shapes; each row shows its heading and its cards in their final shapes and
    slots (the card loading state above). Text lines are body-text height with half-height corners; cards and
    buttons keep their own corners. Fill = the card rest fill. One light sweep runs across every placeholder at
    once, aligned to the screen (white 7 % at its centre, 1.6 s per pass, TM-15), so the page reads as one surface.
    Only shapes that are known get a placeholder, never one of another shape: the action row only where the page
    has controls (not on a passive landing hero); series Detail shows its episode tiles under one pill in the season
    tabs' place (every series has a season; how many isn't known yet), also while its title is there and its seasons
    aren't; movie Detail its cast; a title of unknown type neither; a
    row whose shape nothing in memory says yet (section kind, the last visit) gets no placeholders and appears in
    place. Real content replaces each placeholder in place; nothing moves. Grid pages: the page title and the first
    screen of cards. A section that arrives after its page (Person works, a Calendar day after a day change, the
    profile editor's fields) shows the same way: its real heading, its cards or fields as placeholders. No mark
    on a page or section that has a skeleton.
  - **Bale mark** for everything still loading that has no shape to show: the next page of a grid or Search
    results (zone size, centred where the next row will start), a request or Follow being sent, and sign-in (the
    QR code being fetched: zone size centred in the white QR box, bands in dark ink #111, outline #111 at 45 %; waiting for the
    phone: inline before the status text). A rounded square
    (corners 24 % of its size, outline white 35 %) with three bands inside; the bands fill left to right in turn
    (180 ms apart), stay a moment, then fade together, 1.5 s per cycle (TM-15). Bands are accent mark (§2.2).
    Sizes: zone 20u (button height), centred in the space the content will take; inline 8u, in a button's icon
    place before its label or alone in an icon button. Inside a focused (white) button the bands take the button's
    ink and the outline the ink at 45 %.
  - **Player buffering** mid-play or after a seek (owner 12-07, render x-loading-use-player, option B of two): the
    last frame stays; on the timeline's line the player start's indeterminate bar (white 20 % track, 30 % paper
    segment, 1.4 s) over a bottom shade (black 55 % at the bottom edge to clear, 30u above the bar). Nothing in the
    middle of the picture, no mark, no ring. Shown after the spinner's show delay (behavior-spec); with the player's
    controls up, the bar takes the timeline's place under them.
  - **Player start** (before the first frame; shown from the first loading frame, without the spinner's 500 ms show
    delay, so a start never opens on plain black, owner 12-07): the title's backdrop blurred and dimmed to black 45–85 % (darker at
    the bottom); in the info box's place at the bottom left the title art as the logo slot (empty while the logo loads; the title in page
    title style only when there is no logo or it fails, PL-7), one status line in secondary ink ("Resuming at {time}" or "Starting"; for an episode the series
    logo and "{episode code} · {episode title}" above it, the code as everywhere else in the app), and on the timeline's line an indeterminate bar: white 20 % track,
    a 30 % paper segment sweeping left to right (1.4 s). It fades into the first frame. No mark.
  - **App start** (signing in, reconnecting to the server, loading profiles before the first page): the BALE
    wordmark centred on the page background over a short accent sweep bar (48u × 1u, white 12 % track).
  - System animations off: the sweep stops at rest (flat fill), the mark shows its three bands full, the bars show
    a still 30 % segment.
- **Caption scroll** (as tvOS): a caption cut off with "…" stays cut off on every card except the focused
  one, whose title scrolls left inside the caption box: starts 1 s after focus settles, 30 epx/s, rests 1 s at the
  end, then starts again from the beginning after a 16 epx gap (one copy follows the other), and returns to "…" the
  moment focus leaves. The caption box keeps its size; both ends fade over 4 epx while it scrolls. A title that fits
  never moves.
- **Pills** (approved 12-04, to be checked on the console; render: Favorites, Calendar day pills, grid header with
  and without the A–Z column). Every pill outside the top bar: filter and type pills, Calendar day pills, sort/filter
  and Jump-to-letter pills, season tabs, Person filters, the Calendar's month button and filter. Pill = tab height
  (Calendar day pills: two lines, tab height + S, B.2 item 6), half-height corners, regular-weight label.
  - At rest: white 10 % pill, label white 60 %.
  - Selected (the chosen filter, day or season) or active (Jump to letter while the A–Z column is open): white 20 %
    pill, white label.
  - Focused: the cursor, a white outline the focus line wide drawn inside the pill, and a white label; a selected
    or active pill with focus keeps its 20 % pill.
  - No fill, no bold, no accent: selection is the firmer pill and the brighter label, focus the outline (the same
    language as the top bar and the card focus ring). Marks inside a pill keep their own colour in every state.
    One named exception (owner 12-05): a Calendar release day's number is accent text in every state (§2.2).
  - **Season tabs** (owner 12-06; renders: a series with Specials and 15 seasons and one with 3, in English and
    Ukrainian, focus on a started, a finished and a new season, over five backdrops). Pills as above, starting on
    the content edge in one row; nothing else shares the row.
    - Overflow: when the pills are wider than the content, the row scrolls under the row edge fade (§2.3 rule 4)
      only as far as keeps the focused pill, at its expanded width, whole inside the content edges; the pills before
      it fade out on the left and the next one shows in the right margin. Left/Right stop at the first and last
      season (behavior-spec PM-Series-7).
      The scroll animates like a rail's (behavior-spec TM-2: 250 ms, ease-out cubic, from the offset on screen; owner
      12-07: it moved without animation); with system animations off it moves at once.
    - Focused, the tab expands like a top-bar tab: "<season> · <count>", the count in tertiary ink after a middle
      dot. Count: "N left" (Bale string `detail_episodesLeft`, a plural) for a started season (at least one episode
      watched, not all), else "N episodes" (upstream `detail_episodeCount`) for a new or finished one. N comes from
      the season list (`episode_count`, `user_data.unplayed_count`, `watched_count`, `played`), which counts only
      available episodes (silo-server 835131fe1, `ListSeasons`, `episodeWatchCountsSQL`); never an extra request,
      shown the moment focus lands (not after the season dwell). At rest a tab shows only its name.
      Expand and collapse animate like the top bar's and the Detail action row's (behavior-spec TB-8: TM-1, 120 ms;
      owner 12-07: they snapped): the width grows or shrinks with the count clipped at the moving edge, the tabs after
      it slide with it, and the row's scroll (Overflow) aims at the expanded width from the start. With system
      animations off they change at once.
    - Progress shade: a started season's pill shows its unwatched share darker: from (watched_count / episode_count)
      × pill width to its right end, black 45 % over the pill's own fill, clipped by its outline. New and finished
      seasons look alike (no fill, no mark: the owner rejected a check mark and a full-width fill, 12-06). The shade
      reads clearly on the selected pill and faintly at rest, by design.
    - Accessible name: the full expanded text ("Season 11, 4 episodes left"), also at rest.
    - A season without episodes (behavior-spec PM-Series-9): "No episodes available" where its cards would start, from the
      content edge, body text in secondary ink; the row keeps its height. (as Silo's TV apps; render x-loading-season-empty)
- **Top bar** (icon bar, approved 12-05; renders: the Calendar at rest, focus on another tab, on the current tab and
  on Search, Home over bright art, Russian with all eight tabs; replaces the 12-04 text-pill bar). The wordmark on
  the content's left edge, the profile button on its right edge, and between them one group of tabs centred on the
  screen, so its outer edges stay symmetric. Order: Search, Home, the library-type tabs, For You, Calendar (B.7).
  - Each tab is a circle of tab height (Xbox 28) of #2A2C31 holding its Lucide icon (B.4 Icons) at 8u (16 epx),
    centred; S gap between tabs. Only the focused tab expands into a labelled pill: icon 3u from its left edge (the
    circle's own inset), 3u gap, the label (upstream `topBar_*` strings, regular weight, on its
    optical centre like a button's label, §B.1), 6u right padding. The group
    re-centres as it grows; nothing else changes size or position. Labels never show at rest, so no language can
    overflow the bar (the widest expanded tab, Russian, was measured in the 12-05 render).
  - Two looks, one per bar state (when each applies and the fade between them: behavior-spec TB-7, TM-13). At rest:
    pills 35 %, the current page's 45 %; the current page's icon white, the others white 35 %. Focused: pills 70 %,
    the current page's 90 %; all icons and the label white. The focused tab has the cursor: a white outline 1u drawn
    inside its pill.
  - Current page: its firmer pill plus an **accent bar** (accent mark, §2.2; owner 12-05), 0.75u (1.5 epx) thick with
    round ends. Not focused: under the icon, as wide as the icon's ink (the glyph's 4–20 span of its 24 grid; Xbox
    10.7 epx), centred between the ink's bottom (22/24 of the glyph, Lucide) and the pill's bottom. Focused: it moves
    under the label, as wide as the label, centred between the label's baseline and the pill's bottom. Shown in
    both bar states; the bar is the only colour in the top bar.
  - The wordmark is white with a soft shadow (black 35 %, 1.5u blur); owner 12-04 chose it over #EDEDED, a
    strong shadow and a pill behind it.
  - Accessible name of each tab = its label, also when collapsed.
  - Readability: with focus in the bar every icon sits on a 70 % pill and stays readable over white artwork. At
    rest the other tabs are deliberately quiet and may nearly vanish over bright art; the current page reads by its
    white icon and its accent bar.
- **Back bar** (owner 12-05; renders: a collection grid at rest and with Back focused, a Detail page with the
  wordmark): the top bar of every pushed page (behavior-spec TB-1, TB-9). The top bar's wordmark in its place, no tab
  group, and in the profile button's place a Back button built exactly like a top-bar tab (circle of tab height,
  Lucide `undo-2` at 8u with stroke 2, the tab's pill alphas and icon inks, cursor outline). Focused, it expands into
  a labelled pill ("Back", upstream `common_back`) growing toward the screen's centre, its outer edge fixed on the
  content edge; no accent bar (it is not a page). Mirrored in RTL: on the left edge, the glyph flipped, the wordmark
  on the right. Nothing else on the page moves: content starts where it does under the top bar.
  Scrolling content under the back bar (Detail's info box and rows, Person's header and grid) fades out between
  the bar's bottom and the info box's logo top, so at rest nothing is faded; the backdrop stays still and unmasked
  (owner 12-07).
- **Icons** (owner 12-05): Lucide (`lucide-static`, ISC licence, in THIRD_PARTY_NOTICES).
  Drawn from their SVG paths (24-unit grid scaled),
  stroke 2 at the 24 grid by default, round caps and joins; large icons (empty states) may use 1.5. Fill only for a
  simple "on" state (filled play, filled heart). Icons come in at 8u in the top bar and the label's size elsewhere.
  Mapping of today's glyphs (check each in a render when its page moves):

| Today (MDL2) | Where | Lucide |
|---|---|---|
| E721 Search | Search field, Skyline | `search` |
| E8B2 Movies | library tabs, Detail | `film` |
| E7F4 TV | Series library, trailer popover | `tv` |
| EC4F Music note | Music library | `music` |
| E736 Reading mode | Audiobooks library | `book-headphones` |
| E8C8 (mixed library) | mixed library | `layers` |
| E787 Calendar | Calendar | `calendar` (tab), `calendar-days` (month button) |
| E76B / E76C chevrons | Calendar week arrows (dropped with the sliding strip) | `chevron-left` / `chevron-right` where still needed |
| F5B0 Play solid | Detail play, trailer cards | `play`, filled |
| E892 | Detail restart | `rotate-ccw` |
| E714 Video | trailer | `square-play` |
| E710 Add / E73E Check | Watchlist add / added, card watched badge, player option | `plus` / `check` |
| E712 More | Detail "…" | `ellipsis` |
| E946 Info | action popover | `info` |
| E77B Contact | Search and Detail person placeholder | `user` |
| (none) | back bar's Back button (B.4 Back bar) | `undo-2` |
| (none) | Detail "…" playback rows (12-17, owner via Mobale; touch layouts show them leading the row, the TV panel's rows stay text only unless the owner asks) | Audio `audio-lines`, Subtitles `captions`, Edition `layers`, Version `tv` |

- **Profile menu** (owner 12-10; render x-signin-menu): the menu panel (§B.3 item 3: 128u wide, panel surface, corners,
  floating shadow) without scrim, right edge on the content edge, top one S gap under the top bar. Header: 14u
  avatar, the profile's name (body, semibold) over the **server's name** (caption; not its address). Rows as
  one-line menu rows (20u, pill focus, no divider) with a leading 7u Lucide icon: History `history`, Requests
  `inbox`, Settings `settings`, Switch profile `users` or Add profile `user-plus`, Change account `arrow-left-right`,
  Sign out `log-out` (Destructive colours). Which rows show, and focus, are unchanged.
- **Sign-out dialog** (owner 12-10; render x-signin-signout): one dialog everywhere (profile menu, Settings, Who's
  watching, Accounts), the Accounts page's: "Sign out of {user}?", "This account and its settings will be removed
  from this Xbox." or, for a server's only account, "… from this Xbox, along with its server."; Cancel (focused) and
  Sign out (destructive). Signing out of a server's only account removes the server, as Apple TV.
- **Top-bar menu** (tvOS dropdowns): no scrim, 120 ms fade and scale both ways,
  mono spaced uppercase header, leading icons; library menus show the library column and the section flyout at once
  (flyout follows after 150 ms rest, Right enters it); For You order Watchlist, Favorites, Recommendations; Up at
  the first row returns to the tab with the menu still open as a preview, Back returns to the tab and closes it
  (owner 12-14); the menu's tab stays expanded, without the focus outline, while focus is in its menu; Down past
  the last row goes to the page content. The section column's
  first row aligns with the focused library row, as on tvOS.
