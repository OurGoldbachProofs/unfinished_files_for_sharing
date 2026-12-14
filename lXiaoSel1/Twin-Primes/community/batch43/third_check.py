"""Finite arithmetic and exponent interfaces for the one three-mark test."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd,lcm,prod

D=Q(".165"); E=Q(".009")
LO=tuple(map(Q,(".079",".0796",".0835")))
HI=tuple(map(Q,(".0794",".080",".084")))
p0,p1,r=Q(".151"),Q(".16"),Q(".016")
sq=(1-p1)/2
F=sum(HI)
subsets=[S for k in range(4) for S in combinations(range(3),k)]

def margins():
    assert sum(LO)==Q(".2421") and F==Q(".2434")
    assert max(sum(S) for S in combinations(HI,2))==Q(".164")
    assert D-min(sum(S) for S in combinations(LO,2))==Q(".0064")<E
    assert D-max(sum(S) for S in combinations(HI,2))==Q(".001")
    bv=p0+r+F+E
    end=1+p0+p1+r+F+2*D
    assert bv==Q(".4194")<sq==Q(".42")
    assert sq-(p0+r+F)==Q(".0096") and end==Q("1.9004")
    assert 1+2*p0+r+2*(F+D)==Q("2.1348")
    true_v=(Q(".0793"),Q(".0799"),Q(".0839"))
    assert all(l<v<h for l,v,h in zip(LO,true_v,HI))
    pp0,pp1,rr=map(Q,(".1509",".1598",".0159"))
    ee=Q(".0105")
    mod=pp0+rr+sum(true_v)+ee
    cap=(1-pp1)/2
    assert mod==Q(".4204")>cap==Q(".4201")
    q=1-pp0
    active=[S for S in subsets if ee+sum(true_v[i] for i in S)<=D]
    assert active==[(),(0,),(1,),(2,)]
    coef=sum((-1)**len(S)*(q-ee-sum(true_v[i] for i in S))/q for S in active)
    assert coef==-Q(14341,8491)
    return bv,end,mod,cap,coef

def prime_factors(n):
    p=2
    out=[]
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.append(n)
    return out

def phi(n):
    a=n
    for t in prime_factors(n):a=a//t*(t-1)
    return a

def class_for(p,r,pp,rr,f,e):
    d=p*rr*f*e; m=lcm(6,d); h=rp=r*pp
    if gcd(h,d)>1:
        assert (-2*(r-rr))%gcd(h,d)!=0
        return m,[]
    a0=(-2*(r-rr)*pow(h,-1,d))%d
    good=[]
    for a in range(a0,m,d):
        assert (pp*a+2)%rr==0 and ((pp*a+2)//rr*r-2)%p==0
        s=(pp*a+2)//rr
        q=(r*s-2)//p
        assert q%(f*e)==0
        if gcd(s,6)==1 and gcd(a,m)==1:good.append(a)
    assert len(good)<=1
    return m,good

def residues():
    s=empty=0
    for p,r,pp,rr in ((41,7,43,11),(41,7,43,13),(47,5,53,7)):
        f=17*19*23
        d,a=class_for(p,r,pp,rr,f,1)
        assert len(a)==1 and d==6*p*rr*f
        base=Q(1,phi(d))
        for e in (1,2,3,r,pp,p,rr,29,31,3*29,3*p,rr*29,pp*rr):
            assert gcd(e,f)==1
            de,aa=class_for(p,r,pp,rr,f,e)
            pred=Q(1)
            for t in prime_factors(e):
                if t in (2,r,pp):pred=0
                elif t==3:pred*=int((r-rr)%3!=0)
                elif t in (p,rr):pred*=Q(1,t)
                else:pred*=Q(int((r-rr)%t!=0),t-1)
            assert Q(len(aa),phi(de))==pred*base
            s+=1; empty+=not aa
    # Two local routes to 1/(v-2), after enforcing one root.
    for v in (17,19,23,29):
        for rr in (11,13):
            x=(2*pow(7,-1,v))%v; y=(2*pow(rr,-1,v))%v
            assert x!=y
            two=Q(sum(k not in (x,y) for k in range(v)),v)
            prime=Q(sum(k not in (x,y) for k in range(v)),v-1)
            assert Q(1,v)/two==Q(1,v-1)/prime==Q(1,v-2)
    return s,empty

def aggregate():
    # Finite bilinear algebra only; K symmetric with an arbitrary star.
    K=((0,2,0),(2,0,3),(0,3,0))
    def C(x,y):
        return sum(x[i]*K[i][j]*y[j] for i,j in product(range(3),repeat=2))
    def combine(x,y,z=1):
        return tuple(a+z*b for a,b in zip(x,y))
    tested=0
    for a,b,c in product(range(-2,3),repeat=3):
        Z=(a,2*b,c); W=(b,c,2*a); B0=(-c,b,3*a)
        T=(a*b,-c,1)
        B=combine(Z,B0)
        P=combine(B,T)
        disp=C(W,T)-C(W,P)
        fun=lambda Y:C(Y,Y)+2*C(Y,B0)
        assert fun(Z)-fun(combine(Z,W,-1))==-2*disp-C(W,W)
        tested+=1
    return tested

if __name__=="__main__":
    assert __debug__
    print("short BV, mixed CRT, failed model, square root, weight",*margins())
    print("CRT/five-axis labels, empty classes",*residues())
    print("signed Q identities",aggregate())
