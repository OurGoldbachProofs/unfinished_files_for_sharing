"""R96r-A: finite CRT, bin and rational checks only. Run with assertions."""
from math import prod,gcd,isqrt,comb
from fractions import Fraction as F
from itertools import product
from collections import Counter
assert __debug__
g=F('.70')**3/(6*F('.49')*(1-F('.70')**2/20))
# exp(g) <= 1+g+g^2/(2(1-g/3)).
assert 1+g+g*g/(2*(1-g/3))<F('1.13')
pay=F('37.29')*F('.824')/(F('.305')*F('1.32')*90000)
assert pay<F('.000849') and F('.00093659')-pay>F('.0000875')
assert F(16,33)<F(1,2)
print('exp upper, debit upper, surplus lower', float(1+g+g*g/(2*(1-g/3))),float(pay),float(F('.00093659')-pay))

def u(n,k=2):
    return sum((-1)**i * comb(n,i) for i in range(k+1))
for n in range(50):
    for k in range(2,16,2):
        assert u(n,k)==(comb(n-1,k) if n else 1)
        assert max(u(n,k)-1,0)<=comb(n,k+1)
        assert u(n,k)**2<=4**n

def model(axis,q,r):
    # Unit numerator counts of two-copy divisibility events.
    tab={(0,0):1}; den=1
    for p in axis:
        z=int((q-r)%p==0)
        events={(0,0):p-3+z,(1,0):1-z,(0,1):1-z,(1,1):z}
        nt=Counter()
        for (a,b),m in tab.items():
            for (c,d),n in events.items():
                nt[a+c,b+d]+=m*n
        tab=nt; den*=p-1
    assert sum(tab.values())==den
    mean=F(sum(u(a)*v for (a,b),v in tab.items()),den)
    joint=F(sum(u(a)*u(b)*v for (a,b),v in tab.items()),den)
    return mean,joint
small=[3,5,7]
mid=[11,13,17]
axis=small+mid
qs=[73,139,79]
M=prod(axis)
D=prod(p-1 for p in axis)
assert D==92160
for h in (-2,2):
    total=Counter()
    for m in range(M):
        if gcd(m,M)>1:continue
        vs=[];us=[]
        for q in qs:
            n=m*q+h
            vs.append(u(sum(n%p==0 for p in small)))
            us.append(u(sum(n%p==0 for p in mid)))
        for i,j in product(range(len(qs)),repeat=2):
            v=vs[i]*vs[j]
            total[i,j,0]+=v
            total[i,j,1]+=v*us[i]
            total[i,j,2]+=v*us[i]*us[j]
    var=0
    for i,j in product(range(len(qs)),repeat=2):
        a,b=qs[i],qs[j]
        _,vv=model(small,a,b)
        mu,uu=model(mid,a,b)
        exact=F(total[i,j,2]-2*mu*total[i,j,1]+mu**2*total[i,j,0],D)
        assert exact==vv*(uu-mu*mu)
        var+=exact
    print(h,'unit table',D,'mean U',mu,'variance of weighted bin',var/len(qs)**2)

X=2**20
prime=bytearray(b'\1')*(2*X+3); prime[:2]=bytes(2)
for d in range(2,isqrt(len(prime)-1)+1):
    if prime[d]:
        prime[d*d::d]=bytes((len(prime)-1-d*d)//d+1)
M=73
Q=X//M
order=sorted((q for q in range(Q+1,2*X//89+1) if prime[q]),key=lambda q:(q%15,q))
K=101
bins=[order[i:i+K] for i in range(0,len(order),K)]
if len(bins[-1])<K:
    last=bins.pop(); bins[-1].extend(last)
assert min(map(len,bins))>=K and max(map(len,bins))<=2*K
for h in (-2,2):
    hits=over=selected=nr=0
    for m in range(73,90):
        if not prime[m]:continue
        inds={q for q in order if gcd(m*q+h,15)==1}
        flags=[q in inds for q in order]
        intervals=sum(x and (j==0 or not flags[j-1]) for j,x in enumerate(flags))
        sup={q for B in bins if inds.intersection(B) for q in B}
        actual={q for q in order if prime[m*q+h]}
        assert intervals<=3 and actual<=inds<=sup
        assert len(sup)-len(inds)<=4*K*intervals
        hits+=len(actual);selected+=len(inds);over+=len(sup);nr+=intervals
    print(h,'core intervals, hits, selected, overcover',nr,hits,selected,over)

