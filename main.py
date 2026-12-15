import os
from math import gcd,isqrt
P=[]
s=bytearray(b'\1'*1000)
for i in range(2,1000):
 if s[i]:
  P.append(i);s[i*i::i]=b'\0'*len(s[i*i::i])
def prime(n):
 d=n-1;r=(d&-d).bit_length()-1;d>>=r
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if a:
   x=pow(a,d,n)
   if x not in(1,n-1):
    for _ in range(r-1):
     x=x*x%n
     if x==n-1:break
    else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=2;R=q=g=1
  while g==1:
   x=y
   for _ in range(R):y=(y*y+c)%n
   k=0
   while k<R and g==1:
    z=y
    for _ in range(min(128,R-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   R*=2
  if g==n:
   g=1
   while g==1:z=(z*z+c)%n;g=gcd(x-z,n)
   if g==n:c+=1;continue
  return g
def fac(n,f):
 while n>1:
  for p in P:
   if p*p>n:break
   while n%p<1:f[p]=f.get(p,0)+1;n//=p
  else:
   r=isqrt(n)
   if r*r==n:fac(r,f);fac(r,f);return
   if prime(n):f[n]=f.get(n,0)+1;return
   d=rho(n);fac(d,f);n//=d;continue
  if n>1:f[n]=f.get(n,0)+1
  return
def sigma(n):
 f={};fac(n,f);a=1
 for p,e in f.items():a*=sum(p**i for i in range(e+1))
 return a
name=os.listdir('/input')[0]
data=open('/input/'+name,'rb').read().split()
cache={}
out=[]
for b in data[1:]:
 n=int(b)
 if n not in cache:cache[n]=sigma(n)
 out.append(str(cache[n]))
open('/output/'+name.rsplit('.',1)[0]+'.out','w').write('\n'.join(out)+'\n')
