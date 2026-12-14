"""R95-L4. Rational certificate for the total-variation budget on actual marks."""
from fractions import Fraction as F
from math import factorial as fac, log
assert __debug__
delta,cut,end=F('.0225'),F('.068'),F('.01125')
gamma_hi=sum(F(1,k) for k in range(1,101))-sum(2*F(9,11)**(2*j+1)/(2*j+1) for j in range(60))*2
assert gamma_hi < sum(2*F(2,7)**(2*j+1)/(2*j+1) for j in range(30))
# e^gamma > exp(H_60- log61) > 1.75 by rational comparison
H60=sum(F(1,k) for k in range(1,61))
assert sum(H60**i/fac(i) for i in range(30))>F(7,4)*61
assert F(4,7)/(2*(F('.243')-end))<F(5,4)
C=8*F('.286')/cut*(F(5,12)+F(9,10)+(F(1,3)+F(81,10))/24)
assert C<F('56.13')
assert 2*F('.243') < F('.5')-end
assert 2*delta+end<cut
assert 7*(F('.5')+delta)+5*cut==F('3.9975')
assert 19*(F('.5')+delta)+cut==F('9.9955')
N,Q=4000,10**22
u=[Q]*(N+1)
B=N*Q
for i in range(N+1,14*N+1):
    u.append((B+i-1)//i)
    assert 0<=u[-1]<=u[-2]
    B+=u[i]-u[i-N]
S=[0];T=[0]
for i in range(14*N):
    S.append(S[-1]+u[i])
    T.append(T[-1]+(i+1)*u[i])
# J(z)-J(z+1)=2 int rho(t) min((t-z)_+,1)dt
def jdiff(z):
    i=min(14*N,int(N*z)); j=min(14*N,i+N)
    return 2*(T[j]-T[i]-i*(S[j]-S[i])+N*(S[-1]-S[j]))
def hi(t,N=12):
    n=-((-t*10**N)//1)
    return str(n//10**N)+'.'+str(n%10**N).zfill(N)
for a in map(F,('.00003','.001','.003','.005','.006','.0075','.008','.009','.01','.01125')):
    m=2000
    J=F(sum(jdiff(delta*m/(a*i)-1) for i in range(1,m+1)),m*Q*N*N)+F(4*15,fac(14))
    tiny=180*a/fac(int(F('.5')/a-8)) if a>=F('.001') else 180*a/fac(500)
    err=F('28.065')*a*a+F('2.288')*a*J+tiny
    print('a, rough-cut TV, total TV, error/a^2',a,hi(2288*a*J/1000),hi(err),hi(err/(a*a),3))
print('short coefficient <',hi(C,6))
# True finite check, above asymptotic scale. Use logarithms only in this illustration.
def sample(X=2**18):
    import math
    N=2*X+3
    least=list(range(N))
    for p in range(2,math.isqrt(N-1)+1):
        if least[p]==p:
            for i in range(p*p,N,p):
                if least[i]==i: least[i]=p
    for h in (-2,2):
        rows=count=neg=0
        for n in range(X+1,2*X+1):
            if least[n+h]!=n+h:continue
            p=least[n]
            if p**6>X:continue
            y=n//p
            while y%p==0:y//=p
            ds=[(1,1)]
            while y>1:
                r=least[y];ds+=[(r*d,-s) for d,s in ds]
                while y%r==0:y//=r
            f=lambda d:max(0,1-2*log(d)/log(n))**2
            F0=sum(s*f(d) for d,s in ds+[(p*d,-s) for d,s in ds])
            F1=sum(s*(f(d)-f(p*d)) for d,s in ds)
            assert abs(F0-F1)<1e-11
            rows+=1; count+=int(n%(p*p)==0);neg+=int(F0< -1e-10)
        print('test only a=1/6, shift/rows/p^2/negative',h,rows,count,neg)
sample()
