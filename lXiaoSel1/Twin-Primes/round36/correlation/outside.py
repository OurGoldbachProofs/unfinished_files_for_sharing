"""R36b. Reweighted rejected two-mark cells, including those past 0.6.
Run py -3 -B outside.py. No external packages."""
from fractions import Fraction as F
assert __debug__
Q=10**15
def ceil(a,b):
    assert b>0
    return (a+b-1)//b
def loglo(n,d):
    assert d<=n<=3*d and d>0
    u=n-d;v=n+d
    h=Q*u//v
    s=0
    for k in range(26):
        s+=2*h//(2*k+1)
        h=h*(u*u)//(v*v)
    return s
def loghi(n,d):
    return loglo(n,d)+128
def gain(R):
    assert R%600==0
    # Work throughout in multiples of 1/M. All formulas below are directed.
    C=600*193*665; M=C*R
    assert loghi(125,71)*125<71*Q
    assert F(3269,1000)*F(71,125)<F(93,50)
    def arc(A,B,a,b,up):
        # integral of 4/(A/M-Bw), dw/w, between a/M and b/M.
        if a==b:return 0
        assert 0<a<b and A>B*b
        n=b*(A-B*a)
        d=a*(A-B*b)
        if up:return ceil(4*M*loghi(n,d),A)
        return (4*M*loglo(n,d))//A
    count=[0]*3;kept=[0]*3;tot=[0]*3
    caps=[(F(1,6),0),(F('.18'),0),(F('.2'),0)]
    for i in range(R//7+1,R//5):
        for j in range(max(2*R//15,(R-i)//6+1),min(i-1,3*R//20)):
            if 1000*(i+3*j)>608*R:continue
            u=i*C;U=u+C;v=j*C;V=v+C
            assert 7*u>M and U<=M//5 and V<u and 20*V<=3*M and u+6*v>M
            x=3*M//5-U-V;y=x+2*C
            assert x>V and y<4*(17*M//200) and U-v+8*M//15<3*M//5
            # lower bound of 2/x log((x-v)/v), may be negative
            if x>=2*V:base=2*M*loglo(x-V,V)//x
            else:base=-(ceil(2*M*loghi(V,x-V),x))
            # Loss on v+w>4/15. T = 2*(1-u-5v/2) rounded down.
            T=2*M-2*U-5*V
            a=4*M//15-V
            b=max(a,min(V,(93*y)//193))
            z=max(a,min(b,(93*T)//665))
            assert 193*(93*y//193)==93*y and 665*(93*T//665)==93*T
            cost=arc(T,5,a,z,True)+ceil(93*Q*M*(b-z),50*z*b)-arc(2*y,2,a,b,False)
            assert cost>=0
            # Save on w in [.085,min(v,4/15-v)], with two disjoint routing prices.
            c=(M-3*u-v)//4
            extra=0
            for xi,X,Z,H,J in ((u,U,V,0,c),(v,V,U,c,M)):
                A=max(17*M//200,M//5-xi,H)
                B=min(v,4*M//15-V,4*M//15-X,M-4*Z-X,2*M//5-4*Z//5-X,J)
                if A>=B:continue
                for l,r,D,E in ((A,min(B,M//4-X),M+xi-2*(u+v),1),
                                (max(A,M//4-xi),B,2*M-3*X-2*(u+v),5)):
                    if l>=r:continue
                    assert D-E*r>=2*y-2*r and D-E*l<=6*l
                    assert 2*y-2*r>=2*r
                    extra+=max(0,arc(2*y,2,l,r,False)-arc(D,E,l,r,True))
            h=0 if 5*(U+3*V)<3*M else (2 if 5*(u+3*v)>3*M else 1)
            count[h]+=1
            if base+extra>cost:
                kept[h]+=1
                value=(base+extra-cost)//((i+1)*(j+1))
                tot[h]+=value
                caps=[(cut,prev+value*(U<=cut*M)) for cut,prev in caps]
    print(R,count,kept,tot,[(cut,val,val/Q) for cut,val in caps])
    if R==24000:
        assert [n for _,n in caps]==[4616002882156,6262422744738,6888833836265]
        assert tot[2]==274677572732
        assert F('2.3536654')-F('.003458420006558')+F(sum(tot),Q)>F('2.3570958')
    return sum(F(v,Q) for v in tot)
if __name__=='__main__':
    assert gain(24000)==F(".006888833836265")
