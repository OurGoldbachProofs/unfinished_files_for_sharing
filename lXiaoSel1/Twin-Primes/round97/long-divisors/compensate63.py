"""LD63 certificates, integral exponents only. Imports LD62 set-partitions."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from fractions import Fraction as F
from math import prod
from face62 import partitions,beta

M=60*10**8
R=6000   # grid for r, not Delta
def E(x): return M//6-2*R<=x<=M//6+5*R
def J(x): return M//4-7*R<=x<=M//4+16*R
def B(x,w): return abs(x-M//2)<=w
def cells(t,w):
    x=t[0]
    if len(t)==1:return 1,0,0,0,0,0
    if len(t)==2:return 0,int(B(x,w)),int(J(x)),0,0,0
    if len(t)>3:return 0,0,0,0,0,0
    x,y,z=t
    return 0,0,0,int(E(x) and z<M//2-w),int(B(z,w))*(J(x)+J(y)),int(E(x) and J(y))

terms={n:[(q,beta(q) if k==2 else 1) for k in (2,3)
          for q in partitions(n,k)] for n in (4,5,6)}
def reading(u,theta):
    w=theta*R
    assert all(165*M<1000*a for a in u)
    assert tuple(sorted(u))==u and M<=sum(u)<=M+R//10
    n=len(u)
    row=[{4:6,5:36,6:150}[n],0,0,0,0,0]
    for q,coeff in terms[n]:
        t=sorted(sum(u[i] for i in a) for a in q)
        for i,a in enumerate(cells(t,w)):
            row[i]+=a*coeff
    assert sum(x*y for x,y in zip(row,(4,12,-15,-18,-9,-27)))==0,(u,row,theta)
    return tuple(row)


def geometry():
    ctr=Counter()
    kinds=Counter()
    for theta,ell in product((16,45,46,47,60),(0,R//10-1)):
        total=M+ell
        for abc in combinations_with_replacement(
                [M//6+i*R for i in (-2,0,2,5)],3):
            d=total-sum(abc)
            assert reading((*abc,d),theta)==(6,-2,0,0,0,0)
            ctr["A4"]+=1
            options={abc[-1],M//6+6*R,d//2,M//5}
            for h in (-1,0,1):
                options.update((M//4-7*R+h,d-M//4-16*R+h))
                for t in abc:
                    options.add(t+d-M//2+theta*R+h)
            for u in options:
                v=d-u
                if abc[-1]<=u<=v:
                    n=sum(B(v+t,theta*R) for t in abc)
                    k=J(u)+J(v)
                    assert reading((*abc,u,v),theta)==(36,-3*(1+n),-6*k,2*(3-n),k,3*k)
                    ctr["A5"]+=1
                    kinds[n,k]+=1
        for a,b,c in product((-2,0,5),(-6,-3,0),(-1,0,1)):
            x,y=M//6+a*R,M//4+b*R
            v=M//2-x+c*R
            z=total-x-y-v
            if y<=z:
                assert reading((x,y,z,v),theta)==(6,-1,-4,0,2,2)
                ctr["B4"]+=1
        for a,b,c in combinations_with_replacement((-5,-4,-2,0,1),3):
            xyz=tuple(M//4+i*R for i in (a,b,c))
            v=total-sum(xyz)
            if v>=xyz[-1]:
                assert reading((*xyz,v),theta)==(6,-3,-8,0,12,0)
                ctr["C4"]+=1
        for x,j,k in product((M//6-2*R,M//6,M//6+5*R,M//5,3*M//14+R),
                             (0,R,2*R),(0,R,2*R)):
            y=x+j
            z=(total-x-y-k)//2
            v=total-x-y-z
            if j+v-z<=2*R:
                assert reading((x,y,z,v),theta)==(6,-2,0,0,0,0)
                ctr["D4"]+=1
        for abcde in combinations_with_replacement((-2,-1,0,1,2),5):
            p=tuple(M//6+i*R for i in abcde)
            v=total-sum(p)
            if p[-1]<=v:
                assert reading((*p,v),theta)==(150,-50,0,0,0,0)
                ctr["A6"]+=1
    assert {n for n,k in kinds}==set(range(4))
    assert {k for n,k in kinds}=={0,1,2}
    return ctr,kinds


def refine(q,s):
    parts=tuple(sorted(tuple(sorted(i for j in sub for i in s[j])) for sub in q))
    return parts


def obstruction():
    idx=[q for q in partitions(6,4) if sorted(map(len,q))==[1,1,2,2]]
    assert len(idx)==45
    total=Counter()
    for s in idx:
        for q,c in terms[4]:
            total[refine(q,s)]+=c
    assert len(total)==31+90
    for q,c in terms[6]:
        if len(q)==2:
            m=min(map(len,q))
            assert total[q]=={1:-30,2:-15,3:-9}[m]
            assert 3*c-total[q]==(-12 if m==1 else -6)
        else:
            assert total[q]==3
    assert 3*150-45*6==180
    return len(idx),len(total)


def ordinary():
    u=F(1,5)
    low=sum((2*u**(2*i+1)/(2*i+1) for i in range(15)),F())
    high=low+2*u**31/31/(1-u*u)
    assert F(4051348,10**8)<92-F(1134,5)*high<92-F(1134,5)*low<F(4051349,10**8)
    return float(92-F(1134,5)*high),float((460+F(1134,5)*high)/12)


def sample(h):
    # Small-integer toy, thresholds deliberately enlarged; checks only
    # the weighted congruence rewrite, not the asymptotic theorem.
    X=20000
    sp=list(range(2*X+3))
    for p in range(2,210):
        if p==sp[p]:
            for j in range(p*p,len(sp),p):
                if sp[j]==j:sp[j]=p
    def factors(n):
        while n>1:
            yield sp[n]
            n//=sp[n]
    def row(m):
        p=list(factors(m))
        if len(p)>3 or len(p)!=len(set(p)):return (0,)*6
        # Toy 1/6 collar [3,7], quarter [11,19], balance [97,373].
        x=p[0]
        if len(p)==1:return 1,0,0,0,0,0
        if len(p)==2:return 0,int(97<=x<=373),int(11<=x<=19),0,0,0
        x,y,z=p
        return 0,0,0,int(3<=x<=7 and z<97),int(97<=z<=373)*((11<=x<=19)+(11<=y<=19)),int(3<=x<=7 and 11<=y<=19)
    vals={m:row(m) for m in range(X+1,2*X+1,2)}
    coeff=(4,12,-15,-18,-9,-27)
    t=[sum(x) for x in zip(*vals.values())]
    assert all(t)
    tests=0
    for q in range(1,149,2):
        direct=sum(sum(a*b for a,b in zip(v,coeff)) for m,v in vals.items() if (m-h)%q==0)
        staged=[0]*6
        for m in range(X+1+(h-X-1)%q,2*X+1,q):
            if m%2:
                for j,v in enumerate(vals[m]):staged[j]+=v
        assert sum(a*b for a,b in zip(staged,coeff))==direct
        tests+=1
    return t,tests

if __name__=="__main__":
    print("shapes / A5 cells",*geometry())
    print("refinements / coefficients",*obstruction())
    print("ordinary",ordinary())
    for h in (-2,2):
        print("toy rows",h,*sample(h))
