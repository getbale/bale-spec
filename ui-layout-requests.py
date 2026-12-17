#!/usr/bin/env python3
"""Requests drawn as a library landing (ui-pages.md B.2 item 12): landing backdrop and info box, poster rails."""
# Run:
#   uv run --with babel python -I docs/ui/ui-layout-requests.py xbox
# Writes x-requests-<state>.html to the current directory.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
G = import_module('ui-layout-gen'); OUT = Path.cwd()

G.PB[:] = [([], "")]  # request posters carry no file badges, only the in-library check

def page(name, status=None, credits="Directed by Director 1"):
    it = dict(G.MOVIE); it["credits"] = credits; it["details"] = status or []
    o = []
    G.backdrop(o, it); G.topbar(o, None)
    G.info(o, it)
    if not status:  # info() always adds " · " before details; drop it when there are none
        o[-1] = o[-1].replace(G.DOT + f"<span style='color:{G.TERTIARY}'></span>", "")
    G.cards(o, 'poster', "Trending Movies", G.POST, G.LINE, focus=0, checks=(2,))
    html = f"<html><head><meta charset=utf-8><style>{G.css()}</style></head><body><div id=c>{''.join(o)}</div></body></html>"
    (OUT / f"{name}.html").write_text(html)

# 1 A discover title nobody requested: credit only.
page("x-requests-new")
# 2 Your request, pending: the request facts follow the credit.
page("x-requests-pending", status=["Requested · Pending", "1080p"])
print("ok")
