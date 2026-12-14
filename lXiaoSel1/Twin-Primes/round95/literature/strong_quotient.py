"""Directed upper counts for strong-quotient.md; no solver required."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cm
from pathlib import Path
import importlib.util
p=Path(__file__).resolve().parents[2]/'round94/literature/least_low.py'
spec=importlib.util.spec_from_file_location('least_low',p)
g=importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
Q,K=g.Q,g.K
up,loghi,rho_int,display=g.up,g.loghi,g.rho_int,g.display
def grid(n=210000,m=40000):
    assert n%10500==0 and 182*n%1000==0
    G=[0]*(4*m+1)
    J=[0]*(4*m+1)
    for j in range(3*m,4*m):
        v=loghi(j+1-2*m,m)
        G[j+1]=G[j]+up(v,j-m)
        J[j+1]=J[j]+up(v*m,j*(j-m))
    central=tail=mid=0
    lower={}
    for i in range(182*n//1000):
        t=i+1
        if t*500<=69*n:
            ci=F(5*(n-t),3*n-5*t)
            if t*15<=2*n:
                idx=max(3*m,up((3*n-5*t)*m,2*n-10*t))
            else:
                idx=up((9*n-15*t)*m,4*n-15*t)
        else:
            ci=g.c_inv(t,n)
            idx=3*m
        assert idx<=4*m
        r=2*ci*(1+F(G[idx],Q))/K-1
        R=up(r.numerator*Q,r.denominator)
        assert 0<R<Q//4
        central+=Q+rho_int(i,n,R)
        if 25*i<3*n:
            tail+=loghi(20*(n-2*i),17*n-15*i)
        if 1000*t in (120*n,138*n,169*n,182*n):
            lower[1000*t//n]=[F(4*central,n*Q)*K,F(8*tail,n*Q)*K]
    for j in range(3*m,4*m):
        w1=min(F(2*(j+1)-3*m,10*(j+1)-5*m),F(3*m,5*(j+m)))
        w2=max(F(0),F(4*m,7*(j+m))-F(69,500))
        w=w1+w2
        mid+=up((J[j+1]-J[j])*w.numerator,w.denominator)
    avg=F(16*mid,Q)
    for f in (169,182):
        a,b=lower[f]
        print('endpoint upper: ',f,'/1000 central, middle, tail, total:',*[display(v) for v in (a,avg,b,a+avg+b)])
    a,b=lower[182]
    total=a+avg+b
    assert total<F('2.999')
    # Tiny true piece. Compare price of removed sample, not count savings.
    for i in (3,5,10):
        h=100000
        e=F(i,h)
        ci=F(5*(h-i),3*h-5*i)
        tiny=4*e*(2*ci+4*F(J[4*m],Q)+2*K*F(loghi(20,17),Q))
        ordinary=4*e*(1+2*F(g.loglo(2*(h-2*i),h),Q))
        print('tiny i/100000 upper, excess upper:',i,display(tiny),display(tiny-ordinary))

def test(q=7):
    n=cnt=0
    for s in range(2*q+1):
        for k in range(1,5):
            for vals in cm(range(q+1,3*q+1),k):
                w=vals[::-1]; a=w[0]
                if any(s+sum(w[:i])+3*w[i]>9*q for i in range(0,k,2)): continue
                if a+max(s,w[1] if k>1 else 0)<=4*q or a+2*s>6*q: continue
                n+=1
                for u in range(5*q+1):
                    cnt+=1
                    if k==4 and s<=q:
                        a,b,c,d=w
                        if u<=d: L,M,R=0,b+d,a+c
                        elif u<=c: L,M,R=d,a,b+c
                        elif u<=c+d: L,M,R=c,b+d,a
                        elif u<=6*q-b: L,M,R=c+d,a,b
                        elif u<=b+c: L,M,R=a,b+d,c
                        elif u<=6*q-d: L,M,R=b+c,a,d
                        else: L,M,R=a+c,b+d,0
                    else:
                        M=a+(w[-1] if k==4 else 0)
                        L=R=0
                        v=list(w[1:3])+([s] if s>q else [])
                        for x in sorted(v,reverse=True):
                            if L+x<=u:L+=x
                            else:R+=x
                    assert L<=u and M<=4*q and R<=6*q-u and M+R<=9*q-u
                    assert L+M+R==sum(w)+(s if s>q else 0)
    print('lists and placements tested',n,cnt)
if __name__=='__main__':
    test()
    grid()
