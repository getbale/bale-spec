# /// script
# dependencies = ["babel", "segno"]
# ///
# Sign-in pages, profile menu and sign-out dialog (ui-pages.md B.2 item 9, ui-components.md B.4, approved 12-10).
#   uv run --with babel --with segno python -I docs/ui/ui-layout-signin.py xbox
# Writes x-signin-<state>.html to the current directory.
import io
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
C=import_module('ui-layout-gen'); O=import_module('ui-layout-overlays'); LD=import_module('ui-layout-loading')
import segno
u,E=C.u,C.E; A=C.ACC
def ic(n,s,color): return C.lucide(n,s,color=color)
PT=C.text('page_title')
W2=C.R-309.5; CW=309.5            # card: last three poster slots
FW=418                            # fields: first four poster slots
CY=(C.T+C.BAR_H+C.B)/2
def bg(o):  # accent gradient, ui-tokens.md 2.2
    o.append(f"<div class=a style='inset:0;background:radial-gradient(120% 90% at 30% 10%,{A['backdrop']} 0,rgba(12,13,16,0) 70%);opacity:.4'></div>")
def top(o,back=False):
    t=[];C.backbar(t); o.append(t[0]); 
    if back: o.append(t[1])
    o.append(f"<div class='a t' style='left:{C.L+56}px;top:{C.T}px;line-height:{C.BAR_H}px;color:{C.QUATERNARY}'>a client for Silo</div>")
def col(o,parts): o.append(f"<div class=a style='left:{C.L}px;top:{CY}px;transform:translateY(-50%);width:{W2-C.L-C.G_L}px'>{''.join(parts)}</div>")
def title(t): return f"<div style='font-size:{PT[0]}px;line-height:{PT[1]}px;font-weight:700'>{t}</div>"
def p(t,color=None,mt=None,k='t'): return f"<div class={k} style='color:{color or C.SECONDARY};margin-top:{C.G_S if mt is None else mt}px;max-width:{FW}px;text-wrap:balance'>{t}</div>"
def field(icon,ph,focus=False,w=FW,mt=None,val=None):
    st=f"background:{C.FOCUSED_FILL}" if focus else f"background:{C.REST_FILL}"
    ink='#6b6f77' if focus else C.QUATERNARY
    return f"<div class={'ring' if focus else 'x'} style='width:{w}px;height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;{st};display:flex;align-items:center;gap:{C.G_S}px;padding:0 {C.G_M}px;margin-top:{C.G_S if mt is None else mt}px'>{ic(icon,14,ink)}<span class=t style='color:{ink}'>{ph}</span></div>"
def btn(l,kind='rest',focus=False):
    st={'rest':f"background:{C.PILL_FILL};color:{C.WHITE}",'white':f"background:{C.FOCUSED_FILL};color:{C.INK}",'off':f"background:{C.PILL_FILL};color:{C.WHITE};opacity:.4"}[kind]
    if focus: st=f"background:{C.FOCUSED_FILL};color:{C.INK}"
    return f"<div class='t{' ring' if focus else ''}' style='height:{C.BTN_H}px;line-height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;padding:0 {C.G_M}px;font-weight:600;white-space:nowrap;{st}'>{l}</div>"
def btns(*b,mt=None): return f"<div style='display:flex;gap:{C.G_M}px;margin-top:{C.G_L if mt is None else mt}px'>{''.join(b)}</div>"
def card(o,h,inner): o.append(f"<div class=a style='left:{W2}px;top:{CY}px;transform:translateY(-50%);width:{CW}px;height:{h}px;border-radius:16px;background:{C.color('surface.panel')};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:{C.G_L}px'>{inner}</div>")
CH=348
def code(o):
    b=io.BytesIO(); segno.make('https://example.com/activate?code=K7Q2XM',error='m').save(b,kind='svg',xmldecl=False,svgns=False,border=0,omitsize=True)
    qr=b.getvalue().decode().replace('<svg','<svg width=156 height=156')
    card(o,CH,f"<div style='background:#fff;border-radius:12px;padding:14px;line-height:0'>{qr}</div>"
     f"<div style='font-size:24px;line-height:28px;font-weight:700;letter-spacing:3px;margin-top:{C.G_M}px;font-feature-settings:\"tnum\"'>K7Q 2XM</div>"
     f"<div class=t style='color:{C.TERTIARY};margin-top:2px'>example.com/activate</div>"
     f"<div style='display:flex;align-items:center;justify-content:center;gap:{C.G_S}px;margin-top:{C.G_M}px'><span style='position:relative;width:16px;height:16px'>{LD.mark(16,0,0)}</span><span class=t style='color:{C.QUATERNARY}'>Waiting for approval</span></div>")
def signin():
    o=[];bg(o);top(o)
    col(o,[title('Sign in to Cabin'),p('Scan the code with your phone, or go to example.com/activate and enter it.'),p("Have Silo on your phone? Open it on the same Wi‑Fi to sign in this Xbox.",C.QUATERNARY),btns(btn('Sign in with a password',focus=True),btn('Change server'))]); code(o); return o
def password():
    o=[];bg(o);top(o,True)
    col(o,[title('Sign in to Cabin'),p('Enter your username and password, or scan the code with your phone.'),
      field('user','Username or email',True,mt=C.G_L),
      f"<div style='display:flex;gap:{C.G_S}px;width:{FW}px'>"+field('lock','Password',w=FW-C.BTN_H-C.G_S)+f"<div style='margin-top:{C.G_S}px;width:{C.BTN_H}px;height:{C.BTN_H}px;border-radius:50%;background:{C.PILL_FILL};display:flex;align-items:center;justify-content:center'>{ic('eye',14,'#fff')}</div></div>",
      btns(btn('Sign in','off'),btn('Change server'))]); code(o); return o
def server():
    o=[];bg(o);top(o)
    col(o,[title('Connect to your server'),p('Type the address you use for Silo. Bale tries a secure connection first.'),
      f"<div class=ring style='width:{FW}px;height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;background:{C.FOCUSED_FILL};display:flex;align-items:center;padding:0 {C.G_M}px;margin-top:{C.G_L}px'><span class=t style='color:#6b6f77'>media.example.com</span></div>",
      btns(btn('Connect','off'),btn('Advanced')),
      f"<div class=cap style='margin-top:{C.G_L}px;letter-spacing:.08em;color:{C.TERTIARY}'>FOUND NEARBY</div>",
      f"<div style='width:{FW}px;height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;background:{C.REST_FILL};display:flex;align-items:center;padding:0 {C.G_M}px;margin-top:{C.G_S}px'><span class=t style='flex:1;font-weight:500'>Cabin</span><span class=t style='color:{C.QUATERNARY}'>192.0.2.10 &nbsp;›</span></div>"])
    card(o,CH,f"{ic('smartphone',40,'#fff')}<div class=h style='margin-top:{C.G_M}px'>Easier with a phone</div><div class=t style='color:{C.TERTIARY};margin-top:{C.G_S}px'>Open Silo on a phone or tablet on the same Wi‑Fi and tap Set up. It finishes this for you.</div>"); return o
def signout():
    base=O.base(); body=f"<div class=t style='margin-top:{C.G_S}px;color:{C.TERTIARY}'>This account and its settings will be removed from this Xbox, along with its server.</div>"
    return [base,O.dialog('Sign out of sam?',body,[('Cancel',''),('Sign out','danger')])]
def menu():
    o=[''.join(C.home(False)).replace(' ring','')]
    w=256;x=C.R-w;y=C.T+C.BAR_H+C.G_S;pad=C.G_S
    rows=[('history','History'),('inbox','Requests'),('settings','Settings'),('users','Switch profile'),('arrow-left-right','Change account'),('log-out','Sign out')]
    h=pad*2+48+len(rows)*C.BTN_H+C.G_S
    o.append(f"<div class=a style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:16px;background:{C.color('surface.panel')};box-shadow:{O.FLOATING_SHADOW}'>")
    o.append(f"<div class=a style='left:{pad+C.G_M}px;top:{pad}px;height:48px;right:{pad+C.G_M}px;display:flex;align-items:center;gap:{C.G_S+4}px'><div style='width:28px;height:28px;border-radius:50%;background:#4F7CAC;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:12px'>S</div><div><div class=t style='font-weight:600'>Sam</div><div class=cap>Cabin</div></div></div>")
    yy=pad+48+C.G_S
    for i,(icn,l) in enumerate(rows):
        f=i==0; d=icn=='log-out'; ink=C.INK if f else (C.color('destructive.dark') if d else C.WHITE)
        o.append(f"<div class=a style='left:{pad}px;top:{yy}px;width:{w-2*pad}px;height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;{f'background:{C.FOCUSED_FILL};' if f else ''}display:flex;align-items:center;gap:{C.G_S+4}px;padding:0 {C.G_M}px'>{ic(icn,14,ink)}<span class=t style='color:{ink};{'font-weight:600' if f else ''}'>{l}</span></div>"); yy+=C.BTN_H
    o.append('</div>'); return o
for n,f in dict(signin=signin,password=password,server=server,signout=signout,menu=menu).items():
    open(f'x-signin-{n}.html','w').write(f"<html><head><meta charset=utf-8><style>{C.css()}{LD.anim_css()}</style></head><body><div id=c>{''.join(f())}</div></body></html>")
