"""R83 finite exact checks. Python 3.10+, stdlib only, no Lean or external scripts."""
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
from math import gcd
assert __debug__

@lru_cache(None)
def divisors(q):
    return [d for d in range(1,q+1) if q%d == 0]

@lru_cache(None)
def mob(q):
    return 1 if q == 1 else -sum(mob(d) for d in divisors(q) if d != q)

@lru_cache(None)
def units(q):
    return [u for u in range(q) if gcd(u,q) == 1]

def phi(q):
    return len(units(q))

def divrem(a,b):
    assert b[-1] == 1
    r = a[:]
    d = len(b)-1
    out = [0] * max(len(a)-d,0)
    for i in range(len(a)-1,d-1,-1):
        out[i-d] = r[i]
        if r[i]:
            for j in range(d):
                r[i-d+j] -= r[i]*b[j]
        r[i] = 0
    return out,r[:d]

@lru_cache(None)
def cyclo(n):
    f=[-1]+[0]*(n-1)+[1]
    for d in divisors(n):
        if d < n:
            f,r=divrem(f,cyclo(d))
            assert not any(r)
    assert len(f) == phi(n)+1
    return f

@lru_cache(None)
def coords(q):
    # CRT discrete logarithms, label columns by (prime, order).
    cols=[]; rows={u:[] for u in units(q)}
    for p in divisors(q):
        if len(divisors(p)) != 2:
            continue
        b=p
        while q%(b*p)==0:
            b*=p
        if p==2 and b>=4:
            gen=[b-1,5]; orders=[2,b//4]
        else:
            gen=[next(a for a in units(b) if len({pow(a,k,b) for k in range(phi(b))}) == phi(b))]
            orders=[phi(b)]
        labels={}
        for ix in product(*map(range,orders)):
            z=1
            for a,j in zip(gen,ix): z=z*pow(a,j,b)%b
            labels[z]=list(ix)
        assert len(labels)==phi(b)
        cols.extend((p,d) for d in orders)
        for u in rows: rows[u].extend(labels[u%b])
    return cols,rows

def ram(q,n):
    b=q//gcd(q,n)
    return mob(b)*phi(q)//phi(b)

@lru_cache(None)
def table(q):
    cols,rows=coords(q)
    t=phi(q); data={}
    for ix in product(*(range(d) for p,d in cols)):
        a={u:sum(i*j*(t//d) for i,j,(_,d) in zip(ix,row,cols))%t for u,row in rows.items()}
        d=next(d for d in divisors(q) if all(a[u]==0 for u in rows if (u-1)%d==0))
        def gauss2(j):
            # |tau(chi;j)|^2 = sum_r chi(r) c_q(j(r-1)).
            poly=[0]*t
            for u,k in a.items(): poly[k]+=ram(q,j*(u-1))
            _,r=divrem(poly,cyclo(t))
            assert not any(r[1:]) and r[0]>=0
            return r[0]
        g=gauss2(1)
        assert g in (0,d)
        if g:
            assert mob(q//d) and gcd(d,q//d)==1
        data[ix]=(d,g,gauss2(-2))
    assert len(data)==phi(q)
    return data

@lru_cache(None)
def alpha(h,x):
    return sum(mob(h//b) for b in divisors(h) if b>=x)

def check(q):
    data=table(q); cols,_=coords(q)
    ps=[p for p,j in cols if p>2 and q%(p*p)]
    def support(ix):
        r=1
        for j,(p,_) in zip(ix,cols):
            if p in ps and j==0:r*=p
        return r
    kk=1 if q%2 else 4 if q%8==4 else 2
    ii=2 if q%4==2 else 1
    for ix,(d,g,z) in data.items():
        if z:
            assert q==kk*d*support(ix)
        for h in divisors(support(ix)):
            sub=tuple(i for i,(p,_) in zip(ix,cols) if h%p)
            # Whole equal-local pairing has unnormalized local factor +/-1.
            assert table(q//h)[sub][2]==z
    patterns=set(); pairs=0
    for ix,(d,g,_) in data.items():
        if not g: continue
        for iy,(dd,_,_) in data.items():
            iz=tuple((j-k)%c for j,k,(p,c) in zip(ix,iy,cols))
            w,_,z=data[iz]
            if not z:continue
            m0=gcd(support(ix),support(iy)); k0=support(iz)
            assert q*gcd(d,dd)==ii*m0*d*dd and q==kk*k0*w and k0%m0==0
            patterns.add((m0,k0));pairs+=1
    for m,k in patterns:
        for t,s in product((1,2,3,5,13),(1,2,3,7,31)):
            a=sum(alpha(h,t) for h in divisors(m))
            b=sum(alpha(h,s) for h in divisors(k))
            assert a+(1-a)*b==int(m>=t or k>=s)
    return pairs,len(patterns)

def log_bound(a,b):
    t=F(a-b,a+b)
    assert 0<t<1
    u=2*sum(t**i/i for i in range(1,161,2))
    return u,u+2*t**161/(161*(1-t*t))

def decimals():
    x=F(41,94)
    a=b=v=F(0)
    for j in range(1,80):
        a+=F(1,j);b=(b+a)/2;v+=b*x**(j+1)/(j+1)
    hi=v+x**81/(1-x)
    assert F('.09750952')<v<hi<F('.09750953')
    assert F('-1.027344') < -1+v/8-F('.316254')/8
    assert -1+hi/8 < F('-.98781130')
    a,b=log_bound(839,161);c,d=log_bound(54,46)
    assert F('.5033394')+1-(b+d)/2-F('.264325221')>F('.33343968')
    assert -1+(b+d)/2+F('.264325221')+F('.333424')<F('.5033394')-F(3,2)*F('.0000104')
    print("conditional bounds OK")

if __name__=='__main__':
    qs=list(range(2,97))+[105,120,180,210,231]
    counts=[check(q) for q in qs]
    print("moduli, nonzero pairs, local patterns:",len(qs),sum(t[0] for t in counts),sum(t[1] for t in counts))
    decimals()

