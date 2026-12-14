"""R112 second lock: exact HB cut, constrained margins and true-row signs."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import product
from functools import lru_cache
from math import isqrt
import sys

def factors(n):
    ans=[]
    d=2
    while d*d<=n:
        if n%d==0:
            ans.append(d)
            n//=d
        else:
            d+=1 if d==2 else 2
    if n>1:ans.append(n)
    return tuple(ans)
def prime(n):return n>1 and factors(n)==(n,)
def mu(n):
    a=factors(n)
    return (-1)**len(a) if len(a)==len(set(a)) else 0
@lru_cache(None)
def divs(n):
    return tuple(i for i in range(1,n+1) if n%i==0)
def Id(n,D):
    # n can be large; avoid traversing all divisor candidates.
    c=Counter(factors(n))
    vals=[(1,1)]
    for p in c:
        vals.extend((a*p,-b) for a,b in list(vals) if a*p<=D)
    return sum(b for _,b in vals)
def U(n):
    a=factors(n)
    return F(1,len(a)) if len(set(a))==1 else F(0)

def valuations(v):
    return Counter(factors(v))
@lru_cache(None)
def tuples(v,k):
    if k==1:return ((v,),)
    return tuple((d,)+a for d in divs(v) for a in tuples(v//d,k-1))
def add(r,t,c):
    for p,n in t.items():r[p]+=c*n
def eq(a,b):
    return all(v==0 for p,v in (lambda u:(add(u,b,-1),u)[1])(Counter(a)).items())

def hb():
    from math import prod
    Z=10
    num=ntu=longlog=longone=leftover=0
    with_error=0
    for v in range(2,101):
        up=factors(v)
        true=Counter({up[0]:1}) if len(set(up))==1 else Counter()
        for D in range(1,min(Z,isqrt(v-1))+1):
            num+=1
            I=Counter()
            II=Counter()
            for j,c in enumerate((3,-3,1),1):
                for row in tuples(v,2*j):
                    if max(row[:j])>Z:continue
                    w=c*prod(mu(a) for a in row[:j])
                    if not w:continue
                    L=[i for i in range(j,2*j) if v//row[i]<=D]
                    assert len(L)<=1
                    if L:
                        r=I
                        longlog+=L[0]==2*j-1
                        longone+=L[0]!=2*j-1
                    else:
                        r=II
                        leftover+=1
                    add(r,valuations(row[-1]),w)
                    ntu+=1
            vvec=valuations(v)
            e=Counter({p:n*Id(v,D) for p,n in vvec.items()})
            assert eq(I,e)
            rhs=Counter(true)
            add(rhs,I,-1)
            assert eq(II,rhs)
            with_error+=Id(v,D)!=1
    print('HB symbolic tests',num,ntu,longlog,longone,leftover,with_error)

def corners():
    from itertools import combinations
    x=(F('.218'),F('.220')); y=(F('.238'),F('.240'))
    z=(F('.0988'),F('.0992')); bounds=(x,y,z)
    sumlo,sumhi=F('.5566'),F('.5574')
    kmax=None
    P=set()
    for a in product(*bounds):
        if sumlo<=sum(a)<=sumhi:P.add(a)
    for dims in combinations(range(3),2):
        i,j=dims;k=3-i-j
        for a,b,t in product(bounds[i],bounds[j],(sumlo,sumhi)):
            c=t-a-b
            if bounds[k][0]<=c<=bounds[k][1]:
                p=[0]*3
                p[i]=a;p[j]=b;p[k]=c
                P.add(tuple(p))
    e=F('.001')
    R=[]
    for p,q,m in P:
        k=q+m
        R.append((k+p-e,1-2*e-k,7*(F(153,224)-10*e-k-p),
                  F(57,32)-10*e-4*p-k,F('.7')-e))
    lows=tuple(min(z) for z in zip(*R))
    print('constrained vertices',len(P),'sigma caps',*(str(t) for t in lows))
    assert lows==tuple(map(F,('.5556','.6588','.80945','.55385','.699')))
    assert min(lows)-F('.5491')==F('.00475')
    print('strict margin at sigma=.55',min(lows)-F('.55'),
          'at true slot worst sigma=.5491',min(lows)-F('.5491'))
    assert F('.54')-F('.1121')>F('.4999')-F('.456')
    assert F('.3243')<F(1,3) and F('.5491')<F('.55')

def root(y,b):
    lo=0
    hi=1<<((y.bit_length()+b-1)//b)
    while hi>lo+1:
        m=(lo+hi)//2
        if m**b<=y:lo=m
        else:hi=m
    return lo

def band(X,lo,hi,den=1000):
    a,b=root(X**lo,den)+1,root(X**hi,den)
    if b**den==X**hi:b-=1
    return range(a,b+1)
def rad_cap(X,p,q,r):
    zl=root(X**4999,10000)//(p*q)
    zr=min(root(3*X,3),root(X**11,20)//r)
    return zl,zr

def yesY(X):
    # For the frozen three dyads, 32 < log(3X) < 40 is not always
    # true; use direct log log lower via 16 for moderate X.
    def lnline(a,b):
        u=F(a-b,a+b)
        t=sum(2*u**k/k for k in range(1,120,2))
        return t,t+2*u**121/(1-u*u)
    e=X.bit_length()-1
    assert 2**e==X
    lo,hi=lnline(2,1)
    l3,h3=lnline(3,2)
    low=(e+1)*lo+l3
    high=(e+1)*hi+h3
    # Need log log(3X) large enough; compare log(3X)>16 and affine
    # log bound via ratio to its rational lower endpoint.
    if low>32:
        u=5*lo
    else:
        assert 16<low<32
        u=4*lo+lnline(low.numerator,16*low.denominator)[0]
    assert high<u**3*(lo+l3)
    return True

def row(n, p,q,r,u,s,dl,dr):
    assert p*q*u==n==r*s-2
    assert len(factors(u))>1 or prime(u)
    assert len(factors(s))>1 or prime(s)
    rho=int(u%2==1) # To be used only after yesY on odd u.
    uu,ss=U(u),U(s)
    i,j=rho*Id(u,dl),Id(s,dr)
    dui,dsj=rho*uu-i,ss-j
    f=dui*dsj
    assert i*ss+dui*j+f==rho*uu*ss
    signed=i*j*int(not prime(u) and not prime(s))
    # U differs from prime indicator only on proper powers.
    power=lambda t: len(set(factors(t)))==1 and not prime(t)
    assert f==signed or power(u) or power(s)
    return f,signed,i,j

def sign(f):return ('+' if f>0 else '-' if f<0 else '0')
def held(ex):
    X=2**ex
    assert yesY(X)
    counts=Counter()
    for p in filter(prime,band(X,218,220)):
        for q in filter(prime,band(X,238,240)):
            for r in filter(prime,band(X,200,250)):
                if r in (p,q):continue
                dl,dr=rad_cap(X,p,q,r)
                lo,hi=X//(p*q)+1,2*X//(p*q)
                a=(-2*pow(p*q,-1,r))%r
                u=a+r*((lo-a+r-1)//r)
                if u%2==0:u+=r
                for u in range(u,hi+1,2*r):
                    n=p*q*u
                    s=(n+2)//r
                    assert s>r
                    f,g,i,j=row(n,p,q,r,u,s,dl,dr)
                    counts['rows']+=1
                    counts['F exact '+sign(f)]+=1
                    counts['both composite '+sign(g)]+=1
                    counts['F differs by power']+=f!=g
                    counts['prime both']+=int(prime(u) and prime(s))
                    counts['negative I_L']+=i<0
    print('held',ex,dict(counts))

def find_next(n):
    while not prime(n):n+=1
    return n
def witness(limit=1):
    X=2**56
    assert yesY(X)
    p,q,r=(next(filter(prime,band(X,*lims))) for lims in
          [(218,220),(238,240),(200,250)])
    dl,dr=rad_cap(X,p,q,r)
    assert 5<=dl<7
    print('frozen witness axes:',p,q,r, 'left,right D floors',dl,dr,'s1 trials',limit)
    picked={}
    counts=Counter()
    s1=dr
    for _ in range(limit):
        s1=find_next(s1+1)
        a,b=X//(r*s1)+1,(2*X+2)//(r*s1)
        for case,t in (('+',1),('-',15)):
            if case in picked:continue
            d=p*q*t
            c=2*pow(r*s1,-1,d)%d
            s2=c+d*((a-c+d-1)//d)
            if s2%2==0:s2+=d
            for s2 in range(s2,b+1,2*d):
                s=s1*s2
                n=r*s-2
                if not (X<n<=2*X and n%(p*q)==0 and s2>s1):continue
                counts['CRT slots '+case]+=1
                if not prime(s2):continue
                u=n//(p*q)
                fu=factors(u)
                fs=factors(s)
                assert fs==(s1,s2)
                if case=='+':
                    if len(set(fu))<2 or fu[0]<=dl:continue
                else:
                    if sorted({z for z in fu if z<=dl})!=[3,5]:continue
                f,g,i,j=row(n,p,q,r,u,s,dl,dr)
                assert f==g==(1 if case=='+' else -1) and j==1
                picked[case]=(n,p,q,u,fu,r,s,fs,i,j,f)
                print('witness',case,picked[case])
                break
        if len(picked)==2:break
    print('found',sorted(picked), 'counts',dict(counts))

if __name__=='__main__':
    rootdir=Path(__file__).resolve().parent
    assert sha256((rootdir/'attack.md').read_bytes()).hexdigest().startswith('6da319f9')
    if '--held' in sys.argv:
        for ex in (27,28):held(ex)
    elif '--fallback' in sys.argv:witness(4096)
    else:
        hb()
        corners()
        witness()
