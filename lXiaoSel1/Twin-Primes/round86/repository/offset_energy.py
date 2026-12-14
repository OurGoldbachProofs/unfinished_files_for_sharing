"""Exact full-offset second moment for fixed gap +/-2 at beta=0.
Run from this directory by py -3 -B offset_energy.py. Local R86 verifier + stdlib only.
"""
from pathlib import Path
from contextlib import redirect_stdout
from fractions import Fraction as F
from math import prod
import io,itertools,runpy
with redirect_stdout(io.StringIO()):
    source=runpy.run_path(str(Path(__file__).with_name('verify-slanted.py')))
A,C2,p,m,U=(source[i] for i in ['A','C2','p','m','U'])
def modulus():
    for k in range(1,2000):
        Q=1+2**190*p*k
        for a in (3,5,7):
            if pow(a,(Q-1)//2,Q)!=Q-1: continue
            # As for verify-slanted.py: any prime divisor is > 2**190.
            assert pow(a,Q-1,Q)==1 and Q<2**380
            om=pow(a,(Q-1)//m,Q)
            z=next(pow(b,(Q-1)//p,Q) for b in range(2,1000) if pow(b,(Q-1)//p,Q)!=1)
            assert pow(om,128,Q)==Q-1 and pow(z,p,Q)==1
            print('Q,certificate',Q,a)
            return Q,om,z
    raise ArithmeticError

Q,om,z=modulus()
Z=[pow(z,j,Q) for j in range(p)]
W=[pow(om,i,Q) for i in range(m)]
def fourier(v,sign):
    Fv=[sum(c*Z[(sign*x*y)%p] for x,c in enumerate(v))%Q for y in U]
    return [sum(t*W[(-sign*i*l)%m] for l,t in enumerate(Fv))%Q for i in range(m)]
P=fourier(A,1); B=fourier(C2,-1)
bound=m**5 * sum(map(abs,A)) * sum(map(abs,C2))
assert bound**2<Q
def energy(V):
    return p*(sum(x*x for x in V[1:])-F(sum(V[1:])**2,m))
def checked(V,raw):
    e=sum(((-1)**i)*raw[i]*raw[-i] for i in range(1,m))%Q
    assert e==energy(V)*m
    return F(e,m)
base=checked(A,P)*checked(C2,B)/4
print('squared norm product',base)
for h in (2,-2):
    G=[sum(Z[(-h*y)%p]*W[(l*d)%m] for l,y in enumerate(U))%Q for d in range(m)]
    core={(i,j):P[i]*B[j]*G[(i-j)%m]%Q for i in range(1,m)
          for j in range(1,m) if ((i-j)*64)%m}
    for a,b,d in ((1,-1,1),(1,-1,16),(1,-1,64),(2,3,64),(1,1,64)):
        g=m//d
        tiles=[0]*g
        for (i,j),value in core.items():
            tiles[(a*i-b*j)%g]+=value
        # Conjugation sends offset k to -k. Norm square is Galois fixed
        # and nonnegative; off-axis removal respects all index-unit permutations.
        raw=sum(v*tiles[-k] for k,v in enumerate(tiles))%Q
        assert 0<=raw<=bound**2
        if (a,b,d)==(1,-1,1):
            assert (256*tiles[0]+11934823*(2*m*m))%Q==0
        ratio=F(raw,(2*m*m)**2)/base
        assert 0<=ratio<=1
        print('h,a,b,d,offsets; energy ratio',h,a,b,d,g,ratio,float(ratio))

# Exact 3-local-coordinate test of the triangular control formula.
# At q=105, reduced-character bases over a field containing 420th roots.
from math import isqrt
q=105; P0=(3,5,7); fields=(2,4,6); roots=(2,2,3)
coords=list(itertools.product(*[range(t) for t in fields]))
R=421
assert all(R%u for u in range(2,isqrt(R)+1))
root=next(i for i in range(2,R) if all(pow(i,420//v,R)!=1 for v in (2,3,5,7)))
def e(a,b): return pow(root,(R-1)//b*a,R)
def entry(t,x,y):
    l=P0[t]; n=l-1
    j=-2*pow(q//l,-1,l)
    return sum(e((x-y)*k,n)*e(j*pow(roots[t],k,l),l)
               for k in range(n))*pow(n,-1,R)%R
def cut(t,x,y,past,future):
    # Product order 1 after a context-dependent twist. No X cutoff is tested.
    return (x+y-sum(past)-2*sum(future)-1)%fields[t]==0
def full(x,y):
    return prod(entry(t,x[t],y[t]) for t in range(3))%R
def deleted(x,y):
    return any(cut(t,x[t],y[t],y[:t],x[t+1:]) for t in range(3))
def apply(x,skip):
    V={x:1}
    for t,n in enumerate(fields):
        U0={}
        for idx,value in V.items():
            past,future=idx[:t],idx[t+1:]
            for j in range(n):
                if skip and cut(t,idx[t],j,past,future):continue
                target=past+(j,)+future
                U0[target]=(U0.get(target,0)+entry(t,idx[t],j)*value)%R
        V=U0
    return V
hits=0
for x in coords:
    uncut=apply(x,False)
    cutout=apply(x,True)
    for y in coords:
        u=full(x,y)
        assert uncut[y]==u
        assert (uncut[y]-cutout.get(y,0))%R==u*deleted(x,y)
        hits+=deleted(x,y)
print('ordered CRT q=105: exact entries,deleted',len(coords)**2,hits)
print('PASS: algebra and finite data only.')
