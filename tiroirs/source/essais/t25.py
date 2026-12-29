# archives au 1er janvier : l'horloge passe de 2026 à 2027 puis 2028
import datetime as dt
from playwright.sync_api import sync_playwright as P
import re
T=lambda t,d,s:'%s\nGymnase Exen\nSchiltigheim, le %s\n'%(t,d)+(s+'. ')*20
W=lambda n,x:(open('/tmp/'+n,'w').write(x),'/tmp/'+n)[1]
F=[W('r1.txt',T('Rapport technique','12/03/2026','Constat sur la toiture du bâtiment')),W('r2.txt',T('Rapport technique ancien','12/03/2024','Constat sur la chaufferie')),W('pl27.txt',T('Rapport technique prévisionnel','12/02/2027','Travaux à prévoir'))]
N=W('n1.txt',T('Rapport technique vestiaires','05/01/2027','Constat sur les vestiaires'));V=W('n2.txt',T('Rapport technique tardif','20/12/2026','Constat arrivé en retard'))
Q="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const z=q.result.transaction('d').objectStore('d').getAll();z.onsuccess=()=>{q.result.close();r(z.result.map(d=>[d.id,d.titre,d.chemin,!!d.corb,d.annee,d.inf.act||'']))}}})"
def horl(g,d): # décale l'horloge sans l'arrêter
  g.add_init_script("{const D=window.D0||(window.D0=Date),k=%d-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+k)}static now(){return D.now()+k}}}"%int(d.timestamp()*1000))
ok=lambda n,c:print('OK  ' if c else 'RATE',n)
with P() as p:
  b=p.chromium.launch()
  for n,w,h,m in(('m',360,800,1),('d',1440,900,0)):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m),timezone_id='Europe/Paris');g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    S=lambda k:g.screenshot(path=f'/tmp/{n}_{k}.png');G=lambda u:(g.evaluate('h=>location.hash=h','#'+u),g.wait_for_timeout(700));H=lambda:g.evaluate('decodeURIComponent(location.hash)')
    t=lambda s:g.locator('#v').inner_text();vis=lambda:g.locator('#v [data-doc]').count()
    add=lambda L:(g.set_input_files('#ft',L),g.wait_for_url('**/#/fait',timeout=60000),g.wait_for_timeout(400))
    def heure(s):
      horl(g,dt.datetime.fromisoformat(s));g.reload();g.wait_for_selector('.acc,.ex');g.wait_for_timeout(500)
    horl(g,dt.datetime.fromisoformat('2026-12-31T23:50:00+01:00'));g.goto('http://127.0.0.1:8123/');g.wait_for_selector('.idx');add(F)
    g.click('nav .aj' if m else '#cote [data-aj]');g.click('#a5');g.fill('#nN','Fête du sport');g.click('#fen .b.r');g.wait_for_selector('#a4');g.wait_for_timeout(300);g.click('#fen [data-fx]');g.set_input_files('#fg',['/tmp/IMG_20261201_100000.jpg','/tmp/IMG_20261202_101000.jpg']);g.wait_for_url('**/#/fait',timeout=90000);g.wait_for_timeout(500);A=g.evaluate(Q);[print('  ',x[1:]) for x in A] if m else 0
    G('/tous');ok('31 décembre : tout visible',vis()==5);G('/ar');ok('archives vides',vis()==0 and 'viendront ici' in t(0))
    G('/');heure('2027-01-01T00:05:00+01:00');S('home27');ok('archives 4 sur accueil','4 documents des années passées' in t(0));G('/tous');ok('1er janvier : reste celui de 2027 '+str(vis()),vis()==1)
    ok('rien modifié',g.evaluate(Q)==A)
    G('/d/18%20Photos');ok('dossier 2026 parti',g.locator('#v .dos >> nth=0').locator('.do:has-text("Fête")').count()==0 or g.locator('details .do:has-text("Fête")').count()==1);S('photos27')
    G('/ar');S('ar');ok('années',re.findall(r'20\d\d',' '.join(g.locator('#v .do').all_inner_texts()))==['2026','2024']);g.click('#v .do >> nth=0');g.wait_for_timeout(700);S('ar26');g.click('#v .ix:has-text("Photos")');g.wait_for_timeout(700);g.click('#v .do:has-text("Fête du sport")');g.wait_for_timeout(800);S('arfete');ok('photos dans les archives',vis()==2)
    g.reload();g.wait_for_timeout(1200);ok('recharge garde les archives',vis()==2)
    g.click('#v [data-doc] >> nth=0');g.wait_for_timeout(900);S('ardoc');g.click('[data-act]');g.wait_for_timeout(500);ok('gardé en 2027',sum(x[5]=='2027' for x in g.evaluate(Q))==1);G('/');G('/tous');ok('visible en 2027',vis()==2)
    G('/ar/2026');G('/tous');g.click('#selB');g.click('#v [data-doc] >> nth=0');g.click('#lC');g.wait_for_timeout(200);g.click('#lA');g.wait_for_timeout(500);G('/');G('/tous');ok('gardé en groupe '+str(vis()),vis()==3)
    G('/chercher');g.fill('#q','chaufferie');g.wait_for_timeout(500);S('cher27');ok('recherche dans archives','Dans les archives' in t(0) and vis()==1)
    # ajouter depuis les archives revient à l'année en cours
    G('/ar/2024');add([N,V]);G('/tous');ok('ajouts 2027 visibles '+str(vis()),vis()==5)
    # supprimer un dossier ne touche pas aux archives
    G('/d/02%20Rapports%20techniques');g.click('.ac [data-sd]');S('sup');print('  ',g.inner_text('#fen p'));k=sum(x[3] for x in g.evaluate(Q));g.click('#fo');g.wait_for_timeout(500);R=g.evaluate(Q);ok('archive 2024 intacte',not next(x for x in R if 'chaufferie' in x[1] or '2024' in x[2])[3]);g.reload();g.wait_for_timeout(1000);G('/');ok('catégorie cachée',g.locator('#v .ix:has-text("Rapports techniques")').count()==0);G('/ar/2024');ok('catégorie dans archives',g.locator('#v .ix:has-text("Rapports techniques")').count()==1)
    G('/corbeille');g.click('[data-rdo] >> nth=0');g.wait_for_timeout(500);G('/');ok('catégorie remise',g.locator('#v .ix:has-text("Rapports techniques")').count()==1)
    G('/');heure('2028-01-01T08:00:00+01:00');G('/tous');ok('2028 : à zéro '+str(vis()),vis()==0);G('/ar');print('  ',g.locator('#v .do').all_inner_texts());ok('largeur',g.evaluate('document.documentElement.scrollWidth')<=w)
    c.close()
  b.close()
