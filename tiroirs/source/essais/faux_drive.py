# Faux Google Drive en mémoire, pour les essais
import json,re,hashlib,urllib.parse as U
class Drive:
  def __init__(s):s.f={};s.n=0;s.log=[];s.tok=True;s.plein=False;s.up={}
  def route(s,r):
    q=r.request;u=U.urlparse(q.url);P=dict(U.parse_qsl(u.query));H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*','Access-Control-Expose-Headers':'*'}
    if q.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    J=lambda o,c=200,h={}:r.fulfill(status=c,headers={**H,**h,'Content-Type':'application/json'},body=json.dumps(o))
    if not s.tok:return J({'error':{'errors':[{'reason':'authError'}]}},401)
    s.log.append(q.method+' '+u.path)
    fid=re.search(r'/files/([^/?]+)',u.path);fid=fid and fid[1]
    if u.path.endswith('/about'):return J({'user':{'emailAddress':'service@test.fr'},'storageQuota':{'limit':'16106127360','usage':'1073741824'}})
    if fid and fid not in s.f:return J({'error':{'errors':[{'reason':'notFound'}]}},404)
    def pose(meta,b,i=None):
      if s.plein and b is not None:return None
      if not i:s.n+=1;i=f'g{s.n:05d}';s.f[i]={'id':i,'createdTime':f'{s.n:06d}','trashed':False,'appProperties':{},'parents':['root'],'b':b''}
      for k,v in meta.items():s.f[i][k]=v
      if b is not None:s.f[i]['b']=b;s.f[i]['md5Checksum']=hashlib.md5(b).hexdigest()
      return i
    out=lambda i:J({k:v for k,v in s.f[i].items() if k!='b'}) if i else J({'error':{'errors':[{'reason':'storageQuotaExceeded'}]}},403)
    if u.path.startswith('/upload'):
      if P.get('uploadType')=='multipart':
        b=q.post_data_buffer;bd=re.search('boundary=(.+)',q.headers['content-type'])[1].encode();x=b.split(b'--'+bd);m=json.loads(x[1].split(b'\r\n\r\n',1)[1]);c=x[2].split(b'\r\n\r\n',1)[1][:-2];return out(pose(m,c,fid))
      if 'sess' in P:m,i=s.up.pop(P['sess']);return out(pose(m,q.post_data_buffer,i))
      k=str(len(s.log));s.up[k]=(json.loads(q.post_data),fid);return J({},200,{'Location':'https://www.googleapis.com/upload/drive/v3/files?sess='+k})
    if q.method=='POST':return out(pose(json.loads(q.post_data),None))
    if q.method=='PATCH':
      m=json.loads(q.post_data);i=pose(m,None,fid);F=s.f[i]
      if P.get('removeParents'):F['parents']=[x for x in F['parents'] if x not in P['removeParents'].split(',')]
      if P.get('addParents'):F['parents'].append(P['addParents'])
      return out(i)
    if fid:
      if P.get('alt')=='media':return r.fulfill(status=200,headers=H,body=s.f[fid]['b'],content_type='application/octet-stream')
      return out(fid)
    L=[f for f in s.f.values() if not f['trashed']];z=P['q']
    for k,v in re.findall(r"key='(\w+)' and value='(\w+)'",z):L=[f for f in L if f['appProperties'].get(k)==v]
    m=re.search(r"name='((?:\\.|[^'])*)' and '(\w+)' in parents",z)
    if m:L=[f for f in L if f['name']==m[1].replace("\\'","'") and m[2] in f['parents']]
    return J({'files':[{k:v for k,v in f.items() if k!='b'} for f in L]})
  def chemin(s,i):
    f=s.f[i];p=f['parents'][0];return (s.chemin(p) if p in s.f else '')+'/'+f['name']
  def docs(s):return sorted(s.chemin(i) for i,f in s.f.items() if f['appProperties'].get('mt')=='d' and not f['trashed'])
GSI="""window.google={accounts:{oauth2:{hasGrantedAllScopes:()=>true,initTokenClient:c=>({requestAccessToken(){window.demandes=(window.demandes||0)+1;setTimeout(()=>c.callback({access_token:'tok',expires_in:3600,scope:c.scope}),50)}})}}};"""
def brancher(ctx,d):
  ctx.route('https://www.googleapis.com/**',d.route);ctx.route('https://accounts.google.com/**',lambda r:r.fulfill(body=GSI,content_type='text/javascript'))
