O,W=open,pow
from os import*
from math import*
P=range(2,38)
def mr(n):
 d,s=n-1,0
 while~d&1:d>>=1;s+=1
 for a in P:
  x=W(a,d,n)
  if x in(1,n-1):continue
  for _ in[0]*~-s:
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 if(r:=isqrt(n))*r==n:return r
 c=0
 while 1:
  c+=1;y,r,q,g=2,1,1,1
  while g==1:
   x=y
   for _ in[0]*r:y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in[0]*32:y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=32
   r*=2
  if g==n:
   g,y=1,ys
   while g==1:y=(y*y+c)%n;g=gcd(x-y,n)
  if g<n:return g
def factor(n,d):
 for p in P:
  while n%p<1:d[p]=-~d.get(p,0);n//=p
 if n>1:
  if mr(n):d[n]=-~d.get(n,0)
  else:m=rho(n);factor(m,d);factor(n//m,d)
 return d
makedirs('/output',exist_ok=1);chdir('/input')
ns=[*map(int,O(f:=listdir()[0]).read().split()[1:])]
c={x:prod((p**-~e-1)//(p-1)for p,e in factor(x,{}).items())for x in set(ns)}
O('/output/'+f[:-2]+'out','w').write(''.join(f'{c[x]}\n'for x in ns))
