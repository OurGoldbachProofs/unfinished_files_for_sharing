"""Exact finite test of two complementary odd-character projections. No Lean build."""
from math import gcd
from itertools import product
from sympy import factorint, primitive_root, primerange, cyclotomic_poly, Symbol
import json
x=Symbol('x')
def chars(n):
    units=[u for u in range(1,n) if gcd(u,n)==1]
    factors=[]
    for p,e in factorint(n).items():
        m=p**e
        if p==2 and e>=3:
            t={(-1)**i*pow(5,j,m)%m:(i,j) for i in range(2) for j in range(m//4)}
            for k,order in enumerate([2,m//4]):
                factors.append((order,{u:t[u%m][k] for u in units}))
        else:
            g=int(primitive_root(m)); order=m-m//p
            t={pow(g,j,m):j for j in range(order)}
            factors.append((order,{u:t[u%m] for u in units}))
    h=len(units)
    a=[]
    for v in product(*(range(o) for o,t in factors)):
        f={u:sum(i*(h//o)*d[u] for i,(o,d) in zip(v,factors))%h for u in units}
        if f[n-1]==h//2:a.append(f)
    assert 2*len(a)==h
    return h,a
def run():
    rows=0; without_unit=0; nonzero=0
    for n in range(4,161,2):
        primes=list(primerange(2,n)); h,odd=chars(n)
        phi=list(map(int,cyclotomic_poly(h,x,polys=True).all_coeffs()))
        for k in range(1,n):
            if gcd(k,n)!=1:continue
            P=[p for p in primes if gcd(p,n)==1]
            Q=[q for q in P if k*q<n]
            poly=[0]*h
            for f in odd:
                for p in P:
                    for q in Q:
                        if (2*p-n)*(2*k*q-n)<0:
                            poly[(f[p]-f[k*q])%h]+=2
            pairs=[p for p in primes if (n-p)%k==0 and (n-p)//k in primes]
            count=sum(gcd(n,p)==1 for p in pairs)
            assert 0<=len(pairs)-count<=1
            poly[0]+=h*count
            for j in range(h-1,len(phi)-2,-1):
                z=poly[j]
                if z:
                    for i,v in enumerate(phi):poly[j-i]-=z*v
            assert not any(poly),(n,k,count)
            rows+=1; without_unit+=len(pairs)-count; nonzero+=int(count>0)
    return dict(even_range=[4,160],moduli=79,coprime_rows=rows,rows_with_unit_pairs=nonzero,excluded_pairs=without_unit,exact_mismatches=0)
if __name__=="__main__":print(json.dumps(run(),indent=2))
