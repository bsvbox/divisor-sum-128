import os,sys
from math import gcd
P=2,3,5,7,11,13,17,19,23,29,31,37
def prime(n):
 for p in P:
  if n%p==0:return n==p
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in P:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 if n%2==0:return 2
 c=1
 while True:
  y=r=q=1;g=1;m=128;x=ys=0
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=m
   r*=2
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
  if g<n:return g
  c+=1
def fac(n,d):
 if n==1:return
 if prime(n):d[n]=d.get(n,0)+1;return
 r=int(n**.5)
 if r*r==n:fac(r,d);fac(r,d);return
 p=rho(n);fac(p,d);fac(n//p,d)
def sigma(n):
 d={}
 for p in P:
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
 fac(n,d);s=1
 for p,e in d.items():s*=(p**(e+1)-1)//(p-1)
 return s
f=os.listdir('/input')[0] if os.path.isdir('/input') and os.listdir('/input') else None
data=open('/input/'+f).read().split() if f else sys.stdin.read().split()
out='\n'.join(str(sigma(int(x))) for x in data[1:1+int(data[0])])
if f:open('/output/'+f[:-3]+'.out','w').write(out+'\n')
else:print(out)
