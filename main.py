import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q)as r:return json.load(r)
ST=[];JP=[];MP=[];KP=[];AD=[0,0,2,4,7,11,16,0]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  ST.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else -1)
  c,d=a+dr,b+df
  JP.append(c*4+(d>>1)if 0<=c<8 and 0<=d<8 else -1)
 v=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7)else 0)
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 MP.append(v);KP.append(3*min(f,7-f)+min(r,7-r)-6)
def gen(B,W,K,sd):
 us=B if sd==0 else W;tm=W if sd==0 else B;oc=B|W;out=[];m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;kg=(K>>s)&1;ds=range(4)if kg else(0,1)if sd==0 else(2,3)
  st=[(s,oc&~l,tm,0,(s,))]
  while st:
   cur,o,t,cp,pa=st.pop();any=0
   for d in ds:
    ln=JP[cur*4+d]
    if ln<0 or o>>ln&1:continue
    md=ST[cur*4+d]
    if t>>md&1:
     any=1;nc=cp|1<<md
     if not kg and(ln if sd==0 else 31-ln)>=28:out.append((s,ln,nc,1,pa+(ln,)))
     else:st.append((ln,o&~(1<<md),t&~(1<<md),nc,pa+(ln,)))
   if not any and cp:out.append((s,cur,cp,0,pa))
 if out:return out
 m=us
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;kg=(K>>s)&1;ds=range(4)if kg else(0,1)if sd==0 else(2,3)
  for d in ds:
   to=ST[s*4+d]
   if to>=0 and not oc>>to&1:out.append((s,to,0,1 if not kg and(to if sd==0 else 31-to)>=28 else 0,(s,to)))
 return out
UD=[]
def do(G,mv):
 frm,to,cp,cr,pa=mv;B,W,K,sd,q=G;UD.append((B,W,K,q));kg=(K>>frm)&1
 if sd==0:G[0]=B^(1<<frm)|(1<<to);G[1]=W&~cp
 else:G[1]=W^(1<<frm)|(1<<to);G[0]=B&~cp
 k=K&~cp
 if kg:k^=(1<<frm)|(1<<to)
 elif cr:k|=1<<to
 G[2]=k;G[3]=sd^1;G[4]=0 if cp else q+1
def un(G):
 B,W,K,q=UD.pop();G[0]=B;G[1]=W;G[2]=K;G[3]^=1;G[4]=q
def ev(G):
 B,W,K,sd,q=G;mt=0;ps=0;pc=0
 for m,sg in((B,1),(W,-1)):
  while m:
   l=m&-m;s=l.bit_length()-1;m^=l;pc+=1;j=s if sg>0 else 31-s
   if K>>s&1:mt+=sg*130;ps+=sg*KP[j]
   else:mt+=sg*100;ps+=sg*MP[j]
 v=mt+ps+int(mt*(24-pc)/96)
 return v if sd==0 else -v
MATE=100000;CAP=8000;TT={};ND=[0];AB=[0]
def sr(G,d,a,b,ply):
 ND[0]+=1
 if AB[0]or ND[0]>CAP:AB[0]=1;return 0
 if G[4]>=40:return 0
 ms=gen(G[0],G[1],G[2],G[3])
 if not ms:return -MATE+ply
 cap=ms[0][2]!=0
 if d<=0 and not cap:return ev(G)
 if d<0:d=0
 key=tuple(G);e=TT.get(key);ttm=None
 if e:
  if e[0]>=d:
   v=e[1];v=v-ply if v>MATE-128 else v+ply if v<-MATE+128 else v
   if e[2]==0 or(e[2]==1 and v>=b)or(e[2]==2 and v<=a):return v
  ttm=e[3]
 if cap:ms.sort(key=lambda mv:-mv[2].bit_count())
 elif ttm:
  for i,mv in enumerate(ms):
   if mv[:4]==ttm:ms.insert(0,ms.pop(i));break
 a0=a;best=-MATE-1;bm=ms[0]
 for mv in ms:
  do(G,mv);s=-sr(G,d-1,-b,-a,ply+1);un(G)
  if AB[0]:return 0
  if s>best:best=s;bm=mv
  if s>a:a=s
  if a>=b:break
 fl=2 if best<=a0 else 1 if best>=b else 0
 TT[key]=(d,best+ply if best>MATE-128 else best-ply if best<-MATE+128 else best,fl,bm[:4])
 return best
def txt(pa):return "".join("abcdefgh"[((s&3)<<1)|(s>>2&1)]+str((s>>2)+1)for s in pa)
def choose(pos,legal,nm):
 global CAP
 CAP=8000 if nm<20 else 6000 if nm<50 else 4000
 f=pos.split();B=W=K=0
 for i,ch in enumerate(f[0]):
  if ch in"bB":B|=1<<i
  if ch in"wW":W|=1<<i
  if ch in"BW":K|=1<<i
 G=[B,W,K,0 if f[1]=="b"else 1,int(f[2])];ms=gen(B,W,K,G[3])
 if len(ms)==1:return txt(ms[0][4])
 TT.clear();ND[0]=0;best=ms[0];order=ms
 for d in range(1,64):
  AB[0]=0;a=-MATE-1;sc=[]
  for mv in order:
   do(G,mv);s=-sr(G,d-1,-MATE-1,-a,1);un(G)
   if AB[0]:break
   sc.append((s,mv))
   if s>a:a=s
  if AB[0]or not sc:break
  sc.sort(key=lambda x:-x[0]);best=sc[0][1];order=[m for _,m in sc]
  if a>=MATE-128:break
 t=txt(best[4])
 if t in legal:return t
 for mv in order:
  t=txt(mv[4])
  if t in legal:return t
 return legal[0]
nm=0;cg=0
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 if g["game"]!=cg:cg=g["game"];nm=0
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],nm)});nm+=1
