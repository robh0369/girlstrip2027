"""Builds ../index.html from chicago.html. Set VIDEO=True once videos/chicago.mp4 and preview-chicago.mp4 exist."""
import re,math,os
from urllib.parse import quote_plus
VIDEO=os.path.exists('../videos/chicago.mp4')
p=open('chicago.html',encoding='utf-8').read()
G='https://www.google.com/maps/search/?api=1&amp;query='
rib=''.join(x+'<i>●</i>' for x in('Doors closing','Deep dish','Five-story Starbucks','The boat','The Bean','Armitage','Tiki bar, down the alley','Midwest goodbye'))
p=p.replace('RIBRIB',rib*2)
def badge(m):
    c,k,a,b=m.groups();d=''
    for i in range(36):
        q=42 if i%2 else 49;t=i*math.pi/18;d+=('L' if i else 'M')+f'{math.cos(t)*q:.1f} {math.sin(t)*q:.1f}'
    return f'<svg class="badge" viewBox="-50 -50 100 100" aria-hidden="true"><path fill="{c}" d="{d}Z"/><text fill="{k}" y="-2">{a}</text><text fill="{k}" y="18">{b}</text></svg>'
p=re.sub(r'BADGE([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|',badge,p)
back='<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="18" y="8" width="64" height="70" rx="14" fill="#FFD28A"/><rect x="27" y="20" width="46" height="26" rx="5" fill="#0D3F4C"/><circle cx="33" cy="62" r="6" fill="#F4583F"/><circle cx="67" cy="62" r="6" fill="#F4583F"/><path d="M30 78l-12 16M70 78l12 16" stroke="#FFD28A" stroke-width="6" stroke-linecap="round"/></svg>'
tk=[('The Top Deck','Ninety minutes, dozens of skyscrapers, one bar. Learn a building name to say all weekend.','<path d="M8 62h84l-14 24H22z" fill="#F4583F"/><path d="M22 60V40h52v20" fill="#14586A"/><path d="M82 60V18l-20 18z" fill="#EC3C80"/>'),
('The Big Coffee','Five floors of Starbucks. Everybody orders something different, everybody tries everything.','<path d="M22 34h52l-5 50c-1 6-6 8-11 8H38c-5 0-10-2-11-8z" fill="#FFB04A"/><path d="M16 22h64v14H16z" fill="#C4303F"/><path d="M26 50h44l-2 20H28z" fill="#FFF1E6"/><path d="M36 14c-6-8 6-8 0-14M56 14c-6-8 6-8 0-14" stroke="#14586A" stroke-width="5" fill="none" stroke-linecap="round"/>'),
('The Group Shot','Stand under the Bean and point the camera straight up. Everybody looks strange. That’s the one.','<path d="M8 70C4 30 36 18 58 22c26 4 40 24 34 48H66c-2-16-30-16-34 0z" fill="#14586A"/><path d="M24 44c6-8 16-12 26-12" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>')]
p=p.replace('TICKETS',''.join(f'<button class="tc" type="button" aria-expanded="false" aria-label="{a}: {b}"><span class="bk">{back}</span><span class="fc"><svg viewBox="0 0 100 100" aria-hidden="true">{s}</svg><b>{a}</b><em>{b}</em></span></button>' for a,b,s in tk))
s='stroke="#2C1230" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
flute=f'<path d="M58 14h44l-6 84c-2 14-30 14-32 0z" fill="#fff" {s}/><path d="M62 40h36l-4 56c-2 10-26 10-28 0z" fill="#FFB04A"/><circle cx="76" cy="62" r="4" fill="#fff"/><circle cx="86" cy="78" r="4" fill="#fff"/><path d="M80 108v50M54 162h52" fill="none" {s}/>'
spritz=f'<path d="M36 18h88l-8 62c-3 20-18 28-36 28s-33-8-36-28z" fill="#fff" {s}/><path d="M41 44h78l-6 36c-3 16-16 22-33 22s-30-6-33-22z" fill="#F4583F"/><circle cx="104" cy="36" r="19" fill="#FFB04A" {s}/><path d="M80 108v50M52 162h56" fill="none" {s}/>'
tiki=f'<path d="M96 34l20-30" fill="none" {s}/><path d="M46 30h68l-6 128H52z" fill="#B5653A" {s}/><path d="M40 30h80" {s}/><path d="M58 62h18v10H58zM84 62h18v10H84z" fill="#FFF1E6"/><path d="M74 82h12l4 16H70z" fill="#8A4524"/><path d="M58 112h44v18H58z" fill="#FFF1E6" {s}/><path d="M69 112v18M80 112v18M91 112v18" {s}/><path d="M58 30c-20-6-22-22-10-26 10 4 14 14 10 26z" fill="#1F6B69" {s}/>'
martini=f'<path d="M18 22h124L80 92z" fill="#fff" {s}/><path d="M38 38h84L80 86z" fill="#EC3C80"/><path d="M80 92v66M50 162h60M58 60l50-46" fill="none" {s}/><circle cx="70" cy="50" r="10" fill="#FFD28A" {s}/>'
rocks=f'<path d="M34 60h92l-8 98H42z" fill="#fff" {s}/><path d="M38 94h84l-6 60H44z" fill="#F4583F"/><rect x="58" y="78" width="36" height="36" rx="5" fill="#fff" {s} transform="rotate(14 76 96)"/><path d="M110 60c6-22 18-30 30-32" fill="none" {s}/>'
B=[('Cindy’s','Cindy\'s Rooftop Chicago','12:45','Brunch and spritzes on a roof above Millennium Park.','#FFD28A',flute),
('Summer House','Summer House Santa Monica Chicago','3:30','A sunny room, a spritz, and a cookie counter by the door.','#FF8DB7',spritz),
('Three Dots and a Dash','Three Dots and a Dash Chicago','5:30','Down the alley, down the stairs, into a tiki bar.','#8FD6CC',tiki),
('Z Bar','Z Bar Peninsula Chicago','8:00','A dressed-up terrace over the city for the last round.','#B98BE0',martini),
('Gus’ Sip & Dip','Gus\' Sip & Dip Chicago','Backup','Dip sandwiches and serious cocktails, if a line is too long.','#FFB04A',rocks)]
p=p.replace('BARS',''.join(f'<a class="dr" style="--c:{c};--k:#2C1230" href="{G}{quote_plus(q)}" target="_blank" rel="noopener"><time>{t}</time><b>{n.replace("&","&amp;")}</b><svg viewBox="0 0 160 170" aria-hidden="true">{g}</svg><p>{d}</p></a>' for n,q,t,d,c,g in B))
# transit map: emoji, label, line colour, search, wide x y side, phone x y side
T,P,Y='#1B8A94','#EC3C80','#E8942A'
M=[('🍕','Pequod’s',T,'Pequod\'s Pizza 2207 N Clybourn Chicago',300,110,'r',110,90,'r'),
('🌆','Up Room',T,'The Up Room Robey Hotel Chicago',300,250,'l',110,235,'r'),
('🏠','Our place','#2C1230','#stay',300,430,'below',110,400,'below'),
('🛍️','Armitage',P,'Armitage Avenue Halsted Chicago boutiques',560,110,'above',360,90,'r'),
('🍸','Summer House',P,'Summer House Santa Monica Chicago',760,110,'below',360,200,'r'),
('🕯️','Ciccio Mio',P,'Ciccio Mio Chicago',560,430,'below',360,400,'r'),
('🗿','Three Dots',P,'Three Dots and a Dash Chicago',700,430,'above',360,505,'r'),
('🥂','Z Bar',P,'Z Bar Peninsula Chicago',840,430,'below',360,610,'r'),
('☕','Roastery',P,'Starbucks Reserve Roastery 646 N Michigan Ave Chicago',700,560,'r',360,740,'r'),
('🚤','Boat tour',P,'Chicago Architecture Center River Cruise First Lady',700,680,'r',360,880,'r'),
('🫘','Bean + Cindy’s',P,'Cindy\'s Rooftop Chicago',700,800,'below',360,1000,'below'),
('🥞','Bongo Room',Y,'Bongo Room 1470 N Milwaukee Chicago',130,540,'r',110,540,'r'),
('🥐','Lost Larson',Y,'Lost Larson 2140 W Division Chicago',130,635,'r',110,660,'r'),
('📸','Photo booths',Y,'Strip Club Photobooth Studio 1702 N Damen Chicago',130,730,'r',110,780,'r'),
('👗','Vintage',Y,'Vintage House Chicago 1433 N Milwaukee',130,825,'r',110,900,'r')]
def svg(cls,w,h,art,xi,fs):
    o=f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="group" aria-label="Transit-style map of the Chicago weekend. Every station is a link.">{art}'
    for m in M:
        e,n,c,q=m[:4];x,y,d=m[xi:xi+3];r=36 if xi==7 else 32;W=len(n)*fs*.6
        tx,ty,an={'r':(r+10,fs*.36,'start'),'l':(-r-10,fs*.36,'end'),'below':(0,r+fs+4,'middle'),'above':(0,-r-12,'middle')}[d]
        if d in'rl': hb=((-r-4) if d=='r' else (-r-14-W),-r-4,2*r+18+W,2*r+8)
        else:
            hw=max(W,2*r+8);hb=(-hw/2,-r-4 if d=='below' else -r-fs-14,hw,2*r+fs+20)
        u=f'href="{q}"' if q[0]=='#' else f'href="{G}{quote_plus(q)}" target="_blank" rel="noopener"'
        lab=n+(', jump to details' if q[0]=='#' else ', open in Google Maps')
        o+=f'<a {u} aria-label="{lab}"><g transform="translate({x} {y})"><rect class="hit" x="{hb[0]:.0f}" y="{hb[1]:.0f}" width="{hb[2]:.0f}" height="{hb[3]:.0f}" rx="14"/><circle r="{r}" fill="#fff" stroke="{c}" stroke-width="8"/><text y="{int(r*.36)}" text-anchor="middle" style="font-size:{int(r*.95)}px">{e}</text><text class="lb" x="{tx}" y="{ty:.1f}" text-anchor="{an}" stroke="#FFE3C2" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{n}</text></g></a>'
    return o+'</svg>'
L=lambda d,c,w=16:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
wide='<rect width="1000" height="900" fill="#FFE3C2"/><path d="M1000 0H925c-20 90 40 160 20 260s-50 160-20 270 40 230 0 370h75z" fill="#A9DAD6"/>'+L('M950 680H500L440 740V900','#A9DAD6',30)+'<text class="wt" transform="translate(982 330) rotate(-90)">Lake Michigan</text>'+L('M300 110V430',T)+L('M760 110H560V430M300 430H840M700 430V800',P)+L('M300 430H190L130 490V825',Y)
tall='<rect width="600" height="1100" fill="#FFE3C2"/><path d="M600 0H578c-10 120 12 260 0 420s-12 300 0 680h22z" fill="#A9DAD6"/>'+L('M590 880H375L320 935V1100','#A9DAD6',26)+'<text class="wt" transform="translate(568 1080) rotate(-90)">Lake Michigan</text>'+L('M110 90V400',T)+L('M360 90V1000M110 400H360',P)+L('M110 400V900',Y)
leg='<div class="leg"><span style="--l:#1B8A94">Friday Line</span><span style="--l:#EC3C80">Saturday Line</span><span style="--l:#E8942A">Sunday Line</span></div>'
p=p.replace('MAPSVG',leg+'<div class="map">'+svg('mw',1000,900,wide,4,27)+svg('mt',600,1100,tall,7,22)+'</div><p class="sub" style="margin-top:16px">Tap a station to open it in Google Maps. Drawn for fun, so it isn’t to scale, and these aren’t real L lines.</p>')
p=p.replace('/* practical */','.leg{display:flex;flex-wrap:wrap;gap:10px 26px;margin-bottom:18px;font-weight:600}.leg span::before{content:"";display:inline-block;width:34px;height:10px;border-radius:9px;background:var(--l);margin-right:10px;vertical-align:middle}\n/* practical */',1).replace('.map .mt text{font-size:26px}','.map .mt text{font-size:22px}')
p=re.sub(r'\{\{([^|}]+)\|([^}]+)\}\}',lambda m:f'<a href="{G}{quote_plus(m[1])}" target="_blank" rel="noopener">{m[2].replace("&","&amp;")}</a>',p)
if not VIDEO:
    p=re.sub(r'<button class="win hype".*?</button>','<div class="win"><img src="images/poster-chicago.jpg" alt="" style="width:100%;height:100%;object-fit:cover"><span>Hype video boarding soon</span></div>',p,flags=re.S)
    p=re.sub(r'<button class="hype" type="button">.*?</button>','',p)
    p=re.sub(r'<div class="ovl".*?</div>\n','',p,flags=re.S)
    i=p.index('var o=document.getElementById("ovl")');j=p.index('})();\n</script>');p=p[:i]+p[j:]
    p=p.replace(',pv=document.getElementById("pv");if(calm){pv.removeAttribute("autoplay");pv.pause()}',';')
open('../index.html','w',encoding='utf-8').write(p)
left=re.findall(r'\{\{|BADGE|MAPSVG|RIBRIB|TICKETS|BARS',p);print('built',len(p),'video',VIDEO,left)
