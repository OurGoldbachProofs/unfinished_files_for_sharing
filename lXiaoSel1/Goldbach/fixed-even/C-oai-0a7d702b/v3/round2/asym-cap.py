"""Adaptive triple test. Fixed integer arithmetic except for the initial quadrature-node guess.
See asym-cap.md for the error bounds. Optional arguments are pairs min_limit total_limit.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial,cos,pi
import sys

v,lo,g=Q('.14868'),Q('.500001'),Q('.499999')
alpha=Q(23,10)
Ulo,Uhi=Q('.003850423591'),Q('.003850423594')
Blo,Bhi=Q('.056052483052'),Q('.056052483306')
E=sum((1/alpha)**i/factorial(i) for i in range(30))
zeta=1/(1+E)
assert (1/alpha)**30/factorial(30)*2<Q(1,10**30)
P=10**22
n=32
def fl(a):
    return (a*P)//1
def make_rule():
    xs=[Q(round((1-cos(pi*(2*i+1)/(2*n)))*5000000),10000000) for i in range(n)]
    assert 0<xs[0]<xs[-1]<1 and len(set(xs))==n
    weights=[]
    for xi in xs:
        poly=[Q(1)]
        for y in xs:
            if y!=xi:
                poly=[(p-y*q)/(xi-y) for p,q in zip([0]+poly,poly+[0])]
        weights.append(sum(p/(i+1) for i,p in enumerate(poly)))
    assert min(weights)>0
    for k in range(n):
        assert sum(w*t**k for w,t in zip(weights,xs))==Q(1,k+1)
    return [(fl(t),fl(w)) for t,w in zip(xs,weights)]
rule=make_rule()
coefs=[2*P//j for j in range(51,0,-2)]
def lg(num,den):
    # log(num/den) times P, for positive arguments with near-unit ratio.
    z=(num-den)*P//(num+den)
    assert abs(z)*100<=42*P
    t=z*z//P
    m=0
    for c in coefs:
        m=c+m*t//P
    return z*m//P

def affine(line,x):
    return line[0]+line[1]*x

def tiles(A,h,isF):
    lower,upper=(lo,h) if isF else (3*v,g)
    left,right=(Q(0),Q(1,3)),(-2*v,Q(1))
    Ll,Lu=(-v/2,Q(1,2)),(-2*A,Q(1))
    # change at c=(s-v)/2 for lower, at s-2A for upper,
    # and c=(s-A)/2 where s-2c=A.
    lines={left,right,Ll,Lu,(-A/2,Q(1,2))}
    if not isF:
        clip=(zeta-h,1-zeta)
        lines.add(clip)
    cuts={lower,upper}
    for b,k in lines:
        for a,l in lines:
            if k!=l and lower<(b-a)/(l-k)<upper:
                cuts.add((b-a)/(l-k))
    cuts=sorted(cuts)
    for l,r in zip(cuts,cuts[1:]):
        m=(l+r)/2
        sides=sorted(lines,key=lambda p:affine(p,m))
        sides=sides[sides.index(left):sides.index(right)+1]
        for p,q in zip(sides,sides[1:]):
            c=(affine(p,m)+affine(q,m))/2
            bottom=max(v,m-2*c)
            top=min(A,(m-c)/2)
            if bottom>=top:continue
            yield tuple(map(fl,[l,r,affine(p,l),affine(p,r),affine(q,l),affine(q,r)])), (
              bottom==v,top==A,False if isF else c<affine(clip,m))

@lru_cache(None)
def calc(A,h,isF):
    T=F=F1=G=0
    v0,A0,h0=map(fl,(v,A,h))
    for (l,r,cl,cr,dl,dr),(constant_min,constant_max,sat) in tiles(A,h,isF):
        for x,wx in rule:
            s=l+(r-l)*x//P
            left=cl+(cr-cl)*x//P
            right=dl+(dr-dl)*x//P
            S=P-s
            jac=wx*(r-l)*(right-left)//(P*P)
            for y,wy in rule:
                c=left+(right-left)*y//P
                d=s-c
                a=v0 if constant_min else s-2*c
                b=A0 if constant_max else d//2
                j=lg(b*(d-a),a*(d-b))
                t=(j*jac*wy)//(c*d)
                if isF:
                    T+=t
                    F+=t*lg(S-c,c)//S
                    F1+=t*lg(P-h0-c,h0-s+c)//S
                else:
                    k=P if sat else (23*lg(P-h0-c,h0-s+c))//10
                    G+=t*k//S
    if isF:return tuple(Q(i,P) for i in (T,F,F1))
    return Q(G,P)

err=Q(1,10**11)
def show(A,h):
    assert v<A<=Q('.205') and lo<h<=Q('.525')
    T,F,F1=calc(A,h,True)
    G=calc(Q('.2'),lo,False)
    loss=calc(A,lo,False)-calc(A,h,False)
    gap_lo=Blo-6*alpha*(Uhi-F+err)-4*(G-loss+3*err)
    gap_hi=Bhi-6*alpha*(Ulo-F-err)-4*(G-loss-3*err)
    free=6*alpha*(F1-err)-gap_hi
    def units(a,k=10):return a*10**k//1
    def ratio(deduction):
        low=max(0,gap_lo-deduction)/(6*(T+err))
        high=max(0,gap_hi-deduction)/(6*(T-err))
        return (units(low,6),-units(-high,6))
    print('limits',units(A,6),units(h,6),'T F F1 G Gloss',*(units(f) for f in (T,F,F1,G,loss)),
        'gap',units(gap_lo),-units(-gap_hi),'free>',units(free),
        't',ratio(0),'after.0014',ratio(Q('.0014')),flush=True)
    return T,F,F1,G,loss,gap_lo,gap_hi

if __name__=='__main__':
    pairs=sys.argv[1:] or ['.1545','.520','.1545','.522','.154','.520','.154','.522',
        '.151','.524','.152','.524','.153','.524','.154','.524','.155','.524','.156','.524',
        '.156','.510','.156','.512','.156','.514','.156','.516','.156','.518','.156','.520','.156','.522']
    assert len(pairs)%2==0
    for a,h in zip(pairs[::2],pairs[1::2]):
        show(Q(a),Q(h))

