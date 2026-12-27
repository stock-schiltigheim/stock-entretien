import glob,re,json
from playwright.sync_api import sync_playwright as P
from faux_drive import *
D=Drive();ids="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const t=q.result.transaction(['d','f']),z=t.objectStore('d').getAll(),k=t.objectStore('f').getAllKeys();t.oncomplete=()=>{q.result.close();r(z.result.map(d=>({t:d.titre,c:d.chemin,g:d.gid||'',f:k.result.includes(d.id),corb:!!d.corb,loc:d.loc||0,id:d.id,vig:!!d.apg})))}}})"
open('/tmp/a1.txt','w').write('Convention de mise à disposition\nAssociation ASOR Judo\nGymnase Exen\nFait le 04/09/2026\n'+'La Ville met à disposition. '*20)
open('/tmp/a2.txt','w').write('Évaluation annuelle de l\'agent\nEntretien professionnel 2026\n'+'Objectifs. '*20)
open('/tmp/a3.txt','w').write('Rapport technique\nStade de l\'Aar\nLe 12/03/2025\n'+'Constat sur la toiture du bâtiment. '*20)
open('/tmp/a4.txt','w').write('Compte rendu ajouté sur le téléphone\nGymnase Exen\n02/02/2026\n'+'Point sur les clés. '*20)
def jq(g,x,timeout=60000):
  import time;f=time.time()+timeout/1000
  while not g.evaluate(x):
    if time.time()>f:raise Exception('attente '+x+' état '+str(g.evaluate("document.querySelector('.syn')?.outerHTML"))[:600])
    g.wait_for_timeout(100)
def ok(n,c):print('OK ' if c else '!! ',n)
with P() as p:
  b=p.chromium.launch();E=[]
  def app(w,h,m):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=m,is_mobile=m,device_scale_factor=2 if m else 1,accept_downloads=True);brancher(c,D);g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda x:E.append(x.text[:200]) if x.type=='error' and '401' not in x.text and '404' not in x.text else None);g.goto('http://127.0.0.1:8123/');g.wait_for_selector('.idx');return g
  G=lambda g,u:(g.evaluate('h=>location.hash=h','#'+u),g.wait_for_timeout(700))
  att=lambda g:(g.wait_for_timeout(300),jq(g,"document.querySelector('.syn')?.dataset.e==='ok'",timeout=60000),g.wait_for_timeout(300))
  def syn(g):G(g,'/plus');g.click('#v [data-g7=s]');att(g)
  pc=app(1440,900,False);tel=app(390,844,True);tel.screenshot(path='/tmp/s_tel0.png')
  pc.set_input_files('#ft',['/tmp/a1.txt','/tmp/a2.txt','/tmp/a3.txt']+sorted(glob.glob('/home/claude/app/une/exemples/*')));jq(pc,"location.hash==='#/fait'",timeout=90000);pc.wait_for_timeout(500)
  G(pc,'/plus');pc.click('#v [data-g7]');pc.wait_for_timeout(400);pc.screenshot(path='/tmp/s_dial.png');pc.click('#g7o');att(pc);pc.screenshot(path='/tmp/s_pcplus.png')
  A=pc.evaluate(ids);print(len(A),'docs pc');[print('  ',x['t'],'|',x['c'],'|',x['g'],x['vig']) for x in A];print('\n'.join(D.docs()))
  ok('évaluation pas en ligne',not any('valuation' in x for x in D.docs()) and not any(b'valuation annuelle' in f['b'] for f in D.f.values()))
  G(tel,'/plus');tel.click('#v [data-g7]');tel.wait_for_timeout(300);tel.screenshot(path='/tmp/s_dialtel.png');tel.click('#g7o');att(tel);tel.wait_for_timeout(500)
  B=tel.evaluate(ids);ok(f'téléphone reçoit {len(B)}',len(B)==sum(1 for x in A if x['g']));ok('aucun fichier chargé',not any(x['f'] for x in B))
  G(tel,'/');tel.wait_for_timeout(2500);tel.screenshot(path='/tmp/s_telhome.png');ok('toujours aucun fichier',not any(x['f'] for x in tel.evaluate(ids)))
  j=next(x for x in B if 'Judo' in x['t'] or 'Judo' in x['c']);G(tel,'/doc/'+j['id']);tel.wait_for_timeout(1500);ok('ouverture sur téléphone','met à disposition' in tel.inner_text('#vZ'));tel.screenshot(path='/tmp/s_teldoc.png',full_page=True)
  tel.fill('#tit','Convention judo corrigée');tel.dispatch_event('#tit','change');tel.wait_for_timeout(4500);att(tel);syn(pc)
  ok('titre du téléphone vers le PC',any(x['t']=='Convention judo corrigée' for x in pc.evaluate(ids)));ok('renommé dans Drive',any('Convention judo corrigée.txt' in x for x in D.docs()))
  tel.set_input_files('#ft','/tmp/a4.txt');jq(tel,"location.hash==='#/fait'");tel.wait_for_timeout(4500);att(tel);n=len(pc.evaluate(ids));syn(pc);ok('ajout du téléphone vers le PC',len(pc.evaluate(ids))==n+1)
  # changement de catégorie sur PC, corbeille sur tel
  G(pc,'/doc/'+j['id']);pc.wait_for_timeout(500);pc.screenshot(path='/tmp/s_pcdoc.png');pc.select_option('#s_cat','2');pc.wait_for_timeout(300);syn(pc);syn(tel);ok('catégorie vers le téléphone',any(x['id']==j['id'] and x['c'].startswith('02') for x in tel.evaluate(ids)));print([x for x in D.docs() if 'judo' in x])
  k=next(x for x in B if x['id']!=j['id']);G(tel,'/doc/'+k['id']);tel.wait_for_timeout(500);tel.click('#pan [data-sup]');tel.wait_for_timeout(300);syn(tel);syn(pc);ok('corbeille partagée',any(x['id']==k['id'] and x['corb'] for x in pc.evaluate(ids)))
  G(pc,'/corbeille');pc.click('#cv');pc.click('#fo');pc.wait_for_timeout(500);syn(pc);syn(tel);ok('vidage partagé',not any(x['id']==k['id'] for x in tel.evaluate(ids)+pc.evaluate(ids)));ok('dans la corbeille de Drive',D.f[k['g'] or next(x['g'] for x in A if x['id']==k['id'])]['trashed'])
  # garder ici seulement
  r=next(x for x in tel.evaluate(ids) if x['id']!=j['id']);G(pc,'/doc/'+r['id']);pc.wait_for_timeout(400);pc.click('[data-g7l]');pc.wait_for_timeout(300);syn(pc);syn(tel);ok('retiré du téléphone',not any(x['id']==r['id'] for x in tel.evaluate(ids)));ok('toujours sur PC',any(x['id']==r['id'] and x['f'] and not x['g'] for x in pc.evaluate(ids)))
  G(pc,'/doc/'+r['id']);pc.click('[data-g7l]');syn(pc);syn(tel);ok('repartagé',any(x['id']==r['id'] for x in tel.evaluate(ids)))
  # sur téléphone, doc non chargé classé RH : ne doit pas se perdre
  z=next(x for x in tel.evaluate(ids) if not x['f'] and x['id']!=r['id']);G(tel,'/doc/'+z['id']);tel.wait_for_timeout(200);tel.select_option('#s_cat','10');tel.wait_for_timeout(300);syn(tel);syn(pc);ok('passé en RH : tel garde le fichier',any(x['id']==z['id'] and x['f'] for x in tel.evaluate(ids)));ok('PC garde le sien',any(x['id']==z['id'] and x['f'] for x in pc.evaluate(ids)))
  # dossier et site
  G(tel,'/d/02%20Rapports%20techniques');tel.click('[data-nd]');tel.fill('#nN','Mon dossier');tel.click('#fen .b.r');tel.wait_for_timeout(300);G(tel,'/');tel.click('#nsite');tel.fill('#nN','Salle Zébulon');tel.click('#fen .b.r');tel.wait_for_timeout(300);syn(tel);syn(pc);G(pc,'/d/02%20Rapports%20techniques');ok('dossier créé partagé','Mon dossier' in pc.inner_text('#v'));G(pc,'/');ok('site partagé','Salle Zébulon' in pc.inner_text('#v'))
  G(pc,'/d/02%20Rapports%20techniques%2FMon%20dossier');pc.click('.ac [data-sd]');pc.click('#fo');pc.wait_for_timeout(300);syn(pc);syn(tel);syn(pc);G(tel,'/d/02%20Rapports%20techniques');ok('dossier supprimé partagé','Mon dossier' not in tel.inner_text('#v'))
  # doublon ajouté des deux côtés
  n1=len([x for x in tel.evaluate(ids)]);G(pc,'/');pc.evaluate("0")
  for g in(pc,tel):open('/tmp/a5.txt','w').write('Devis identique sur les deux\nGymnase Exen\n03/03/2026\n'+'Fourniture. '*30);g.context.set_offline(True);g.set_input_files('#ft','/tmp/a5.txt');jq(g,"location.hash==='#/fait'");g.wait_for_timeout(300)
  for g in(pc,tel):g.context.set_offline(False)
  for g in(pc,tel,pc,tel):g.wait_for_timeout(1500);syn(g)
  for n,g in(('pc',pc),('tel',tel)):ok('pas de doublon '+n,sum('identique' in x['t'] for x in g.evaluate(ids))==1)
  ok('un seul dans Drive',sum('identique' in x for x in D.docs())==1);ok('fichier présent',all(any('identique' in x['t'] and (x['f'] or x['g']) for x in g.evaluate(ids)) for g in(pc,tel)))
  # calme : plus rien ne s'écrit
  D.log=[];syn(pc);syn(tel);syn(pc);D.log=[];syn(tel);syn(pc);print('au repos',D.log)
  # jeton expiré
  D.tok=False;G(tel,'/plus');tel.click('#v [data-g7=s]');jq(tel,"document.querySelector('.syn').dataset.e==='pause'");w=next((x for x in tel.evaluate(ids) if not x['f'] and x['g']),None);G(tel,'/doc/'+w['id']);tel.wait_for_timeout(500);tel.screenshot(path='/tmp/s_pause.png');D.tok=True;tel.click('#vZ [data-g7]');tel.wait_for_timeout(1500);att_=tel.inner_text('#vZ');ok('reprise et ouverture','Reconnecter' not in att_)
  D.plein=True;open('/tmp/a6.txt','w').write('Note divers\n'+'x '*300);pc.set_input_files('#ft','/tmp/a6.txt');jq(pc,"document.querySelector('.syn')?.dataset.e==='plein'",timeout=20000);ok('Drive plein signalé',True);D.plein=False;syn(pc)
  # rechargement
  pc.reload();pc.wait_for_timeout(1500);att(pc);print('largeur tel',tel.evaluate('document.documentElement.scrollWidth'));print('ERREURS',E);b.close()
