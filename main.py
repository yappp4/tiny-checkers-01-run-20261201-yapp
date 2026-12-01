import json,os,urllib.request as w
E=os.environ["MAKEFUN_ENV_URL"]
def S(y,x):return 4*y+(x-(y&1))//2
A=[[]for _ in range(32)];C=[[]for _ in range(32)]
for q in range(32):
 y=q>>2;x=(q&3)*2+(y&1)
 for dy,dx in((1,1),(1,-1),(-1,1),(-1,-1)):
  y2,x2=y+dy,x+dx
  if 0<=y2<8 and 0<=x2<8:
   t=S(y2,x2);A[q].append((t,dy))
   y3,x3=y+2*dy,x+2*dx
   if 0<=y3<8 and 0<=x3<8:C[q].append((S(y3,x3),t,dy))
def jp(b,q,p,sd,pa):
 r=[]
 for t,m,dy in C[q]:
  v=b[m]
  if b[t]==0 and v and (sd>0)==(v>2) and (p%2==0 or dy==sd):
   b[m]=0;b[q]=0;b[t]=p
   if p%2==1 and (t>>2)==(sd+1)*7//2:r.append(pa+(t,))
   else:r+=jp(b,t,p,sd,pa+(t,))
   b[t]=0;b[q]=p;b[m]=v
 if not r and len(pa)>1:r.append(pa)
 return r
def mv(b,sd):
 o=[q for q,p in enumerate(b) if p and (sd>0)==(p<3)];r=[]
 for q in o:r+=jp(b,q,b[q],sd,(q,))
 if r:return r
 for q in o:
  p=b[q]
  for t,dy in A[q]:
   if b[t]==0 and (p%2==0 or dy==sd):r.append((q,t))
 return r
def do(b,m,sd):
 p=b[m[0]];b[m[0]]=0;cp=[];o=p
 for a,c in zip(m,m[1:]):
  if abs(c-a)>5:
   q=(a+c)//2+((a>>2)&1);cp.append((q,b[q]));b[q]=0
 if p%2==1 and (m[-1]>>2)==(sd+1)*7//2:p+=1
 b[m[-1]]=p
 return cp,o
def un(b,m,cp,p):
 b[m[-1]]=0
 for q,v in cp:b[q]=v
 b[m[0]]=p
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:
   y=i>>2;x=(i&3)*2+(y&1);a=(y,7-y)[p>2]
   v=100+a*6+(2<=x<=5)*4+(a==0)*5 if p%2 else 173-abs(y*2-7)
   s+=v if p<3 else -v
 return s
TT={};N=0;INF=100000;KL=[0]*128;HS=[0]*1024
class BO(Exception):pass
def od(b,ms,sd,tm,pl):
 def sc(m):
  v=10000 if m==tm else 0
  p=b[m[0]];z=m[0]*32+m[-1]
  v+=400*(z==KL[pl*2] or z==KL[pl*2+1])+min(HS[z]//32,400)
  for a,c in zip(m,m[1:]):
   if abs(c-a)>5:
    q=b[(a+c)//2+((a>>2)&1)];v+=1100+(q%2==0)*200-(p%2==0)*8
  if p%2==1 and (m[-1]>>2)==(sd+1)*7//2:v+=50
  return -v
 return sorted(ms,key=sc)
def qz(b,sd,al,be,qd,pl):
 global N;N+=1
 if N>24000:raise BO
 st=ev(b)*sd
 if st>=be:return be
 if st>al:al=st
 if qd>=10:return al
 ms=mv(b,sd)
 if not ms:return -INF+pl
 if abs(ms[0][1]-ms[0][0])<6:return al
 for m in od(b,ms,sd,None,pl):
  cp,p=do(b,m,sd)
  try:v=-qz(b,-sd,-be,-al,qd+1,pl+1)
  finally:un(b,m,cp,p)
  if v>=be:return be
  if v>al:al=v
 return al
def ab(b,sd,d,al,be,pl):
 global N;N+=1
 if N>24000:raise BO
 k=(bytes(b),sd);e=TT.get(k)
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 if d<=0:return qz(b,sd,al,be,0,pl)
 ms=mv(b,sd)
 if not ms:return -INF+pl
 a0=al;bm=None;bv=-INF
 for m in od(b,ms,sd,e[3] if e else None,pl):
  cp,p=do(b,m,sd)
  try:v=-ab(b,-sd,d-1,-be,-al,pl+1)
  finally:un(b,m,cp,p)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:
   z=m[0]*32+m[-1]
   if not cp:
    KL[pl*2+1]=KL[pl*2];KL[pl*2]=z;HS[z]+=d*d
   break
 fl=(bv>=be)+2*(bv<=a0)
 if len(TT)>300000:TT.clear()
 TT[k]=(d,bv,fl,bm)
 return bv
def pick(b,sd,lg):
 global N
 if len(lg)==1:return lg[0]
 n=32-b.count(0)
 D=8 if n>=14 else 10 if n>=8 else 12
 bs=lg[0];N=0
 for d in range(1,D+1):
  try:
   al=-INF;bb=None
   for m in od(b,lg,sd,bs,0):
    cp,p=do(b,m,sd)
    try:v=-ab(b,-sd,d-1,-INF,-al,1)
    finally:un(b,m,cp,p)
    if v>al:al=v;bb=m
   if bb is not None:bs=bb
  except BO:break
 return bs
def rq(p,b):
 q=w.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with w.urlopen(q) as r:return json.load(r)
 except Exception:return None
def ms(m):return "".join("abcdefgh"[(s&3)*2+((s>>2)&1)]+str((s>>2)+1) for s in m)
def mp(s):return tuple(S(int(r)-1,ord(f)-97) for f,r in zip(s[::2],s[1::2]))
while True:
 g=rq("/game",{})
 if g is None:continue
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=[".bBwW".index(c) for c in g["position"][:32]];sd=2*(g["colour"]=="black")-1
  lg=[mp(m) for m in g["legal_moves"]]
  ch=pick(b,sd,lg)
  g2=rq("/move",{"game":g["game"],"move":ms(ch)})
  if g2 is None:g2=rq("/move",{"game":g["game"],"move":ms(lg[0])}) or rq("/resign",{"game":g["game"]})
  g=g2 or rq("/game",{})
