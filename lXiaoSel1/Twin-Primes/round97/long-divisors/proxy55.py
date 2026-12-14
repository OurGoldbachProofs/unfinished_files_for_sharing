"""LD55: directed rational verification; no imports outside the standard library."""
from fractions import Fraction as F
from itertools import combinations, pairwise

one=F(1); half=one/2; lo=F('.22'); high=one/3; bound=F('.42859')
def v(L,x):
    return L[0]+x*L[1]

# all numbers in these cutoffs are exact
M=(
    ((F(0),one),),
    ((F('.61160'),-one),(F('1.28124'),-4*one)),
    ((F('.49999'),-2*one/3),(F('.66665'),-4*one/3),
     (F('.99999'),-5*one/2)),
    ((F('.57142'),-one),))
B=M+(((F('.49999'),-half),(F('.99999'),-5*one/2)),)

def cuts(C,t):
    L=[p for row in C for p in row]+[(half,-half)]
    roots={(a-c)/(d-b) for (a,b),(c,d) in combinations(L,2) if d!=b}
    points=sorted({lo,t,high}|{x for x in roots if lo<x<high})
    pieces=[]
    for x,y in pairwise(points):
        z=(x+y)/2
        key=lambda p:v(p,z)
        f=max((min(row,key=key) for row in C),key=key)
        if v(f,z)>(1-z)/2: continue
        if pieces and pieces[-1][2]==f and x!=t and pieces[-1][1]==x:
            pieces[-1]=(pieces[-1][0],y,f)
        else:
            pieces.append((x,y,f))
    return pieces

def logq(x):
    u=(x-1)/(x+1)
    assert abs(u)<=one/3
    return sum(2*u**n/n for n in range(1,60,2))

def mul(a,b):
    p=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            p[i+j]+=x*y
    return p

def unit(p): # expectation over uniform [-1,1]
    return sum(p[i]/(i+1) for i in range(0,len(p),2))

def integ(l,r,f,t):
    c=(l+r)/2; h=(r-l)/2
    y=v(f,c); z=1-c-y
    K=(h/c,-h/(1-c),h*f[1]/y,-h*(1+f[1])/z)
    if max(map(abs,K))>one/8:
        a,b=integ(l,c,f,t); d,e=integ(c,r,f,t)
        return (a+d,b+e)
    for x in (l,r):
        assert x>=lo and (1-x)/2>=v(f,x)>=F('.28571') and 1-x-v(f,x)<=bound
    assert l>=t or r<=t
    a,b,d,e=K
    p=[logq(z/y)]+[((-d)**n-(-e)**n)/n for n in range(1,19)]
    for k in (a,b):
        p=mul(p,[(-k)**n for n in range(19)])
    m=(r-l)/(c*(1-c))
    return m*unit(p), (m*unit(mul(p,[t-c,-h])) if r<=t else F(0))

def display(x):
    Q=10**12
    e=one/10**12
    return ((x-e)*Q//1,-((-x-e)*Q//1))
def constants(C,t):
    mass=res=0
    pc=cuts(C,t)
    for x,y,f in pc:
        a,b=integ(x,y,f,t)
        mass+=a; res+=b
    g=2/(1-3*t)
    c=1-2*mass; d=(1-t)*logq((1-t)/(1-bound))-t*logq(bound/t)
    u=1+g*(d+res)
    print(len(pc),float(t),display(c),display(u))
    print('TV / chi-square',display((1-c)*(u-1)/(u-c)),display((1-c)*(u-1)))
    print('positive / negative magnitude at centre',display(8*c),display(16-8*c))
    return c,u

if __name__=='__main__':
    c,u=constants(M,F('.243'))
    assert c>F('.7440709632') and u<F('1.5545765554')
    c,u=constants(B,F('.246'))
    assert c>F('.8355623098') and u<F('1.5534475102')
