"""Reprice R97-L3d with LD43 + LD44, same assembly as reverse.py --full."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import sys
from reverse import oldbands, area
assert __debug__
assert sha256(Path(__file__).with_name('reverse.py').read_bytes()).hexdigest().startswith('0bc22e0c')
def discount(active):
    pl=[(min(active[j:j+42]),max(active[j:j+42])) for j in range(0,len(active),42)]
    assert len(pl)==107
    total=extra=F()
    count=0
    for L,R,C in oldbands():
        a=F('.17')/(1-L) if R<=F(1,15) else (F('.19') if R<=F('.17') else F('.18'))
        for i in range(25,132):
            r=(1000+i-1)//i-1
            z,w=F(i,1000),F(i+1,1000)
            lox=max(F(1,40),(1-w)/r,L-w)
            if R<=z+lox or L>=2*w or lox>=w:continue
            # x>.025, x>=lox, x<w
            low,high=zip(*pl[max(0,int(1000*lox)-25):i+1-25])
            lo=F(min(low),1000); hi=F(max(high),1000)
            ly=F(pl[i-25][0],1000)
            plus=4*ly/(1-z)
            basic=8*a*ly/(1-z)
            fwd=min(8*a*lo/(1-lox),2/(1-max(L,lox+z))-(4-8*a)*hi/(1-w))
            assert fwd>0
            weight=4*C*area(z,w,r,L,R)
            total+=weight*min(plus,basic+fwd)
            if weight:count+=1
            if L>=F('.25'):extra+=weight*min(plus,basic+fwd)
    print('areas, floors',count,int(total*10**12),int(extra*10**12))
    return int(total*10**10)
def full():
    import hinge as hh
    from hinge import p,c,N,H,Q,mode,cuts,b,choices
    import prefix43 as child
    assert sha256(Path(child.__file__).read_bytes()).hexdigest().startswith('a383300e')
    import strip44 as ss
    assert sha256(Path(ss.__file__).read_bytes()).hexdigest().startswith('0c9bff6f')
    gain=ss.build()
    table=child.costs()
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
        adj=0 if i in {N//v for v in cuts if N%v} else gain[i]
        credits=[ss.credit(i,adj,lam) for lam in choices]
        for j,m in enumerate(mode):
            pay=F(table[m][cell],10**6) if cell<len(table[m]) else F(10)
            value,lam=min((b0+lam*pay-credit,lam) for lam,b0,credit in zip(choices,out,credits))
            if 25<=cell<132:
                assert F('.54')<=lam<=F('.72'),(m,i,lam)
                active[j].append(int(lam*1000))
            rows.append(c.ce(H*value))
        for v in cuts:
            if i>=N//v:totals[v]=[x+y for x,y in zip(totals[v],rows)]
    print('positive overlap gates',[(len(e),min(e),max(e)) for e in active])
    savings=[discount(e) for e in active]
    for v,row in totals.items():
        prior=[c.ce(F(w*4*10**10,N*H)) for w in row]
        print(v,*prior,*[a-b for a,b in zip(prior,savings)])
if __name__=='__main__':full()
