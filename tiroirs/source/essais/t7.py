import glob
from playwright.sync_api import sync_playwright as P
ids="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const z=q.result.transaction('d').objectStore('d').getAll();z.onsuccess=()=>{q.result.close();r(z.result.map(d=>[d.titre,d.chemin,d.inf.site,!!d.corb]))}}})"
open('/tmp/conv judo.txt','w').write('Convention de mise à disposition\nEntre la Ville de Schiltigheim et l\'association ASOR Judo\nObjet : occupation du dojo\nGymnase Exen\nFait le 04/09/2026\n'+'Article 1. La Ville met à disposition les locaux désignés. '*12)
with P() as p:
  b=p.chromium.launch()
  for n,w,h,m in(('d',1440,900,0),('m',390,844,1)):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m),device_scale_factor=2 if m else 1,accept_downloads=True);g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda x:print(x.type,x.text[:200]) if x.type=='error' else None)
    S=lambda k,f=False:g.screenshot(path=f'/tmp/{n}_{k}.png',full_page=f)
    G=lambda u:(g.evaluate('h=>location.hash=h','#'+u),g.wait_for_timeout(1500))
    g.goto('http://127.0.0.1:8123/');g.wait_for_selector('.idx');g.wait_for_timeout(400);S('vide');g.click('#exe');g.wait_for_timeout(1300);S('lit');g.wait_for_selector('text=C’est rangé',timeout=60000)
    g.set_input_files('#ft',['/tmp/conv judo.txt','/tmp/zz truc.txt','/tmp/zz bidule.txt']+glob.glob('/tmp/Tri3/*.*'));g.wait_for_selector('.al',timeout=120000);g.wait_for_timeout(500);S('fait')
    print([x[:2] for x in g.evaluate(ids) if 'onvention' in x[0]])
    G('/');g.wait_for_timeout(1500);S('home',True);print(n,g.evaluate('document.documentElement.scrollWidth'))
    G('/d/23%20Plans');S('plans');G('/tous');S('tous');g.click('[data-mode=liste]');g.wait_for_timeout(700);S('liste');g.click('[data-mode=grille]')
    g.click('.ca >> nth=0');g.wait_for_timeout(1500);S('doc');g.select_option('#s_cat','24');g.wait_for_timeout(200);print('conv:',g.inner_text('.pl9 span').split('\n')[0]);g.select_option('#s_nom','SUS Basket');g.wait_for_timeout(200);print('conv:',g.inner_text('.pl9 span').split('\n')[0]);g.click('#ret');g.wait_for_timeout(500)
    G('/trier');S('trier');g.click('.un [data-sup]');g.wait_for_timeout(300);G('/chercher');g.fill('#q','exen');g.wait_for_timeout(900);S('cher');g.click('#selB');g.click('[data-doc] >> nth=0');g.wait_for_timeout(200);S('sel');g.click('#lS');g.wait_for_timeout(300);G('/corbeille');S('corb');print('corbeille',g.locator('[data-rem]').count());G('/plus');S('plus');G('/s/Gymnase%20Exen');S('site')
    if not m:
      G('/tous');g.drag_and_drop('.ca >> nth=0','nav .cor');g.wait_for_timeout(300);print('glissé',g.inner_text('nav .cor'))
      G('/d/02%20Rapports%20techniques');g.click('.ac [data-sd]');S('dial');g.click('#fo');g.wait_for_timeout(500);print(g.evaluate('location.hash'));g.reload();g.wait_for_timeout(900);print('supprimé',g.locator('#cote [data-go*="02%20"]').count());G('/corbeille');g.click('[data-rdo]');g.wait_for_timeout(300);print('remis',g.locator('#cote [data-go*="02%20"]').count())
      G('/plus')
      with g.expect_download() as d:g.click('#sv')
      d.value.save_as('/tmp/s16.zip')
  b.close()
