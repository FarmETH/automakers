import json,html,os
M=json.load(open('map.json'));e=html.escape
R=[
('my-auto','My Auto Inc.','1771 Tomlinson Road','Drag the slider and watch the tread wear down on that big tire.','Tires, used and new'),
('marios-auto','Mario’s Auto Repair','9989 Global Road','The car turns see-through on the lift, so you can look at the brakes.','Repairs for old and new cars'),
('liams-auto-repair','Liam’s Auto Repair','9236 State Road','Keep scrolling. You drive in through the garage door.','General repairs'),
('bargain-auto','Bargain Auto Center','509 Knorr Street','Pull the dents out with the slider, then pick a new paint color.','Collision and body work'),
('algburi-auto','Algburi Auto','4118 Kensington Avenue','That yellow muffler man stands outside the real shop too.','Mufflers and exhausts'),
('cusos-auto','Cuso’s Auto Repair & Towing','1824 East Cambria Street','Pick the warning light on your dash. It tells you what to do next.','Diagnostics and towing'),
('dg-5th-street','DG 5th Street Auto','3113 North 5th Street','Turn the wheels yourself and see what bad alignment does.','Wheel alignment and service'),
('ants-auto-tow','Ant’s Auto Repair and Tow','2750 North Broad Street','Listed as open 24 hours, so I set it at night. Scroll and the tow truck comes.','Towing and repairs'),
('resurrected-auto','Resurrected Auto Repair','2310 North Howard Street','A knight guards the real door. Drag the slider to bring the car back to life.','Repairs and inspections'),
('kx-auto','KX Auto','2429 Washington Avenue','Their sign is in English and Chinese, so the site speaks both.','State inspections'),
]
broad='M340 317L312 480L288 628L262 790L228 1003'
base=f'<path d="{M["city"]}" fill="#ffe14a"/><g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{M["river"]}" stroke="#fff" stroke-width="22"/><path d="{M["i"]}" stroke="#16130c" stroke-width="7"/><path d="{M["blvd"]}{broad}" stroke="#16130c" stroke-width="3.5"/></g>'
pins=''.join(f'<a href="#{s}" aria-label="{e(n)}, {e(a)}"><circle cx="{M["pins"][s][0]}" cy="{M["pins"][s][1]}" r="34" fill="transparent"/><circle class="p" cx="{M["pins"][s][0]}" cy="{M["pins"][s][1]}" r="21"/><text x="{M["pins"][s][0]}" y="{M["pins"][s][1]+8}">{i+1}</text></a>' for i,(s,n,a,_,_) in enumerate(R))
route='M'+'L'.join(f'{M["pins"][s][0]} {M["pins"][s][1]}' for s,*_ in R)
stops=''
for i,(s,n,a,note,what) in enumerate(R):
    x,y=M['pins'][s];q=e(f'{n}, {a}, Philadelphia, PA')
    import urllib.parse as u;g='https://www.google.com/maps/search/?api=1&query='+u.quote(f'{n}, {a}, Philadelphia, PA')
    lz='' if i==0 else ' loading="lazy"'
    stops+=f'''<article id="{s}" data-stop><a class="pic" href="{s}/" aria-label="Open the {e(n)} site"><img src="img/{s}.jpg" width="1400" height="833" alt="{e(n)} site: the shop front built in 3D"{lz}><img class="in" src="img/{s}-in.jpg" width="800" height="476" alt="Inside the shop, further down the same site" loading="lazy"></a>
<div class="say"><h2>{e(n)}</h2><p class="what">{e(what)}</p><p class="hand">{e(note)}</p>
<div class="where"><svg viewBox="{x-150} {y-150} 300 300" aria-hidden="true"><rect x="-400" y="-400" width="1900" height="1900" fill="#ffd100"/><use href="#m"/><circle cx="{x}" cy="{y}" r="34" fill="#d3221b"/><text x="{x}" y="{y+14}">{i+1}</text></svg><div><p class="hand red">{e(a)}</p><a href="{e(g)}" target="_blank" rel="noopener">See it on the map</a></div></div>
<a class="go" href="{s}/">Open the site</a></div></article>'''
D=os.path.expanduser('~/Documents/Claude/automakers/')
open(D+'index.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Automakers: ten garages, ten websites</title>
<meta name="description" content="Ten 3D website samples for ten Philadelphia auto shops, by Tosco."><meta name="robots" content="noindex"><meta name="theme-color" content="#ffd100">
<meta property="og:title" content="Automakers: ten garages, ten websites"><meta property="og:description" content="Ten 3D website samples for ten Philadelphia auto shops, by Tosco."><meta property="og:image" content="https://farmeth.github.io/automakers/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23ffd100'/%3E%3Ccircle cx='16' cy='16' r='8' fill='%23d3221b'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Overpass:wght@500;700;900&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:"Caveat Hand";src:url(font/caveat.ttf);font-display:swap}}
:root{{--y:#ffd100;--k:#16130c;--r:#d3221b;color-scheme:light}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth}}body{{margin:0;background:#fff;color:var(--k);font:500 17px/1.5 Overpass,"Helvetica Neue",Arial,sans-serif;overflow-x:clip}}
h1,h2,p{{margin:0}}h1,h2{{font-weight:900;line-height:1.02;letter-spacing:-.02em;text-wrap:balance}}a{{color:inherit;text-underline-offset:4px}}img,svg{{display:block;max-width:100%}}
:focus-visible{{outline:4px solid var(--r);outline-offset:4px}}
.hand{{font:400 38px/1.12 "Caveat Hand",cursive;color:#1f3fae}}.ink .hand:not(.on){{color:transparent}}.red{{color:var(--r)}}
header{{position:relative;background:var(--y);overflow:hidden}}
.top{{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 4vw;font-weight:700}}.top a{{padding:8px 0}}
.hero{{position:relative;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);min-height:min(820px,92vh)}}
.lead{{position:relative;z-index:2;padding:5vh 0 60px 4vw;align-self:center}}h1{{font-size:clamp(46px,5.6vw,96px)}}.lead>p{{font-size:clamp(18px,1.4vw,22px);max-width:34ch;margin-top:22px}}
.lead .hand{{font-size:clamp(34px,3vw,48px);margin-top:30px;max-width:11em}}
.map{{position:absolute;right:0;top:-76px;height:calc(100% + 76px);width:58vw}}.map{{-webkit-mask:linear-gradient(90deg,transparent,#000 16%);mask:linear-gradient(90deg,transparent,#000 16%)}}.map>svg{{width:100%;height:100%}}
.map text,.where text{{font:900 24px Overpass,Arial,sans-serif;fill:#fff;text-anchor:middle;pointer-events:none}}.where text{{font-size:42px}}
.p{{fill:var(--r);transition:r .2s}}.map a:hover .p,.map a:focus-visible .p{{r:29px}}
.route{{fill:none;stroke:var(--r);stroke-width:5;stroke-dasharray:2 14;stroke-linecap:round}}
main{{padding:0 4vw}}article{{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:clamp(28px,4.5vw,80px);align-items:center;padding:clamp(56px,8vw,120px) 0;max-width:1500px;margin:auto;scroll-margin-top:0}}
article+article{{border-top:4px solid var(--k)}}
.pic{{position:relative;display:block;padding-bottom:11%}}.pic img{{width:100%;height:auto;border-radius:6px}}.pic .in{{position:absolute;right:-3%;bottom:0;width:46%;border:6px solid #fff;border-radius:10px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}}
@media(hover:hover){{.pic:hover .in{{transform:scale(1.09)}}.go:hover{{background:var(--r)}}}}
h2{{font-size:clamp(32px,3.1vw,50px)}}.what{{margin-top:8px}}.say .hand{{margin-top:22px}}
.where{{display:grid;grid-template-columns:112px 1fr;gap:18px;align-items:center;margin-top:26px}}.where svg{{border-radius:50%;width:112px;height:112px}}.where .hand{{margin:0;font-size:32px}}
.where a{{display:inline-block;padding:8px 0}}
.go{{display:inline-flex;align-items:center;min-height:52px;padding:4px 26px 0;margin-top:26px;background:var(--k);color:#fff;font-weight:700;border-radius:6px;text-decoration:none;transition:background .2s}}
footer{{background:var(--y);padding:clamp(56px,8vw,120px) 4vw 44px}}footer>div{{max-width:1500px;margin:auto}}footer h2{{font-size:clamp(40px,6vw,92px);max-width:13ch}}footer .hand{{margin-top:22px}}.ft{{display:flex;flex-wrap:wrap;gap:12px;margin-top:8px}}
small{{display:block;margin-top:56px;font-size:15px;max-width:76ch}}
@media(max-width:860px){{.hero{{display:block;min-height:0}}.lead{{padding:14px 5vw 0}}.map{{-webkit-mask:none;mask:none;position:relative;top:0;width:100%;height:auto;margin-top:8px}}.map>svg{{height:auto}}.map text{{font-size:32px}}.p{{r:28px}}
.top{{padding:14px 5vw}}main{{padding:0 5vw}}article{{grid-template-columns:minmax(0,1fr);gap:26px}}.pic .in{{right:-2%;width:52%;border-width:4px}}footer{{padding-inline:5vw}}.hand{{font-size:36px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{transition:none!important}}}}
</style></head><body>
<header><nav class="top"><span>Automakers</span><a href="https://farmeth.github.io/">All my work</a></nav>
<div class="hero"><div class="lead"><h1>Ten garages, ten websites</h1><p>I rebuilt ten Philadelphia auto shops in 3D. Scroll through each site and try something.</p><p class="hand">Tap a number to see that shop</p></div>
<div class="map"><svg viewBox="0 0 1000 1003" preserveAspectRatio="xMidYMid slice" role="group" aria-label="Map of Philadelphia with the ten shops"><defs><g id="m">{base}</g></defs><use href="#m"/><path class="route" d="{route}"/>{pins}</svg></div></div></header>
<main>{stops}</main>
<footer><div><h2>Got a shop, or any small business?</h2><p class="hand">Send me your street. I’ll build the front of it.</p><div class="ft"><a class="go" href="https://farmeth.github.io/work/web/">More websites</a><a class="go" href="https://farmeth.github.io/">All my work</a></div>
<small>These are samples I made on my own from public listings and photos. The shops did not commission them, and none is a shop’s official website. Garage interiors and cars are partly imagined. Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. Handwriting drawn with <a href="https://github.com/gkurt/tegaki">Tegaki</a>.</small></div></footer>
<script src="hand.js" defer></script></body></html>''')
