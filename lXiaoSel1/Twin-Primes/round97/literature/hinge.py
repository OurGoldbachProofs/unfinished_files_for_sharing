"""R97-L2. Clip the returned and moving pieces as well as the far tail.
Python 3.10+, numpy. Use the same frozen arithmetic tables as R97-L1c.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import numpy as np
import newprice as p
from newprice import c,N,H,Q,mode,cuts,b
assert __debug__ and sha256(Path(p.__file__).read_bytes()).hexdigest().startswith('23e9ae36')
B=c.B; M=c.M
choices=[F(i,1000) for i in (0,540,550,560,564,568,570,572,575,578,580,582,584,586,588,590,592,595,598,600,603,605,608,610,615,620,625,720)]
def receipt(i):
    l,h=F(i,N),F(i+1,N)
    z=[]
    for L,R,C in b.bands:
        s=max(h/(1-h),(L-l)/(1-l))
        t=min(F('.14'),(R-h)/(1-h))
        if t>s:z.append((s,t,C))
    return z
def positive_sums(i):
    j=np.arange(c.ell4(i+1)//4,min((N-i)//5,(2*N-5*i)//9)+1,dtype=np.int64)
    j=j[j>=i]
    if not len(j):return 1,[0],[0]
    high,DU=c.step(i,j)
    debit=-(-4*(N-i)*(high+100)*(H//B)//(DU*j))
    v=j+1
    e=N-i-1
    wt=-(-2*B*v//e)
    lf=4*B*v*(e-v)//e//e
    assert (j>4400).all() and (debit<2*10**9).all() and (5*v<=e+10).all()
    def suffix(x):
        return list(map(int,np.cumsum(x[::-1])[::-1]))+[0]
    return int(j[0]),suffix(-(-wt*debit//B)),suffix(lf*debit//B)
def stop(lam):return 1-F(1,2)/lam if lam else F(0)
def moving(i,lam):
    j=c.fl(c.st(i))-3*M
    t=min(c.S1,c.up(c.d(i)*M,i))
    C=F(c.d(i),N-i)
    err=0
    if lam:
        lim=c.ce(M*C/stop(lam))
        if lim<=t:err=F(1,M*M)
        t=min(t,lim)
    t-=3*M
    if j>=t:return F(0)
    return (F(c.fup[t]-c.fup[j],Q)-
        2*lam*(F(c.flo[t]-c.flo[j],Q)-C*F(c.fu1[t]-c.fu1[j],Q))+err)
def test():
    assert F(3,4)>max(choices)
    d=F(385,1000)
    assert sum(F(81,100)**k/__import__('math').factorial(k) for k in range(15))+F(1,10**10)<(1+d)/(1-d)
    assert d<1/max(choices)-1
    assert (1-d*d)*(1-2*max(choices)*d)>F(36,100)
    assert (3-max(choices))*F(12,100)*(1-d*d)>F(18,100)
    assert 2-max(choices)*F('2.64')>F('.099')
    assert F('.54')*(8*F('.17')*F('.86')-2*F('.14'))>F('.099')
def run(table):
    totals={v:[0]*9 for v in cuts}
    events=[[0]*len(choices) for m in mode]
    for i in range(N//75,N//7):
        _,k,m0,m1,*_=c.ab(i)
        A,T=c.central(i,k)
        j0,q0,q1=positive_sums(i)
        assert m0==F(q0[0],H) and m1==F(q1[0],H)
        z=receipt(i)
        out=[]
        for lam in choices:
            n=min(len(q0)-1,max(0,c.fl(stop(lam)*(N-i-1))-j0))
            front=F(q0[n]-lam*q1[n],H)
            gross=c.ceilQ(A-lam*T+front+moving(i,lam)+c.tail(i,lam))
            amt=p.price(z,lam) if lam<=F('.572') else extra(z,lam)
            out.append((gross,amt))
        cell=1000*i//N
        rows=[]
        for j,m in enumerate(mode):
            pay=F(table[m][cell],10**6) if cell<len(table[m]) else F(10)
            raw=[v+lam*pay for lam,(v,_) in zip(choices,out)]
            use=[x-z for x,(_,z) in zip(raw,out)]
            if cell>=len(table[m]):assert use[0]==min(use)
            old=c.ce(H*min(raw[:4]))
            wide=c.ce(H*min(raw))
            net=c.ce(H*min(use))
            assert 0<net<=wide<=old
            events[j][use.index(min(use))]+=1
            rows.extend([old,wide,net])
        for v in cuts:
            if i>=N//v:totals[v]=[x+y for x,y in zip(totals[v],rows)]
    for m,ev in zip(mode,events):
        print(m,[(int(y*1000),n) for y,n in zip(choices,ev) if n>0])
    print('cut M(old,wide,new) I(old,wide,new) II(old,wide,new) upper x1e10')
    for v,row in totals.items():
        yy=[c.ce(F(w*4*10**10,N*H)) for w in row]
        print(v,*yy)
        if v==75:assert yy[::3]==[19309462683,19295122659,19252877502]
def extra(z,lam):
    k=stop(lam)
    r=F(0)
    for s,t,C in z:
        u=min(t,k)
        if u<=s:continue
        rat=(1-s)/(1-u)
        r+=C*max(F(0),4*lam*(u-s)-2*F(c.loghi(rat.numerator,rat.denominator),Q))
    return F(c.fl(r*H),H)
if __name__=='__main__':
    test()
    run(p.l.costs())
