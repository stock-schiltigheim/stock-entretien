import glob,shutil
from playwright.sync_api import sync_playwright as P
ids="new Promise(r=>{const q=indexedDB.open('mes-dossiers');q.onsuccess=()=>{const t=q.result.transaction(['d','f']),z=t.objectStore('d').getAll(),k=t.objectStore('f').count();t.oncomplete=()=>{q.result.close();r([z.result.map(d=>d.titre+'|'+d.chemin).sort(),k.result])}}})"
with P() as p:
  b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8124/');g.set_input_files('#ft',glob.glob('/tmp/Tri3/*.*')+glob.glob('/tmp/Tri4/*.*'));g.wait_for_selector('text=C’est rangé',timeout=120000);A=g.evaluate(ids)
  shutil.copytree('/home/claude/app/une/web','/tmp/site',dirs_exist_ok=True);g.goto('http://127.0.0.1:8124/?a');g.wait_for_selector('.idx');g.wait_for_timeout(800);B=g.evaluate(ids);print(len(A[0]),len(B[0]),'identiques',A==B,'bouton Google caché',g.locator('[data-g7]').count()==0);b.close()
