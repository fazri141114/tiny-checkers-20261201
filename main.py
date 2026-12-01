import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
def q(f,r):return r*4+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
S=[];J=[]
for r in range(8):
 for f in range(8):
  if (f+r)%2:continue
  S.append([q(f+d,r+e)for d,e in((1,1),(-1,1),(1,-1),(-1,-1))])
  J.append([(q(f+2*d,r+2*e),q(f+d,r+e))for d,e in((1,1),(-1,1),(1,-1),(-1,-1))])
def jp(b,s,i,p,c,o):
 a=0
 for d in range(4):
  if abs(b[i])==1 and(d>1)==(s>0):continue
  l,m=J[i][d]
  if l>=0 and b[m]*s<0 and b[l]==0:
   a=1;v=b[m];x=b[i];b[i]=0;b[m]=0;b[l]=x;r=l//4
   if abs(x)==1 and((s>0 and r==7)or(s<0 and r==0)):b[l]=2*s;o.append((p+[l],c+[m]))
   else:jp(b,s,l,p+[l],c+[m],o)
   b[m]=v;b[l]=0;b[i]=x
 if not a and c:o.append((p,c))
def gn(b,s):
 o=[]
 for i,x in enumerate(b):
  if x*s>0:jp(b,s,i,[i],[],o)
 if o:return o
 for i,x in enumerate(b):
  if x*s<=0:continue
  for d in range(4):
   if abs(x)==1 and(d>1)==(s>0):continue
   t=S[i][d]
   if t>=0 and b[t]==0:o.append(([i,t],[]))
 return o
def dm(b,s,m):
 p,c=m;x=b[p[0]];v=[b[y] for y in c];b[p[0]]=0
 for y in c:b[y]=0
 b[p[-1]]=2*s if abs(x)==1 and((s>0 and p[-1]//4==7)or(s<0 and p[-1]//4==0))else x
 return x,v
def um(b,s,m,x,v):
 p,c=m;b[p[-1]]=0
 for y,w in zip(c,v):b[y]=w
 b[p[0]]=x
def ev(b,s):
 t=0
 for i,x in enumerate(b):
  if not x:continue
  r=i//4;f=(i%4)*2+r%2
  if abs(x)==1:
   a=r if x>0 else 7-r;v=100+4*a+(6 if a==0 else 0)+(3 if f in(3,4)else 0)
  else:v=200+(4 if 2<=f<=5 and 2<=r<=5 else 0)
  t+=v if x*s>0 else -v
 return t
T={};K={};N=0;B=20000
class A(Exception):pass
def sc(b,s,d,a,be):
 global N;N+=1
 if N>B:raise A
 k=(tuple(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(b,s)
 if not ms:return -9999
 if d<=0:
  v=ev(b,s)
  if v>=be:return v
  if v>a:a=v
  ms=[m for m in ms if m[1]]
  if not ms:return v
 ms.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4 if s>0 else 7-m[0][-1]//4)))
 if K.get(d)in ms:ms.remove(K[d]);ms.insert(0,K[d])
 if e and e[3]in ms:ms.remove(e[3]);ms.insert(0,e[3])
 a0=a;bv=-99999;bm=ms[0]
 for j,m in enumerate(ms):
  x,v=dm(b,s,m)
  w=-sc(b,-s,d-1,-be,-a)if j==0 else -sc(b,-s,d-1,-a-1,-a)
  if j and a<w<be:w=-sc(b,-s,d-1,-be,-a)
  um(b,s,m,x,v)
  if w>bv:bv=w;bm=m
  if w>a:a=w
  if a>=be:K[d]=m;T[k]=(d,bv,1,bm);return bv
 T[k]=(d,bv,2 if bv<=a0 else 0,bm)
 return bv
def rt(b,s,ms):
 global N;N=0
 if len(T)>30000:T.clear()
 ms.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4 if s>0 else 7-m[0][-1]//4)))
 bm=ms[0];bv=-99999
 for d in range(2,10):
  try:
   w=-99999;z=ms[0]
   for m in ms:
    x,v=dm(b,s,m);u=-sc(b,-s,d-1,-99999,-w);um(b,s,m,x,v)
    if u>w:w=u;z=m
   bm,bv=z,w;ms.remove(bm);ms.insert(0,bm)
  except A:break
 return bm
def ps(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as z:return json.load(z)
 except Exception as e:sys.exit(p+":"+str(e))
def nm(m):return "".join(F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in m[0])
def ch(g):
 p=g["position"].split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 s=1 if p[1]=="b" else -1
 ms=gn(b,s)
 if not ms:return g["legal_moves"][0]
 if len(ms)==1:return nm(ms[0])
 m=nm(rt(b,s,ms))
 return m if m in g["legal_moves"]else g["legal_moves"][0]
while 1:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=ps("/move",{"game":g["game"],"move":ch(g)})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
