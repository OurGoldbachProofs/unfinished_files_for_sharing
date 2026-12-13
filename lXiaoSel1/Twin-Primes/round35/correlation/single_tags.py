"""R35 single-tag tables. No external packages. All decisions are rational."""
from fractions import Fraction as F
assert __debug__
N=600000
Q=10**14
sixth=F(1,6)
alpha=F('.18')
gain_l={sixth:F('.08871853282407'),alpha:F('.10847357958622')}
def loglo(x):
    z=(x-1)/(x+1)
    assert 0<=z<=F('.5')
    return 2*sum(z**j/j for j in range(1,66,2))
def logup(x):
    z=(x-1)/(x+1)
    return loglo(x)+2*z**67/(67*(1-z*z))
def L(a):
    assert sixth<=a<=F('.25')
    gain=gain_l[max(u for u in gain_l if u<=a)]
    return F(7,2)*loglo(F(3))-4*logup(6*a/(1-a))+gain
def ceil(n,d):
    return (n+d-1)//d
# T(u)=u omega(u) at grid i/N.
T=[Q]*(2*N+1)
for i in range(2*N,5*N):
    T.append(T[i]+ceil(T[i+1-N],i-N))
def exact(x):
    y=N*x
    assert y.denominator==1
    return int(y)
def band(r,s):
    R=exact(r);S=exact(s)
    assert N//6<=R<S<=N//2
    return F(sum(ceil(N*T[ceil(N*(N-i),R)],i*(N-i-1)) for i in range(R,S)),Q)
du=F('1.000914')   # R35 caps
kap=F('3.269')
def check(cuts,*rows):
    a=cuts[0];last=cuts[-1]
    assert last<=F(1,3) and all(cuts[j]<cuts[j+1] for j in range(len(cuts)-1))
    fm=sum(band(x,y) for x,y in zip(cuts,cuts[1:]))+band(last,F(1,2))
    for v,w in rows:
        d=F(v)
        assert F('.4')<d<=F('.5') and 2*last+d>=1
        s=logup((1-d)/d)
        z=L(a)-du*fm-(kap-du)*s
        print(' '.join(str(i) for i in cuts),d,float(fm),float(L(a)),float(z))
        assert z>F(w)
check([alpha,F('.285')],('.5','.35226'),('.47','.07976'),('.4613','.00046'))
check([F('.2'),F('.295')],('.5','.27797'),('.47','.00548'))
check([sixth,F('.22'),F('.303')],('.5','.56123'),('.45','.10609'),('.4385','.00044'))
check([sixth,F('.2'),F('.245'),F('.311')],('.5','.64234'),('.43','.00308'))
