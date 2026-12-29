import re,json,base64,os,shutil,sys
U=os.path.dirname(os.path.abspath(__file__))+'/';M=U+'moteur/';D=os.path.dirname(U[:-1])+'/';N=os.environ.get('MODULES',U+'node_modules')+'/' # npm i lucide-static @fontsource-variable/raleway @fontsource-variable/hanken-grotesk
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/tiroirs-essai/'
v=open(M+'src.html').read();s3=open(M+'src3.html').read();lire=open(M+'lire2.js').read();voir=open(M+'voir.js').read()
def fn(t,a,b): i=t.index(a);return t[i:t.index(b,i)]
lib=fn(s3,'async function unzip(','const pdfOpen=')+fn(s3,'const b64=','async function mail(')+fn(s3,'const T32=','async function pack(')
src=open(M+'arbre.py').read().split('G="""')[0];ns={};exec(src,ns)
al=set()
for d in ns['D']:
    p=d.split('/')
    for i in range(1,len(p)+1):al.add('/'.join(p[:i]))
for t in ns['D'][:]:pass
def plus(p):
    q=p.split('/')
    for i in range(1,len(q)+1):al.add('/'.join(q[:i]))
for d in [x for x in al if x.startswith('06 ') or x.startswith('07 ')]:
    q=d.split('/')
    if len(q)==3 and q[1]!=ns['COM'] and not q[2].isdigit():plus('24 Conventions/'+'/'.join(q[1:]))
plus('24 Conventions/Secteur Ouest');plus('24 Conventions/'+ns['COM'])
for n in ['23 Plans']+[x for x in sorted(al) if '/' not in x and x[:2] in('01','02','04','05','13','14','15','17','18','21')]:
    for sec,L in ns['SEC'].items():
        for x in L:plus(f'{n}/{sec}/{x}')
    if n=='23 Plans':plus(n+'/'+ns['COM'])
core=v[v.index('const IC=%%ICONS%%'):v.index('const save=async t=>')].replace('%%LIB%%',lib)+v[v.index('let charge9=false,LOURD'):v.index('async function trier(L)')]
app=open(M+'app.js').read();app=app[:app.index('// ---- Claude lit')]
a=' const court=nm';assert app.count(a)==1;app=app.replace(a,' if(x.force!=null)n=x.force;\n'+a)
def sub(a,n):
    global app
    assert app.count(a)==1,(app.count(a),a);app=app.replace(a,n)
sub(",['22','Archives','archive','#8A8177']]",",['22','Archives','archive','#8A8177'],['23','Plans','drafting-compass','#5B8FE0'],['24','Conventions','handshake','#1E8E6E']]")
sub("if(n===6||n===7){","if(n===24&&!nom){const z=site9(o.site);return z?`${T}/Secteur ${z[1]}/${z[0]}/${y}`:`${T}/${S}/${y}`}if(n===6||n===7||n===24){")
sub("else if(x.na)n=18;","else if(x.na)n=18;else if(/\\bconventions?\\b(?! collective)/.test(nm+' '+t.slice(0,140)))n=24;")
sub("let nom=n===7?ec:as","let nom=n===7?ec:n===24?as||ec:as")
sub("'Plans':21","'Plans':23");sub("else if(x.na==='plan')n=21","else if(x.na==='plan')n=23");sub("+(o.plan?'/Plans':'')","")
sub("if(S===COM)return`${T}/${COM}/${y}`;","{const z=site9(o.site);if(z)return`${T}/Secteur ${z[1]}/${z[0]}/${y}`}if(S===COM)return`${T}/${COM}/${y}`;")
sub("const SITEN={}","let SITEN={}")
sub("['00','À trier','inbox'","['00','En attente','inbox'")
GID=os.environ.get('GID') if 'GID' in os.environ else open(U+'client_id.txt').read().strip()
ui=open(U+'ui.js').read()+open(U+'drive.js').read()+open(U+'code.js').read()
cof='let MK=null;'+fn(s3,'const E8=','const saveCfg=').replace('D8=new TextDecoder,','')
EXE=sorted(os.listdir(D+'exemples'))
js='const VER=25,GID='+json.dumps(GID)+';'+"const LOGO='data:image/png;base64,%%LG%%';let cfg={};const D8=new TextDecoder,nb9=n=>n+' document'+(n>1?'s':''),js=u=>new Promise((o,k)=>{const s=document.createElement('script');s.src=u;s.onload=o;s.onerror=()=>k({});document.head.append(s)});"+core+lire+voir[:voir.index('const ferme9=')]+cof+'\nconst TREE='+json.dumps(sorted(al),ensure_ascii=False)+',EXE='+json.dumps(EXE,ensure_ascii=False)+';\n'+app+ui
names=set(re.findall(r"\['\d\d','[^']+','([\w-]+)'",app))|set(re.findall(r"ic\('([\w-]+)'\)",ui+app))|set(re.findall(r"ch9q\((?:'[^']*'|[^,]*),'([\w-]+)'",ui))|{'lock','cloud','cloud-off','cloud-alert','refresh-cw','handshake','house','files','list','inbox','folder-tree','users','school','user-round','check','x','square-check','layout-grid','building-2','calendar','download','trash-2','search','inbox','folder','archive','plus','search','folder-open','settings'}
I=lambda n:re.sub(r'\s+',' ',re.sub(r'<!--.*?-->|class="[^"]*"','',open(f'{N}lucide-static/icons/{n}.svg').read(),flags=re.S)).strip().replace('<svg','<svg aria-hidden="true"')
js=js.replace('%%ICONS%%',json.dumps({n:I(n) for n in names}))
b=lambda f:base64.b64encode(open(f,'rb').read()).decode();lg=b(M+'img0.png');js=js.replace('%%LG%%',lg)
css=(open(U+'style.css').read()).replace('%%RW%%',b(N+'@fontsource-variable/raleway/files/raleway-latin-wght-normal.woff2')).replace('%%IN%%',b(N+'@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2'))
csp="default-src 'none'; script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' https://accounts.google.com/gsi/client; frame-src https://accounts.google.com/gsi/; style-src 'unsafe-inline'; img-src 'self' data: blob:; media-src blob:; font-src data:; worker-src 'self' blob:; manifest-src 'self'; connect-src 'self' data: blob: https://www.googleapis.com/ https://accounts.google.com/gsi/; form-action 'none'; base-uri 'none'"
h=f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Mes tiroirs</title>
<meta http-equiv="Content-Security-Policy" content="{csp}"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><meta name="theme-color" content="#ffffff"><link rel="manifest" href="tiroirs.webmanifest"><link rel="apple-touch-icon" href="icone-180.png"><link rel="icon" href="icone-192.png">
<style>{css}</style></head><body>
<aside id="cote" aria-label="Navigation"></aside><header><img src="data:image/png;base64,{lg}" alt="Ville de Schiltigheim"><b>Mes tiroirs</b></header>
<main id="v"></main><nav id="nav" aria-label="Menu"></nav><div id="lotb" role="toolbar" aria-label="Documents choisis" hidden></div><dialog id="fen"></dialog><div id="tr" role="status" hidden></div><div id="to" role="status" hidden></div>
<input type="file" id="ft" multiple hidden><input type="file" id="fg" accept="image/*" multiple hidden><input type="file" id="fd" webkitdirectory hidden><input type="file" id="fp" accept="image/*" capture="environment" hidden><input type="file" id="fz" accept=".zip" hidden>
<script>{{
{js}
if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js',{{scope:'./',updateViaCache:'none'}}).catch(()=>{{}});
}}</script></body></html>'''
assert '%%' not in re.sub(r'data:[^"\')]*','',h)
os.makedirs(OUT,exist_ok=True)
if OUT!=D:
    shutil.rmtree(OUT);shutil.copytree(D,OUT,ignore=shutil.ignore_patterns('source'))
if not os.path.exists(OUT+'ancien'):
    o=open(OUT+'index.html').read();os.makedirs(OUT+'ancien')
    o=re.sub(r"if\('serviceWorker'in navigator[^\n]*",'',o)
    o=re.sub(r"(?<=['\"`(])lib/",'../lib/',o).replace('href="tiroirs.webmanifest"','href="../tiroirs.webmanifest"').replace('href="icone-180.png"','href="../icone-180.png"')
    open(OUT+'ancien/index.html','w').write(o)
if os.path.exists(OUT+'lib/d3.js'):os.remove(OUT+'lib/d3.js')

open(OUT+'index.html','w').write(h)
s=open(OUT+'sw.js').read().replace('e.respondWith(fetch(e.request).then(',"e.respondWith((e.request.mode==='navigate'||/version\\.json/.test(u.pathname)?fetch(u.href,{cache:'no-store',credentials:'same-origin'}):fetch(e.request)).then(");s=s.replace('if(r.ok){','if(r.ok&&!/version\\.json/.test(u.pathname)){');assert 'no-store' in s;open(OUT+'sw.js','w').write(re.sub(r"mes-tiroirs-\d+'","mes-tiroirs-25'",s))
open(OUT+'version.json','w').write(json.dumps({"v":25,"date":"29 décembre 2026","nouveautes":["Archives : au 1er janvier, les années passées quittent l’écran et se retrouvent dans Archives, année par année.","Dossiers : on crée, on choisit plusieurs photos, et on peut en déplacer plusieurs à la fois.","Code d’ouverture, à choisir sur chaque appareil.","Synchronisation entre appareils par Google Drive.","Nouveau design, avec l’aperçu de chaque document.","Dossier Conventions, classé par association ou école.","Tiroir Plans, choix du site, de la catégorie et de l’année dans chaque document, arborescence, suppression des dossiers.","La corbeille est au centre de la barre du bas.","Nouvelle application : un meuble, 22 tiroirs, un seul bouton pour ajouter.","Les documents sont lus, titrés et rangés tout seuls, sur l’appareil.","Reprise des anciens documents en un geste."]},ensure_ascii=False))
print(len(h)//1024,'Ko');open('/tmp/une.js','w').write(js)
