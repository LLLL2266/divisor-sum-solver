import os,glob
from math import isqrt,gcd
P=(2,3,5,7,11,13,17,19,23,29,31,37)
def mr(n):
 if n<2:return 0
 for p in P:
  if n%p==0:return n==p
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in P:
  if a>=n:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=pow(x,2,n)
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 if n%2==0:return 2
 if mr(n):return n
 for c in range(1,100):
  y=2;r=1;m=128;g=1;q=1;ys=y;x=y
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=gcd(q,n);k+=m
   r*=2
  if g==n:
   g=1;y=ys
   while g==1:y=(y*y+c)%n;g=gcd(abs(x-y),n)
  if 1<g<n:return g
 return n
def factor(n,f=None):
 if f is None:f={}
 if n<2:return f
 for p in P:
  while n%p==0:f[p]=f.get(p,0)+1;n//=p
 if n==1:return f
 if mr(n):f[n]=f.get(n,0)+1;return f
 r=isqrt(n)
 if r*r==n:factor(r,f);factor(r,f);return f
 d=rho(n);factor(d,f);factor(n//d,f)
 return f
if fs:=glob.glob("/input/*"):
 ip=fs[0];od="/output";os.makedirs(od,exist_ok=True)
 op=os.path.join(od,os.path.splitext(os.path.basename(ip))[0]+".out")
 t=open(ip).read().split()
 res=[];cache={}
 for l in t[1:1+int(t[0])]:
  x=int(l)
  if x in cache:res.append(cache[x]);continue
  s=1
  for p,e in factor(x).items():s*=(pow(p,e+1)-1)//(p-1)
  cache[x]=rs=str(s);res.append(rs)
 open(op,"w").write("\n".join(res)+"\n")
