"""LD64 finite checks, not tests of external distribution results."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
from itertools import combinations_with_replacement as cwr, product
from collections import Counter
from face62 import partitions

M=420*10**7
R=M//10**6  # r, not Delta
const={4:6,5:36,6:150}
triples={j:list(partitions(j,3)) for j in const}


def h(a,b,z,r):
    assert a<=b<=z
    base=(M//6-2*r<=a<=3*M//14+3*r and abs(z-a-b)<=2*r)
    i=(M//6-2*r<=a and b<=M//6+11*r)
    j=(M//4-7*r<=a and b<=M//4+16*r)
    return 3*base+24*i+12*j  # doubled


def regions(t,r):
    x,y,z,v=t[:4]
    e,j=M//6,M//4
    if x>=e-2*r and z<=e+5*r:
        yield "A%d"%len(t)
    if len(t)==4:
        if e-2*r<=x<=e+5*r and abs(y-j)<=6*r and abs(x+v-M//2)<=r:
            yield "B4"
        if x>=j-5*r:
            yield "C4"
        if e-2*r<=x<=3*M//14+r and y-x+v-z<=2*r:
            yield "D4"


def rebate(t,r):
    return sum(h(*sorted(sum(t[i] for i in b) for b in p), r)
               for p in triples[len(t)])-2*const[len(t)]


def shapes():
    ctr=Counter()
    def check(t,want):
        assert t==tuple(sorted(t)) and M<=sum(t)<M+R//10
        last=-1
        for r in (R//4,R//2,R,R+1):
            s=list(regions(t,r))
            if r==R:
                assert want in s
                ctr[want]+=1
            curr=rebate(t,r) if s else 0
            assert curr>=0 and curr>=last
            if "D4" in s and t[0]>M//6+11*r:
                assert curr==0
                if r==R:ctr["D4-exact"]+=1
            last=curr

    for total in [M,M+R//10-2]:
        for abc in cwr([M//6+i*R for i in (-2,0,2,5)],3):
            d=total-sum(abc)
            check((*abc,d),"A4")
            for q in (abc[-1],M//6+11*R,M//5,d//2):
                if abc[-1]<=q<=d-q:check((*abc,q,d-q),"A5")
        for ab in cwr([M//6+i*R for i in (-2,-1,0,1,2,5)],5):
            v=total-sum(ab)
            if v>=ab[-1]:check((*ab,v),"A6")
        for a,b,c in product((-2,0,5),(-6,-3,0),(-1,0,1)):
            x,y=M//6+a*R,M//4+b*R
            v=M//2-x+c*R
            z=total-x-y-v
            if y<=z:check((x,y,z,v),"B4")
        for a,b,c in cwr((-5,-4,-2,0,1),3):
            xyz=tuple(M//4+i*R for i in (a,b,c))
            v=total-sum(xyz)
            if v>=xyz[-1]:check((*xyz,v),"C4")
        for x,i,j in product((M//6-2*R,M//6,M//6+11*R,M//6+11*R+1,
                              M//5,3*M//14,3*M//14+R),range(13),range(13)):
            u,w=i*R//6,j*R//6
            if u+w>2*R:continue
            z=(total-2*x-u-w)//2
            check((x,x+u,z,z+w),"D4")
    assert all(ctr[key]>0 for key in ["A4","A5","A6","B4","C4","D4","D4-exact"])
    return ctr


def moments():
    # Triangle integral of u^i w^j via the beta formula. Scale r=1.
    def integral(i,j):
        return F(2**(i+j+2)*factorial(i)*factorial(j),factorial(i+j+2))
    for k in range(41):
        lhs=sum(F((a**i)*(b**(k-i))*comb(k,i),2**k)*integral(i,k-i)
                for i in range(k+1) for a,b in product((-1,1),repeat=2))
        assert lhs==F(4*(1+(-1)**k),k+1)
    t=F(1,5)
    lo=24*sum(t**(2*i+1)/(2*i+1) for i in range(16))
    hi=lo+24*t**33/33/(1-t*t)
    assert F("4.865581297297972") < lo < hi < F("4.865581297297974")
    return k+1, float(lo)


def rows(shift):
    # Toy supports: positive H_3,H_*,G on odd squarefree rows.
    # The finite algebra only. No artificial assertion that D(F) vanishes.
    X=20000
    sp=list(range(2*X+1))
    for p in range(2,isqrt(2*X)+1):
        if sp[p]==p:
            for k in range(p*p,2*X+1,p):
                if sp[k]==k:sp[k]=p
    def factors(n):
        while n>1:
            yield sp[n]
            n//=sp[n]
    def data(m):
        p=list(factors(m))
        if len(set(p))!=len(p):return (0,)*4
        return int(len(p)==1),3*int(len(p)==3 and p[-1]**2<=2*m<4*p[-1]**2),\
            12*int(len(p)>=4 and p[0]<=7),6*int(len(p)>=4)
    rows={m:data(m) for m in range(X+1,2*X+1,2)}
    mass=[sum(r) for r in zip(*rows.values())]
    assert all(mass)
    count=0
    for q in range(1,149,2):
        phi=q
        for p in set(factors(q)):phi=phi//p*(p-1)
        z=[sum(r) for r in zip(*(v for m,v in rows.items() if (m-shift)%q==0))]
        p,t,s,g=z
        dp,dt,ds,dg=[a*b-c for a,b,c in zip([phi]*4,z,mass)]
        def err(c):
            return sum(sum(x*y for x,y in zip(c,v))*(phi*((m-shift)%q==0)-1)
                       for m,v in rows.items())
        upper=err((1,0,0,1))
        lower=err((1,-1,-1,0))
        assert dp==dt+ds+lower==upper-dg
        assert dp>=phi*t-mass[1]-mass[2]-abs(lower)
        assert dp<=mass[3]+abs(upper)
        count+=1
    return mass,count


if __name__=="__main__":
    print(shapes())
    print("moments and lead", *moments())
    for h0 in (-2,2):print("toy",h0,*rows(h0))