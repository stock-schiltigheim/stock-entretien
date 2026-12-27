import glob
from playwright.sync_api import sync_playwright as P
from faux_drive import *
D=Drive()
def ok(n,c):print('OK ' if c else '!! ',n)
with P() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);brancher(c,D);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.clock.install();U='http://127.0.0.1:8123/';g.goto(U);w=lambda ms:(g.clock.run_for(ms),g.wait_for_timeout(300))
  g.wait_for_selector('.idx');w(500);g.set_input_files('#ft','/home/claude/app/une/exemples/A3_0007.pdf')
  for _ in range(60):
    w(500)
    if 'fait' in g.evaluate('location.hash'):break
  g.evaluate("location.hash='#/plus'");w(900);ok('pas de code sans Google',g.locator('[data-k8]').count()==0)
  g.click('#v [data-g7]');w(300);g.click('#g7o');w(800);w(6000);g.click('[data-k8=n]');w(200);g.fill('#n8','2468');g.fill('#m8','2469');g.click('#fen .b.r');w(900);ok('codes différents refusés','différents' in g.inner_text('#f8'));g.fill('#m8','2468');g.click('#fen .b.r');w(1500);g.screenshot(path='/tmp/k_plus.png',full_page=True)
  ok('verrou proposé',g.locator('[data-k8=v]').count()==1)
  # une vieille page réécrit les réglages : le code doit rester
  g.evaluate("new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const s=q.result.transaction('k','readwrite').objectStore('k');const z=s.get('opt');z.onsuccess=()=>{const o=z.result;delete o.code;s.put(o,'opt').onsuccess=()=>{q.result.close();r()}}}})")
  g.goto(U+'?x#/tous');g.wait_for_selector('#clef');w(500);g.screenshot(path='/tmp/k_clef.png');ok('rien dessous','Plan' not in g.inner_text('body') and g.inner_text('#v')=='')
  g.fill('#c8','1111');g.click('#clef .b.r');w(900);ok('mauvais code','pas le bon' in g.inner_text('#e8'));g.evaluate("location.hash='#/plus'");w(500);ok('changer de page ne contourne pas',g.locator('#clef').count()==1 and g.inner_text('#v')=='')
  g.fill('#c8','2468');g.click('#clef .b.r');w(1500);ok('ouvert',g.locator('#clef').count()==0 and 'Code d' in g.inner_text('#v'))
  g.evaluate("Object.defineProperty(document,'hidden',{get:()=>window.h9,configurable:true});window.h9=true;document.dispatchEvent(new Event('visibilitychange'))");w(40000);g.evaluate("window.h9=false;document.dispatchEvent(new Event('visibilitychange'))");w(500);ok('verrou au retour',g.locator('#clef').count()==1);g.fill('#c8','2468');g.click('#clef .b.r');w(1200)
  g.evaluate("document.getElementById('fp').addEventListener('click',e=>e.preventDefault());document.getElementById('fp').click();window.h9=true;document.dispatchEvent(new Event('visibilitychange'))");w(60000);g.evaluate("window.h9=false;document.dispatchEvent(new Event('visibilitychange'))");w(500);ok('pas de verrou après une photo',g.locator('#clef').count()==0)
  w(320000);w(500);ok('verrou après 5 min',g.locator('#clef').count()==1)
  for i in range(5):g.fill('#c8','000'+str(i));g.click('#clef .b.r');w(900)
  ok('attente après 5 essais','Trop' in g.inner_text('#e8') and g.is_disabled('#c8'));g.goto(U+'?y');g.wait_for_selector('#clef');w(300);ok('attente gardée après rechargement',g.is_disabled('#c8'));w(31000);ok('attente finie',not g.is_disabled('#c8'))
  g.click('#o8');w(1500);ok('code oublié par Google',g.locator('#clef').count()==0 and g.locator('[data-k8=n]').count()==1);ok('documents intacts',g.evaluate("new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const z=q.result.transaction('d').objectStore('d').count();z.onsuccess=()=>r(z.result)}})")==1)
  ok('code absent de Google',not any(b'"code"' in f['b'] for f in D.f.values()));g.goto(U+'?z');w(500);w(1500);w(1000);ok('invitation à choisir un code',g.locator('#n8').count()==1);g.screenshot(path='/tmp/k_inv.png');print(E);b.close()
