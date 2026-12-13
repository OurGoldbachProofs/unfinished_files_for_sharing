"""Independent, all-rational simplex integration and outward paper budgets.
No imports from the other author, no data sampling, no project-state writes.
Run: py -3 -X utf8 two-shell-independent.py
"""
from fractions import Fraction as Q
from math import comb, factorial as fac
import json

def log_interval(z, n=90):
    assert z >= 1 and isinstance(z,Q)
    t=(z-1)/(z+1)
    low=2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
    return low,low+2*t**(2*n+1)/((2*n+1)*(1-t*t))

def poly_mul(f,g):
    out=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            out[i+j]+=a*b
    return out

def ck(k, h, m=86):
    # h a rational cutoff; d = dimension. For a unit-simplex coordinate x,
    # v/(h+vx) = q/(1-q(1-x)). Truncate (1-x)^j at j=m, q=v/(h+v).
    # Full integrand is >= truncated product >= (1-q^(m+1))^d full.
    assert isinstance(h,Q) and k>=2
    if k*h>=1: return Q(0),Q(0)
    if k==2: return log_interval((1-h)/h)
    d=k-1; v=1-k*h; q=v/(h+v); a,b=q.numerator,q.denominator
    terms=[a**(j+1)*b**(m-j) for j in range(m+1)]
    poly=[(-1)**i*fac(i)*sum(comb(j,i)*terms[j] for j in range(i,m+1)) for i in range(m+1)]
    prod=[1]
    for _ in range(d):
        prod=poly_mul(prod,poly)
    # Unit simplex integral of prod x_i^j_i is prod j_i!/(d+sum j_i)!.
    z=fac(d+len(prod)-1)
    low=Q(sum(c*(z//fac(d+j)) for j,c in enumerate(prod)), z*b**((m+1)*d)*fac(d))
    high=low/(1-q**(m+1))**d
    return low,high

def show(q):
    den=10**10
    return [str((q[0]*den)//1) + '/10^10', str(-((-q[1]*den)//1))+'/10^10']

def lower_l(h,t):
    # Classical lower main term, valid only after the corresponding sieve input.
    assert 2<t/h<4
    return tuple(2*x/t for x in log_interval(t/h-1))

def pack(h):
    c={k:ck(k,h) for k in range(2,int(1/h)+1)}
    w=tuple(c[2][j]+c[3][j] for j in (0,1))
    tail=tuple(4*sum(c[k][j] for k in c if k>=4) for j in (0,1))
    l=lower_l(h,Q(5714,10000))
    rate=tuple((l[j]-tail[1-j])/w[1-j] for j in (0,1))
    if h==Q(39,250):
        assert tail[1]<Q('0.456010') and w[1]<Q('2.485414')
        assert l[0]>Q('3.428') and l[0]-tail[1]-w[1]*Q('1.19')>Q('0.01365')
    return {"cut":str(h), "shells":{k:show(val) for k,val in c.items()},
            "C23":show(w),"upper_tail_4plus":show(tail),
            "conditional_lower_BFI_main":show(l),"conditional_rate_BFI_main":show(rate)}

if __name__=="__main__":
    print(json.dumps([pack(Q(i,1000)) for i in (150,156,160,165,170,175,180)], indent=2))
