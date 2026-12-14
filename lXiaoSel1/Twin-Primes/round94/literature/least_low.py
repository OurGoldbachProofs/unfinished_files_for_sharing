"""Upper (ceiling) replay for least-low.md. Python 3, integer-only assertions."""
from fractions import Fraction as F
from math import isqrt
Q=10**24
K=F(324331,100000)
def up(a,b): return -((-a)//b)
def loglo(a,b):
    # Q*log(a/b): lower, error <300 units. For y=(a-b)/(a+b)
    # each y^(2j+1) truncation costs <5 units by induction.
    assert b<=a<=2*b
    y=(a-b)*Q//(a+b); yy=y*y//Q
    z=0; t=y
    for j in range(24):
        z+=2*t//(2*j+1); t=t*yy//Q
    return z
def loghi(a,b):
    return loglo(a,b)+300
def exphi(R):
    # Q*exp(R/Q) upper. 25!/(1/2)^25 >10^32.
    assert 0<=R<=Q//2
    t=z=Q
    for j in range(1,25):
        t=t*R//(Q*j); z+=t
    return z+100
def rho_int(i,n,R):
    # int_0^(R/Q) rho_(i/n); returned as a scaled upper integer
    E=exphi(R)
    tlo=loglo(n,n-2*i)
    if R>tlo+300: # z>=1/2 branch reached
        # 1-(n-2i)^2 t1/(2i(n-i)) + 2 log[2(1-x)/(1+exp(-r))]
        head=0 if not i else Q-((n-2*i)**2*tlo//(2*i*(n-i)))
        # at i=0 the first integral is zero
        W=Q*Q//E
        return head+2*loghi(2*(n-i)*Q,n*(Q+W))
    if R<=tlo and i:
        return (up(Q*(n-i)*(E-Q),i*(E+Q))
                - ((n-2*i)**2*R//(2*i*(n-i))))
    return R
def c_inv(i,n):
    return F(7*(n-i),4*n-7*i) if 7*i<=n else F(2)
def grid(n=350000,m=56000):
    assert 182*n%1000==0 and 4*n%35==0
    central=tail=mid=tiny_mid=0
    for i in range(182*n//1000):
        r=2*c_inv(i+1,n)/K-1
        R=up(r.numerator*Q,r.denominator)
        assert 0<R<Q//4
        central+=Q+rho_int(i,n,R)
        if 35*i<4*n:
            tail+=loghi(28*(n-2*i),24*n-21*i)
    for j in range(3*m,4*m):
        v=loghi(j+1-2*m,m)
        mid+=up(v*m*m,j*(j-m)*(j+m))
        tiny_mid+=up(v*m,j*(j-m))
    return (F(4*central,n*Q)*K,F(64*mid,7*Q),F(8*tail,n*Q)*K,F(4*tiny_mid,Q))
def display(v,b=12):
    j=up(v.numerator*10**b,v.denominator)
    return str(j//10**b)+'.'+str(j%10**b).zfill(b)
def check():
    central,mid,tail,tiny_mid=grid()
    total=central+mid+tail
    print('upper central, middle, tail, total:',*[display(v) for v in (central,mid,tail,total)])
    assert total<F('3.05')
    assert K*F('1.570262019')>F('5.0928465')
    assert K*F('1.570262020')<F('5.0928466')
    i,n=3,100000
    e=F(i,n)
    tiny=4*e*(2*c_inv(i,n)+tiny_mid+2*K*F(loghi(7,6),Q))
    tiny_model=4*e*(1+2*F(loglo(2*(n-2*i),n),Q))
    print('tiny upper / ordinary lower (floor on 2nd)',display(tiny),tiny_model.numerator*10**12//tiny_model.denominator,'/1e12')
    print('ordinary remaining upper',display(F('2.746262020')-tiny_model))
    for b in ('2.7465657','2.7466261'):
        print('remaining threshold floor', ((F(b)-tiny)*10**12).__floor__(),'/1e12')
        assert F(b)-tiny>F('2.746262020')-tiny_model+F('.000030')
def integer_test(X=2**19):
    # The tiny cutoff and asymptotic x prices are not tested here.
    # Exact weighted order, both signs and second least sieving.
    N=2*X+3
    lp=list(range(N))
    for p in range(2,isqrt(N-1)+1):
        if lp[p]==p:
            for i in range(p*p,N,p):
                if lp[i]==i: lp[i]=p
    from math import log,tanh
    for h in [-2,2]:
        pair=triple=raw=matches=0
        for n in range(X+1,2*X+1):
            p=lp[n]; r=n//p
            if r<=1 or lp[n+h]!=n+h or lp[r]==p: continue
            x=log(p)/log(n)
            if x>.182: continue
            q=lp[r]; w=r//q
            if w>1 and not(q<w and lp[w]==w): continue
            y=log(q)/log(n)
            c=max((4/7-x)/(1-x),.5)
            z=1-x-y if w>1 else 0
            es=[x,y,z] if w>1 else [x,y]
            direct=sum((-1)**j.bit_count()*max(0,1-2*sum(ii for k,ii in enumerate(es) if j>>k&1))**2 for j in range(1<<len(es)))
            pair+=w==1; triple+=w>1
            t=0 if w==1 else log(z/y)
            D=4*x*(1-x); rho=1 if w==1 else (2/(1+z/y) if z>=.5 else 1-x/(2*(1-x))-(1-x)/(2*x)*tanh(t/2)**2)
            assert abs(direct-D*rho)<2e-13
            for s in (3,3.25,3.5,3.75,4):
                included=y>=c*(1-x)/s
                assert included==(t<=log(s/c-1))
                raw+=1; matches+=included
        print('h, pair, triple, labels, sifted',h,pair,triple,raw,matches)
        assert pair*triple>0
if __name__=='__main__':
    check(); integer_test()
