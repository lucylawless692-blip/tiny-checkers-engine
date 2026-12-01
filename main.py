import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 return json.loads(R.urlopen(q).read())
NB=[[]for _ in range(32)]
JP=[[]for _ in range(32)]
NM=[""]*32
for i in range(32):
 r=i>>2;f=2*(i&3)+r%2
 NM[i]="abcdefgh"[f]+str(r+1)
 for x,y in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=f+x,r+y
  if 0<=a<8 and 0<=b<8:
   j=b*4+(a-b%2)//2;NB[i].append((j,y))
   a,b=f+2*x,r+2*y
   if 0<=a<8 and 0<=b<8:JP[i].append((j,b*4+(a-b%2)//2,y))
AV=[8,2,5,9,14,20,27,0]
KV=220
TV=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i>>2;f=2*(i&3)+r%2
 c=6 if 2<=f<=5 and 2<=r<=5 else 0
 k=8 if 2<=f<=5 and 2<=r<=5 else 3
 TV[1][i]=100+AV[r]+c;TV[2][i]=KV+k;TV[3][i]=-100-AV[7-r]-c;TV[4][i]=-KV-k
def E(B):
 s=0;m=0;t=0;o=0
 for i in range(32):
  p=B[i]
  if p:
   s+=TV[p][i];t+=1
   if p==1:
    m+=100
    for j,y in NB[i]:
     if y==1 and not B[j]:o+=1
   elif p==2:
    m+=KV
    for j,y in NB[i]:
     if not B[j]:o+=1
   elif p==3:
    m-=100
    for j,y in NB[i]:
     if y==-1 and not B[j]:o-=1
   else:
    m-=KV
    for j,y in NB[i]:
     if not B[j]:o-=1
 s+=4*o
 if t<24:s+=m*(24-t)//24
 return s
def D(B,i,p,pa,ca,o):
 g=0;c=(p-1)//2;w=1 if c==0 else -1;m=p&1;l=7 if c==0 else 0
 for d,n,y in JP[i]:
  q=B[d]
  if q and (q-1)//2!=c and not B[n] and (not m or y==w):
   g=1;B[i]=0;B[d]=0;B[n]=p
   if m and n>>2==l:o.append((pa+(n,),ca+(d,)))
   else:D(B,n,p,pa+(n,),ca+(d,),o)
   B[i]=p;B[d]=q;B[n]=0
 if not g and ca:o.append((pa,ca))
def G(B,s):
 o=(1,2)if s==0 else(3,4);c=[]
 for i in range(32):
  p=B[i]
  if p in o:D(B,i,p,(i,),(),c)
 if c:return c
 w=1 if s==0 else -1;u=[]
 for i in range(32):
  p=B[i]
  if p in o:
   for j,y in NB[i]:
    if not B[j]and(not p&1 or y==w):u.append(((i,j),()))
 return u
def M(B,v):
 a,c=v;p=B[a[0]];B[a[0]]=0;z=[B[x]for x in c]
 for x in c:B[x]=0
 q=p
 if p==1 and a[-1]>27:q=2
 if p==3 and a[-1]<4:q=4
 B[a[-1]]=q
 return p,z
def Z(B,v,t):
 a,c=v;p,z=t;B[a[-1]]=0;B[a[0]]=p
 for x,y in zip(c,z):B[x]=y
T={};H=[[0]*32 for _ in range(32)];N=[0];BD=[0];RP=[0]
class A(Exception):pass
def S(B,s,d,al,be,nc,pl):
 N[0]+=1
 if N[0]>BD[0]:raise A
 if nc>39:return 0
 v=G(B,s)
 if not v:return pl-100000
 if RP[0]+pl>399:return 0
 cp=bool(v[0][1])
 if d<=0 and not cp:
  e=E(B);return e if s==0 else -e
 k=(bytes(B),s);e=T.get(k);bm=None
 if e:
  bm=e[3]
  if e[0]>=d:
   x=e[1]
   if e[2]==0:return x
   if e[2]==1:al=max(al,x)
   else:be=min(be,x)
   if al>=be:return x
 def ms(m):
  z=100000 if m==bm else 0
  for c in m[1]:z+=200 if B[c]%2==0 else 100
  if m[1]:z+=10*len(m[1])
  else:z+=H[m[0][0]][m[0][-1]]//64
  p=B[m[0][0]]
  if p&1 and m[0][-1]>>2==(7 if p==1 else 0):z+=60
  return z
 v.sort(key=ms,reverse=True)
 a0=al;bs=-10**9;bv=v[0]
 nd=d if len(v)==1 else d-1 if d>0 else 0
 f=1
 for m in v:
  t=M(B,m);w=0 if m[1] else nc+1
  if f:x=-S(B,1-s,nd,-be,-al,w,pl+1);f=0
  else:
   x=-S(B,1-s,nd,-al-1,-al,w,pl+1)
   if al<x<be:x=-S(B,1-s,nd,-be,-al,w,pl+1)
  Z(B,m,t)
  if x>bs:bs=x;bv=m
  if x>al:al=x
  if al>=be:
   if not m[1]:H[m[0][0]][m[0][-1]]+=d*d
   break
 if d>0:T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bv)
 return bs
def C(B,s,nc,pl):
 RP[0]=pl;BD[0]=15000 if pl<80 else 9000 if pl<160 else 4500
 v=G(B,s)
 if len(v)==1:return v[0]
 N[0]=0;bs=v[0];d=1
 try:
  while d<41:
   al=-10**9;bv=-10**9;bm=v[0]
   v.sort(key=lambda m:(m==bs,sum(200 if B[c]%2==0 else 100 for c in m[1])+10*len(m[1])),reverse=True)
   for m in v:
    t=M(B,m)
    x=-S(B,1-s,d-1,-10**9,-al if al>-10**9 else 10**9,0 if m[1] else nc+1,1)
    Z(B,m,t)
    if x>bv:bv=x;bm=m
    if x>al:al=x
   bs=bm;d+=1
 except A:pass
 return bs
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 T.clear()
 for r in H:r[:]=[0]*32
 while g["status"]=="your_move":
  a=g["position"].split()
  B=[".bBwW".index(c)for c in a[0]]
  m=C(B,0 if a[1]=="b" else 1,int(a[2]),g["plies"])
  g=P("/move",{"game":g["game"],"move":"".join(NM[x]for x in m[0])})
