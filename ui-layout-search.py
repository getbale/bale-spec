#!/usr/bin/env python3
"""Search with titles to request (ui-pages.md B.2 item 5): the rail under the results, and the Request filter."""
# Run:
#   uv run --with babel python -I docs/ui/ui-layout-search.py xbox
# Writes x-search-request*.html to the current directory.
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
C = import_module("ui-layout-gen")
P = import_module("ui-layout-pages")
OUT = Path.cwd()

LIBRARY = C.sample_cards("search_library", 12)
WANTED = C.sample_cards("search_request", 16)
QUERY = C.sample("search_query", "Title")
REQUESTED = {1}  # of WANTED: the viewer's own request is under way
FILTERS = ["All", "Movies", "Series", "Request"]

HEIGHT = C.height("poster")
TITLE_LINE = C.TXT["body"][1]
MARK = float(C.TOK["watch_badge_size"])
MARK_ICON = float(C.P["card_progress"]["check_size"])

ROW1, ROW2 = P.GRID_ROW1, P.GRID_ROW2
RESTING = C.LINE  # the rail's heading with focus on the rail: where a landing's row has it
UNDER_ROW = ROW1 + HEIGHT + C.G_S + TITLE_LINE + C.G_S  # and S under the titles of a row on the first line
# S under the People rail: its heading, the circles, and names of up to two lines.
UNDER_PEOPLE = ROW1 + C.D["heading_to_art"] + C.height("cast") + C.G_S + 2 * TITLE_LINE + C.G_S


def wash():
    return (f"<div class=a style='inset:0;background:radial-gradient(120% 90% at 30% 10%,{C.ACC['backdrop']} 0,"
            f"{C.rgba(C.PAGE_BG, 0)} 70%);opacity:.4'></div>")


def header(o, count, chosen=0, field=False):
    y, width = P.HDR_TOP, C.P["search"]["field_width"]
    C.topbar(o, "Search")
    ring = f"outline:{C.RING_W}px solid {C.color('focus_ring')};outline-offset:-{C.RING_W}px;" if field else ""
    o.append(f"<div class=a style='left:{C.L}px;top:{y}px;width:{width}px;height:{C.BTN_H}px;{ring}"
             f"border-radius:{C.BTN_H/2}px;background:{C.PILL_FILL};display:flex;align-items:center;gap:{C.G_S}px;"
             f"padding:0 {C.G_M}px;font-size:{C.TXT['head'][0]}px'>{C.lucide('search', 9*C.u)}{C.E(QUERY)}</div>")
    o.append(f"<div class='a cap' style='left:{C.L+width+C.G_M}px;top:{y+(C.BTN_H-C.TXT['cap'][1])/2}px'>"
             f"{C.E(count)}</div>")
    P.pills(o, FILTERS, -1, y + (C.BTN_H - C.TAB_H) / 2, right=True, chosen=chosen)


def cards(items, y, focus=-1, library=False, peek=False):
    n, w, xs = C.fit("poster")
    o = []
    for i, item in enumerate(items[:n + peek]):
        x = xs[0] + i * (xs[1] - xs[0])
        place = f"left:{x}px;top:{y}px;width:{w}px;height:{HEIGHT}px;border-radius:{C.POSTER_RAD}px;object-fit:cover"
        o.append(C.artwork(item.get("image"), place, "a ring" if i == focus else "a"))
        if library:
            top, bottom = C.PB[i % len(C.PB)]
            C.badges(o, x, y, w, HEIGHT, [C.E(t) for t in top], C.E(bottom))
        elif items is WANTED and i in REQUESTED:
            o.append(f"<div class=a style='left:{x+w-C.G_M-MARK}px;top:{y+C.G_M}px;width:{MARK}px;height:{MARK}px;"
                     f"border-radius:50%;background:rgba(0,0,0,.72);display:flex;align-items:center;"
                     f"justify-content:center'>{C.lucide('clock', MARK_ICON)}</div>")
        ink = "" if i == focus else f"color:{C.CARD_TITLE}"
        o.append(f"<div class='a t' style='left:{x}px;top:{y+HEIGHT+C.G_S}px;width:{w}px;white-space:nowrap;"
                 f"overflow:hidden;text-overflow:ellipsis;{ink}'>{C.E(item['title'])}</div>")
    return "".join(o)


def rail(y, focus=-1):
    o = [f"<div class='a h' style='left:{C.L}px;top:{y}px'>Available to request</div>"]
    C.masked(o, [cards(WANTED, y + C.D["heading_to_art"], focus, peek=True)], C.row_mask())
    return "".join(o)


def people(y):
    _, w, xs = C.fit("cast")
    o = [f"<div class='a h' style='left:{C.L}px;top:{y}px'>People</div>"]
    for i in range(3):
        side, top = C.height("cast"), y + C.D["heading_to_art"]
        o.append(f"<div class=a style='left:{xs[i]}px;top:{top}px;width:{side}px;height:{side}px;border-radius:50%;"
                 f"background:#36383d'></div><div class='a t' style='left:{xs[i]}px;top:{top+side+C.G_S}px;width:{w}px;"
                 f"text-align:center;color:{C.CARD_TITLE}'>Person {i+1}</div>")
    return "".join(o)


def page(name, parts, count, chosen=0, field=False, message=None):
    o = [wash()]
    C.masked(o, parts, C.grid_mask(C.IB["logo"][1], ROW1))
    if message:
        middle = (P.HDR_TOP + C.BTN_H + RESTING) / 2
        size, line = C.TXT["head"]
        top = middle - (line + C.G_S + C.TXT["cap"][1]) / 2
        o.append(f"<div class=a style='left:0;width:{C.W}px;top:{top}px;text-align:center'>"
                 f"<div style='font-size:{size}px;line-height:{line}px;font-weight:600'>{C.E(message[0])}</div>"
                 f"<div class=cap style='margin-top:{C.G_S}px'>{C.E(message[1])}</div></div>")
    header(o, count, chosen, field)
    (OUT / f"{name}.html").write_text(f"<html><head><meta charset=utf-8><style>{C.css()}</style></head><body><div id=c "
                                      f"style='background:{C.PAGE_BG}'>{''.join(o)}</div></body></html>", encoding="utf-8")


shift = UNDER_ROW - RESTING
some = LIBRARY[:3]
# As the answer comes, focus still in the field.
page("x-search-request", [cards(some, ROW1, library=True), rail(UNDER_ROW)], "3 results", field=True)
# Focus on the rail, also at the end of a long list: the last row of results is right above it.
page("x-search-request-rail", [cards(some, ROW1 - shift, library=True), rail(RESTING, 0)], "3 results")
page("x-search-request-end", [cards(LIBRARY[8:], ROW1 - shift, library=True), rail(RESTING, 0)], "12 results")
# No results, but people; and nothing at all.
page("x-search-request-people", [people(ROW1), rail(UNDER_PEOPLE)], "No matching titles", field=True)
page("x-search-request-none", [rail(RESTING)], "No results", field=True,
     message=(f"No matches for “{QUERY}”", "You can request a title below."))
# The Request filter.
page("x-search-request-filter", [cards(WANTED[:8], ROW1, 0), cards(WANTED[8:], ROW2)], "16 to request", chosen=3)
print("ok")
