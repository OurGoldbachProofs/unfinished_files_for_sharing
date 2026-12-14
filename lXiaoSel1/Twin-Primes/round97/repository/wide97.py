"""R97r-A: threshold arithmetic and a finite genuine-semiprime support check.
Toy cutoffs: p>19 and P^-(k) in (3,19]. No claim on filler calibration here.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import isqrt,gcd
from hashlib import sha256
assert __debug__
def ledger():
    c,a,b=F('.01'),F('.182'),F('.206')
    g=lambda s:4-8*s
    w=8*(b-a)
    assert w==F('.192')<F('.371881891')
    assert g(c)>F('3.916959907991')
    assert g(c)-3*g(a)+3*g(b)==g(c)-3*w==F('3.344')
    assert g(c)-3*w>F('.79392356')
    assert F(16,35)<F('1.298995947446')
    assert g(c)-g(F(1,7))/2+g(F(2,7))/2==g(c)-F(4,7)
    assert g(c)-F(4,7)>F('.01997206')
    print("G, P, SigmaW, SigmaD:",g(c),w,g(c)-3*w,g(c)-F(4,7))
def toy():
    X=1<<24
    hi=2*X+4
    P=bytearray(b'\x01')*(hi+1)
    P[:2]=b'\0\0'
    for p in range(2,isqrt(hi)+1):
        if P[p]:P[p*p::p]=bytes((hi-p*p)//p+1)
    W=5*7*11*13*17*19
    rows={}
    table=set()
    with localcontext() as ctx:
        ctx.prec=55
        L=D(X).ln();H=D('1.3203236')*X/L**2 # proxy for finite row sizes
        for p in range(20,isqrt(X)+1):
            if not P[p]:continue
            v=D(p).ln()/L
            quota=int(2*H/(p-1)/(1-v))
            assert quota>=1
            qs=[q for q in range(X//p+1,2*X//p+1) if P[q]]
            assert qs and min(qs)>p
            for h in (-2,2):
                pool=[p*q+h for q in qs if X+3<p*q+h<2*X-3 and
                      gcd(p*q+h,6)==1 and gcd(p*q+h,W)>1]
                assert len(pool)>=quota,(p,h,quota,len(pool))
                rows[p,h]=(quota,len(pool))
                table.update(pool[:quota])
    assert len(table)==sum(q for q,N in rows.values())
    recovered={r:0 for r in rows}
    g={h:0.0 for h in (-2,2)}
    mid={h:0.0 for h in g}
    sig={h:0.0 for h in g}
    # Index every multiple, not only the intended assignment.
    from math import log
    for p,h in rows:
        for q in range(X//p+1,2*X//p+1):
            n=p*q;k=n+h
            if not P[q] or k not in table:continue
            assert q>p>19 and not P[k] and not P[k-2] and not P[k+2]
            assert k-2 not in table and k+2 not in table
            assert (h==2)==(k%3==1)
            recovered[p,h]+=1
            x=log(p)/log(n)
            # Complex or empirical estimates are not used for the asymptotic prices.
            w=4*x*(1-x)
            assert abs(w-(1-(1-2*x)**2))<1e-14
            low=p**500<=X**91
            high=p**500>X**103
            g[h]+=w
            if not(low or high):mid[h]+=w
            sig[h]+=w*(1 if low or high else -2)
        assert recovered[p,h]==rows[p,h][0]
    cap=min((N-q,p,h,q,N) for (p,h),(q,N) in rows.items())
    print("X, signs*rows, table, min slack tuple",X,len(rows),len(table),cap)
    p=max(p for p,h in rows)
    print("right endpoint p, quotas & pools",p,rows[p,-2],rows[p,2])
    for h in (-2,2):
        assert abs(sig[h]-g[h]+3*mid[h])<1e-6
        print("h; G P Sigma finite proxy",h,*[round(v[h]/float(H),7) for v in (g,mid,sig)])
    print("sha256",sha256(b''.join(k.to_bytes(4,'little') for k in sorted(table))).hexdigest())
if __name__=='__main__':ledger();toy()

