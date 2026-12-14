"""R97r-J. Directed arithmetic for the original M-column, alpha=1.1, t=.475."""
from fractions import Fraction as Q

def baseline():
    K=Q('3.243310')
    a=Q('.189')
    tail=Q(2,5)*K*(1-5*a)**4/(24*120*a**5)
    core=Q('3.923040092010')-3*(Q('.0016771598')-tail)
    result=core+Q('.0380448410606582')
    assert tail < Q('.00001709219') and result < Q('3.95610474')
    print('tail, core, old directional result:',float(tail),float(core),float(result))
    return core


def ceil(n,d):
    return (n+d-1)//d

def linear(N,S):
    # price pair already multiplied by exp(-gamma)
    size=16*N+1
    fl,fh,Fl,Fh=([0]*size for _ in range(4))
    el=ceil(2*S,3*N*N)
    ll=lh=0
    ul=uh=4*N*S
    for i in range(N,size):
        if i>2*N:
            k=i-N
            ll+=Fl[k-1]+Fl[k]-el
            lh+=Fh[k-1]+Fh[k]+el
            fl[i]=ll//(2*i)
            fh[i]=ceil(lh,2*i)
        if i<=3*N:
            Fl[i]=2*S*N//i
            Fh[i]=ceil(2*S*N,i)
        else:
            k=i-N
            ul+=fl[k-1]+fl[k]-el
            uh+=fh[k-1]+fh[k]+el
            Fl[i]=ul//(2*i)
            Fh[i]=ceil(uh,2*i)
        assert fl[i]<=fh[i] and Fl[i]<=Fh[i] and fl[i]<=Fh[i]
    return fl,Fh

def directional(N=10000,V=10**5,S=10**15,J=100):
    assert V%1000==0 and N%(10*J)==0
    fl,Fh=linear(N,S)
    cache={}
    up=down=old=0
    for i in range(V//100,475*V//1000):
        k=i+1
        s=min(16*N,(100*V-200*k)*N//V,(100*V-175*k)*N//(3*V),(50*V-95*k)*N//V)
        assert 4875*N//1000<=s<=16*N
        if s not in cache:
            r=[s-N-l*(N//(10*J)) for l in range(1,J+1)]
            c1=sum(Fh[u]-fl[s] for u in r)
            c2=sum(Fh[s]-fl[u] for u in r)
            c3=J*(Fh[r[-1]]-fl[r[-1]])
            assert c1>=0 and c2>=0 and c3>=0
            cache[s]=(c1,c2,c3)
        c1,c2,c3=cache[s]
        if 182*V//1000<=i<206*V//1000:
            c1,c2,c3=2*c2,2*c1,2*c3
        up+=(V-i)*c1
        down+=(V-i)*c2
        old+=(V-i)*c3
    print('N,V,S,J, -A numerator, +A numerator, denominator:',N,V,S,J,up*400,down*400,V*V*J*S)
    vals=[Q(400*t,V*V*J*S) for t in (up,down,old)]
    print('new upper -A, new upper +A, control (common lower level):',*[float(x) for x in vals])
    return vals[:2]

if __name__=='__main__':
    core=baseline()
    a,b=directional()
    assert a==Q(18073245491900349509067200,10**27)
    assert b==Q(18027507732111350867049200,10**27)
    assert core+a<Q('3.93613314')
    assert Q('.79392356427062')-Q('.324331')-b>Q('.45156505')
    assert Q('.45156505')+Q('4.47929506')==Q('4.93086011')
    print('T1+B upper, T1+B lower diagnostics:',float(core+a),float(Q('.79392356427062')-Q('.324331')-b))

