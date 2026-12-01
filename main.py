import json,os,sys,urllib.request
E=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
def P(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(r)as x:return json.load(x)
N=[];J=[]
for i in range(32):
 y=i//4;x=(i%4)*2+(y&1);n=[];j=[]
 for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)):
  a=x+dx;b=y+dy
  if 0<=a<8 and 0<=b<8:
   k=b*4+(a-(b&1))//2;n.append((k,dy))
   c=x+2*dx;d=y+2*dy
   if 0<=c<8 and 0<=d<8:j.append((k,d*4+(c-(d&1))//2,dy))
 N.append(tuple(n));J.append(tuple(j))
def nm(i):
 y=i//4;return chr(97+(i%4)*2+(y&1))+str(y+1)
def V(B):
 s=0;n=0
 for i,v in enumerate(B):
  if v:
   n+=1;y=i//4;x=(i%4)*2+(y&1)
   if abs(v)==1:a=100+(y*8 if v>0 else (7-y)*8)+(4 if 2<=x<=5 else 0)
   else:a=260+(3 if 2<=x<=5 else 0)
   s+=a if v>0 else -a
 return s+s*(24-n)//24
def _j(B,p,v,ph,C,s):
 e=0
 for m,l,dy in J[p]:
  if B[m]*s<0 and B[l]==0 and(abs(v)==2 or dy*s>0):
   y=l//4
   if abs(v)==1 and((s>0 and y==7)or(s<0 and y==0)):C.append(ph+(l,));e=1;continue
   q=B[m];B[p]=0;B[m]=0;B[l]=v
   if not _j(B,l,v,ph+(l,),C,s):C.append(ph+(l,))
   B[p]=v;B[m]=q;B[l]=0;e=1
 return e
def G(B,s):
 C=[]
 for i,v in enumerate(B):
  if v*s>0:_j(B,i,v,(i,),C,s)
 if C:return C
 M=[]
 for i,v in enumerate(B):
  if v*s>0:
   for k,dy in N[i]:
    if B[k]==0 and(abs(v)==2 or dy*s>0):M.append((i,k))
 return M
def mid(a,b):
 ya=a//4;yb=b//4;xa=(a%4)*2+(ya&1);xb=(b%4)*2+(yb&1);my=(ya+yb)//2;mx=(xa+xb)//2;return my*4+(mx-(my&1))//2
TT={};CNT=[0];LIM=12000;R={}
class A(Exception):pass
def S(B,s,d,a,b,pl):
 CNT[0]+=1
 if CNT[0]>LIM:raise A
 ms=G(B,s)
 if not ms:return -10000+pl
 if d<=0:
  ms=[m for m in ms if abs(m[1]//4-m[0]//4)==2]
  if not ms:return s*V(B)
 key=(tuple(B),s,d);t=TT.get(key)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]<=a:return t[1]
  if t[2]==2 and t[1]>=b:return t[1]
 def sc(m):
  c=0
  for x,y in zip(m,m[1:]):
   if abs(x//4-y//4)==2:c+=abs(B[mid(x,y)])
  return c*10+(1 if abs(B[m[0]])==1 and((s>0 and m[-1]//4==7)or(s<0 and m[-1]//4==0))else 0)
 ms.sort(key=sc,reverse=True)
 if t:
  bm=t[3]
  if bm in ms:ms.remove(bm);ms.insert(0,bm)
 be=-99999;bm=ms[0];al=a
 for m in ms:
  v=B[m[0]];cs=[]
  B[m[0]]=0
  for x,y in zip(m,m[1:]):
   if abs(x//4-y//4)==2:q=mid(x,y);cs.append((q,B[q]));B[q]=0
  f=m[-1]//4
  B[m[-1]]=2*s if abs(v)==1 and((s>0 and f==7)or(s<0 and f==0))else v
  try:z=-S(B,-s,d-1,-b,-al,pl+1)
  finally:
   B[m[-1]]=0
   for q,w in cs:B[q]=w
   B[m[0]]=v
  if z>be:be=z;bm=m
  if be>al:al=be
  if al>=b:break
 TT[key]=(d,be,1 if be<=a else 2 if be>=b else 0,bm)
 return be
def choose(B,s):
 ms=G(B,s)
 if len(ms)==1:return ms[0]
 CNT[0]=0;best=ms[0]
 for d in(2,4,6,8,10):
  ms.sort(key=lambda m:-R.get(m,-9999))
  try:
   al=-99999
   for m in ms:
    v=B[m[0]];cs=[];B[m[0]]=0
    for x,y in zip(m,m[1:]):
     if abs(x//4-y//4)==2:q=mid(x,y);cs.append((q,B[q]));B[q]=0
    f=m[-1]//4;B[m[-1]]=2*s if abs(v)==1 and((s>0 and f==7)or(s<0 and f==0))else v
    try:z=-S(B,-s,d-1,-99999,-al,1)
    finally:
     B[m[-1]]=0
     for q,w in cs:B[q]=w
     B[m[0]]=v
    R[m]=z
    if z>al:al=z;best=m
  except A:break
 return best
M={'b':1,'B':2,'w':-1,'W':-2,'.':0}
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  pos=g['position'].split();B=[M[c]for c in pos[0]];s=1 if pos[1]=='b' else -1
  mv=choose(B,s);mv=''.join(nm(i)for i in mv)
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
