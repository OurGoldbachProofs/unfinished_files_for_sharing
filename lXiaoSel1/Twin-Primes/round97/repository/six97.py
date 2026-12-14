"""R97r-B. Check the lower, upper and integer third-position comparisons.
Run from this project's tree. Requires NumPy only for R96b replay.
"""
from fractions import Fraction as F
import sys,io,contextlib,hashlib
from pathlib import Path
from math import gcd,isqrt,prod
from itertools import combinations
assert __debug__

def log_iv(x,n=16):
    assert x>=1
    y=(x-1)/(x+1)
    s=sum(2*y**j/j for j in range(1,2*n,2))
    return s,s+2*y**(2*n+1)/((2*n+1)*(1-y*y))

def bounds():
    last=F(1,9)
    for t in map(F,('.13','.14','.15')):
        lo=3*(2/(1+t)*log_iv((F(2,3)-3*t)/t)[0]
             +2/(1+2*t-F(1,3))*log_iv(F(204*3,397))[0])
        hi=F('.64')/last
        assert lo-hi>F('.033')
        print('T bin',last,t,'available >',int(lo*10**6),'vs needed <=',-int((-hi*10**6)//1),'(millionths)')
        last=t
    upper=3*F(794,253)*log_iv(F(20,13))[1]**2/2*log_iv(F(27,20))[1]*log_iv(F(204,43))[1]
    assert upper<F('.409')
    assert 2+3*upper+F('.035')<F('3.263')<4
    assert F('.226')+F('.387')*(F(2,3)+F('.15'))+F('.204')<F('.747')
    print('six-pool total <',-int((-upper*10**6)//1),'(millionths)')
    d=F('.189')-F('.182')
    assert 8*d==F('.056')>F('.00647536')
    assert F('3.344')+2*8*d==F('3.456')

def stops():
    p=Path(__file__).resolve().parents[2]/'round96'/'lead'/'third96.py'
    assert hashlib.sha256(p.read_bytes()).hexdigest().lower().startswith('c6577243')
    sys.path.insert(0,str(p.parent))
    import third96
    with contextlib.redirect_stdout(io.StringIO()):
        R=third96.receipts(6000)
    assert len(R)==100
    mx=[max(x[h][0] for x in R.values()) for h in (0,1)]
    assert mx==[343087738606213,727336118095]
    assert mx[0]<35*10**13 and mx[1]<10**12
    print('100 stop rows. max P, O (1e-16):',*mx)

def witness():
    # The four examples use true arithmetic inputs, not the asymptotic cutoffs.
    # p and l_1,l_2,l_3 give a credited O cell at t=3.
    X=2**144;p,l1,l2,l3=894186211,506683,63361,173
    assert X**206 < p**1000 <= X**207
    M=6000
    i,l,k=1990,1675,780
    for z,t in zip((l1,l2,l3),(i,l,k)):
        assert X**t < z**(2*M)*p**t
        assert z**(2*M)*p**(t+1)<=X**(t+1)
    m=i+l;U=M-m-k
    g=min(k//2,(8*M*43-3*(k+1)*793)//(2*793))
    E=min(4*k,U-3+g)
    assert M//15<=k<3*M//20 and M//4<=m<2*M//3 and g>3
    assert E>max(U,2*(k+1)) and U<2*k
    assert max(k+1,m+1-M//3)<=l<=min((m-1)//2,M+g-m-k-5)
    print('O cell j,i,l,k,U,g,E',206,i,l,k,U,g,E)
    tab=set()
    for r,h,co,u,base in [(2753,-2,189885201,33,5),(2753,2,189885158,33,3),
                            (7574927,-2,4416825,27,11),(7574927,2,4416794,27,3)]:
        q=co*(1<<u)+1
        # Each prime divisor of q equals 1 modulo 2^u, by the order of base.
        assert q<2**(2*u) and pow(base,(q-1)//2,q)==q-1
        P=p,l1,l2,l3,r,q
        assert len(set(P))==6
        for z in P[:-1]:
            assert z>=2 and all(z%b for b in range(2,isqrt(z)+1))
        n=prod(P);out=n+h
        assert X+3<out<2*X-3 and gcd(out,30)==1 and gcd(out,7*11*13*17*19*23)>1
        assert (h==2)==(out%3==1) and n%3 and (n+2*h)%3==0
        assert q**1000 > X**253 and r**1000<=X**204
        assert l3<r<l2 or X<p*r**6
        assert l1**6*p<X and l3**20*p**3<X**3
        assert min(P)==l3 and l3**100>X
        # Exact minimal-quotient label and count all possible Y pairs, not just designated ones.
        Y=sum(a**6*p<X and (a*b*l3**3)**2*p>X for a,b in
              combinations(sorted((l1,l2,r,q),reverse=True),2))
        assert 1<=Y<=3
        # Symbolic numerator of F on the half-cube: log(n/d^2)^2, vector of prime logs.
        mtx=[[0]*6 for _ in range(6)]
        for m in range(64):
            v=[1-2*((m>>j)&1) for j in range(6)]
            D=prod(z for z,x in zip(P,v) if x<0)
            if D*D<n:
                for a in range(6):
                    for b in range(6):
                        mtx[a][b]+=prod(v)*v[a]*v[b]
        assert not any(map(any,mtx))
        tab.add(out)
        print('r h q Y F:',r,h,q,Y,0)
    assert len(tab)==4 and all(a+2 not in tab for a in tab)
if __name__=='__main__':bounds();witness();stops()
