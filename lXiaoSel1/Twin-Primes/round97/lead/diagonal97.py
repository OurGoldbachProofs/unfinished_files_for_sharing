"""R97z.7. Integer-directed cubature; actual paired signs and divisibility line, no non-stdlib packages."""
from hashlib import sha256
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import sys

ld=Path(__file__).resolve().parents[1]/'long-divisors'
assert sha256((ld/'refund65.py').read_bytes()).hexdigest()=='2b3b2ff84698b8f670b2c11c20ce9bea3636931df6324127c5408ba3d64b0cd2'
sys.path.insert(0,str(ld))
from refund65 import curve
g=curve()[1]
S=10**10;T=10**18
l=[int(x*S) for x in g[:4800]]+[S]*6000
h=[min(S,x+4) for x in l]
def inner():
    n=10000
    s=0;m=0
    for i in range(2060,2500):
      for j in range(i,4998-i-1):
        a=max(0,l[i]+l[j]-h[i+j+2])
        s+=T*n*2*(l[i]**2+a*a)//(S*S*(i+1)*(j+1)*(n-i-j)*(1+(i==j)))
        m+=1
    print('triple',m,s)
    assert (m,s)==(192721,33350016617224573)
    return s
def sq(a,b):return max(abs(a),abs(b))**2
def quad(n):
    step=10000//n
    assert n*step==10000 and n%500==0
    a=l[::step];b=h[step::step]
    d=[S-t for t in h[2*step::step]];e=[S-t for t in a]
    total=cnt=0
    for s in [1,2,3]:
      for i in range(206*n//1000,n//4+1):
       for j in range(i,(n-s-i)//3+1):
        L=a[i]+a[j]-S+d[i+j];H=b[i]+b[j]-S+e[i+j]
        U=b[i]**2+sq(L,H)
        for k in range(j,(n-s-i-j)//2+1):
          r=n-s-i-j-k
          span=24 if i==r else 6 if i==k or j==r else 2**((i==j)+(j==k)+(k==r))
          A=a[i]+a[k]-S+d[i+k];B=b[i]+b[k]-S+e[i+k]
          C=a[i]+a[r]-S+d[i+r];D=b[i]+b[r]-S+e[i+r]
          E=L+a[k]-S+d[i+k]+d[j+k];F=H+b[k]-S+e[i+k]+e[j+k]
          G=L+a[r]-S+d[i+r]+d[j+r];I=H+b[r]-S+e[i+r]+e[j+r]
          J=A+a[r]-S+d[i+r]+d[k+r];K=B+b[r]-S+e[i+r]+e[k+r]
          M=E+a[r]-S+d[i+r]+d[j+r]+d[k+r]
          O=F+b[r]-S+e[i+r]+e[j+r]+e[k+r]
          v=U+sq(A,B)+sq(C,D)+sq(E,F)+sq(G,I)+sq(J,K)+sq(M,O)
          den=6*span*i*j*k*r*S*S
          total+=(v*T*n*(4 if s==2 else 1)+den-1)//den
          cnt+=1
    print('quad',n,cnt,total)
    assert (cnt,total)==(932008,10092018685345152)
    return total

def directed():
    I=Fr(inner(),T)
    J=Fr(324331,100000)*quad(2000)/T
    assert I>Fr('.0333500166172245') and J<Fr('.0327315451223668')
    assert I-J>Fr('.00061847149')
    # log(250/206)<.194 follows by exponentiating.
    b=Fr('.194')
    assert 1+b+b*b/2+b**3/6+b**4/24>Fr(250,206)
    assert b*Fr('0.00000196')<Fr('.000618')**2
    assert I*I/b>Fr('.005733')
    assert Fr('4.753045909558')-Fr('.175')*(I-Fr('.000618'))<Fr('4.74731780665')
    print('quad, margin [units 1e-16]',int(J*10**16)+1,int((I-J)*10**16))

def live():
    # Actual labels and P(n+h); G rounded to its left grid, toy auxiliary radius .27.
    # Larger toy radius avoids empty divisor lists. It only tests algebra, not BV.
    X=2**18
    sp=[0]*(2*X+3)
    for p in range(2,len(sp)):
        if not sp[p]:
            for a in range(p,len(sp),p):
                if not sp[a]:sp[a]=p
    @lru_cache(None)
    def ix(d):
        if d>=X:return 10000
        return ((d**5000).bit_length()-1)//9
    @lru_cache(None)
    def f(d):return S-l[ix(d)]
    @lru_cache(None)
    def R(d):
        if d==1:return S
        p=sp[d]
        assert (d//p)%p!=0
        return sum((1-2*(i%2))*sum(f(product(t)) for t in combinations(fac(d),i)) for i in range(len(fac(d))+1))
    @lru_cache(None)
    def fac(n):
        t=[]
        while n>1:
            t.append(sp[n]);n//=sp[n]
        return tuple(t)
    def product(t):
        z=1
        for p in t:z*=p
        return z
    def cc(n):
        t=fac(n)
        return (-1)**len(t)*(sum(R(product(U))**2 for i in range(len(t)+1) for U in combinations(t,i))-2*S*S)
    def gate(m,t):
        u=list(set(fac(m)))
        return sum((-1)**i*sum((t-ix(product(v)))*max(0,2700**2-ix(product(v))**2)**2 for v in combinations(u,i)) for i in range(len(u)+1))
    @lru_cache(None)
    def admissible(p,q):
        return (p*q)**2<X and p**500>X**103 and (p*q)**5000<=X**2499
    for h0 in [-2,2]:
        # One common block of labels, since 16 < X^.206 and X^.2499 < 32.
        labels=[p for p in range(17,33) if sp[p]==p]
        blocks={p:{} for p in labels}
        hits=triple=multi=0
        for n in range(X+1,2*X+1):
            if sp[n+h0]!=n+h0:continue
            count=0
            for p,q in combinations(sorted(set(fac(n))),2):
                if not admissible(p,q):continue
                assert p in labels
                m=n//(p*q)
                t=10000-ix(p*q)
                v=2*(R(p)**2+R(p*q)**2)
                num=gate(m,t);den=t*2700**4
                hits+=1;count+=1
                if sp[m]==m:
                    assert p<q<m and num==den and cc(n)+cc(n//p)==-v
                    triple+=1
                else:
                    assert len(fac(n))>=4
                    z=Fr(num*v,den)
                    blocks[p][n]=blocks[p].get(n,0)+z
            multi+=int(count>1)
        # Compute inner products by full character sums, with h subtracted only in the first sum.
        A=sum(sum(d.values()) for d in blocks.values())
        for r in labels:
            D=sum(blocks[r].values())
            C=sum(z for d in blocks.values() for n,z in d.items() if n%r==0)
            Z=D+((A-D)/(r-1)-(C-D))/(r-2)
            def Ram(a):return r*int(a%r==0)-1
            inn=sum(z*Ram(-p)*(Ram(n)+Fr(Ram(n+h0),r-1)) for p,d in blocks.items() for n,z in d.items())
            assert inn==Z*r*(r-2)
        print('h, pairs, triples, multi, frequencies',h0,hits,triple,multi,len(labels))
        assert triple>0 and multi>0 and A!=0

if __name__=='__main__':
    directed()
    live()
