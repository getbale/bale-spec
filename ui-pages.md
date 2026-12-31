# Bale UI specification: hero, rows and pages

Part of the UI specification; start at `ui-spec.md` (the index: how to change the UI, principles, status,
migration). This file holds Part B's B.1 Hero and rows and B.2 Pages. Section IDs are the same as before the split (2026-12-07), so
references such as "B.2 item 7" or "§2.3 rule 4" still name the same text.

# Part B: TV surface (Bale)

## B.1 Hero and rows

1. Info box hangs from the first-row line (§2.3 rule 3): L gap, buttons (Detail only; the band stays empty on landings), M, details line,
   S, synopsis (2 lines, half the content width), S, metadata, M, logo slot. Logo slot = space down from the top
   bar's bottom + M, max 40u, identical on every page, so the hero never moves. Every band keeps its place when
   its text is empty or short (no synopsis: the details line stays on its own line, nothing moves up).
2. One line of text under every card; cast cards carry two centred lines, name (semibold) then role (regular), as the renders and C# draw them (weights: owner 12-12). A person card with no role line (Search's People row, and any other row of people without roles) lets the name wrap into that line's room: up to two lines, then "…"; with a role the name stays on one line (owner 12-12: wrap whenever the card has room, never taller than a cast card). Detail's action row (owner 12-06): Play/Resume always
   carries its label (and its time left); every other action (Restart, Trailer, Watchlist, "…") is labelled only
   while focused, see "Action row" below. Overflow (audio, subtitles, edition, version, mark watched) in "…", opened as a panel
   on the right content edge, bottom level with the buttons.
3. Backdrop (tied to the grid): with C = content width and CL = content left (§2.3 rule 1; not the L gap), it spans from x = CL + snap(C/4) (where the horizontal scrim stops
   being opaque, so no hidden pixels are decoded) to the right screen edge, and from the top edge to the first-row
   line + 4M (Xbox: x 267–960, 693 epx wide). Scrims: horizontal scrim opaque to CL + C/4, 60 % at CL + C/2,
   clear at CL + 3C/4 (each snapped); vertical scrim clear to the details line, 85 % at the first-row line, opaque 4M below it.
   Person pages use no backdrop.

Xbox numbers: first-row line 314.5; logo 72.5–138.5, metadata 154.5, synopsis 178.5–210.5, details 218.5,
buttons 250.5–290.5. Home's button band stays empty, so the hero is identical on Home and Detail. Posters 8 across
(92.5×138.5). Badges: as the server's card-overlays settings say, drawn like the web client (§2.3 rule 5).

Buttons and pills with an icon: the icon box is the body text size (6u, 12 epx). The icon box's centre and the label's
optical centre sit on the button's centre line. Labels stay in mixed case; the optical centre is halfway
between the middle of the capitals and the middle of the lowercase, (cap height + x-height) / 4 above the baseline,
with both heights read from the font (§2.2 Font), never a hand-tuned margin.
Two numbers (ui-tokens.yaml `derived.label`): the true centre, the middle of the line box, (ascent − descent) / 2
above the baseline; and the optical correction (`box_lift`), how far a label is raised so its optical centre sits there.

Resume progress: the Resume/Play button keeps the standard 20u height
like every other button. Its watched share is shown as a tint inside the button: from the left edge to
(watched fraction × button width), the white button fill becomes the progress tint (#C9CCD2), clipped by the
button's own rounded outline; the label, icon and text colours do not change. The row stays 20u tall and the gap
below it stays L. No progress: plain white button.
A saved point belongs to the edition it was saved in (12-21, as Silo's apps do): with another edition, or another part
of a multi-part title, picked in "…", the button reads Play, starts from the beginning and shows no time left, tint or
Start Over. Another file of the same edition keeps Resume.

Action row (owner 12-06; renders: a movie and a series page in English and Ukrainian, focus on Play, Trailer and
Watchlist; option C of three). The row starts on the content edge with Play/Resume: a white button of button height
with its icon (a filled play triangle, owner 12-12; the other actions keep their outline icons), its label (upstream `detail_playEpisodeCode` / `detail_resumeEpisodeCode` wording) and, when resuming,
the time left in #555555 (secondary ink on the white button; the dark-surface secondary would vanish), the progress tint above; always fully labelled. Every other action is a circle of
button height (the rest fill, its icon centred) and expands into a labelled pill only while it has focus: icon at the
circle's own inset, S gap, the label (`detail_startOver`, `catalog_extra_trailer`, `detail_watchlist`), the Play
button's side padding, growing away from Play (mirrored in RTL); the buttons after it slide along, Play never moves.
"…" stays a circle (it has no label). At most one secondary action is expanded, so the row's width is Play plus one
label in any language. Worst case measured 12-06 over all 44 upstream languages (browser font fallback, "Resume
S12:E24", "154 min left", each secondary label in turn): Bulgarian with Start Over focused, 640 of the 852 epx content
width (ends at about three-quarters of the screen); English with Start Over is about 485. Watchlist shows its state
by its icon (`plus` / `check`), not by a label. Accessible name of every button = its label, also when collapsed.

Audiobooks: coming soon (owner 12-17, until audiobook playback exists in Bale). An audiobook's Detail keeps its hero,
metadata line and details line, but Play/Resume and Start Over give way to one white pill in Play's place and size:
the label "Audiobooks coming soon" (Play's text style, no icon, no progress tint, no time left). Select on it does
nothing (no player, no toast); focus enters on it; its accessible name is its label. Watchlist and "…" follow it as
usual; "…" leaves out the playback rows (Audio, Subtitles, Edition, Version), keeping Favorite and Watched. Card
menus on an audiobook (behavior-spec card menu, ui-components hold menu) leave out Play, Resume and Play from the
beginning the same way. Every other page and route treats audiobooks as before.

Title slot on Detail (owner 12-22, decision 48; also Request Detail): the title's logo, once its picture is decoded.
With no logo, or one that can't be read, the title as text (ui-tokens.md: Inter Tight Black, at most 2 lines). A logo that
isn't there yet TM-18 after the page shows the title's content: the title as text until the logo arrives, which then
takes its place at once. So the slot is empty for at most TM-18, and a logo from the cache never shows text first. The
player's start screen keeps its own rule (PL-7: no text while the logo loads).

Other item types (owner 12-17, C# Detail page deleted): every title's Detail is the same page. A title opened
without a known type shows Detail's skeleton while it loads, then takes its type's layout. Series, seasons and
episodes keep their layouts; every other type (movie, audiobook, video, music, books or a type Bale doesn't know)
lays out as a movie. What each type offers (Play, supporting sections, "…" rows) stays as the C# Detail page had it.
A load that fails shows the standard error with Retry.

Rails swap in place (PROVISIONAL, owner 12-12; render review-rail-swap; to be confirmed on the console). On landings and Detail the info box stays and exactly one rail shows, its top on the first-row line, so one whole row always sits just above the safe bottom. Down/Up to the next rail: the current rail slides up (or down) and fades out under the info box while the next one slides into the same place; rails never stack and never show cut. A large block that is not a rail (Detail's Details facts, any section taller than the space under the info box) scrolls the whole page up instead, the info box leaving with it, and Up from its top brings the page back to the rail layout. Nothing shows below the focused rail (decisions #21).

Details section (Detail's last section, shown with the other supporting sections as C# does; one focus stop with the synopsis's soft highlight, Select does nothing): label/value rows, label in caption size uppercase white 70 % 140 epx wide, value body text wrapping up to 4 lines then "…", rows S apart with a white 12 % hairline between them, the list half the content width. Rows in order: Director, Written by (both name everyone, in alphabetical order), Starring (owner 12-12: the full cast credit, top-billed first, so the names the details line cuts short are readable in full), Studio, Country, Genres, Released; a row with no value is left out.

Row headings on Detail show a count after the title when the row holds more items than its visible slots and its
full list is already loaded (cast, trailers): body size, tertiary colour, one S gap. More Like This asks for twelve
titles and carries no total, so it shows no count. A count never costs an extra request.

Collections row on Detail (every client; owner 12-17 via Mobale; as Silo's web and Android `ItemCollectionsRow`,
built in Bale since the C# Detail page). Only a movie or series page asks the server which collections hold the
title (one read, after the hero; a failed read shows no row). Two forms:
- **One collection** with other titles: the row's heading is the collection's name over up to 6 of its other titles
  (Detail poster size, the title itself left out). The collection opens from the heading on touch screens (a tap,
  with a trailing `chevron-right`) and from an Explore all card at the end of the rail on TV, where headings take no
  focus. A preview title opens its Detail page.
- **Several collections** (or one with no other titles): an "Also in" row of collection posters, every collection,
  never capped; each opens its collection.
Place: movies after Trailers & More, before More like this; series after Cast (tvOS TVSeriesDetailView). TV leaves out
server collections whose library it doesn't show (as Home does); personal collections always stay. No row when no
collection is left.

Ratings on the metadata line (owner 12-08, option 3; renders rating4–6 in the 12-08 session): each score sits in a
box in its source's own two colours (tokens colors.rating; height 7u, padding 2u, radius 1.5u, outline 0.5u inset in
the source's contrast colour), the score in bold Inter, no star and no source name, the box replacing the old
"★ 7.9". At most two scores: the first two the server lists for the title, in the server's order (Silo's own are IMDb
then TMDB). Sources Bale has no colours for use `other` and show the server's plain-text source name before the score
inside the box; so do two shown sources that share colours (Rotten Tomatoes critic and audience). No third-party
logos. Scores keep the server's scale (7.6, 95%), but a perfect "10.0" reads "10".
Each source's box has one width, the score centred in it (owner 12-11): room for its longest score in that font
plus the side padding: "4.4" for IMDb, TMDB and Letterboxd (4 is Inter's widest figure), "100%" for Rotten Tomatoes
and Trakt, "100" for Metacritic. Shorter scores keep that width and gain no zeros ("9%", never "09%"); a longer one
stretches its box; a box showing a source name fits its text. When both Rotten Tomatoes scores show, their names are
"RT" (critics) and "RTA" (audience) whatever the server calls them (owner 12-11). A line too long for its width keeps
at least one of each attribute (year, length, rating, genre, score) where possible: first the second score is left
out whole, with its dot (a score is never cut off or shown as "…"), then the genres after the first; only then does
the text before the score end in "…" (owner 12-11). The list is always the server's: the title's `ratings` (IMDb, TMDB and the sources its administrator turned
on), never one Bale picks (owner 12-08). Every hero (Home, library landings, Detail, episodes) shows the `ratings` of the
title's detail once it has loaded; the raw IMDb/TMDB scores of a list row stand in only until then, and only on a server
that sends no `ratings` at all. Box text is bold caption size (5u), a dot separator before each box, the outline inside the
box edge (owner 12-08, seen on the console). The synopsis reader, which draws no boxes, writes them as plain text with
the source name: "IMDb 8.0 · TMDB 7.9" (owner 12-08).

Details line, every page with the info box: "<credit> · <audio language> <channels> · Subtitles off|<language>
· HD|4K", parts the page doesn't know are left out (a landing may not know the default audio or subtitle track); never
codec names (EAC3, AC3, AAC…), which stay in the selectors and badges. When the line is too long, the playback parts (audio, subtitles, quality) always show whole and the credit gives way: it ends in "…" just before its separator (owner 12-12: the video details matter most). The line's total width is still open (owner 12-12); until decided it keeps the synopsis width. Focus on landings: the info box (synopsis
included) is not focusable; only Detail's synopsis opens the reader.

## B.2 Pages

Generator: `docs/ui/ui-layout-pages.py` (imports the tokens).

1. **Page header and top bar.** Every page that shows the top bar shows the landing's bar (§B.1 geometry), so the
   bar never moves between pages. Page header = title (12u on a 14u line) one L gap under the top bar, with the
   page's controls (sort/filter pills, search filters) right-aligned on the same line. Grid pages place the line as
   in item 2.
2. **Grid pages** (Explore all, Watchlist, Favorites, History, Collection, a library's Collections). Grids use the rail's card size
   (8×92.5 posters, badges on). The header's title line ends on the landing's logo-slot bottom (Xbox 138.5),
   controls centred on that line. The first row's art starts one L gap below it (Xbox 162.5); the second row's art
   top sits on the landing row's art top (first-row line + heading line + M; Xbox 350.5), so the focused row keeps
   its height between a landing and its grid. The row gap derives from those two lines (Xbox 25.5 = 350.5 − 162.5 −
   (art + S + caption line)); rows scroll by whole pitches and rest on the same two lines; two full rows fill the
   safe area and the next row starts in the bottom margin under the grid's edge fade. Nothing scrolls behind the
   header or the bar: the grid's one fixed mask (§2.3 rule 4) takes its top stop from the header, clear at the
   header line's bottom (Xbox 138.5) and opaque at row 1's art top (162.5), linear across that L gap.
   A library's **Collections** list (library menu › Collections) is a grid page too (owner 12-07, render
   x-collections; replaces tvOS's six larger collection posters): title = the library's name, count "N collections"
   (all groups together), no controls; the collection posters take the rail's card size, captions as the other grids,
   no badges. **Shelves** (owner 12-08, render x-collections-shelves): an admin may put a library's collections on
   named shelves (the server's groups; web admin › Collections › Arrange › New shelf); collections on no shelf form
   one unnamed section. The grid keeps every grid-page rule above (same rows, lines and resting, so two full rows
   show): no heading lines between rows. Each section starts a new row, in the server's order. While focus is in
   the grid, the title line names the focused card's shelf, right-aligned in the controls slot (where Browse has
   Sort), in the eyebrow style (ui-tokens), one line, ending in an ellipsis past 40 % of the content width; the
   unnamed section shows no name. Rows of the other sections take the grid section dim (ui-tokens), so the
   focused shelf stands out. Focus outside the grid (top bar): no name, nothing dimmed. A library with no shelves
   looks exactly like this page without them. Replaces the tvOS headings on their own line (owner chose this over
   them 12-08: those headings broke the two-full-rows rule and disappeared into the top fade).
   **Touch screens** (phones; owner 12-17 via Mobale, getbale/mobale a42189b, mockups `docs/mockups/collections*.png`):
   with no focus and no two-row rule, each named shelf gets a heading line over its collections in the Home row
   heading style, in the server's order, and the collections on no shelf follow under "More collections" (no heading
   when the library has no shelves). No shelf name on the title line and no dimming: both exist only for TV focus.
   A **Collection** page on touch screens opens with a hero, as Silo's web (CollectionPageHero): the collection's
   backdrop, the eyebrow "Collection", its name, its description (up to 3 lines, then "…"; left out when empty), then
   a caption line "N titles" and the grid. No Shuffle for now. TV keeps the grid page above.
3. **A–Z column.** Nothing at rest, so grids keep the rail size; the header carries a "Jump to letter" control, and
   Right from a row's last card opens the same column (behavior-spec PM-Grid-3). The column (All, #, A–Z) fades in
   at the right edge over the grid, as on the other clients. Column 20u wide, right edge on the content edge
   (Xbox 866–906), entries centred in it, kept in order and stacked without gaps; the column is centred vertically
   in the grid band (row 1's art top to the bottom safe line, Xbox 162.5–513), so it shifts a little as the
   magnification moves. Sizes by distance from the highlighted entry:

   | Distance | Text | Line | Look |
   |---|---|---|---|
   | highlight | 12u, weight 700 | 14u | chip 20u wide, focused fill (white, #111 text), corner 7u |
   | ±1 | 8u | 10u | text primary |
   | ±2 | 6u | 8u | text secondary |
   | others | 5u | 5u | text quaternary |

   The chosen entry (behavior-spec PM-Grid-3), when not highlighted, is accent text (§2.2 Accent), weight 700.
   All is drawn as the grid glyph, not the word (owner 12-04: a three-letter word in a one-letter chip never lines
   up): the four-square mark of the library menu's Browse row (24-unit box, squares 3–11 and 13–21 on each axis),
   in a square box of 0.72 × the entry's text size, centred in the entry's line and the column; same size steps and
   colours as the letters (ink in the chip, accent when it is the chosen entry). Its accessible name stays "All".
   Behind the column a black scrim, 0 % at the second-last grid column's left edge to 85 % at the A–Z column's left
   edge, 85 % to the screen's right edge, full height. The top bar and the page header are drawn above the scrim;
   while the column is open, "Jump to letter" shows active (B.4 Pills). Motion: the column and
   scrim fade in and out over 150 ms; sizes ease over 100 ms as the highlight moves; nothing slides. No large preview
   letter beside the column.
4. **Empty states.** The message (heading, and its one-line hint in caption colour) is centred on the screen
   (W/2, H/2), not in the area under the header; the header stays as on the full page. An empty state's one action
   (e.g. Clear filters) sits one M under the centred text block, which stays centred on the screen.
   **Errors** (owner 12-11) look the same on every page: the message is the heading, with no hint, and Retry is the
   action. A second action (Clear filters) sits one S under Retry. This covers a page or zone that failed to load,
   the player's failed start, and the profile picker's failed load (12-16). A failed *action* on a page
   that stays usable (switching account, Request, Cancel, a title page's buttons) is not an error state: its message
   is one Destructive caption line where the page shows it (Change account: under the title; Request Detail: last in
   the details line; a title page: in the details line's place, since the playback parts leave it no room), and the
   viewer retries by acting again. The next action removes it.
5. **Search.** Field (half width) and type filters on one line (the result count as caption text after the field
   when it fits; like every count in the app with the language's thousands separators, owner 12-29), results grid with
   the grid pages' rows. The People rail, when there is one, sits between the
   header and the results and scrolls away with them (it fades out at the header stop like any grid content), after
   which result rows rest on the grid pages' two lines.
   **Titles to request** (owner 12-29, "Go ahead"; renders x-search-request, -rail, -end, -people, -none, -filter;
   generator `ui-layout-search.py`; decision 69). Only where the profile menu has Requests; elsewhere the page is as
   above.
   - **Rail "Available to request"**, under All, Movies and Series: one poster rail under the last row of results, with
     the landing row heading and the row-end fade. It holds what the request search finds and the library doesn't
     have, of the chosen filter's kind. Its heading is S under the line above it (a card's title line, or the room of
     the People rail's names). With focus on it, it rests where a landing's row does (heading on the first-row line),
     with the last row of results right above it.
   - **Cards:** as on Requests (item 12): no file badges, one title line. A title the viewer has requested carries the
     clock mark while the request is under way: Lucide `clock`, white, in a circle of black 72 %, with the watched
     mark's place and sizes (`ui-components.md` B.4). For a screen reader the status follows the title
     ("Requested · Pending").
   - **No results:** the rail rests on its place from the start, and between the header and its heading are the empty
     state's two lines, centred: "No matches for “…”" and "You can request a title below." With people and no titles
     there is no message, as before.
   - **Filter "Request"**, the last pill: these titles alone, movies and series, as the grid, with the next pages. The
     count reads "16 to request" ("40+ to request" while there are more), "None to request" without any; empty: "No
     matches for “…”", "Try a shorter title or a different filter."; error with Retry (ST-2). No People rail.
   - **Touch screens** (phones; owner 12-29 via Mobale, getbale/mobale 5edd998, mockup
     `docs/mockups/search-request.png`): without results the two lines start right under the filters, where the first
     heading would be, and the rail follows one gap L below them, so that its posters stay in view above the phone's
     keyboard. The filter "Request" has no count by the field: its grid carries the heading "Available to request" with
     the count beside it, as "Titles" has ("16", "40+" while there are more).
6. **Calendar** (day view, owner 12-05; renders: e-busy, e-few with the safe lines, the picker open, and the
   worst cases Bulgarian, Czech, Arabic, Latvian, Japanese). Focus and data: behavior-spec PM-Cal.
   **Provisional** (owner 12-05): the page layout is still being explored against the
   first-party apps (web, tvOS, Android TV and Roku all show one Monday–Sunday week per page), so this page is a
   placeholder to build on and may change. Check upstream before building it, and again before release.
   - **Header**, two lines, no page title, caption or day heading (the bar's Calendar tab names the page, the strip
     the day, the month button the month). Line 1, one M under the top bar: the month button on the content's left
     edge, the filter menu on its right edge. Line 2, one S under it: the day strip, centred on the screen (Xbox:
     line 1 at 71, strip at 107).
   - **Day strip:** 7 day pills with an S gap, the selected day always in the middle slot; the strip slides one day
     per move, with no arrows. Each pill is two lines: the weekday
     (CLDR stand-alone short, `cccccc`: "Mo", "خميس"; caption size, 75 % of the label's opacity) over the day number (CLDR day number, weight 600). Pill height = tab height + S (Xbox
     36), width = the widest weekday or number across the 39 languages + 2 × 6u (Xbox 52: Arabic "خميس" 28, CJK
     "27日" 27.5). The selected day has the selected pill and the focus ring when focus is on the strip; the two
     outer pills on each side fade (outermost 35 %, next 70 %) to show the strip goes on. A day with releases (under
     the current filter) has its number in accent text, in every pill state (named exception, §2.2); no dot.
     Today has a white bar under its number in every state (6u wide, 0.75u thick, round ends, its bottom 1.5u above
     the pill's bottom): with no day heading, it is the only today mark. Strip width on Xbox 7 × 52 + 6 × 8 = 412.
   - **Month button:** a pill (B.4 Pills) with the Lucide `calendar-days` icon and the selected day's month and
     year, always (owner 12-05), in CLDR `yMMM` ("Dec 2026", Japanese "2026年12月", Vietnamese "thg 12 2026";
     Bulgarian's own format is numeric, "12.2026 г.", and is kept). Worst case Czech "červenec 2027" 81.5 epx
     (button ≈ 135), far inside the 418 the button may take on its own line. Select opens the picker (below).
   - **Filter:** one menu pill, label + ▾ (the triangle optically centred, §1 principle 1), opening a menu
     (B.3 item 3) with Following, Trending, All (upstream strings `calendar_filter_*`). Worst case Bulgarian Trending
     "Набиращи популярност" 133.5 epx (pill ≈ 185). On its own line, the button and the menu may each take up to
     half the content width less M (Xbox 418). The menu opens below its pill (owner-approved 12-05, like the
     picker): right-aligned on the content's right edge, top one S under the pill (the strip line, Xbox 107); B.3
     item 3's bottom-level-with-the-button placement leaves no room for three rows under the top bar here.
   - **Day grid** (owner 12-05, render g-grid): only the selected day's releases, as a grid of the standard wide
     card (slots `wide`: 4 per row, 201×113 on Xbox, as Home's wide rows); title + caption ("S03E05 · 9:00 PM", episode code as everywhere, `EpisodeCode.Format`; a whole
     season, which the server lists as `season_premiere` while its first episode has no date, is "Season 2 · 9:00 PM",
     upstream string `web.calendar.event.season`; a movie's caption is its release kind; any other type shows only
     its time). Card art (owner 12-05), first that exists: (1) an episode's own still; (2) the
     series' (a movie's own) wide art; (3) the title's logo (the series' for an episode or a season) centred over its
     portrait poster, the poster filling the card blurred 16 px and dimmed to 40 % (render B; full-day render with
     real art approved by the owner 12-05); (4) a logo
     but no poster: the logo centred on the card's rest fill (render A); (5) the whole poster, centred at the
     card's height over its own edges (render variant D): each side is filled with the poster's outermost pixel
     column on that side stretched across, blurred 12 px and dimmed to 55 %, so a black poster sits on black and
     a bright one on its own edge colours; never cropped; (6) nothing: the empty card. The logo box (3, 4) is
     70 % of the card's width and 60 % of its height, centred, the logo fitted inside it (never cropped or
     stretched) with a soft shadow (black 50 %, 1.5u blur). Logos follow the profile's Silo setting
     `ui.title_art` ("Show title art", default on): off skips 3 and 4.
     Calendar events carry only the poster, so the still and
     the wide art are fetched per title and cached. Spoilers: when the profile's Silo setting
     `catalog.hide_unwatched_episode_images` is on and the episode is unwatched (not played, not started; unknown
     counts as unwatched), the still is skipped, not blurred, and the card shows the series' wide art (deviation,
     behavior-spec §13). The time follows the official apps (silo-android `CalendarTimeFormatter.kt`):
     `air_at` converted to the viewer's zone when the server sends it; otherwise `air_time` shown as the wall-clock
     time it is, unconverted (it can't be converted safely); "00:00" or none = no time shown. Format: CLDR `jmm`
     for the viewer's language (9:00 PM, 21:00). Measured on the owner's server (Oct–Nov 2026, 610 titles): 14 had
     no time, 479 had only a wall-clock time. In the server's order:
     by air time, titles without a time last (a "00:00" wall clock counts as no time here too: the server sorts it as
     midnight, Bale moves it to the untimed entries by title, owner 12-05, behavior-spec §13), so the grid reads in time order without headings. Top-anchored one L
     gap under the strip, like the grid pages (Xbox: first row at 167, the second ends at 489); the third row's top
     shows in the bottom margin, and the grid scrolls by rows (grid pages' rules). A quiet day is a short grid; the
     rest of the page stays empty. The Calendar's own card size (`calendar_wide`, 72u) is no longer used.
   - **Empty day** (any day without releases under the current filter; owner 12-05, option B): an empty state
     centred on the screen in the grid's area, the Lucide `calendar-x` icon at 12u (stroke 1.5, white 50 %) over one
     caption-size line in secondary text, an S apart. It takes no focus and offers no filter buttons. Wording, the
     same for every filter (owner 12-05): the web client's upstream string `web.calendar.nothingScheduledFor`
     ("Nothing scheduled for **{date}**.", the date in primary text, weight 600), translated in all its languages;
     {date} = CLDR `MMMMEEEEd` (or `MMMMEd` with the weekday widened to `EEEE`), e.g. "Saturday, December 5".
   - **Picker** (opens from the month button): a menu panel (panel surface, corner 8u, 40 % menu scrim, the
     floating-surface shadow), its left edge on the content's left edge, its top one S under the month button
     (over the strip). Width = 7 cells + 6 gaps + 2 S of padding (Xbox 292). The same height on every level and in every
     month, so the title and Today never move (owner 12-11).
     - Title, as wide as Today (owner 12-11): on the days level one bar, tab height, pill fill, outer ends rounded like
       a pill, split into two equal buttons: the month (CLDR `LLLL`) and the year, each centred in its half, white
       labels, in the order the language's `yMMMM` puts them (year first in hu, ja, ko, lt, lv, zh). Between the
       halves a centred line 1 epx wide (u / 2), half the bar high, white 20 %; hidden while either half has focus.
       The focused half has the selected-pill fill and the focus ring in its own shape: round on the outer side,
       square on the inner one. Months level: the year alone, one full-width pill. Years level: the decade range
       ("2020 – 2029") as plain centred text, weight 600, in a line as tall as the bar; it takes no focus.
     - Days level: a weekday row (CLDR stand-alone short `cccccc`, caption size, secondary text), Monday first (ISO, as
       the official apps' weeks), then always six weeks. Cells 36 × 28 epx (Xbox; 18u ×
       tab height), 2u gaps, plain numbers (no 日/일 suffix). Days outside the month dimmed to 35 %; release days of
       the shown month only in accent text. Today has the selected pill; focus is the ring. No mark for the
       selected day (one mark per meaning, owner 12-05).
     - Months level: 3 × 4 grid, CLDR `LLL` (worst case Vietnamese "Tháng 10" 51 epx). Years level: 3 × 4 grid, the
       decade with its two neighbouring years dimmed. Both: cells as high as the tab height (focus is the pill
       shape), an S between columns, the row gap g that makes the four rows as tall as the days level's weekdays and
       weeks: g = (6 × 2u + caption line + 2 × tab height) / 4 (Xbox 22), with g / 2 more above the first row and
       below the last. On these two levels the month or year you came from has a faint
       band (white 7 %); no current-month or current-year mark.
     - Today: a full-width pill under the grid, pill fill with a white label (upstream `calendar_today`), one S
       under the last row.
   - **RTL** (ar, iw): the header lines, strip and picker mirror (the slide direction follows reading order); no size
     changes. Part of the app-wide RTL pass (§B.7 open), not a Calendar-only change.
7. **Person.** Plain background (no title backdrop, the page is about the person); the info box with the round
   photo in the logo slot and the name beside it, birth details, 2-line bio (opens in full), details line ("N titles
   in your library"; Silo sends no known-for department, so no "Actor ·"); first row "In Your Library" with type filter pills on the heading line (All N first,
   then Movies / Series / Music / Audiobooks only when nonzero, as Bale already loads them). Silo returns library
   titles only, so no not-in-library cards. The bio opens in full like Detail's synopsis (PM-Movie-2): Up from the
   first row focuses it, Select opens the reader (name, birth line, full bio, Close). States (12-07, no render):
   no photo = the round slot keeps its size, surface fill, up to two initials centred in the dialog-title text,
   secondary colour; no bio = its two lines stay empty with no focus stop, so every Person page lines up (owner 12-07); loading and error/Retry as the grid pages.
   Counts only where Bale already has the number.
8. **Settings.** Categories in the first quarter, rows (label, value, ›) in the rest, the focused row's description
   on the bottom safe edge. Rows come in groups with a small header (caption size, tertiary, upper case); the
   content column scrolls with focus above the description and never covers it. A row with › opens a panel
   (behavior-spec PM-Settings-6), one without is on/off (PM-Settings-2). Approved 12-07 (renders
   x-settings-subtitles, -subtitles-look, -appearance, -choice-panel).
   - **Labels** say plainly what a row does; where tvOS's wording is vague, Bale renames (owner 12-07: "clean and
     clear, not ambiguous"): Behavior → When to show subtitles; Metadata language → Description language (moved to
     Appearance); Learned limit → Reset learned connection speed; Field rate → Deinterlaced frame rate; Still
     watching → Ask if still watching after…; Use device settings → Use Xbox caption settings (the label names the
     platform, e.g. "Use Apple TV caption settings"); Only on this device → Keep look on this Xbox only.
   - **Description** (owner 12-07, instead of an info button: no extra press, no gamepad-only key): every row has
     one, one or two plain sentences on what the row does and what its values mean (e.g. "Titles always stay in
     their original language."). It shows for the focused row, secondary text, caption size, at most two lines
     (sized for the worst-case language, principle 8). On a locked row it says why and what unlocks it.
   - **Choices an older server doesn't know** (Off under Next episode, Original language) are left out there, from the list
     and from the description.
   - **Locked rows** (PM-Settings-4): 40 % opacity, 55 % with focus, so focus reads but the row still looks
     locked. **Destructive rows** (Sign out, Reset look): label in the
     Destructive colour (§2.2 table: #FF6B78 on the dark row, #D22F3F on the focused white row), confirm first.
   - **Subtitle sample line** (Look group): drawn by the subtitle renderer's own preview with the current look
     settings (size, font, outline as in playback, as Bale v1's preview), not with layout tokens; the box around
     it is a row-width panel, 2 × BTN_H tall, radius BTN_H/2. The render's text size and shadow are stand-ins.

   Categories and rows (owner 12-07; from the tvOS app's panes and Bale v1, deviations below):
   - **Account:** Server name and address (info); Accounts ›; Profile ›; Profile at launch ›; Sign out.
   - **Playback:** *Quality* Max resolution ›, Max bitrate ›, Buffering quality ›, Reset learned connection speed
     (both only once the server has a value, as tvOS); *Connection* Test speed (result under the row); *Video*
     Match display resolution (Bale only), HDR, Dolby Vision, Hardware decoding, SDR brightness ›; *Streaming*
     Buffer ahead ›, Deinterlacing ›, Deinterlaced frame rate ›; *Episodes* Next episode › (Use profile setting /
     Auto-play / Ask / Off; owner 12-24), Ask if still watching after… ›, Next up prompt › (locked while Next episode is
     Off), Skip intros ›, Skip credits › (Use profile setting / On / Off). While Next episode, Skip intros (owner 12-29) or
     Skip credits follows the profile, its value reads the effective one, e.g. "Profile setting · Auto-play", "Profile
     setting · Ask to skip" (on phones "Ask"; mockup getbale/mobale `docs/mockups/settings-episodes.png`); with a value of
     this device's own it reads that value alone; *Skip buttons* Back ›, Forward ›.
   - **Audio:** Audio language › (Use profile setting / Original language / the languages; owner 12-24; as everywhere the
     choice says "Use profile setting" and the row's value "Profile setting", owner 12-29), Lossless audio,
     TrueHD / Atmos; Dolby and DTS sound › (owner 12-16, from Mobale:
     values "On this phone" (default; the platform's word for the device) / "On the server", description "Phones
     can't play Dolby or DTS sound, so it's converted. Choose where."; per device, not synced to the profile; shown
     only where the app can't decode Dolby and DTS itself, so they have to be converted somewhere; Bale on Xbox
     doesn't show it); passthrough rows join here later.
   - **Subtitles:** When to show subtitles ›, Subtitle language ›, Forced subtitles; *Look* a sample line that
     follows the settings (as tvOS and Bale v1), Use Xbox caption settings (the console's caption style, Settings →
     Accessibility → Closed captions), Keep look on this Xbox only (not synced to the profile; locked while the
     platform style is used), Font size ›, Font ›, Colour ›, Opacity ›, Outline, Outline colour ›, Background
     style ›, Background opacity ›, Background colour ›, Position › (locked while Use Xbox caption settings is
     on), Reset look. Look panels show a sample line (PM-Settings-3).
   - **Appearance:** Accent colour ›; Home sections ›; *Top menu* Show audiobooks; *Cards* Poster size ›, Show age
     rating; *Title pages* Title art ›; Theme music, Loop; *Language* App language ›, Description language ›.
   - **About:** App version (info); Diagnostics › (its own page; hidden in release builds, see below); Privacy policy ›; Licences ›. Each opens its link sheet, titled
     as its row (owner 12-29): the sentence, centred, the QR code in its white frame with 10 epx above and below it, the
     address, centred (decision 75; a trailer's sheet is the same); then two buttons side by side:
     "Done" (focused first) and "Open in Edge", which launches the page in the system browser (Microsoft Edge on
     Xbox; the platform's browser elsewhere) and closes the sheet. Owner 12-08.

   Deviations from tvOS: Audio is its own category (passthrough will grow it; tvOS keeps it in Playback);
   Appearance replaces General, whose profile rows move to Account; Diagnostics is a row under About, not a
   category; Description language moves out of Subtitles. Rows for features Bale has not built (theme music, app
   language, poster size, title art) stay hidden until built; that is not the locked state, which is only for rows
   another setting locks.
   Appearance → **Accent colour** (owner 12-05, §2.2 Override; per profile, stored locally). The chooser matches the
   server's admin accent chooser (owner 12-07; silo-server `web/src/pages/admin-settings/AppearanceSettings.tsx`,
   43beecd9a): a panel of round swatches, no list and no colour names. In its order: "Server" (default; a neutral
   swatch with the reset icon, the server's "Theme default"), the eight `ACCENT_PRESETS` #4F46E5, #0EA5E9, #10B981,
   #F59E0B, #EF4444, #EC4899, #8B5CF6, #64748B, then "Custom" (a hue-wheel swatch; the server's Custom chip). Exactly
   one swatch is selected, marked with a check in swatch ink (ui-tokens, 12-17) (the server's rule: Server when nothing is stored, the matching
   preset, else Custom); focus is the focus line around the swatch. One line under the swatches names the focused
   one: "Server · your server's colour", the preset's hex (the server's accessible name "Use accent #hex", so
   presets need no translated names), or "Custom". The sample (behavior-spec PM-Settings-3; owner 12-12, kept as
   the console build drew it) sits gap M under that line: a plate as wide as the swatch row, two button heights
   high, corner radius half a button height, filled with the page's accent gradient (§2.2) for the focused colour,
   from its centre colour at the top-left corner to the page background. It follows focus, in the Custom panel too
   (there it shows under the scrim); nothing changes on the page until Select. Bale's own default #E3B54B is what "Server" shows when the
   server has none, not a swatch. Custom: the server uses the browser's colour dialog, which on a
   TV-class browser is a preset grid; Bale opens a dialog panel of its own with the same idea (owner 12-07,
   render x-settings-custom): 12 Tailwind hues about evenly round the wheel (red, orange, amber, yellow, lime,
   green, teal, cyan, blue, indigo, purple, pink; no greys) × shades 400/500/600, 36 round swatches of tab height
   with gap S (touch screens: gap = the platform's touch gap, each swatch keeping a 44-point touch area around it; 12-17, via Mobale, for 320-wide phones), the title "Custom accent", one hint line, and the focused swatch's hex under the
   grid. Left/Right change the hue, Up/Down the shade (vertical never wraps or shifts sideways); Select stores
   the colour and closes, Back closes without change. Focus enters on the stored colour, else the 500 of the
   first hue; the stored colour carries the check, focus the focus line. No hex entry. The contrast derivation
   applies to it like any accent.
   - **Accounts** (Account › Accounts ›; owner 12-07, render x-accounts: tvOS TVAccountsSettingsView, no
     Android additions). A pushed page with the Back bar and the page title "Accounts"; one column of Settings
     rows, the first server's group header on the grid pages' first line (as the approved render; corrected 12-08).
     The list scrolls inside a clip that starts at that line, so a scrolled row never runs up under the page title. Per saved server: its name as a group header, one
     row per signed-in account (username; value "N profiles", or "Sign in again" when its sign-in has expired,
     ›), "Add an account on {server}" ›, and "Remove server" (destructive). After the servers: "Add a server" ›.
     No rename, no "Current" marker, no account dialog. Select on an account: one confirmation ("Sign out of
     {user}?", what leaves this Xbox, and that the server goes too when it is the server's only account;
     Cancel focused first, Sign out destructive). A server that goes takes all its accounts along: the session of each
     is ended on the server too, and one that can't be reached still leaves this Xbox (owner 12-29). Select on an account that needs signing in: "Sign in again",
     "Sign out" (destructive), Cancel. Remove server confirms first, naming the accounts it signs out of. The
     tvOS footer becomes the account rows' description ("Sign out of this account. It and its settings leave
     this Xbox; signing out of a server's only account removes the server too."); every row has one. Up/Down
     only; focus enters on the first account, else the first "Add an account", else "Add a server". With no
     servers only "Add a server" remains. Device nouns say "this Xbox" (the platform's name), never "this TV".
   - **Diagnostics** (About › Diagnostics ›; owner 12-07): **hidden in release builds**. Reports never go to
     Silo's hosted diagnostics service (first-party apps only). A later version sends reports only to the
     user's own Silo server (`/api/v2/diagnostics`), with consent and nothing sent automatically, in debug
     builds first; spec its page when it is built. Until then release builds collect and send nothing (Store
     privacy declarations stay "none").
   - **Home sections** (Appearance › Home sections ›; owner 12-08, renders x-home-edit, -grab, -options: tvOS
     TVHomeCustomizeOverlay). The layout is the **profile's, saved on the server** (`/api/v2/profile/sections`,
     scope home): the same layout the web app and an admin's per-profile Home card edit, so it follows the
     profile to every device. Nothing is kept on this Xbox; Home renders `/api/v2/home/sections` in server order.
     A pushed page with the Back bar, the title "Customize Home" and the pills Add row, Options, Done on the
     title line (right-aligned). One column of row cards (1.5 button heights): grip, the row's name, a tag
     **Server** (from the server's default layout) or **Yours** (added by this profile), its title count, three
     wide thumbnails, and an eye (eye-off when hidden). Hidden rows sit dimmed under a "HIDDEN (N)" group heading
     after the visible ones. A hint line on the bottom line names the keys of the current state.
     - Rest: Up/Down move focus; Select grabs the row; Right opens its row options; Back or Done saves and leaves.
     - Grabbed: the grip becomes an up/down chevron and the card lifts; Up/Down move the row one place (never
       past the visible group's ends); Select places it; Back puts it back where it was.
     - Row options (a panel at the row's right end, focus on the first item): Hide row (Show row when hidden),
       Move to top, Move to bottom, Delete row (destructive, only on Yours rows). Back closes it.
     - Add row: the server's recipe gallery (`/api/v2/sections/recipes`, grouped by category) plus the
       profile's and the server's collections; the new row is a Yours row at the end of the visible group.
     - Options: "Reset to server default" (confirms first) deletes the profile's saved layout.
     - Saving follows the official rule (silo-apple ProfileHomeLayout, upstream PR 878): positions are written
       only once the profile reorders; until then a show/hide stores only visibility, so admin changes to the
       order keep reaching the profile. A failed save keeps the page open with an error notice.
     Focus enters on the first row. Directions, Select and Back only (no bumpers or triggers). Library page
     layouts (scope library) use the same page later.
9. **Sign-in pages** (owner 12-10; renders x-signin-signin, -password, -server; generator `ui-layout-signin.py`).
   Wordmark in its Back bar place followed by "a client for Silo" (body, quaternary) one top-bar-tab gap after it; the Back
   button only when Back leads somewhere inside the app. Accent gradient background (§2.2). Two parts, both
   centred vertically between the top bar and the safe bottom:
   - **Left column** on the content edge, at most four poster slots wide (Xbox 418; text wraps balanced): page
     title; one secondary line; controls. A field is a button-height pill, rest fill with a quaternary Lucide icon
     and placeholder; focused: white fill, focus ring, #6B6F77 placeholder, #111 text. Fields S apart; the first
     field and the button row sit L below what precedes them; buttons M apart. A button that can't act yet is at
     40 % opacity. An error shows in the Destructive colour, body size, S under the fields.
   - **Card** over the last three poster slots (Xbox 309.5 × 348, all three pages the same box, so nothing moves
     between them): panel surface, panel corners, no border or shadow.
   Pages:
   - **Sign in** (code): title "Sign in to {server}"; "Scan the code with your phone, or go to {host}/activate and
     enter it."; a quaternary line "Have Silo on your phone? Open it on the same Wi‑Fi to sign in this Xbox."; buttons
     "Sign in with a password" (focused first) and "Change server". The card: QR code (156 in a white box, 14
     padding, 12 corner), the code (page-title size, bold, 3 epx tracking), {host}/activate (tertiary), and the
     status line (inline Bale mark + quaternary text). A code problem replaces the QR with its icon and adds
     "Show a new code" as the first button.
   - **Password**: the same title; "Enter your username and password, or scan the code with your phone."; the username
     (focused first; its field says "Username or email", as the server takes either; decision 76), Password with a
     round show/hide button; "Sign in", "Change server". **The card stays the
     live code**: both ways work at once and either one signs in, so there is no "Use your phone instead" button.
     A server without code sign-in has no card and says "This server only supports password sign-in." When
     the server names a sign-in provider, a quaternary line under the fields says "If you sign in with {provider},
     use the code." Back returns to the code page.
   - **Server address**: "Connect to your server"; "Type the address you use for Silo. Bale tries a secure connection
     first."; the address field; "Connect", "Advanced" (opens the scheme pills and port field under the row, as
     before); then FOUND NEARBY (group header) with one Settings-style row per server found (name; address ›).
     The card: Lucide `smartphone`, "Easier with a phone" (heading), its one tertiary sentence.
   - **Notices** (signed out, session expired): one body line above the title, secondary, with an `info` icon.
     An unencrypted server shows "Not encrypted" (Destructive) after its address in that place; a secure one says
     nothing (the old server card and SECURE badge are gone).
10. **Profile and account pages** (owner 12-10; renders x-profiles-who, -manage, -new, -edit, -picture, -account,
   -pin; generator `ui-layout-profiles.py`). Background, wordmark line and Back button as item 9.
   - **Who's watching**: centred on the screen: page title "Who's watching?"; "Signed in as {username}" (body,
     quaternary) S under it; 2 L below, one row of round pictures (56u) L apart, at most six per row (further rows
     L below the names, the block scrolling when it would meet the buttons). Focus is the focus line and a white
     semibold name; nothing scales. Name M under the picture (body, tertiary), one line, at most picture + L wide,
     ellipsis. A profile with a PIN has a small Lucide `lock` before its name; nothing is drawn over the
     pictures. Kids profiles carry no label. "Add profile" is the last circle (rest fill, `plus` 16u). On the safe
     bottom, centred, M apart: buttons "Manage profiles" (`pencil`), "Change account" (`arrow-left-right`), "Sign
     out" (`log-out`; the sign-out dialog of ui-components). Each shows under the same conditions as before.
     Picture row and text block centre vertically between the top bar and the buttons. Focus starts on the profile
     that is open, or was until Switch profile closed it, else on the first one. (tvOS; 12-23)
   - **Manage profiles**: the same page; title "Manage profiles", "Choose a profile to change it." (secondary), a
     round `pencil` badge (15u, panel surface; white with dark icon on focus) on each picture's lower right, no Add
     profile, one button "Done" (`check`). Select opens the editor. Back does the same as Done. Managing goes on until
     then, whatever was opened, saved or cancelled before it or during it (owner 12-29).
   - **New profile / Edit profile**: item 9's two parts, all on one screen. Left column: title; Name (item 9's
     field, `user` icon; focused first on New); rows S apart, button-height pills with rest fill, label left, value
     (quaternary) and › right, focused as a Settings row: "PIN" Off/On ›, "Kids profile" Off/On (Select toggles),
     "Maximum rating" ›, "Libraries" All / "{n} of {m}" ›; L below, "Create profile" (40 % opacity until there is
     a name) or "Save" and "Delete profile" (destructive; not on the primary profile). An error takes the place of
     the description. The focused row's description, two lines at most, on the bottom safe edge. Card (item 9's box): picture 70u, the name
     (heading; "Name" in quaternary while empty), "Change picture". Edit focuses Name's row first too, without
     opening the keyboard. Back leaves without saving; there is no Cancel button. Left/Right move between the
     column and "Change picture"; Up/Down stay in the column.
     "Maximum rating" opens the option panel Settings uses; "Libraries" the same panel as a check list, "All
     libraries" first, then each library. "PIN" when off opens the PIN pad ("Choose a PIN"); when on, the option
     panel with "Change PIN" and "Remove PIN".
   - **Choose a picture**: pushed from "Change picture". Page title; the style pills (Identicon, Initials, Bottts,
     Fun emoji, Pixel art) on the header line, "Shuffle" (`refresh-cw`) ending at the sixth poster slot's right
     edge; 6 × 3 round pictures, one per poster slot 1–6 (slot width), the third row ending on the safe bottom.
     Slots 7–8: the focused picture at 80u and the profile's name (heading), centred on the grid's height. A check
     badge (accent mark) marks the current picture. Focus enters on it, else the first. Select takes the
     picture and returns. Focusing a pill doesn't change the style; Select does. Initials shows no grid and no
     Shuffle: Select on its pill takes it and returns.
   - **Change account**: Settings' page layout with the page title "Change account". Left: one pill per server, then
     "Add a server" (`plus`). Right, for the focused or last focused server: one row per account (menu detail row
     height + 2u, rest fill, S apart), all on one line: a tab-height circle with the username's initial, the username,
     then at the right (at least L after the name) the caption "N profiles" or "Sign in again" and the place of a
     `check`, drawn on the current account; last "Add an account" (`plus`). Every row is as wide as the widest one
     needs with its name in the focused weight, so focus never changes the width; at most the rest of the content
     width, where the name ellipsizes. Columns
     scroll with the shared list fade; no arrows. Focus enters on the current account, else the first. Left returns to the
     servers. As the root page it has no Back button.
   - **PIN pad**: a dialog panel (dialog surface, panel corners, floating shadow, scrim), centred: picture 28u, name
     (heading), "Enter your PIN" (tertiary; a wrong PIN says so here in Destructive), four dots (6u), and a 3 × 4
     pad of button-height circles S + 2u apart (pill fill; focused white with the focus line), 0 and backspace on
     the last row. Focus enters on 5. Digits typed on a keyboard work too. Back cancels; there is no Cancel button.
   - **Remember offer** after the first pick: the standard dialog, "Open {name} automatically?", "Ask every time"
     and "Remember".
11. **Request Detail** (owner 12-16, "build it as rendered"; renders x-request-new, -pending, -follow, -rail; generator
    `ui-layout-request.py`; decisions #34). A title that is not in the library, opened from Requests, Search or a
    request rail. It is the movie Detail page (B.1: backdrop and scrims, back bar, info box, rails) with the request
    parts in place of playback; nothing else moves.
    - **Info box:** logo or text title as Detail; metadata line (year · runtime · rating · genre · ratings chips);
      synopsis (opens the reader as Detail's); details line = credit ("Directed by X", "Created by A, B"), then the
      request facts, separated by the details dot: your own request "Requested <day> · <quality summary>"; someone
      else's "Requested by another member"; an ended request its status and reason ("Declined · <reason>",
      "Failed · <reason>"). The credit gives way first, as on Detail. No audio, subtitle or file parts.
    - **Action row** (B.1 Action row geometry, starting on the content edge). First place, always labelled:
      - nothing requested: white **Request** (`plus`); while sending, the same button reads **Requesting…** and
        takes no input; after an ended request **Request Again** (`rotate-ccw`);
      - in the library: white **Open in Library** (`film`), which opens the title's Detail page;
      - a request in progress: the **status pill** in the rest fill (not white), icon + the status's long label
        ("Requested · Pending" with `clock`, "On the way" with `download`; "Not confirmed yet" while the server has
        not confirmed a send). It is information: it takes no focus.
      Second place, only when it applies, in the rest fill and **always labelled** (a deliberate difference from
      Detail's circles: these actions are rare and must read without moving focus): **Cancel request** (`x`), only
      while your own request is pending; **Notify me when available** / **Stop notifying me** (`bell` / `bell-off`),
      only when someone else requested it and the server supports following. The two never show together.
    - **More like this:** one poster rail (the Detail rail size) on the first-row line; posters carry no file badges,
      only the in-library check (B.1). It never scrolls the page: the info box stays in place (Detail's rail-swap
      layout with one rail). No recommendations: no heading, nothing below the action row.
    - **Loading and errors:** Detail's skeleton until the title loads; a failed load shows the standard error with
      Retry (ST-2); a failed Request, Cancel or Follow leaves the row as it was
      and puts its message (Destructive) last in the details line until the next action.
    - **Touch screens** (phones; owner 12-28 via Mobale, getbale/mobale 86e32af, mockup
      `docs/mockups/request-detail.png`): the two places are stacked, each at the full content width: the second
      (Cancel request, Notify me when available / Stop notifying me) below the first. Labels, icons and fills as above.
12. **Requests** (owner 12-16, "build it as rendered"; renders x-requests-new, -pending; generator
    `ui-layout-requests.py`; decisions #35). The page the profile menu's Requests opens. It is a library landing (B.1:
    top bar, backdrop and scrims, info box, rows); nothing else is its own.
    - **Hero:** the focused title's backdrop with the landing scrims (no tint, no wash of its own); the info box as a
      landing's: logo or text title in the logo slot, metadata line (year · Movie or Series · ratings chips), synopsis
      (2 lines), details line = credit when known, then the request facts. This page has no status pill, so the status
      leads: your own request in progress "<status long label> · <quality summary>" ("Requested · Pending · 1080p",
      "On the way · 4K"); someone else's "Requested by another member"; an ended request "Declined · <reason>" /
      "Failed · <reason>" (as B.2 item 11); "In your library" when it is; nothing when nobody requested it. The day
      stays on Request Detail. The button band stays empty, as on Home.
    - **Rows:** "Your requests" first (when there are any), then the server's discover rows in its order, each a
      poster rail with the landing row heading (no eyebrow). Posters carry no file badges, only the in-library check;
      one title line under each card (no year line). Rows scroll as a landing's.
    - **Loading, empty, error:** the landing skeleton; empty: the standard empty state ("Nothing here yet", hint "Use
      Search to find a movie or series to request"); error with Retry (ST-2).
    - **Touch screens** (phones; owner 12-28 via Mobale, getbale/mobale 86e32af, mockup `docs/mockups/requests.png`):
      no hero. The page opens like History: back button, page title, then the rows, over the accent gradient, as every
      page without a backdrop of its own. A card of "Your requests" carries the request's status as a caption line under
      the title: the status alone, without "Requested" and without a reason ("Pending", "On the way", "Declined",
      "Failed"); Declined and Failed in Destructive (Failed: owner 12-29). The other rows keep one title line. Press and hold on one of your requests opens its request actions (behavior-spec PM-ReqList-2) under the
      title's name, and the request facts are the menu's last line, in caption size, as there is no hero to carry them:
      "Requested <day> · <status> · <quality summary>" ("Requested Dec 14 · Pending · 1080p").
