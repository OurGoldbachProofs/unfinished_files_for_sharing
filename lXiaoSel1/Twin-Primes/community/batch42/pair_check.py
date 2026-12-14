"""Batch42: rational endpoint/shape checks, finite residues, exact M6 test."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd,lcm,prod

D=Q(".165")
F=Q(".164")
J=Q(".1645")
lo_x,hi_x=Q(".079"),Q(".080")
lo_y,hi_y=Q(".0835"),Q(".084")
P=(5,7,11,13)
I=P[:2]
II=P[2:]
sets=[t for k in range(len(P)+1) for t in combinations(P,k)]

def endpoints():
    assert lo_x+lo_y==Q(".1625")>Q(".162")
    assert hi_x+hi_y==F<D and D-J==J-F==Q(".0005")
    end=1+Q(".32")+Q(".02")+2*(D+F)
    assert end==Q("1.998")
    assert (J-F)/8==Q(1,16000)
    assert lo_x+lo_y+lo_x==Q(".2415")
    assert 2*lo_x==Q(".158")
    assert Q(".84")-F-Q(".071")==Q(".605")
    assert Q(".84")-F-Q(".091")==Q(".585")
    assert Q(".84")-F-hi_x==Q(".596")
    assert 1-(F+Q(".071"))/Q(".84")>Q(".72")
    assert 1-Q(".091")/Q(".84")>Q(".89")
    assert 1-(F+hi_x)/Q(".84")>Q(".70")
    return end,(J-F)/8

def m6():
    rows=wrong=exact=0
    for es in product(range(4),repeat=4):
        q=prod(p**e for p,e in zip(P,es))*17
        expected=int(sum(es[:2])==sum(es[2:])==1)
        val=bad=0
        for v,w in product(I,II):
            for E in sets:
                d=prod(E)
                s=(-1)**len(E)
                val+=s*int(q%(v*w*d)==0)
                bad+=s*int(q%lcm(v*w,d)==0)
        assert val==expected
        rows+=1
        exact+=expected
        wrong+=bad!=expected
    assert wrong>0 and exact==4
    return rows,exact,wrong

def roots():
    # Both q rows are integral on two classes modulo 6 p p'.
    # Their forced tag products are above |r-r'| and below p,p'.
    p,pp,r,rr=41,43,7,11
    base=6*p*pp
    root=[s for s in range(base) if gcd(s,6)==1
          and (r*s-2)%p==0 and (rr*s-2)%pp==0]
    assert len(root)==2
    tags=[(13,17),(13,19),(17,23),(19,23),(23,29)]
    compat=0
    for A,B in product(tags,repeat=2):
        f,g=prod(A),prod(B)
        t=lcm(f,g)
        hit=0
        for s0 in root:
            for i in range(t):
                s=s0+i*base
                q,qq=(r*s-2)//p,(rr*s-2)//pp
                if q%f != 0 or qq%g != 0:
                    continue
                # No extra root on the opposite leg at a forced prime.
                assert all(qq%v!=0 for v in A)
                assert all(q%v!=0 for v in B)
                hit+=1
        if gcd(f,g)==1:
            assert Q(hit,2*t)==Q(1,f*g)
            compat+=1
        else:
            assert hit==0
    return len(tags)**2,compat

def signs():
    v,w,n=Q(".0795"),Q(".08375"),Q(".845")
    ens=[]
    for a,m in ((Q(".0705"),3),(Q(".0905"),1),(Q(".0797"),3)):
        u=n-v-w-a
        E=(v,w,a,u)
        assert u>D and v+w<D
        pairs=[x+y for x,y in combinations(E,2) if x+y<=D]
        assert len(pairs)==m and v+w+a>D
        ans=0
        for j in range(5):
            for S in combinations(E,j):
                if sum(S)<=D:
                    ans-=(-1)**j*(1-sum(S)/n)
        expected=1-a/n if m==1 else -1+(v+w+a)/n
        assert ans==expected
        ens.append(ans)
    assert ens[0]<-Q(".72") and ens[1]>Q(".89") and ens[2]<-Q(".70")
    return ens

if __name__=="__main__":
    assert __debug__
    print("endpoint, one-coordinate tail saving",*endpoints())
    print("M6 rows, exactly one each, cases missed by lcm",*m6())
    print("paired CRT, compatible",*roots())
    print("four-prime shape signs",*signs())
