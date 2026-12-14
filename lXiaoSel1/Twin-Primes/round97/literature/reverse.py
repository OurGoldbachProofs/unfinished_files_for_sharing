"""R97-L3: collect both orientations, but spend each forced row only once.
Default is a small rational validation + old prices. --full reruns R97-L2.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
for n,h in [('hinge.py','e0bf9230'),('return97.py','29c047ad'),('forced.py','924c2f03')]:
    assert sha256(Path(__file__).with_name(n).read_bytes()).hexdigest().startswith(h)
from forced import low, bad
prices={75:(19281104572,19266431147,19222964462),60:(18759571934,18745244851,18702201547),
55:(18525561659,18511516190,18468903355),50:(18239891684,18226272055,18184440448),
45:(17895274154,17882272830,17841714473),40:(17461977733,17449883026,17411269893)}
def oldbands():
    from return97 import bands
    yield from bands
    for j in range(250,263):
        l,r=F(j,1000),F(j+1,1000)
        t=(1-F(5,2)*r)/(1-r)
        assert 1-F(5,2)*r>F(1,3)
        z=low(t,F('.18'))-bad(F('.18'))
        assert z>F('.00842')
        yield l,r,F((z*10**6).__floor__(),10**6)
def area(z,w,r,L,R):
    # width min(y,R-y) - max((1-y)/r,L-y,.025)
    all_lines=[(1,0),(-1,R),(F(-1,r),F(1,r)),(-1,L),(0,F(1,40))]
    mesh={z,w}
    for (a,b),(q,t) in combinations(all_lines,2):
        if a==q: continue
        y=F(t-b,a-q)
        if z<y<w: mesh.add(y)
    def width(y):
        x=[a*y+b for a,b in all_lines]
        return max(F(0),min(x[:2])-max(x[2:]))
    mesh=sorted(mesh)
    return sum((b-a)*(width(a)+width(b))/2 for a,b in zip(mesh,mesh[1:]))
def gain():
    l,h=F('.564'),F('.598')
    assert F('.132')<F('.17')*(1-F('.17'))
    assert F('.132')<F('.18')*(1-F('.263'))
    tot=solo=extra=mass=0
    for L,R,C in oldbands():
        a=F('.17')/(1-L) if R<=F(1,15) else (F('.19') if R<=F('.17') else F('.18'))
        for i in range(25,132):
            r=(1000+i-1)//i-1
            z,w=F(i,1000),F(i+1,1000)
            lox=max(F(1,40),(1-w)/r,L-w)
            if R<=z+lox or L>=2*w or lox>=w:continue
            assert a>=F('.17')
            plus=4*l/(1-z)
            basic=8*a*l/(1-z)
            fwd=min(8*a*l/(1-lox),2/(1-max(L,lox+z))-(4-8*a)*h/(1-w))
            assert fwd>0
            weight=4*C*area(z,w,r,L,R)
            mass+=weight
            solo+=weight*basic
            tot+=weight*min(plus,basic+fwd)
            if L>=F('.25'):extra+=weight*min(plus,basic+fwd)
    print('1e-12 floors 4c area, one-way, both, piece above 1/4:',*[int(t*10**12) for t in (mass,solo,tot,extra)])
    sub=int(tot*10**10)
    print('sub',sub)
    for v,pr in prices.items():print(v,*[x-sub for x in pr])
def full():
    import hinge as hh
    from hinge import p,c,N,H,Q,mode,cuts,b,choices
    table=p.l.costs()
    totals={v:[0]*3 for v in cuts}
    active=[[] for m in mode]
    for i in range(N//75,N//7):
        _,k,m0,m1,*_=c.ab(i)
        A,T=c.central(i,k)
        j0,q0,q1=hh.positive_sums(i)
        z=hh.receipt(i)
        out=[]
        for lam in choices:
            n=min(len(q0)-1,max(0,c.fl(hh.stop(lam)*(N-i-1))-j0))
            front=F(q0[n]-lam*q1[n],H)
            gross=c.ceilQ(A-lam*T+front+hh.moving(i,lam)+c.tail(i,lam))
            amt=p.price(z,lam) if lam<=F('.572') else hh.extra(z,lam)
            out.append(gross-amt)
        cell=1000*i//N
        rows=[]
        for j,m in enumerate(mode):
            pay=F(table[m][cell],10**6) if cell<len(table[m]) else F(10)
            value,lam=min((b0+lam*pay,lam) for lam,b0 in zip(choices,out))
            if 25<=cell<132:
                assert F('.564')<=lam<=F('.598'),(m,i,lam)
                active[j].append(int(lam*1000))
            rows.append(c.ce(H*value))
        for v in cuts:
            if i>=N//v:totals[v]=[x+y for x,y in zip(totals[v],rows)]
    print('positive overlap gates',[(len(e),min(e),max(e)) for e in active])
    for v,row in totals.items():
        assert tuple(c.ce(F(w*4*10**10,N*H)) for w in row)==prices[v]
if __name__=='__main__':
    gain()
    if '--full' in sys.argv:full()
