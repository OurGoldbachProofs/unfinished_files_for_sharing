"""Independent compact 8-factor ordinary credit. Fractions, no L48 grids."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, lcm
from hashlib import sha256
from pathlib import Path
from collections import Counter
import runpy
A,D,u,v=map(F,('.125','.25','2.245','1.728'))
C0=u*A+v*(D-A)
n=8
K=F(324331,100000)
DOMAINS=list(zip(map(F,('.123','.120','.112','.107','.102')),
                 map(F,('.139','.160','.144','.149','.149'))))
def rational_profile():
    p=Path(__file__).resolve().parent.parent/'brainstorm-r111'/'recompute111.py'
    assert sha256(p.read_bytes()).hexdigest()=='9d92c619020cf7fc31cbd2313559a6c06b16c15a771937f41da964a3885ef072'
    d=runpy.run_path(str(p))
    G=d['Profile'](d['masses']())
    unit=d['Z']
    def band(x):
        if x>=F('.48'):return F(0),F(0)
        w=G.at(1000)
        assert (x*1000).denominator==1 and 0<=x<F('.48')
        a,b=w(int(x*1000))
        return F(unit-b,unit),F(unit-a,unit)
    # endpoint calls reusable
    from functools import lru_cache
    return lru_cache(None)(band)
def plus(v):return max(v,0)
def rounded(x,up,s=24):
    z=x*10**s
    k=-(-z.numerator//z.denominator) if up else z.numerator//z.denominator
    return ('-' if k<0 else '')+str(abs(k)//10**s)+'.'+str(abs(k)%10**s).zfill(s)
def Rband(x,profile):
    c=Counter({F(0):1})
    for j in range(1,5):
        for a in combinations(x,j):c[sum(a)]+=(-1)**j
    lo=hi=1
    for t,w in c.items():
        if t==0:continue  # f(0)=1 exactly
        a,b=profile(t)
        lo+=w*(a if w>=0 else b)
        hi+=w*(b if w>=0 else a)
    return lo,hi
rates=((F('.125'),F('.15'),F('.098')),(F('.15'),F('.175'),F('.289')),
       (F('.175'),F('.2'),F('.621')),(F('.2'),F('.225'),F('.395')),
       (F('.225'),F('.25'),F('.893')))
def QplusZUpper(x,lo,hi):
    a=max([F(0)]+[rate for l,r,rate in rates if r>=lo and l<=hi])
    t1=sum(plus(A-z) for z in x)
    t2=sum(plus(D-y-z) for y,z in combinations(x,2))
    coeff=F(0) if lo>=F('.123') else F(7,2)-(u-v)
    assert coeff>=0 and 3*lo>D and hi<D and lo>F(1,16)
    return C0-v+a+v*t2+coeff*t1
def domain(d,b,profile):
    m=F(1,n)
    assert d<m<b
    for j,L,U in [(1,F(0),F('.2057')-F(1,10**12)),(3,F('.3048'),F('.48')-F(1,10**12))]:
        a=max(j*d,1-(n-j)*b);z=min(j*b,1-(n-j)*d)
        assert L<=a and z<=U
    assert 5*d>=F('.48')
    E=1-n*d
    hz=b-d
    high=int(E//hz)
    res=E-high*hz
    vertices=[b]*high+([d+res] if res else [])
    vertices+=[d]*(n-len(vertices))
    assert sum(vertices)==1
    rl=Rband([m]*n,profile)[0]
    ru=Rband(vertices,profile)[1]
    qo=QplusZUpper(vertices,d,b)
    assert rl<=ru
    h=min(max(0,rl,-ru),max(0,-qo))
    volume=sum((-1)**j*comb(n,j)*plus(E-j*hz)**(n-1) for j in range(n+1))
    volume/=factorial(n-1)*factorial(n)
    assert volume>0
    mass=n**n*volume
    credit=K*h*h*mass
    print('domain',d,b,'vertex',[str(z) for z in vertices])
    print('  R enclosure',rounded(rl,False),rounded(ru,True),'Q+Z up',rounded(qo,True),
          '|amplitude| down',rounded(F(h),False),
          'ordinary mass down',rounded(mass,False),'K-credit down',rounded(credit,False))
    return credit
def parent(ref):
    u0=(F('4.753045909558'),F('4.748594742231'))
    j48=F(108083345946,10**14)
    j6=K*F(5054274412205,10**15)
    print('old exact credits',rounded(j48,False),rounded(j6,False))
    for p in u0:
        old=p-j48-j6
        print('old exact envelope',rounded(old,True),
              'old cap up',rounded(old,True,14),'new cap up',rounded(old-ref,True,14))
if __name__=='__main__':
    prof=rational_profile()
    credits=[domain(lo,hi,prof) for lo,hi in DOMAINS]
    for d,c in zip(DOMAINS,credits):
        print('domain lower K credit exact',tuple(map(str,d)),c)
    k=max(credits)
    assert k>0
    parent(k)
