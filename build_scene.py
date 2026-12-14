from pathlib import Path
import json
O=Path('/mnt/user-data/outputs'); (O/'images').mkdir(exist_ok=True)
# Every object's bounds are authored once; SVG artwork and HTML hit regions are generated from this list.
items=[
('salt','Salz',250,802,120,150,'sack','Ein Salzsäckchen. „Das ist die Sorte, die selbst Suppe zum Träumen bringt.“',0,'✥'),
('sulfur','Schwefel',1030,425,128,58,'bowl','Schwefelkristalle! „Sie knistern fast so laut wie die Capulets.“',1,'♨'),
('poppy','Mohn',1570,212,100,111,'plant','Mohnblüten. „Schön genug, um sie nicht in einen Topf zu werfen.“',2,'✿'),
('cactus','Kaktusblüte',2200,610,102,138,'cactus','Eine Kaktusblüte. „Autsch. Diesmal nur beim Anschauen.“',3,'❀'),
('nectar','Papaya-Nektar',1395,604,140,66,'pitcher','Papaya-Nektar. „Süß, fruchtig und nicht zu verwechseln mit Schuhwichse.“',4,'◉'),
]
# Funny red herrings, deliberately placed on one of the room's shelves, tables, hooks or floor.
clutter=[
('Kräuterglas',180,205,'jar'),('Bohnen im Glas',355,205,'jar'),('Der einsame Knoblauch',520,205,'garlic'),('Schüssel mit Rosinen',690,205,'bowl'),('Ein Glas mit einem Löffel darin',855,205,'jar'),('Ein sehr kleiner Topf',1220,205,'pot'),('Buch: „Suppen für Eilige“',1375,205,'book'),('Drei verdächtige Zwiebeln',1770,205,'garlic'),('Honigglas',1960,205,'jar'),
('Kupferkessel',180,395,'pot'),('Ein geheimnisvoller Krug',355,395,'jar'),('Staubige Teetasse',520,395,'cup'),('Ein Laib Brot',690,395,'bread'),('Kräuterbund',855,395,'herbs'),('Schale mit Pfeffer',1220,395,'bowl'),('Leere Schüssel',1375,395,'bowl'),('Ein Buch über Botanik',1770,395,'book'),('Ein sehr ernster Löffel',1960,395,'spoon'),
('Karotte mit Haltung',300,592,'carrot'),('Eine Schale mit Kohl',495,592,'bowl'),('Pilze aus dem Wald',690,592,'mushroom'),('Ein Krug, der schweigt',875,592,'jar'),('Altes Rezeptbuch',1080,592,'book'),('Ein winziger Käse',1230,592,'cheese'),('Ein Bund Petersilie',1615,592,'herbs'),('Ein roter Apfel',1770,592,'fruit'),('Der verlorene Deckel',1950,592,'pot'),
('Weinfass',150,812,'barrel'),('Kiste voller Holzlöffel',465,818,'crate'),('Ein Sack Mehl',675,812,'sack'),('Kohlkopf',870,834,'cabbage'),('Brotkrumen für die Maus',1080,837,'bread'),('Der Besen des Abts',1240,820,'spoon'),('Kräutertopf',1595,817,'plant'),('Kiste mit Rüben',1785,824,'crate'),('Ein müder Kürbis',1980,823,'fruit'),('Holzschuhe',2395,820,'book'),('Leerer Tonkrug',2590,820,'jar'),('Zwei Äpfel',2780,825,'fruit'),
('Hängende Pfanne',580,111,'pan'),('Der Suppenschöpfer',760,111,'spoon'),('Ein Bund trockener Kräuter',1040,111,'herbs'),('Räucherwürste',1850,111,'sausage'),('Ein kleiner Kupferlöffel',2025,111,'spoon')]
# Convert the shared source records to JSON once; ingredient and red-herring target geometry is reused unchanged.
data=[dict(id=i,name=n,x=x,y=y,w=w,h=h,kind=k,lead=lead,slot=s,icon=ic) for i,n,x,y,w,h,k,lead,s,ic in items]
for j,(n,x,y,k) in enumerate(clutter): data.append(dict(id=f'c{j}',name=n,x=x,y=y,w=112 if k not in ('barrel','crate') else 138,h=78 if y<700 else 93,kind=k,lead=f'„{n}. { ["Das ist bestimmt wichtig.","Ich schreibe es auf. Nein, doch nicht.","Mein Gedächtnis hat dazu leider keine Notiz."][j%3]}“',slot=-1,icon=''))

def draw(o):
 x,y,w,h=o['x'],o['y'],o['w'],o['h']; k=o['kind']; cx=x+w/2; base=y+h
 stroke='#30221b'; sw=7
 if k in ('sack',): return f'<path d="M{x+12} {base-10} Q{x-5} {y+30} {cx} {y+12} Q{x+w+5} {y+30} {x+w-12} {base-10} Q{cx} {base+8} {x+12} {base-10}Z" fill="#c5ae83" stroke="{stroke}" stroke-width="{sw}"/><path d="M{x+22} {y+33}q{w/2-22} 14 {w-44} 0m-70 38 78-5" fill="none" stroke="#e8d4a8" stroke-width="6"/><path d="M{cx-28} {y+19}q28-22 56 0l-5 20q-24 10-46 0z" fill="#e1d0a5" stroke="{stroke}" stroke-width="5"/>'
 if k=='bowl': return f'<path d="M{x+5} {y+18}q{w/2} 18 {w-10} 0l-14 {h-24}q-{w/2-10} 25 -{w-24} 0z" fill="#b76847" stroke="{stroke}" stroke-width="{sw}"/><path d="M{x+18} {y+20}l18-25 18 23 19-29 17 32 22-20 10 22" fill="#e6c452" stroke="#78502b" stroke-width="5"/>'
 if k=='plant': return f'<path d="M{x+18} {base-34}h{w-36}l-8 32q-{w/2-10} 18 -{w-4} 0l-8-32" fill="#b36c48" stroke="{stroke}" stroke-width="6"/><path d="M{cx} {y+44}v{h-68}m0 34q-30-30-45-19m45 5q28-33 43-22" stroke="#66844e" stroke-width="7" fill="none"/><circle cx="{cx}" cy="{y+20}" r="13" fill="#df7c83" stroke="#74424a" stroke-width="4"/><circle cx="{cx-12}" cy="{y+19}" r="7" fill="#f1c7a2"/><circle cx="{cx+12}" cy="{y+19}" r="7" fill="#f1c7a2"/>'
 if k=='cactus': return f'<path d="M{cx} {base-38}v-75q0-18 15-18t15 18v44m-44 0q-24 0-24-23v-13m67 21q22 0 22-19v-12" fill="none" stroke="#658653" stroke-width="18" stroke-linecap="round"/><path d="M{cx-11} {y+11}h20" stroke="#edb8ce" stroke-width="7"/><path d="M{cx+2} {base-40}h58l-7 35q-22 12-45 0z" fill="#b46a48" stroke="{stroke}" stroke-width="6"/>'
 if k=='pitcher': return f'<path d="M{x+22} {y+14}h{w-44}l-5 {h-23}q{w/2-7} 21 {w-34} 0l-4-{h-23}m{w-22} 14q35-8 24 29l-18 6" fill="#84aa9b" fill-opacity=".9" stroke="{stroke}" stroke-width="6"/><path d="M{x+30} {y+34}h{w-60}" stroke="#f0d38f" stroke-width="6"/>'
 # red herrings represented by clean little illustrated silhouettes, all floor/shelf supported.
 colors={'jar':'#719085','garlic':'#dfd1ab','bowl':'#b8754f','pot':'#637c7b','cup':'#bc8d61','bread':'#c59250','herbs':'#71884e','book':'#8c5140','spoon':'#c2b58e','carrot':'#c77c3d','mushroom':'#ae8060','cheese':'#e0bd59','fruit':'#bb5140','barrel':'#714b34','crate':'#956b43','cabbage':'#849454','pan':'#596b67','sausage':'#9c4f38'}
 col=colors.get(k,'#a37b53')
 if k in ('jar','cup','pot','fruit','bread','cheese','mushroom','cabbage','garlic','carrot','herbs','book','spoon','pan','sausage','barrel','crate','bowl'):
  if k in ('barrel','crate','book'): shape=f'<path d="M{x+8} {y+5}h{w-16}v{h-8}h-{w-16}z"'
  elif k in ('spoon','pan'): shape=f'<ellipse cx="{cx}" cy="{y+25}" rx="25" ry="19"'
  elif k=='bowl': shape=f'<path d="M{x+4} {y+20}q{w/2} 15 {w-8} 0l-13 {h-23}q-{w/2-8} 20 -{w-22} 0z"'
  elif k=='herbs': shape=f'<path d="M{cx} {base-8}q-5-40-35-55m35 50q12-44 42-54m-42 55q-3-35 3-68"'
  else: shape=f'<path d="M{x+22} {y+10}q{w/2-22}-13 {w-44} 0l-4 {h-20}q-{w/2-7} 17 -{w-36} 0z"'
  return f'{shape} fill="{col}" stroke="{stroke}" stroke-width="5"/><path d="M{x+18} {y+17}h{w-36}" stroke="#ecd49b" stroke-width="4" opacity=".7"/>'
 return ''

svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3000 1000" preserveAspectRatio="none" role="img" aria-label="Eine warme, vollgestellte Klosterküche bei Nacht"><defs>
<linearGradient id="wall" x2="0" y2="1"><stop stop-color="#1f4550"/><stop offset=".5" stop-color="#32605a"/><stop offset="1" stop-color="#543c32"/></linearGradient><linearGradient id="floor" x2="0" y2="1"><stop stop-color="#93603c"/><stop offset="1" stop-color="#39241f"/></linearGradient><linearGradient id="wood" x2="0" y2="1"><stop stop-color="#d49a59"/><stop offset=".28" stop-color="#805034"/><stop offset="1" stop-color="#38251d"/></linearGradient><radialGradient id="glow"><stop stop-color="#ffcf79" stop-opacity=".8"/><stop offset="1" stop-color="#e76832" stop-opacity="0"/></radialGradient><pattern id="planks" width="240" height="80" patternUnits="userSpaceOnUse"><path d="M0 2H240M0 77H240M130 2v75M0 40h130M185 40h55" stroke="#261b18" stroke-width="5" opacity=".6"/><path d="M12 12h85m58 42h67" stroke="#d59b60" stroke-width="2" opacity=".24"/></pattern><filter id="grain"><feTurbulence baseFrequency=".45" numOctaves="2" seed="19"/><feColorMatrix values=".3 0 0 0 .25 .2 0 0 0 .18 .1 0 0 0 .1 0 0 0 .1 0"/><feBlend in="SourceGraphic" mode="soft-light"/></filter></defs>
<rect width="3000" height="1000" fill="url(#wall)"/><path d="M0 0h3000v106L0 146z" fill="#271e1b"/><path d="M0 61L3000 0v51L0 119zM500 0h86l450 114h-76zm1420 0h88l-260 59h-62z" fill="url(#wood)" stroke="#2b1d18" stroke-width="11"/>
<!-- moonlit window --> <path d="M2390 120h390v390h-390z" fill="#191d29" stroke="#68462d" stroke-width="26"/><path d="M2415 145h340v340h-340z" fill="#203650"/><path d="M2415 338q60-100 125 0t110-20 90 6v161h-325z" fill="#42606a"/><circle cx="2690" cy="213" r="38" fill="#f7dda0"/><path d="M2580 145v340m-165-165h340" stroke="#795238" stroke-width="17"/>
<!-- wall stone strokes --> <path d="M0 162h3000M0 376h2220M0 566h2280" stroke="#193a3e" stroke-width="12" opacity=".42"/><path d="M180 162v102m220 0v112m380-214v105m195 0v106m315-211v104m220 0v107m370-214v103m185 0v108" stroke="#19383c" stroke-width="8" opacity=".45"/>
<!-- shelves on fixed grid y=285 and y=475 --> <path d="M100 285h2140v38H100zM100 475h2140v42H100z" fill="url(#wood)" stroke="#342219" stroke-width="12"/><path d="M145 322v140m530-140v140m600-140v140m550-140v140" stroke="#63402b" stroke-width="25"/>
<!-- chandelier and suspended cookware --> <path d="M1220 98v104m-260 0h520m-472 0-77 71m144-71-34 75m356-75 34 75m49-75 77 71" fill="none" stroke="#34251e" stroke-width="17"/><g fill="#da9b56" stroke="#30221b" stroke-width="6"><path d="M860 252h100l-10 28h-80zM1010 270h90l-8 27h-72zM1150 201h105l-8 32h-89zM1325 270h90l-8 27h-72zM1475 252h100l-10 28h-80z"/></g><g fill="#ffdf91"><path d="M900 250q-20-30 0-49 19 22 0 49m154 2q-19-30 0-49 18 22 0 49m148-65q-19-29 0-49 19 21 0 49m172 65q-19-30 0-49 18 22 0 49m150-2q-20-30 0-49 19 22 0 49"/></g><path d="M555 133v96q0 37 40 37t40-37v-96m195-7v128q0 34 41 34t41-34V126m939 12v108q0 40 39 40t40-40V138" fill="none" stroke="#25302e" stroke-width="12"/><path d="M530 224h130q-7 106-65 106t-65-106zm206 4h133q-7 98-67 98t-66-98zm965-6h137q-7 112-69 112t-68-112z" fill="#5d706d" stroke="#241e1b" stroke-width="8"/>
<!-- fireplace, isolated from objects --> <path d="M2510 585h380v195h-380z" fill="#564336" stroke="#2a211c" stroke-width="17"/><path d="M2560 655q0-115 140-115t140 115v105h-280z" fill="#211d1a" stroke="#9d7048" stroke-width="12"/><ellipse cx="2700" cy="690" rx="180" ry="155" fill="url(#glow)"/><path d="M2610 753q25-97 64-64 32-97 66 0 44-68 66 64" fill="#f07b35"/><path d="M2550 780h300" stroke="#d4a162" stroke-width="15"/>
<!-- floor and broad plank perspective --> <path d="M0 748h3000v252H0z" fill="url(#floor)"/><path d="M0 748h3000v252H0z" fill="url(#planks)" opacity=".8"/><path d="M0 748h3000" stroke="#291d18" stroke-width="15"/>
<!-- worktable: object tops sit at y=668 --> <path d="M875 670h735v48H875z" fill="url(#wood)" stroke="#352219" stroke-width="12"/><path d="M920 718h45v205h-45zm590 0h45v205h-45z" fill="#4b3325" stroke="#332117" stroke-width="8"/><path d="M890 930h710" stroke="#b57a45" stroke-width="12"/>
<!-- rug --> <path d="M1030 814q300-45 610 0l-36 145q-270 35-540 0z" fill="#873d35" stroke="#c59860" stroke-width="10"/><path d="M1063 837q265-35 541 0l-24 101q-247 30-493 0z" fill="none" stroke="#dfb879" stroke-width="6"/>
<!-- hearth light on stone, never under pantry objects --> <ellipse cx="2700" cy="710" rx="400" ry="330" fill="url(#glow)" opacity=".55"/>
'''
# render every authored object with its exact listed bounding rectangle
svg+='\n<!-- Object illustrations and their single-source authored coordinates -->\n<g stroke-linecap="round" stroke-linejoin="round">\n'+''.join(f'<g id="art-{o["id"]}" data-object="{o["id"]}">{draw(o)}</g>\n' for o in data)+'</g>\n'
# rough grain + warm light on prep surface
svg+='<ellipse cx="1250" cy="620" rx="560" ry="360" fill="url(#glow)" opacity=".17"/><rect width="3000" height="1000" filter="url(#grain)" opacity=".1" pointer-events="none"/></svg>'
(O/'images/kueche.svg').write_text(svg)
# Replace only the data portion of current build output. Hotspot rectangles use the exact generated records.
p=O/'index.html'; old=p.read_text()
# retain rich puzzle functions and refactor around that code below in separate template assembled later
(O/'items.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
# Build-time embed ensures clickable regions are always sourced from the same data records as the SVG.
import re
html_path=O/'index.html'
if html_path.exists():
    html=html_path.read_text()
    html,n=re.subn(r'const objects=__GENERATED_OBJECTS__;|const objects=\[.*?\](?:;let offset=0,)?worldW=0,got=', 'const objects=__GENERATED_OBJECTS__;let offset=0,worldW=0,got=', html, count=1, flags=re.S)
    if n: html=html.replace('__GENERATED_OBJECTS__',json.dumps(data,ensure_ascii=False,separators=(',',':')))
    html_path.write_text(html)
print('Generated',len(data),'objects')
