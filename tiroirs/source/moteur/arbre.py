import zipfile,time
R='Mes dossiers';AN=['2026','2027']
EST=['Nelson Mandela',"Stade de l'Aar",'Stade du Canal','Gymnase Exen','Cour Elmia','Maison des Sociétés','Halles du Scilt','Villa des projets']
OUE=['Centre sportif Ouest','La Briqueterie','Stade Romens','Gymnase des Malteries','Le Quartz','Gymnase Europe']
ASSO=['ASCM Aikido','ASOR Aikido','ASOR Escrime','ASOR Judo','ASOR Tai Chi','Aurora TT','AUS Gym','AUS TT','Badminton Club','CD67 Tennis de table','Cécifoot Schiltigheim','Club de Danse Moderne','CSC Marais','CSNM Amicale (futsal)','École des Arts','ESSAHB Club','Kung Fu Contact','Schilick Aventure Escalade','Sporting Club de Schiltigheim','STT','SUS Basket','SUS TT','Unis vers le Sport','UTA TT']
ECO=['Collège Rouget de Lisle','École Rosa Parks','Écoles primaires','Lycée Aristide Briand','Lycée Émile Mathis']
SEC={'Secteur Est':EST,'Secteur Ouest':OUE};COM='Commun aux deux secteurs'
STR=['Associations','Scolaires','Structures extérieures','Ville et bâtiments']
MP='_NOM Prénom (à copier)';ME='_Entreprise (à copier)';MA='_Association (à copier)';MS='_Établissement (à copier)'
D=[]
def an(p):
    for a in AN:D.append(f'{p}/{a}')
def structure(t,entr=False,ctrl=False):
    for s in SEC:
        for x in STR:an(f'{t}/{s}/{x}')
        if entr:an(f'{t}/{s}/Entreprises/{ME}')
        if ctrl:an(f'{t}/{s}/Contrôles')
    an(f'{t}/{COM}')
def gens(t):
    for s in [*SEC,COM]:
        an(f'{t}/{s}/Documents généraux');an(f'{t}/{s}/Personnes/{MP}')
def simple(t):
    for s in [*SEC,COM]:an(f'{t}/{s}')
def f(kind,nom,**k):f.n+=1;kind(f'{f.n:02d} {nom}',**k)
f.n=0
D.append('00 À trier')
f(structure,'Manifestations');f(structure,'Rapports techniques',entr=True);f(simple,'Notes de service');f(structure,'Dégradations');f(structure,'Mails')
def asso(t):
    for a in [*ASSO,MA]:an(f'{t}/Secteur Est/{a}')
    an(f'{t}/Secteur Ouest/{MA}');an(f'{t}/{COM}')
def eco(t):
    for a in [*ECO,MS]:an(f'{t}/Secteur Est/{a}')
    an(f'{t}/Secteur Ouest/{MS}');an(f'{t}/{COM}')
f(asso,'Associations');f(eco,'Scolaire')
for n in('Service vie associative et sport','Service technique','Service RH','Direction','CTM'):f(gens,n)
f(structure,'ATAL');f(structure,'Devis',entr=True);f(structure,'Budget');f(gens,'Agents');f(structure,'Planning');f(structure,'Photos');f(gens,'Formation')
def erp(t):
    for s,L in SEC.items():
        for x in L:
            for y in('Commissions de sécurité','Contrôles','Entreprises'):an(f'{t}/{s}/{x}/{y}')
    an(f'{t}/{COM}')
f(erp,'ERP');f(structure,'Maintenance',entr=True,ctrl=True)
for a in('2023','2024','2025'):D.append(f'22 Archives/{a}')
assert f.n==21
G="""MES DOSSIERS : MODE D'EMPLOI

L'ORDRE EST TOUJOURS LE MÊME
Thématique > Secteur > Structure ou personne > Année

NOMMER UN FICHIER
Date, sujet, lieu. Exemple : 2026-03-14 Devis peinture Exen

AJOUTER UN DOSSIER
Clic droit dans le dossier, Nouveau, Dossier. Tu peux y mettre autant de fichiers que tu veux.

AJOUTER UNE PERSONNE, UNE ASSOCIATION OU UNE ENTREPRISE
Copie le dossier dont le nom finit par (à copier), colle-le au même endroit, puis renomme-le.

RANGER
Ce qui arrive va dans 00 À trier. Vide ce dossier une fois par semaine.

ARCHIVER
En janvier, déplace les documents terminés dans 22 Archives, dans l'année concernée.
"""
al=set()
for d in D:
    p=d.split('/')
    for i in range(1,len(p)+1):al.add('/'.join(p[:i]))
t=time.localtime()[:6]
with zipfile.ZipFile('Mes dossiers.zip','w',zipfile.ZIP_DEFLATED) as z:
    for d in ['',*sorted(al)]:
        i=zipfile.ZipInfo(f'{R}/{d}/' if d else f'{R}/',t);i.external_attr=(0o40755<<16)|0x10;z.writestr(i,'')
    z.writestr(zipfile.ZipInfo(f'{R}/Mode d\'emploi.txt',t),'\ufeff'+G.replace('\n','\r\n'))
print(len(al),'dossiers, chemin max',max(map(len,al)))
bad=[d for d in al if any(c in d for c in '<>:"\\|?*') or any(q.endswith(('.',' ')) for q in d.split('/'))];print('noms interdits',bad)
