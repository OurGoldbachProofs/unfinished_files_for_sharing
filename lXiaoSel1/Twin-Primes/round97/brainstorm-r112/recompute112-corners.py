"""Independent R112 exact corner audit and directed p,q envelope."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from pathlib import Path
import runpy

def f(s):return F(str(s))
P,Q,M,R=[tuple(map(f,z)) for z in [('.218','.220'),('.238','.240'),('.098','.100'),('.20','.25')]]
e=f('.001')
def cap(x,y,z):
    k=y+z
    return (k+x-e,1-2*e-k,7*(F(153,224)-10*e-k-x),F(57,32)-10*e-4*x-k,F('.7')-e)
def corners(p=P,q=Q,m=M,sig=f('.550')):
    c=[(a,b,c) for a,b,c in product(p,q,m)]
    res=[(min((cap(*u)[i],u) for u in c)) for i in range(5)]
    for i,(v,u) in enumerate(res,1):
        print('inequality',i,'sigma cap',v,'margin as sigma',v-sig,'corner',tuple(map(str,u)))
    return min(x[0] for x in res)
def outward(x,up=False,s=24):
    v=x*10**s
    n=(-(-v.numerator//v.denominator)) if up else v.numerator//v.denominator
    return ('-' if n<0 else '')+str(abs(n)//10**s)+'.'+str(abs(n)%10**s).zfill(s)
def rational():
    worst=corners()
    assert worst==f('.55125')
    assert worst-max(R)==f('.30125')
    cs=cap(f('.219'),f('.239'),f('.099'))
    assert min(cs)==f('.556')
    print('center .549 margins in original linear lhs units',*[str((c-f('.549'))/(7 if j==2 else 1)) for j,c in enumerate(cs)])
    print('center sigma cap',min(cs),'center row 4 cap',cs[3], 'strict point delta cap',cs[0]-f('.225'))
    print('independent r with fixed delta .324',max(R)+f('.324'),'whole-box slack',worst-max(R)-f('.324'))
    print('r ceiling with fixed delta .324',worst-f('.324'))
    # p,q plus six left HB legs, r plus four right HB legs.
    # Each of the 13 exponents independently perturbed by .0005. Left/right
    # totals separately before imposing any correlation.
    w=f('.0005')
    print('independent full-leg box total left',1-8*w,1+8*w,
          'right',1-5*w,1+5*w)
    sl=f('.549')+4*w
    z=corners((f('.219')-w,f('.219')+w),
              (f('.239')-w,f('.239')+w),
              (f('.099')-2*w,f('.099')+2*w),sl)
    print('full-leg box worst sigma',sl,'bottleneck supported cap',z,'margin',z-sl)
    assert z-sl==f('.00275')
    # Keep full original p,q,m1 but centered narrow r,d with power slack.
    assert worst-f('.549')==f('.00225')
    print('margin eps candidates at fixed .55',
       f('.554')-f('.55'),(1-f('.890'))/2,
       (F(153,224)-f('.560')-f('.55')/7)/10,
       (F(57,32)-f('1.770'))/10, f('.7')-f('.55'))

def shape():
    src=Path(__file__).resolve().parent.parent/'brainstorm-r111'/'recompute111.py'
    assert sha256(src.read_bytes()).hexdigest()=='9d92c619020cf7fc31cbd2313559a6c06b16c15a771937f41da964a3885ef072'
    d=runpy.run_path(str(src))
    Profile,masses,lnlow,PREC,Z,ceil=[d[k] for k in
        ('Profile','masses','lnlow','PREC','Z','ceil')]
    g=Profile(masses())
    def lnb(a,b):
        h=lnlow(a,b)
        return F(h-1,PREC),F(h+101,PREC)
    al,ah=[2*z for z in lnb(16,15)]
    ll,lh=[4*z for z in lnb(6,5)]
    print('A coefficient',outward(al),outward(ah,True), 'L coefficient',
        outward(ll),outward(lh,True),'ratio',outward(ll/ah),outward(lh/al,True))
    big=4*f('.002')**2/(f('.218')*f('.238')*f('.54'))
    print('coarse I0 cap',outward(big,True),'A cap',outward(ah*big,True),
        'L cap',outward(lh*big,True))
    assert ah*big<f('.000074') and lh*big<f('.000417')
    for N in [32,25]:
        M=1000*N
        g0=g.at(M)
        S=10**27
        zl=zh=0
        for p,q in product(range(N),repeat=2):
            x0=218*N+2*p;y0=238*N+2*q
            x1=x0+2;y1=y0+2
            # In this box x+y is about .46, not in the zero support of f.
            # Concavity implies the nonnegative mixed term increases in
            # both arguments; bound W at the consistent corners.
            u0,v0=g0(x0)[0],g0(y0)[0]
            u1,v1=g0(x1)[1],g0(y1)[1]
            w0=u0**2+max(0,u0+v0-g0(x0+y0)[1])**2
            w1=u1**2+max(0,u1+v1-g0(x1+y1)[0])**2
            # Numerator 8 M: area 4/M^2 times W unit 2/Z^2,
            # times reciprocal density M^3/(x y (M-x-y)).
            # All three-coordinate denominator extrema safe and monotonic
            # in x,y because 1-2x-y, 1-x-2y are both positive.
            assert M-2*x1-y1>0 and M-x1-2*y1>0
            zl+=8*S*M*w0//(Z**2*x1*y1*(M-x1-y1))
            zh+=ceil(8*S*M*w1,Z**2*x0*y0*(M-x0-y0))
        a,b=F(zl,S),F(zh,S)
        print('shape grid',N,'integral',outward(a),outward(b,True),
          'A box',outward(al*a),outward(ah*b,True),'L upper',outward(lh*b,True))

if __name__=='__main__':
    rational()
    shape()
