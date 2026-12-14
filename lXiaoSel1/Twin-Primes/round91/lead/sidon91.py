"""R91 exact replay. Only integer arithmetic for assertions.
No stored number-theory tables, external modules, or floating decisions."""
from math import gcd, isqrt
assert __debug__
def factors(n):
    r=[]
    for l in range(2,isqrt(n)+1):
        if n%l==0:
            r.append(l)
            while not n%l:n//=l
    if n>1:r.append(n)
    return r
def root(q,d):
    u=factors(d)
    for z in range(2,100):
        r=pow(z,(q-1)//d,q)
        if all(pow(r,d//l,q)!=1 for l in u):
            assert pow(r,d,q)==1
            return r
    raise AssertionError
def field(m,p):
    for j in range(1,2000):
        q=1+j*m*p*2**80
        assert m**8<q<2**160
        if any(pow(z,(q-1)//2,q)==q-1 for z in range(3,42,2)):
            # Each prime divisor is 1 mod 2^80; hence q itself is prime.
            return q,root(q,m),root(q,p)
    raise AssertionError
def row(p):
    assert factors(p)==[p]
    m=p-1
    g=root(p,m)
    U=[pow(g,j,p) for j in range(m)]
    log={x:i for i,x in enumerate(U)}
    P=[(log[t],log[(1-t)%p]) for t in range(2,p)]
    v={((a-c)%m,(b-d)%m):(a,b) for a,b in P for c,d in P if (a,b)!=(c,d)}
    assert len(v)==(m-1)*(m-2)
    assert all(x and y and x!=y for x,y in v)
    # Independent scan of all ordered triples of log points. Count also
    # the incorrect convention det=0 rather than 2 det=0.
    C=Cbad=0
    for (x,y),(a,b) in v.items():
        vals=[(x*(d-b)-y*(c-a))%m for c,d in P]
        Cbad+=vals.count(0)
        C+=vals.count(0)+vals.count(m//2)
    T0=m*sum(gcd(2*i,2*j,m) for i in range(m) for j in range(m))
    sixth=m*m*(p*(m*m+3*m*(m-1)+C)-T0)
    assert 0<sixth<m**8 and C>Cbad
    q,w,z=field(m,p)
    roots=[pow(w,j,q) for j in range(m)]
    powers=[pow(z,x,q) for x in U]
    lin=[[roots[i*j%m] for j in range(m)] for i in range(m)]
    sums=[]
    for k in range(m):
        chirp=[powers[v]*roots[k*v*v%m]%q for v in range(m)]
        sums.append([sum(x*y for x,y in zip(chirp,V))%q for V in lin])
    # In the complex formula conjugation changes c=1 to -1.
    # The shift by m/2 changes the constant, even if 4 does not divide m.
    moments=[0,0,0]
    for k in range(m):
        for l in range(m):
            b=m//2
            R=sums[k][l]*sums[-k][-l]*roots[(l*b-k*b*b)%m]%q
            moments[0]+=R
            moments[1]+=R*R
            moments[2]+=R**3
    M2,M4,M6=[x%q for x in moments]
    assert M2==m**3 and M6==sixth
    # Independent check of fourth moment by differencing in v:
    # h=0 gives m^2; nonzero h gives p unless 2kh=0, then 1.
    assert M4==m*sum(m*m+p*(m-gcd(2*k,m))+gcd(2*k,m)-1 for k in range(m))
    print(p,m,g,C,Cbad,T0,M6)
print('p m generator triples2 triples1 T0 moment6')
for p in (7,13,19,31,37,41,59,61,73,97,101,131,151,211,257):row(p)
print('PASS')
