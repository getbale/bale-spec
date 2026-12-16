#!/usr/bin/env python3
"""Request Detail drawn as the Detail page (ui-pages.md B.2 item 11): Detail's hero and info box, request parts on top."""
# Run:
#   uv run --with babel python -I docs/ui/ui-layout-request.py xbox
# Writes x-request-<state>.html to the current directory.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
G = import_module('ui-layout-gen'); OUT = Path.cwd()
G.SVG["x"] = "<path d='M6 6l12 12M18 6L6 18' stroke='currentColor' stroke-width='2.2' stroke-linecap='round'/>"
G.SVG["bell"] = ("<path d='M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z' fill='none' stroke='currentColor' stroke-width='2' stroke-linejoin='round'/>"
                 "<path d='M10 20.5a2 2 0 0 0 4 0' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'/>")
G.SVG["clock"] = ("<circle cx='12' cy='12' r='8.5' fill='none' stroke='currentColor' stroke-width='2'/>"
                  "<path d='M12 7.5V12l3 2' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'/>")

G.PB[:] = [([], "")]  # request posters carry no file badges, only the in-library check
ITEM = dict(G.MOVIE); ITEM["details"] = []
def item(status=None):
    it = dict(ITEM)
    it["credits"] = "Directed by Director 1"
    it["details"] = status or []
    return it

def page(buttons, focus, status=None, rail_focus=None, name=""):
    o = []; it = item(status)
    G.backdrop(o, it); G.backbar(o)
    G.info(o, it, buttons, focus=focus)
    if not status:  # info() always adds " · " before details; drop it when there are none
        o[-2 if buttons else -1] = o[-2 if buttons else -1].replace(G.DOT + f"<span style='color:{G.TERTIARY}'></span>", "")
    G.cards(o, 'poster', "More like this", G.POST, G.LINE, focus=rail_focus, checks=(2, 3))
    html = f"<html><head><meta charset=utf-8><style>{G.css()}</style></head><body><div id=c>{''.join(o)}</div></body></html>"
    (OUT / f"{name}.html").write_text(html)

# 1 Not requested: one primary action.
page([('p', 'Request', 'plus', None, 0)], 0, name="x-request-new")
# 2 Your request, pending: status as the primary (no action), Cancel as a secondary icon, labelled while focused.
page([('', 'Requested · Pending', 'clock', None, 0), ('', 'Cancel request', 'x', None, 0)], 1,
     status=["Requested 14 Dec", "1080p"], name="x-request-pending")
# 3 Someone else requested it: status primary + Notify me.
page([('', 'Requested · Pending', 'clock', None, 0), ('', 'Notify me when available', 'bell', None, 0)], 1,
     status=["Requested by another member"], name="x-request-follow")
# 4 Focus on the rail: nothing scrolls, the info stays in place.
page([('p', 'Request', 'plus', None, 0)], None, rail_focus=0, name="x-request-rail")
print("ok")
