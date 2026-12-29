# dossiers : création, ajout de plusieurs photos, déplacement groupé
import os
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
F=[]
for i in range(7):
    im=Image.effect_noise((900,700),60+i*9).convert('RGB');ImageDraw.Draw(im).rectangle((50*i,40*i,300+50*i,300),fill=(40*i%255,120,200));f=f'/tmp/IMG_2026120{i+1}_10{i}000.jpg';im.save(f);F.append(f)
Q="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const z=q.result.transaction('d').objectStore('d').getAll();z.onsuccess=()=>{q.result.close();r(z.result.map(d=>d.chemin))}}})"
from collections import Counter
ok=lambda n,c:print('OK ' if c else 'RATE',n)
with P() as p:
  b=p.chromium.launch()
  for n,w,h,m in(('m',360,800,1),('d',1440,900,0)):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m));g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://127.0.0.1:8123/');g.wait_for_selector('.idx');H=lambda:g.evaluate('decodeURIComponent(location.hash)')
    g.click('nav .aj' if m else '[data-aj] >> nth=0');g.wait_for_selector('#a5');g.screenshot(path=f'/tmp/{n}_menu.png');g.click('#a5');g.fill('#nN','Fête du sport');g.screenshot(path=f'/tmp/{n}_nouv.png');g.click('#fen .b.r');g.wait_for_selector('#a4');g.wait_for_timeout(400)
    ok('dossier ouvert '+H(),H().endswith('18 Photos/Fête du sport'));g.screenshot(path=f'/tmp/{n}_pret.png')
    with g.expect_file_chooser() as fc:g.click('#a4')
    ok('choix multiple',fc.value.is_multiple());fc.value.set_files(F[:5]);g.wait_for_url('**/#/fait',timeout=120000);g.wait_for_timeout(600);C=g.evaluate(Q);print(Counter(C));ok('5 dans le dossier',C.count('18 Photos/Fête du sport')==5)
    g.evaluate("location.hash='#/d/'+encodeURIComponent('18 Photos')");g.wait_for_timeout(900);g.screenshot(path=f'/tmp/{n}_cat.png');g.click('[data-nd]');g.fill('#nN','Vestiaires');g.click('#fen .b.r');g.wait_for_selector('#a4');g.wait_for_timeout(300);g.click('#fen [data-fx]');ok('2e dossier '+H(),H().endswith('18 Photos/Vestiaires'))
    g.evaluate("location.hash='#/d/'+encodeURIComponent('18 Photos/Fête du sport')");g.wait_for_timeout(900);g.click('#selB');[g.click(f'#v [data-doc] >> nth={i}') for i in(0,1,2)];g.click('#lC');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/{n}_classer.png');g.click('#lD');g.click('#fen button:has-text("Photos")');g.click('#fen button:has-text("Vestiaires")');g.click('#ici');g.wait_for_timeout(600);C=g.evaluate(Q);print(Counter(C));ok('3 déplacées',C.count('18 Photos/Vestiaires')==3)
    g.click('#to button');g.wait_for_timeout(500);ok('annulé',g.evaluate(Q).count('18 Photos/Fête du sport')==5)
    g.reload();g.wait_for_timeout(1200);g.evaluate("location.hash='#/d/'+encodeURIComponent('18 Photos')");g.wait_for_timeout(900);ok('les 2 dossiers restent',g.locator('#v .do:has-text("Vestiaires")').count()==1 and g.locator('#v .do:has-text("Fête du sport")').count()==1);ok('largeur',g.evaluate('document.documentElement.scrollWidth')<=w)
    c.close()
  b.close()
