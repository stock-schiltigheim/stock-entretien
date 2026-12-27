import time
from playwright.sync_api import sync_playwright as P
from faux_drive import *
D=Drive()
rem="""async n=>{const b=await new Promise(o=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>o(q.result)});const t=b.transaction(['d','f'],'readwrite');for(let i=0;i<n;i++){const id='vieux'+i;t.objectStore('f').put(new TextEncoder().encode('contenu '+i+' '+'mot '.repeat(500)).buffer,id);t.objectStore('d').put({id,titre:'Devis numéro '+i,chemin:'14 Devis/Secteur Est/Gymnase Exen/'+(2015+i%12),nom:'d'+i+'.txt',type:'text/plain',taille:2100,tx:('mot'+i+' ').repeat(1500),annee:String(2015+i%12),cree:1.7e12+i,hash:'h'+i,vig:'',sur:2,inf:{site:'Gymnase Exen',tiroir:'',g:'',na:''}})}await new Promise(o=>t.oncomplete=o);b.close()}"""
nb="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const z=q.result.transaction('d').objectStore('d').getAll();z.onsuccess=()=>{q.result.close();r([z.result.length,z.result.filter(d=>d.gid).length])}}})"
with P() as p:
  b=p.chromium.launch();E=[]
  def app():
    c=b.new_context(viewport={'width':1200,'height':800});brancher(c,D);g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://127.0.0.1:8123/');g.wait_for_selector('.idx');return g
  def att(g,T=150):
    t=time.time()
    while g.evaluate("document.querySelector('.syn')?.dataset.e")!='ok':
      g.wait_for_timeout(100)
      if time.time()-t>T:raise Exception(g.evaluate("document.querySelector('.syn')?.outerHTML"))
    return round(time.time()-t,1)
  def lie(g):g.evaluate("location.hash='#/plus'");g.wait_for_timeout(500);g.click('#v [data-g7]');g.wait_for_timeout(300);g.click('#g7o');g.wait_for_timeout(300)
  a=app();a.evaluate(rem,700);a.reload();a.wait_for_selector('.idx');a.wait_for_timeout(500);print(a.evaluate(nb))
  lie(a);a.wait_for_timeout(4000);print(a.inner_text('#cote .syn'));a.reload();a.wait_for_timeout(1500);print('repris après coupure, envoi s',att(a),a.evaluate(nb),'dans Drive',len(D.docs()))
  a.wait_for_timeout(300);print(a.inner_text('#v .car7')[:160])
  t=app();lie(t);print('réception s',att(t),t.evaluate(nb));print('index Ko',[len(f['b'])//1024 for f in D.f.values() if f['appProperties'].get('mt')=='x'])
  t.evaluate("location.hash='#/chercher'");t.wait_for_timeout(400);t.fill('#q','mot333');t.wait_for_timeout(500);print(t.inner_text('#res')[:120]);print(E);b.close()
