import json,os,sys,urllib.error,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh";BUD=12000;INF=10**9
RC=[(i//4,2*(i%4)+((i//4)&1))for i in range(32)]
SQ=[F[c]+str(r+1)for r,c in RC]
def ix(r,c):return r*4+(c-(r&1))//2 if 0<=r<8 and 0<=c<8 and(r+c)%2==0 else -1
DR=(-1,-1,1,1);DC=(-1,1,-1,1);ST=[];JP=[]
for r,c in RC:
 ST.append([ix(r+DR[d],c+DC[d])for d in range(4)]);row=[]
 for d in range(4):
  m,t=ix(r+DR[d],c+DC[d]),ix(r+2*DR[d],c+2*DC[d]);row.append((m,t)if m>=0 and t>=0 else None)
 JP.append(row)
def dr(p,b):return range(4)if p==2 else(2,3)if b else(0,1)
def ps(pos):
 s,sd,h=pos.split();v=[0,0,0,0]
 for i,ch in enumerate(s):
  if ch in"bBwW":v["bBwW".index(ch)]|=1<<i
 return(v[0],v[1],v[2],v[3],sd=="b",int(h))
def bt(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def mp(nb,sq,t,p,b):
 bit,tb=1<<sq,1<<t;i=(1 if p==2 else 0)if b else(3 if p==2 else 2);nb[i]=(nb[i]&~bit)|tb
 if p==1 and((b and t>=28)or(not b and t<4)):
  nb[0 if b else 2]&=~tb;nb[1 if b else 3]|=tb
  return True
 return False
def cap(st,sq,p,b,path,out):
 foe=(st[2]|st[3])if b else(st[0]|st[1]);occ=st[0]|st[1]|st[2]|st[3];fnd=False
 for d in dr(p,b):
  j=JP[sq][d]
  if j is None:continue
  m,t=j
  if(foe>>m)&1 and not(occ>>t)&1:
   fnd=True;nb=list(st[:4]);mb=1<<m;cr=mp(nb,sq,t,p,b);nb[2 if b else 0]&=~mb;nb[3 if b else 1]&=~mb
   if cr:out.append((tuple(path+[t]),tuple(nb)))
   else:cap(tuple(nb)+st[4:],t,p,b,path+[t],out)
 if not fnd and len(path)>1:out.append((tuple(path),tuple(st[:4])))
def gen(st):
 b=st[4];men,kg=(st[0],st[1])if b else(st[2],st[3]);cs=[]
 for s in bt(men):cap(st,s,1,b,[s],cs)
 for s in bt(kg):cap(st,s,2,b,[s],cs)
 if cs:return cs,True
 occ=st[0]|st[1]|st[2]|st[3];mv=[]
 for sq,p in[(s,1)for s in bt(men)]+[(s,2)for s in bt(kg)]:
  for d in dr(p,b):
   t=ST[sq][d]
   if t>=0 and not(occ>>t)&1:
    nb=list(st[:4]);mp(nb,sq,t,p,b);mv.append(((sq,t),tuple(nb)))
 return mv,False
def ap(st,m,ic):n=m[1];return(n[0],n[1],n[2],n[3],not st[4],0 if ic else st[5]+1)
def ev(st):
 sc=0
 for s in bt(st[0]):r,c=RC[s];sc+=100+r*7+(6 if 2<=c<=5 else 0)+(4 if r==0 else 0)
 for s in bt(st[2]):r,c=RC[s];sc-=100+(7-r)*7+(6 if 2<=c<=5 else 0)+(4 if r==7 else 0)
 for s in bt(st[1]):r,c=RC[s];sc+=285+10-abs(2*r-7)-abs(2*c-7)
 for s in bt(st[3]):r,c=RC[s];sc-=285+10-abs(2*r-7)-abs(2*c-7)
 tot=(st[0]|st[1]|st[2]|st[3]).bit_count()
 if tot<24:sc+=sc*(24-tot)//60
 return sc if st[4] else -sc
TT={};ND=0
class X(Exception):pass
def od(mv,ic,tm):return sorted(mv,key=lambda m:-((10**7 if tm==m[0] else 0)+(10**5*(len(m[0])-1)if ic else 0)))
def sr(st,d,a,b,pl):
 global ND;ND+=1
 if ND>BUD:raise X
 if st[5]>=40:return 0
 mv,ic=gen(st)
 if not mv:return-100000+pl
 if d<=0 and(not ic or pl>24):return ev(st)
 k=(st[0],st[1],st[2],st[3],st[4],min(st[5],40));tm=None;e=TT.get(k)
 if e is not None:
  ed,fl,v,tm=e
  if ed>=d:
   if fl==0:return v
   if fl==1:a=max(a,v)
   else:b=min(b,v)
   if a>=b:return v
 nd=d-1 if d>0 else 0;bst,bm=-INF,None;a0=a
 for m in od(mv,ic,tm):
  v=-sr(ap(st,m,ic),nd,-b,-a,pl+1)
  if v>bst:bst,bm=v,m[0]
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,2 if bst<=a0 else 1 if bst>=b else 0,bst,bm);return bst
def ch(pos,legal):
 st=ps(pos);mv,ic=gen(st);bn={"".join(SQ[s]for s in m[0]):m for m in mv};cs=[bn[m]for m in legal if m in bn]
 if not cs:return legal[0]
 if len(cs)==1:return"".join(SQ[s]for s in cs[0][0])
 global ND;ND=0;TT.clear();best=cs[0]
 try:
  for d in range(1,13):
   cur,bv,a=best,-INF,-INF
   for m in od(cs,ic,best[0]):
    v=-sr(ap(st,m,ic),d-1,-INF,-a,1)
    if v>bv:bv,cur=v,m
    if v>a:a=v
   best=cur
 except X:pass
 n="".join(SQ[s]for s in best[0]);return n if n in legal else legal[0]
def po(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+" HTTP "+str(e.code))
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=po("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
