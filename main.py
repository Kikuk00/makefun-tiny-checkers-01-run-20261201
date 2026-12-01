import os,json,urllib.request
NB=[tuple(-1 if a<0 or a>7 or b<0 or b>7 else a*4+(b-(a&1))//2 for a,b in((r+1,c-1),(r+1,c+1),(r-1,c-1),(r-1,c+1)))for r in range(8)for k in range(4)for c in(2*k+(r&1),)]
DD=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
def caps(b,s,i,p,path,took,out):
 nxt=[]
 for d in DD[p+2]:
  j=NB[i][d]
  if j>=0 and b[j]*s<0:
   l=NB[j][d]
   if l>=0 and not b[l]:nxt.append((d,j,l))
 if not nxt:
  if took:out.append((tuple(path),tuple(took)))
  return
 for d,j,l in nxt:
  x=b[j];b[j]=0;b[i]=0;b[l]=p
  if abs(p)==1 and(l//4==7 if s>0 else l//4==0):out.append((tuple(path+[l]),tuple(took+[j])))
  else:caps(b,s,l,p,path+[l],took+[j],out)
  b[j]=x;b[i]=p;b[l]=0
def gen(b,s):
 o=[];t=[]
 for i,p in enumerate(b):
  if p*s>0:
   caps(b,s,i,p,[i],[],o)
   for d in DD[p+2]:
    j=NB[i][d]
    if j>=0 and not b[j]:t.append(((i,j),()))
 return o or t
def stepok(b,s):
 for i,p in enumerate(b):
  if p*s>0:
   for d in DD[p+2]:
    j=NB[i][d]
    if j>=0 and not b[j]:return 1
 return 0
def make(b,s,m):
 t,q=m;p=b[t[0]];v=[b[x] for x in q];b[t[0]]=0
 for x in q:b[x]=0
 b[t[-1]]=2*s if abs(p)==1 and(t[-1]//4==7 if s>0 else t[-1]//4==0)else p
 return p,v
def takeback(b,s,m,z):
 t,q=m;p,v=z;b[t[-1]]=0;b[t[0]]=p
 for x,w in zip(q,v):b[x]=w
def name(i):return chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
PM=tuple(100+8*(i//4)+(4 if i%4 in(1,2)else 0)for i in range(32))
PK=tuple(175-int(c)for c in"75465346532431243124532453467546")
def score(b):
 s=n=0
 for i,p in enumerate(b):
  if p==1:s+=PM[i];n+=1
  elif p==2:s+=PK[i];n+=1
  elif p==-1:s-=PM[31-i];n+=1
  elif p==-2:s-=PK[31-i];n+=1
 return s*(56-n)//32
TT={};KL=[[0,0]for _ in range(64)];HS=[0]*1024;ND=0;LIM=12000
AB=Exception
def order(ms,b,s,tt,y):
 def key(m):
  v=HS[m[0][0]*32+m[0][-1]]+len(m[1])*1000
  if m==tt:v+=10000
  elif m==KL[y][0] or m==KL[y][1]:v+=400
  if abs(b[m[0][0]])==1 and(m[0][-1]//4==7 if s>0 else m[0][-1]//4==0):v+=60
  return v
 if len(ms)>1:ms.sort(key=key,reverse=True)
def quies(b,s,a,e,y):
 global ND;ND+=1
 if ND>LIM:raise AB
 if y>40:return s*score(b)
 t=s*score(b)
 if t>=e:return e
 if t>a:a=t
 c=[]
 for i,p in enumerate(b):
  if p*s>0:caps(b,s,i,p,[i],[],c)
 if not c:return -100000+y if not stepok(b,s) else a
 order(c,b,s,None,y)
 for m in c:
  z=make(b,s,m)
  try:v=-quies(b,-s,-e,-a,y+1)
  finally:takeback(b,s,m,z)
  if v>a:a=v
  if a>=e:break
 return a
def search(b,s,d,a,e,y):
 global ND;ND+=1
 if ND>LIM:raise AB
 if d<=0:return quies(b,s,a,e,y)
 k=(tuple(b),s);w=TT.get(k);tt=None
 if w and w[0]>=d:
  v,fl,tt=w[1:]
  if fl==0:return v
  if fl==1 and v>=e:return v
  if fl==-1 and v<=a:return v
  if fl==1 and v>a:a=v
  if fl==-1 and v<e:e=v
 ms=gen(b,s)
 if not ms:return -100000+y
 order(ms,b,s,tt,y)
 best=-10**9;bm=None;fl=-1
 for m in ms:
  z=make(b,s,m)
  try:v=-search(b,-s,d-1,-e,-a,y+1)
  finally:takeback(b,s,m,z)
  if v>best:best,bm=v,m
  if v>a:a=v;fl=0
  if a>=e:
   if not m[1]:
    if KL[y][0]!=m:KL[y][1]=KL[y][0];KL[y][0]=m
    HS[m[0][0]*32+m[0][-1]]+=d*d
   fl=1;break
 TT[k]=(d,best,fl,bm)
 if len(TT)>99999:TT.clear()
 return best
def choose(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 best=ms[0];order(ms,b,s,None,0)
 global ND
 for d in range(1,13):
  ND=0
  try:
   a=-10**9;w=None
   for m in ms:
    z=make(b,s,m)
    try:v=-search(b,-s,d-1,-10**9,-a,1)
    finally:takeback(b,s,m,z)
    if v>a:a,w=v,m
   best=w;ms.remove(w);ms.insert(0,w)
  except AB:break
 return best
E=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,d):
 q=urllib.request.Request(E+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as x:return json.load(x)
def run():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   o,t,_=g['position'].split()
   b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in o]
   s=1 if t=='b' else -1
   m=choose(b,s);mv=''.join(name(i)for i in m[0])
   lm=g.get('legal_moves') or []
   if lm and mv not in lm:mv=lm[0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':run()
