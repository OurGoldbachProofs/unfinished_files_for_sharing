"""R112 finite true solution retention; no inference from counts.
Integer roots by comparisons to powers of two. Only h=+2 per lock.
"""
from math import isqrt, prod
from collections import Counter
from decimal import Decimal, localcontext

def allowed(lo,hi,ex,den=1000):
    assert 0<lo<hi<den
    # ex is exponent of X (X=2**ex).
    def floor(k):
        target=1<<(ex*k)
        a=0;b=1<<((ex*k+den-1)//den)
        if b**den<=target: b*=2
        while b>a+1:
            m=(a+b)//2
            if m**den<=target:a=m
            else:b=m
        return a
    a=floor(lo)+1
    b=floor(hi)
    if b**den==1<<(ex*hi):b-=1
    return range(a,b+1)
def run(ex):
    X=1<<ex
    pbox=allowed(218,220,ex)
    qbox=allowed(238,240,ex)
    if not pbox or not qbox:
        print('empty integer axis:',ex,list(pbox),list(qbox))
        return None
    lim=2*X+2
    lim0=isqrt(lim)
    P=bytearray(b'\1')*(lim0+1)
    P[:2]=b'\0\0'
    for p in range(2,isqrt(lim0)+1):
        if P[p]:
            P[p*p::p]=bytes(1+(lim0-p*p)//p)
    small=tuple(p for p in range(2,lim0+1) if P[p])
    def fac(n):
        out=[]
        for p in small:
            if p*p>n: break
            while n%p==0:
                out.append(p)
                n//=p
        if n!=1:out.append(n)
        return tuple(out)
    ps=[p for p in pbox if P[p]]
    qs=[q for q in qbox if P[q]]
    rs=set(allowed(200,250,ex))
    low=set(allowed(200,225,ex))
    print('X, p/q primes, r range',X,ps,qs, sorted(rs))
    ans=Counter()
    example={}
    for p in ps:
        for q in qs:
            assert p<q and (p*q)**5000<=X**2499
            a,b=X//(p*q)+1,2*X//(p*q)
            C=bytearray(b'\1')*(b-a+1)
            for z in small:
                if z*z>b:break
                u0=max(z*z,((a+z-1)//z)*z)
                if u0<=b:C[u0-a::z]=bytes(1+(b-u0)//z)
            for u in range(a,b+1):
                if not C[u-a]:continue
                assert fac(u)==(u,)
                assert u>q and u**5000>X**2501
                ans['P(u)']+=1
                n=p*q*u
                m=n+2
                facts=fac(m)
                assert prod(facts)==m
                assert all(t not in (p,q,u) for t in facts)
                ans['shared left factor']+=any(t in (p,q,u) for t in facts)
                if len(facts)==1:
                    ans['right prime']+=1
                elif len(set(facts))==1:
                    ans['right proper power']+=1
                    ans['square semiprime']+=len(facts)==2
                elif len(facts)==2 and facts[0] in rs:
                    r,s=facts
                    assert r<s and fac(r)==(r,) and fac(s)==(s,) and p*q*u+2==r*s
                    ans['strict true tag']+=1
                    if r not in low:
                        ans['lost at .225']+=1
                        example.setdefault('lost at .225',(n,p,q,u,r,s))
                    example.setdefault('true tag',(n,p,q,u,r,s))
                elif len(facts)==2:
                    ans['outside r band']+=1
                else:
                    ans['right higher composite']+=1
    keys=['P(u)','right prime','right proper power','square semiprime',
          'strict true tag','lost at .225','outside r band','right higher composite',
          'shared left factor']
    assert ans['P(u)']==sum(ans[k] for k in (
        'right prime','right proper power','strict true tag','outside r band','right higher composite'))
    print({k:ans[k] for k in keys})
    for name,(n,p,q,u,r,s) in example.items():
        assert p*q*u==n and r*s==n+2
        print(name,tuple((n,p,q,u,r,s)),n+2)
        with localcontext() as ctx:
            ctx.prec=30
            rate=Decimal(r).ln()
            print('decimal displays only: log_X r=',rate/Decimal(X).ln(),
                  'retained b_r=',rate/Decimal(n+2).ln())
    if not ans['lost at .225']:print('no loss witnessed')
    return ans
if __name__=='__main__':
    for ex in [23,24,27,28]:run(ex)
