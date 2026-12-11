#!/usr/bin/env python3
"""Who's watching, the profile editor, the picture picker, Change account and the PIN pad (ui-pages.md B.2 item 10)."""
# Run:
#   uv run --with babel python -I docs/ui/ui-layout-profiles.py xbox
# Writes x-profiles-<state>.html to the current directory. BALE_MOCK_AVATARS names a folder of sample pictures
# (0.png to 17.png); without it they draw as plain circles.
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
C=import_module('ui-layout-gen'); O=import_module('ui-layout-overlays')
u=C.u; A=C.ACC; PT=C.text('page_title')
AV=os.environ.get('BALE_MOCK_AVATARS'); HUES=['#4F7CAC','#5C949E','#759E85','#8F7AB8','#B08A66','#C77A85','#C7A361']
def ic(n,s,color,stroke=2): return C.lucide(n,s,stroke=stroke,color=color)
def av(i,d):
    fill=f"url({(Path(AV).resolve()/f'{i}.png').as_uri()}) center/cover" if AV else HUES[i%7]
    return f"<div style='width:{d}px;height:{d}px;border-radius:50%;flex:none;background:{fill}'></div>"
def bg(o): o.append(f"<div class=a style='inset:0;background:radial-gradient(120% 90% at 30% 10%,{A['backdrop']} 0,rgba(12,13,16,0) 70%);opacity:.4'></div>")
def top(o,back=True):
    t=[];C.backbar(t);o.append(t[0])
    if back: o.append(t[1])
    o.append(f"<div class='a t' style='left:{C.L+56}px;top:{C.T}px;line-height:{C.BAR_H}px;color:{C.QUATERNARY}'>a client for Silo</div>")
BODY,CAP=C.TXT['body'],C.TXT['cap']
def at(x,y,w,h,html,st='',cls='a'): return f"<div class='{cls}' style='left:{x}px;top:{y}px;width:{w}px;{f'height:{h}px;' if h else ''}{st}'>{html}</div>"
def pillbtn(l,icon=None,focus=False,off=False,red=False):
    st=f"background:{C.FOCUSED_FILL};color:{C.INK}" if focus else f"background:{C.PILL_FILL};color:{C.color('destructive.dark') if red else C.WHITE}"
    i=ic(icon,14,C.INK if focus else (C.color('destructive.dark') if red else C.WHITE)) if icon else ''
    return f"<div class='t{' ring' if focus else ''}' style='height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;padding:0 {C.G_M}px;font-weight:600;white-space:nowrap;display:flex;align-items:center;gap:{C.G_S}px;{st};{'opacity:.4' if off else ''}'>{i}{l}</div>"
def btnrow(y,bs,x=None,center=False):
    pos=f"left:0;width:{C.W}px;justify-content:center" if center else f"left:{C.L if x is None else x}px"
    return f"<div class=a style='{pos};top:{y}px;display:flex;gap:{C.G_M}px'>{''.join(bs)}</div>"
def picker(o,manage=False):
    ppl=[('Alex',7,True,False),('Sam',3,False,False),('Robin',2,False,False),('Kids',5,False,True)]
    D=56*u; gap=C.G_L; n=len(ppl)+(0 if manage else 1); tot=n*D+(n-1)*gap; x0=(C.W-tot)/2
    bh=PT[1]+C.G_S+BODY[1]+2*C.G_L+D+C.G_M+BODY[1]+CAP[1]
    y=(C.T+C.BAR_H+C.B-C.BTN_H-C.G_M-bh)/2
    o.append(at(0,y,C.W,PT[1],"Manage profiles" if manage else "Who's watching?",f"text-align:center;font-size:{PT[0]}px;line-height:{PT[1]}px;font-weight:700"))
    o.append(at(0,y+PT[1]+C.G_S,C.W,None,"Choose a profile to change it." if manage else "Signed in as alex",f"text-align:center;color:{C.SECONDARY if manage else C.QUATERNARY}",'a t'))
    ay=y+PT[1]+C.G_S+BODY[1]+2*C.G_L
    for i,(nm,a,lock,kid) in enumerate(ppl):
        x=x0+i*(D+gap); f=i==(1 if manage else 0)
        o.append(f"<div class='a{' ring' if f else ''}' style='left:{x}px;top:{ay}px;border-radius:50%'>{av(a,D)}</div>")
        if manage:
            b=15*u
            o.append(f"<div class=a style='left:{x+D-b}px;top:{ay+D-b}px;width:{b}px;height:{b}px;border-radius:50%;background:{C.FOCUSED_FILL if f else C.color('surface.panel')};display:grid;place-items:center'>{ic('pencil',7*u,C.INK if f else C.WHITE)}</div>")
        lk=ic('lock',11,C.WHITE if f else C.TERTIARY,2.4) if lock else ''
        o.append(f"<div class='a t' style='left:{x-gap/2}px;top:{ay+D+C.G_M}px;width:{D+gap}px;display:flex;align-items:center;justify-content:center;gap:5px;color:{C.WHITE if f else C.TERTIARY};font-weight:{600 if f else 400}'>{lk}{nm}</div>")
    if not manage:
        x=x0+len(ppl)*(D+gap)
        o.append(f"<div class=a style='left:{x}px;top:{ay}px;width:{D}px;height:{D}px;border-radius:50%;background:{C.REST_FILL};display:grid;place-items:center'>{ic('plus',16*u,C.SECONDARY,1.8)}</div>")
        o.append(f"<div class='a t' style='left:{x}px;top:{ay+D+C.G_M}px;width:{D}px;text-align:center;color:{C.TERTIARY}'>Add profile</div>")
    o.append(btnrow(C.B-C.BTN_H,[pillbtn('Done','check')] if manage else [pillbtn('Manage profiles','pencil'),pillbtn('Change account','arrow-left-right'),pillbtn('Sign out','log-out')],center=True))
W2=C.R-309.5;CW=309.5;FW=418;CH=348;CY=(C.T+C.BAR_H+C.B)/2
def row(l,v,f=False,chev=True,icon=None):
    bgc=f'background:{C.FOCUSED_FILL};color:{C.INK}' if f else f'background:{C.REST_FILL}'
    return f"<div class='t{' ring' if f else ''}' style='height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;display:flex;align-items:center;gap:{C.G_S}px;padding:0 {C.G_M}px;margin-top:{C.G_S}px;{bgc}'><span style='flex:1;font-weight:{600 if f else 500}'>{l}</span><span style='color:{'#555' if f else C.QUATERNARY}'>{v}</span>{f"<span style='opacity:.6'>›</span>" if chev else ''}</div>"
def field(ph,val=None,f=False):
    ink='#6b6f77' if f else C.QUATERNARY
    return f"<div class='{'ring' if f else ''}' style='height:{C.BTN_H}px;border-radius:{C.BTN_H/2}px;display:flex;align-items:center;gap:{C.G_S}px;padding:0 {C.G_M}px;margin-top:{C.G_L}px;background:{C.FOCUSED_FILL if f else C.REST_FILL}'>{ic('user',14,ink)}<span class=t style='color:{(C.INK if f else C.WHITE) if val else ink}'>{val or ph}</span></div>"
def editor(o,edit=False):
    top(o)
    rows=[row('PIN','On' if edit else 'Off'),row('Kids profile','On' if edit else 'Off',f=edit,chev=False),row('Maximum rating','PG' if edit else 'Any'),row('Libraries','2 of 4' if edit else 'All')]
    h=[f"<div style='font-size:{PT[0]}px;line-height:{PT[1]}px;font-weight:700'>{'Edit profile' if edit else 'New profile'}</div>",field('Name','Kids' if edit else None,not edit),*rows]
    bs=[pillbtn('Save'),pillbtn('Delete profile',red=True)] if edit else [pillbtn('Create profile',off=True)]
    h.append(f"<div style='display:flex;gap:{C.G_M}px;margin-top:{C.G_L}px'>{''.join(bs)}</div>")
    o.append(f"<div class=a style='left:{C.L}px;top:{CY}px;transform:translateY(-50%);width:{FW}px'>{''.join(h)}</div>")
    o.append(f"<div class=a style='left:{W2}px;top:{CY}px;transform:translateY(-50%);width:{CW}px;height:{CH}px;border-radius:16px;background:{C.color('surface.panel')};display:flex;flex-direction:column;align-items:center;justify-content:center'>{av(5 if edit else 7,70*u)}<div class=h style='margin-top:{C.G_M}px;color:{C.WHITE if edit else C.QUATERNARY}'>{'Kids' if edit else 'Name'}</div><div style='margin-top:{C.G_L}px'>{pillbtn('Change picture')}</div></div>")
    if edit: o.append(at(C.L,C.B-CAP[1],FW+60,None,"Limits this profile to kid-friendly ratings and the libraries you choose.",f'color:{C.SECONDARY}','a cap'))
def picture(o):
    top(o); O.PAGES.title(o,'Choose a picture',y=O.PAGES.HDR_TOP)
    y=O.PAGES.HDR_TOP+PT[1]+C.G_M
    ps=['Identicon','Initials','Bottts','Fun emoji','Pixel art']
    o.append(f"<div class=row style='left:{C.L}px;top:{y}px;gap:{C.G_S}px'>"+''.join(f"<div class=t style='height:{C.TAB_H}px;line-height:{C.TAB_H}px;padding:0 {C.G_M}px;border-radius:{C.TAB_H/2}px;{C.pill_style(i==3,False)}'>{p}</div>" for i,p in enumerate(ps))+'</div>')
    n,w,xs=C.fit('poster')
    gx=[xs[i] for i in range(6)]; right=gx[5]+w
    o.append(f"<div class='a t' style='right:{C.W-right}px;top:{y}px;height:{C.TAB_H}px;display:flex;align-items:center;gap:6px;padding:0 {C.G_M}px;border-radius:{C.TAB_H/2}px;{C.pill_style(False,False)}'>{ic('refresh-cw',12,'rgba(255,255,255,.6)')}Shuffle</div>")
    gy=y+C.TAB_H+C.G_M+4; D=w; st=(C.B-gy-D)/2
    for k in range(18):
        x=gx[k%6]; yy=gy+(k//6)*st; f=k==8
        chk=f"<div class=a style='right:0;bottom:0;width:24px;height:24px;border-radius:50%;background:{A['mark']};display:grid;place-items:center'>{ic('check',14,A['ink'],3)}</div>" if k==7 else ''
        o.append(f"<div class='a{' ring' if f else ''}' style='left:{x}px;top:{yy}px;border-radius:50%'>{av(k,D)}{chk}</div>")
    px=xs[6]; pw=C.R-px; pd=80*u; my=(gy+C.B)/2
    o.append(f"<div class=a style='left:{px}px;top:{my}px;transform:translateY(-50%);width:{pw}px;display:flex;flex-direction:column;align-items:center'>{av(8,pd)}<div class=h style='margin-top:{C.G_M}px'>Robin</div></div>")
def accounts(o):
    top(o); O.PAGES.title(o,'Change account')
    cw=(C.R-C.L)/4;y0=O.PAGES.HDR_TOP+PT[1]+C.G_L
    for i,c in enumerate(['Cabin','Family server']):
        o.append(at(C.L,y0+i*(C.BTN_H+C.G_S),cw,C.BTN_H,c,f"line-height:{C.BTN_H}px;padding:0 {C.G_M}px;border-radius:{C.BTN_H/2}px;{'background:rgba(255,255,255,.14);font-weight:600' if i==0 else f'color:{C.TERTIARY}'}",'a t'))
    yy=y0+2*(C.BTN_H+C.G_S)
    o.append(at(C.L,yy,cw,C.BTN_H,ic('plus',14,C.TERTIARY)+'Add a server',f"display:flex;align-items:center;gap:{C.G_S}px;padding:0 {C.G_M}px;color:{C.TERTIARY}",'a t'))
    x=C.L+cw+C.G_L;RH=C.TOK['menu_detail_row_height']+4
    o.append(f"<div class=a style='left:{x}px;top:{y0}px;max-width:{C.R-x}px;display:inline-grid;gap:{C.G_S}px'>")
    for i,(n,d,v) in enumerate([('alexandra.reyes@example.com','3 profiles','check'),('robin','Sign in again',''),('+','','')]):
        f=i==0;ink=C.INK if f else C.WHITE
        ini=f"<div style='width:{C.TAB_H}px;height:{C.TAB_H}px;border-radius:50%;background:{'#d9dbdf' if f else 'rgba(255,255,255,.12)'};display:grid;place-items:center;font-weight:600;flex:none' class=t>{n[0].upper() if n!='+' else ic('plus',14,ink)}</div>"
        name='Add an account' if n=='+' else n
        det=f"<div class=cap style='margin-left:{C.G_L-C.G_M+4}px;white-space:nowrap;color:{'#555' if f else C.TERTIARY}'>{d}</div>" if d else ''
        chk=f"<div style='width:14px;flex:none'>{ic('check',14,ink) if v else ''}</div>"
        o.append(f"<div class='{'ring' if f else ''}' style='min-width:0;height:{RH}px;border-radius:{RH/2}px;background:{C.FOCUSED_FILL if f else C.REST_FILL};display:flex;align-items:center;gap:{C.G_M-4}px;padding:0 {C.G_M+4}px 0 12px;color:{ink}'>{ini}<div class=t style='flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:{600 if f else 500}'>{name}</div>{det}{chk}</div>")
    o.append('</div>')
def pin(o):
    b=[];bg(b);top(b,False);picker(b);o.append(''.join(b).replace(' ring',''));o.append(O.SCRIM)
    K=C.BTN_H;g=C.G_S+4;w=3*K+2*g+2*C.G_L*2
    dots=''.join(f"<div style='width:12px;height:12px;border-radius:50%;{'background:#fff' if i<2 else 'box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.4)'}'></div>" for i in range(4))
    keys=''
    for k in ['1','2','3','4','5','6','7','8','9','','0','⌫']:
        f=k=='5'
        keys+= '<div></div>' if not k else f"<div class='h{' ring' if f else ''}' style='width:{K}px;height:{K}px;border-radius:50%;display:grid;place-items:center;font-weight:500;background:{C.FOCUSED_FILL if f else C.PILL_FILL};color:{C.INK if f else C.WHITE}'>{k}</div>"
    o.append(f"<div class=a style='left:50%;top:50%;transform:translate(-50%,-50%);width:{w}px;padding:{C.G_L}px;border-radius:16px;background:{C.color('surface.dialog')};box-shadow:{O.FLOATING_SHADOW};display:flex;flex-direction:column;align-items:center'>{av(7,28*u)}<div class=h style='margin-top:{C.G_S}px'>Alex</div><div class=t style='color:{C.TERTIARY};margin-top:2px'>Enter your PIN</div><div style='display:flex;gap:14px;margin:{C.G_M}px 0 {C.G_L}px'>{dots}</div><div style='display:grid;grid-template-columns:repeat(3,{K}px);gap:{g}px'>{keys}</div></div>")
for n,f in dict(who=lambda o:(top(o,False),picker(o)),manage=lambda o:(top(o),picker(o,True)),new=editor,edit=lambda o:editor(o,True),picture=picture,account=accounts,pin=pin).items():
    o=[]
    if n!='pin': bg(o)
    f(o); open(f'x-profiles-{n}.html','w').write(f"<html><head><meta charset=utf-8><style>{C.css()}</style></head><body><div id=c>{''.join(o)}</div></body></html>")
