"""R111: true positive-line J enclosure and clipped variational gates.
All 439 p cells; lower and upper q rectangles, endpoint rounding, no randomness.
Integer and exact rational throughout. Tests the envelope, not arithmetic asymptotics.
Run: py -3 -B round97/brainstorm-r111/tools111.py from the project root.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys
proj=Path(__file__).resolve().parents[1]
pins={
    'lead/diagonal.md':'d4bfbb25f28d8c870a6a4d9c2f1d090a6a50942d5b99158e54610dba8dec7777',
    'literature/projection.md':'b609d47375aa5b8b055e4638e8b821c4decaf2bfc036bb011ebcec67dfd3619f',
    'long-divisors/refund65.py':'2b3b2ff84698b8f670b2c11c20ce9bea3636931df6324127c5408ba3d64b0cd2',
    'long-divisors/reclaim52.py':'0375b37812580d3e13c579196e1da397252c13da5c06d36aa0d134e278a61b47',
}
for path,pin in pins.items():
    assert sha256((proj/path).read_bytes()).hexdigest()==pin
sys.path.insert(0,str(proj/'long-divisors'))
from refund65 import curve
from reclaim52 import lg
N=10000; S=10**10; P=10**18
low=[int(x*S) for x in curve()[1][:4800]]+[S]*300
high=[min(x+4,S) for x in low]
A,B=2060,2499
a,b=F(A,N),F(B,N)
D=2*B
assert F(low[2490],S)>F('.55') and F(high[2500],S)<F('.561')
# G concave; therefore G(x)+G(y)<=2 G(.25) here. Width 2(b-x).
assert 4*(F('.561')**2+F('.122')**2)/(F('.249')*F('.5002'))<F('10.6')
assert 4*(a/F('.48'))**2/(F('.2938')*F('.588'))>4
Jlo=Jhi=nlo=nhi=peak=0
for i in range(A,B):
    lo=hi=0
    for j in range(i,D-i):
        l=low[i]+low[j]-high[i+j+2]
        u=high[i+1]+high[j+1]-low[i+j]
        num=2*N*P*(high[i+1]**2+max(abs(l),abs(u))**2)
        den=S*S*j*(N-i-j-2)
        hi+=(num+den-1)//den
        nhi+=1
        if j>=i+1 and i+j+2<=D:
            lo+=2*N*P*(low[i]**2+max(0,l)**2)//(S*S*(j+1)*(N-i-j))
            nlo+=1
    assert 0<=lo<=hi
    peak=max(peak,hi)
    Jlo+=lo*lo//(P*(i+1))
    Jhi+=(hi*hi+P*i-1)//(P*i)
print('grid p, q lower/upper, peak upper x 1e18:',B-A,nlo,nhi,peak)
print('J lower, upper x 1e18:',Jlo,Jhi)
assert (nlo,nhi,peak,Jlo,Jhi)==(192282,193160,285635653939032836,7029083594985471,7114325999055896)
assert F(Jlo,P)>F('.00702908') and F(Jhi,P)<F('.00711433') and F(peak,P)<F('.286')
water=F('.00321'); slope=F('10.6')
assert b-water/slope>F('.249')
assert (F('.075')*12)**2 < 4*a
R=lg(b/a,True)
assert R<F('.19318467')
for c,target in [(F('.000618'),F('.00000198112')),(F('.00061847149'),F('.00000198415'))]:
    baseline=c*c/lg(b/a,False)
    bound=2*water*c-water*water*R+water**3/(3*b*slope)
    assert bound>target>baseline
    print('cap',c,'plain upper, clipped lower x 1e18:',int(baseline*P)+1,int(bound*P))
# Extreme inputs, including both signs, cap saturation and clipping contact.
for i in range(1,101):
    cap=F(i,50)
    for j in range(101):
        y=4*cap*F(j,100)
        z=cap-y
        ep=max(z,0)**2
        em=min(z,F(0))**2
        assert ep+em/F(9)<=cap**2
        assert cap*y/4<=cap**2-ep<=2*cap*y
        k=F(1)
        assert ep-2*k*em/(3*max(k,cap))>=2*k*z-k*k+max(k-cap,0)**2
print('10100 scalar endpoint/stability tests passed; not a prime theorem.')

