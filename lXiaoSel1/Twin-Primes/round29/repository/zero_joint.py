"""A bounded sign change that removes both batch 05 gates in a projection model.
All inequalities are integer certificates (not finite tests on primes)."""
from fractions import Fraction as F
from functools import lru_cache
assert __debug__
Q=10**14
@lru_cache(None)
def logs(x,y):
    assert 2*y<=2*x<=9*y and y>0
    u=x-y;v=x+y
    t=u*Q//v
    s=0
    for k in range(40):
        s+=2*t//(2*k+1)
        t=t*u*u//(v*v)
    # u/v<=7/11; divisions cost <=4 per step for the power, plus one per summand.
    assert 4*Q*7**81 < 81*11**81
    return s,s+256
def lo(x,y):return logs(x,y)[0]
def hi(x,y):return logs(x,y)[1]
def ceil(a,b):return (a+b-1)//b
def upper_omega(M=500):
    # (1+log(v-1))/v on v in [2+i/M,2+(i+1)/M].
    w=[ceil((Q+hi(M+i+1,M))*M,2*M+i) for i in range(M)]
    m=M*(Q+hi(2,1))
    g=[F(m,3*M*Q)]
    for i in range(M):
        m+=w[i]
        g.append(F(m,(3*M+i+1)*Q))
    print('upper omega',float(max(g)))
    assert max(g)<F('.5644')
upper_omega()
Zmax=F('1.72323')+F('.24975')*F('.5644')/F('.6')
BUD=F('3.6099879500324')
def grid(N=6000):
    A=144*N//1000;B=272*N//1000
    assert N%1000==0
    # x+y index. Harmonic upper and lower sums for ordered pairs (x,y).
    top=[0]*(2*B+1); bot=top[:]
    for i in range(A,B):
        for j in range(A,B):
            top[i+j]+=ceil(Q,i*j)
            bot[i+j]+=Q//((i+1)*(j+1))
    # h(t) = integral of lambda times C times J. We only need signed lower.
    m2=F(lo(N-B,B),Q)+F(lo(B*(N-A),A*(N-B)),2*Q)
    def price(T):
        assert A<=T<3*N//8
        j2=F(hi(N-A,N-min(T,B)),2*Q)
        if T>B:j2+=F(hi(N-B,N-T),Q)
        # one labelled coordinate l, remaining pair; reciprocal 1/(1-l).
        j3=0
        for i in range(A,T):
            h=lo(N-i-1-B,B)
            if i>=B:h+=lo(N-i-1-A,A)
            j3+=h//(N-i)
        signed=m2-2*j2-F('0.33948')+F(j3,Q)-(F('1.38375')-m2)
        assert signed>0
        zz=Zmax**2-signed**2
        if T>=B:
            # 2/3 integral of remaining triple; upper harmonic at left endpoints.
            p=sum(top[s]*hi(max(A,min(B,N-T-s)),A)
                   for s in range(2*A,2*B))
            pf=F(2*p,3*Q**2)
        else:
            # 4 f minus 2 * integral log((1-x-y-a)/(1-x-y-min(t,1-b-x-y))).
            def j(s):
                t=max(A,min(T,N-B-s))
                return lo(N-A-s,N-t-s)
            p=sum(bot[s]*min(j(s),j(s+2)) for s in range(2*A,2*B))
            pf=4*F('.10642')-F(2*p,Q**2)
        return zz,pf,signed
    return price
if __name__=='__main__':
    price=grid()
    def report(x):
        t,z,p,s=x
        print(t,'sign, ZZ, PF, joint, margin',*[round(float(v),12) for v in (s,z,p,z+p/2,BUD-z-p/2)])
    def score(x):return x[1]+x[2]/2
    table=[(i,*price(i*6)) for i in range(144,375)]
    full=min(table,key=score)
    both=min((x for x in table if x[2]<F('.18') and x[1]<F('3.53')),key=score)
    for x in [full,both,table[272-144],table[-1],('1595/6000',*price(1595))]:report(x)
    print('best whole-scale, both',full[0],both[0])
    alt=[]
    z0,p0,s0=table[0][1:]
    for i,z,p,s in table:
        if p>F('.18'):continue
        beta=(p0-F('.18'))/(p0-p)
        v=s0+beta*(s-s0)
        alt.append((i,Zmax**2-v*v,F('.18'),v))
    report(min(alt,key=score))
    assert full[0]==234 and score(full)<F('2.940846')
    assert both[0]==266 and score(both)<F('2.944586') and both[1]<F('2.855001') and both[2]<F('.179171')
    assert score(full)<score(table[0]) and score(both)<min(map(score,alt))
    assert BUD-score(both)>F('.665402') and BUD-score(full)>F('.669142')
    assert price(1595)[1]<F('.179511') and score(('x',*price(1595)))<F('2.944545')
    assert table[-1][2]<F('.109485') and score(table[-1])<F('3.005715')
    assert table[128][2]<F('.166778') and score(table[128])<F('2.946124')

