import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S="/4//45//56//67//89019:12:;23;/3//</4<=45=>56>?67@A89AB9:BC:;C/;//D/<DE<=EF=>FG>?HI@AIJABJKBCK/C//L/DLMDEMNEFNOFG//HI//IJ//JK//K/"
ST=[tuple(ord(c)-48 for c in S[i*4:i*4+4])for i in range(32)]
CB=(15<<28,15);MA=100000;ND=0;LM=12000;TT={};KI=[0]*802;HI=[0]*2048
class X(Exception):pass
def nm(q):return chr(97+(q%4)*2+q//4%2)+str(q//4+1)
def mk(B,W,K,s,pk):
 fr=pk&31;to=pk>>5&31;cr=pk>>10&1;cp=pk>>11;K2=K&~cp
 if K>>fr&1:K2=K2&~(1<<fr)|(1<<to)
 elif cr:K2|=1<<to
 return((B^1<<fr|1<<to,W&~cp,K2)if s==0 else(B&~cp,W^1<<fr|1<<to,K2))
def jm(q,kg,oc,th,tk,pa,s,ou):
 d0=0 if kg or s==0 else 2;d1=3 if kg else d0+1;f=0
 for d in range(d0,d1+1):
  m=ST[q][d];l=-1 if m<0 else ST[m][d]
  if l<0 or oc>>l&1:continue
  if not th>>m&1:continue
  f=1;z=tk|1<<m
  if not kg and CB[s]>>l&1:ou.append((pa+(l,),z,1))
  else:jm(l,kg,oc&~(1<<m),th&~(1<<m),z,pa+(l,),s,ou)
 if not f and tk:ou.append((pa,tk,0))
def gn(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;jp=[];sp=[];b=us
 while b:
  x=b&-b;q=x.bit_length()-1;b^=x
  jm(q,K>>q&1,oc&~x,th,0,(q,),s,jp)
  kg=K>>q&1;d0=0 if kg or s==0 else 2;d1=3 if kg else d0+1
  for d in range(d0,d1+1):
   t=ST[q][d]
   if t>=0 and not oc>>t&1:sp.append((q|t<<5|(CB[s]>>t&1)<<10,(q,t)))
 if jp:return[(pa[0]|pa[-1]<<5|tk<<11|cr<<10,pa)for pa,tk,cr in jp]
 return sp
def pv(B,W,K,s):
 v=0;mt=0;n=0
 for A,g in((B,1),(W,-1)):
  b=A
  while b:
   x=b&-b;q=x.bit_length()-1;b^=x;n+=1
   r=q//4;f=(q%4)*2+r%2
   if g<0:r=7-r;f=7-f
   if K>>q&1:a=200+2*(min(f,7-f)+min(r,7-r));mt+=200
   else:
    a=100+r*(r+1)//2*(r<7)+3*(2<=r<=5 and 2<=f<=5)+5*(r==0);mt+=100
   v+=g*a
 t=v+mt*(24-n)//100
 return t if s==0 else-t
def sr(B,W,K,s,q,pl,dp,al,be):
 global ND
 ND+=1
 if ND>=LM:raise X
 if q>=40:return 0
 mv=gn(B,W,K,s)
 if not mv:return -MA+pl
 if pl>=400:return 0
 if dp<=0 and not mv[0][0]>>11:return pv(B,W,K,s)+2*len(mv)
 ky=(B,W,K,s,q);e=TT.get(ky);tm=-1
 if e and e[0]>=dp:
  sc=e[2]
  if e[1]==1 or e[1]==2 and sc>=be or e[1]==3 and sc<=al:return sc
  tm=e[3]
 def kk(m):
  pk=m[0];c=pk>>11
  return(100000 if pk==tm else 0)+1000*c.bit_count()+500*(c&K>0)+200*(pk>>10&1)+min(HI[s*1024+(pk&1023)],500)
 mv.sort(key=kk,reverse=True)
 a0=al;bv=-MA-1;bm=mv[0][0]
 for i,(pk,pa) in enumerate(mv):
  cp=pk>>11;B2,W2,K2=mk(B,W,K,s,pk);nq=0 if cp else q+1
  a2=-be if not i else -al-1;b2=-al
  sc=-sr(B2,W2,K2,1-s,nq,pl+1,dp-1,a2,b2)
  if i and al<sc<be:sc=-sr(B2,W2,K2,1-s,nq,pl+1,dp-1,-be,-al)
  if sc>bv:bv=sc;bm=pk
  if sc>al:al=sc
  if al>=be:
   if not cp and not pk>>10&1:
    if KI[pl*2]!=pk:KI[pl*2+1]=KI[pl*2];KI[pl*2]=pk
    HI[s*1024+(pk&1023)]+=dp*dp+1
   break
 if len(TT)>200000:TT.clear()
 if bv<MA-1000 and bv>1000-MA:TT[ky]=(dp,3 if bv<=a0 else 2 if bv>=be else 1,bv,bm)
 return bv
def ch(B,W,K,s,q,bs):
 global ND,LM
 LM=3600+(24-(B|W).bit_count())*275
 mv=gn(B,W,K,s)
 if len(mv)==1:return"".join(nm(x)for x in mv[0][1])
 od=mv;ND=0
 for dp in range(1,13):
  scs=[]
  try:
   al=-MA-1
   for pk,pa in od:
    cp=pk>>11;B2,W2,K2=mk(B,W,K,s,pk)
    sc=-sr(B2,W2,K2,1-s,0 if cp else q+1,bs+1,dp-1,-MA-1,-al)
    scs.append((sc,pk,pa))
    if sc>al:al=sc
  except X:break
  scs.sort(key=lambda t:-t[0]);od=[(p,pa)for _,p,pa in scs];bp=scs[0]
  if scs[0][0]>=MA-200:break
 return"".join(nm(x)for x in bp[2])
def ps(t):
 B=W=K=0
 for i,c in enumerate(t[:32]):
  y=1<<i
  if c in"bB":B|=y
  elif c in"wW":W|=y
  if c in"BW":K|=y
 return B,W,K,0 if t[33]=="b" else 1,int(t[35:])
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception:return{"status":"err","game":b.get("game")}
gc=0
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  if g["game"]!=gc:
   gc=g["game"];TT.clear();HI=[0]*2048
  B,W,K,s,q=ps(g["position"])
  lm=g["legal_moves"]
  if len(lm)==1:m=lm[0]
  else:
   try:m=ch(B,W,K,s,q,g["plies"])
   except Exception:m=lm[0]
  g=post("/move",{"game":g["game"],"move":m})
  if g["status"]=="err":g=post("/move",{"game":g["game"],"move":lm[0]})
