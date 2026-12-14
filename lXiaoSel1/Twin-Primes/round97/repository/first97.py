"""R97r-P. Directed integral for the loss; finite shape/cut checks only."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations_with_replacement, combinations

def mass(N=20000):
    # On [.22,.285], y>=.57-x; on [.285,1/3], y>=x.
    # Couple the two endpoints by bounds, not by assuming monotonicity of product.
    U = 10**19
    def prices(t):  # log t via 2*atanh
        a,b=t.numerator-t.denominator,t.numerator+t.denominator
        assert 0 <= 4*a <= b
        c,d,w=a,b,0
        for j in range(15):
            w+=2*U*c//((2*j+1)*d)
            c,d=c*a*a,d*b*b
        return w,w+15+(2*U*c*b*b+31*d*(b*b-a*a)-1)//(31*d*(b*b-a*a))
    lo=hi=0
    for l,r,fun,inc in [(Q(22,100),Q(285,1000),lambda x:Q(43,100)/(Q(57,100)-x),True),
                       (Q(285,1000),Q(1,3),lambda x:(1-2*x)/x,False)]:
        h=(r-l)/N
        x=l;L,R=prices(fun(x))
        for j in range(N):
            y=l+(j+1)*h
            ll,rr=prices(fun(y))
            D=(y*(1-y));d=(x*(1-x))
            lo+=int(h*(L if inc else ll)/D)
            hi+=int(h*(rr if inc else R)/d)+1
            x,L,R=y,ll,rr
    print("1 - 2J, times 1e19",U-2*hi,U-2*lo)
    assert Q(U-2*hi,U)>Q(".69490")
    assert Q(U-2*lo,U)<Q(".69494")
    print("i=1, -[Q], via lower .6949",Q(".69490")*8,16-Q(".69490")*8)

def tests(N=200,delta=Q(1,1000)):
    # rational mesh of *output* shapes, not a distribution test
    def parts(n,j,a):
        if j==1:
            if n>=a: yield (n,)
            return
        for p in range(a,n//j+1):
            for z in parts(n-p,j-1,p): yield (p,)+z
    def g5(s,t):
        assert Q(1,2)+delta<s+t<Q(137,224)
        assert t<Q(1,2) and 4*s+t<Q(41,32)
    cnt=[0]*7; wall=[0]*7;loss=0
    for j in range(1,7):
        for tup in parts(N,j,(165*N+999)//1000):
            v=[Q(x,N) for x in tup]
            cuts=[(sum(a),(-1)**u) for u in range(j+1) for a in combinations(v,u)]
            if any(abs(s-Q(1,2))<=2*delta for s,_ in cuts):
                wall[j]+=1;continue
            val=sum(c for s,c in cuts if s<Q(1,2)-delta)
            if j==3:
                x,y,z=v
                if z<Q(1,2):
                    assert val==-2
                    if x<=Q(".22"):g5(x,y);val+=2
                    elif x+y<=Q(".57"):
                        assert x<=y<=Q(3,4)*(x+y) and Q(1,2)+delta<x+y<Q(4,7)
                        val+=2
                    else:
                        assert y>=max(x,Q(".57")-x)
                        loss+=1;continue
            if j==5:
                x,y,z,t,w=v
                if x+y+z>Q(1,2):g5(x,y+z)
                elif x+y+t>Q(1,2):g5(x,y+t)
                else:g5(t,w)
                val=0
            assert val==(j==1)
            cnt[j]+=1
    print("outside (not loss), close, loss",cnt[1:],wall[1:],loss)
    assert Q(".61")<Q(137,224) and Q("1.27")<Q(41,32)
    assert Q(".57")<Q(4,7) and Q(".165")<Q(1,6)
    assert Q(".625")-Q(".75")*Q(".165")==Q(".50125")
    assert Q(".625")-Q(".75")*Q(".14")==Q(".52")
    for m in range(12,40):
        for j in range(m):
            for n in range(2*m):
                w=sum((-1)**(s-j)*comb(s,j)*comb(n,s) for s in range(j,m))
                assert abs(w-(n==j))<=comb(m,j)*comb(n,m)
    print("signed factorial tests",sum(2*m*m for m in range(12,40)))

if __name__=="__main__":
    assert __debug__
    mass()
    tests()
