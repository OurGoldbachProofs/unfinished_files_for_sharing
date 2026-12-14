"""LD46: exact rational certificate.  Run with assertions enabled."""
from weighted45 import F, comb, factorial, linear, prefix
C=F(40,49)
K=F('3.243310')
def marks(N):
    assert N%280==0
    S=2450*N*N
    c=S*40//49
    def m(i):
        x=min(4*i,N)
        # S*max{ 4t-8t^2 at t=min(i/N,1/4), 4i(N-i)/N² - .26 }
        a=S*x*(2*N-x)//(2*N*N)
        b=S*4*i*(N-i)//(N*N)-S*13//50
        return c-max(a,b)
    return S,c,m

def first(N=20000,R=700000,S=10**14):
    Q,c,m=marks(R)
    fl,Fh=linear(N,S)
    base=C*F(7*Fh[42*N//10],S)
    total=0
    for i in range(R//7+1,11*R//40+1):
        t2=(6*R//5-2*i if 5*i<=R else min(R-i,2*R-5*i))
        s=(7*N*t2)//(2*R)
        assert 2*N<s<=4*N and 0<m(i)<=m(i-1)
        total+=7*fl[s]*m(i)//i
    low=F(total,S*Q)
    print('base, mark, initial',float(base),float(low),float(base-low))
    return base-low

def excess(N=14000,Q=10**8):
    a=N//7; b=11*N//40
    S,c,m=marks(N)
    assert 2*m(a)==c and 3*m(b)>c
    wd=24
    def pack(lo,hi,tilt=False):
        seq=[0]*lo+[((Q+i-1)//i)*(m(i) if tilt else 1) for i in range(lo,hi)]
        return sum(seq),int.from_bytes(b''.join(i.to_bytes(wd,'little') for i in seq),'little')
    s,f=pack(a,b); t,g=pack(b,N); _,tilt=pack(a,b,True)
    assert S*(s+t)**5<256**wd
    size=wd*(N+1)
    mask=(1<<(8*size))-1
    def powers(x):
        p=[1]
        for n in range(5):
            p.append((p[-1]*x)&mask)
        return p
    p=powers(f);q=powers(g)
    def get(table,h):
        return int.from_bytes(table[wd*h:wd*(h+1)],'little')
    e=F(0)
    for k in range(4,7):
        num=0
        for j in range(2,k):
            mul=(p[j-1]*q[k-1-j])&mask
            t0=((f*mul)&mask).to_bytes(size,'little')
            t1=((tilt*mul)&mask).to_bytes(size,'little')
            for h in range((k-1)*a,N-a):
                l=max(a,N-h-(k-1))
                if j+(l<b)<3:
                    continue
                coeff=j*get(t1,h)+get(t0,h)*((m(l) if l<b else 0)-c)
                assert coeff>=0
                num+=comb(k-1,j)*coeff*((N*Q+l-1)//l)
        v=K*num/(factorial(k)*Q**k*S)
        print(k,'excess',float(v))
        e+=v
    return e

def high():
    z=F(3,7)
    lo=2*sum(z**i/i for i in range(1,49,2))
    v=K*(F(6,7)-C*lo)
    print('high',float(v))
    return v

def savings(replay):
    sums=[7712731089046,2556258583316,2355584497514,24075655104124]
    if replay:
        assert prefix(3500)==(46768544860560,2*10**15)
    v=(C*(sums[0]+sums[2])+(C-F(1,2))*(sums[1]+sums[3]))/10**15
    print('savings',float(v))
    return v

if __name__=='__main__':
    import sys
    assert __debug__
    result=first()+excess()+high()-savings('--replay' in sys.argv)
    D=10**12
    assert result<F('3.031815279866')
    print('upper in 1e-12',-((-result*D)//1))
