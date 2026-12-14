"""Local static audit of immutable Git objects with Git. No Lean execution.
Required argv[1] is a path to an existing git tree clone containing the commit."""
from pathlib import Path
import subprocess,re,sys,hashlib
from fractions import Fraction as F
from math import isqrt
assert __debug__
if len(sys.argv)!=2: raise SystemExit('Usage: lean_triangle_source.py PATH_TO_GIT_CLONE')
G=Path(sys.argv[1])
pin='b7915e0f7172b5a939700f953cc5a8b577d6841e'
f='lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss'
def git(*argv):
    return subprocess.check_output(['git','--no-lazy-fetch','-C',str(G),*argv])
assert git('rev-parse',pin+':'+f).strip()==b'8fd48b0bf94d046f7e7da03e42277389f4a714d9'
raw=git('show',pin+':'+f+'.lean')
assert hashlib.sha256(raw).hexdigest()=='913ab5a2de86642f9aa9c905bc98d0e22e91e2de9277292e0a63fe7b1f81569b'
assert 'p+2 = r*s*t ∧ U^2 ≤ r^7 ∧ r*s^2 < U' in raw.decode()
def read(fn):
    return git('show',pin+':'+f+'/'+fn+'.lean').decode('utf8')
ver=read('PriceVerified')
rows=[re.sub(r'\s','',s) for s in re.findall(r'⟨([0-9, ]+)⟩',read('RowData'))]
ids=list(map(int,re.findall(r'Invoice\.cons paid(\d+) ',ver)))
assert ids==list(range(len(rows))) and len(rows)==159
paid={}
for j in range(40):
    body=read(f'PriceCheck{j:02}')
    for i,row,z in re.findall(r'^theorem paid(\d+) : Paid ⟨([0-9, ]+)⟩ (\d+) :=',body,re.M):
        k=int(i);assert k not in paid and rows[k]==re.sub(r'\s','',row)
        paid[k]=int(z)
assert sorted(paid)==ids
inv=sum(paid.values())
assert inv==834950718925554<int(835*10**12)
assert 'Invoice uRows '+str(inv) in ver
assert 'def whole : ℕ := 1000000000000000000' in read('PriceEngine')
charge=F(835,10**6)+F(30,8*10**6)+F(1,10**6)
assert charge<=F(84,100000)
upper=F(3200004,10**6)*F(46611,10**6)+F(841,10**6-1)
assert upper<F(3,20)
print('entry sha256, invoice, example, upper',hashlib.sha256(raw).hexdigest(),inv,paid[0],upper,float(upper))
# Exercise the actual U,Y, strict inequalities and boundary gap on a real dyad.
X=2**21
U=2*X;Y=X-2
pr=bytearray(b'\x01')*(U+3);pr[0]=pr[1]=0
for p in range(2,isqrt(U+2)+1):
    if pr[p]:
        pr[p*p::p]=bytes((U+2-p*p)//p+1)
counts=[0,0,0];first=[None]*3
for r in range(2,1+isqrt(U)):
    if r**3>=U:break
    if not pr[r] or r**1000<=X**279:continue
    for s in range(r+1,1+isqrt(U//r)):
        if not pr[s]:continue
        for t in range(max(s+1,X//(r*s)+1),U//(r*s)+1):
            n=r*s*t;p=n-2
            if not(pr[t] and pr[p]):continue
            assert X<n<=2*X and Y<p<=U and r*s*s<U and p+2==n
            k=2 if r**7>=U*U else (1 if r**7>X*X else 0)
            counts[k]+=1
            if first[k] is None:first[k]=(p,r,s,t)
print('true triples r: (.279,2/7], transition, Lean',counts,first)
assert counts[1] and counts[2]
