"""Directed ledger for descent.md. Run python -B descent_check.py [--l4]."""
from fractions import Fraction as F
import numpy as np
from pathlib import Path
import sys, hashlib
assert __debug__
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'round94'/'literature'))
from least_low import Q, K, rho_int, exphi, loglo, loghi, display, up
N=42000; M=20000; B=10**9; H=10**12
S1=21*M//5
def fl(x):return x.numerator//x.denominator
def ce(x):return -fl(-x)
def ceilQ(x):return F(ce(Q*x),Q)
def log2lo(i,m):
    if i>2*m:return loglo(i,2*m)+loglo(2,1)
    return loglo(i,m)
def primitives():
    # scaled upper G, lower G, upper/lower of the cut-independent price,
    # upper of same price divided by s
    ret=[[] for _ in range(5)]
    row=[0]*5
    for j in range(3*M,S1+1):
        for a,y in zip(ret,row):a.append(y)
        lo=log2lo(j-2*M,M); hi=log2lo(j+1-2*M,M)+600
        row[0]+=up(hi,j-M)
        row[1]+=lo//(j+1-M)
        row[2]+=up(4*M*hi,j*(j-M))
        row[3]+=4*M*lo//((j+1)*(j+1-M))
        row[4]+=up(4*M*M*hi,j*j*(j-M))
    return ret
gu,gl,fup,flo,fu1=primitives()
def ell4(i):
    return max(4*(N//5-i),3*N//5-i)
def d(i):return 3*N//5-i
def st(i):return F(4*d(i)*M,ell4(i))
def k0(i,upper):
    j=(ce(st(i)) if upper else fl(st(i)))-3*M
    return F(2*(N-i),d(i))*(1+F((gu if upper else gl)[j],Q))

def wlog(a,b):
    # 2 atanh(a/b), floor odd powers at B. Every a,b here broadcast.
    assert ((a>=0)&(2*a<=b)&(b<=N)).all()
    z=B*a//b
    y=0
    for j in range(1,24,2):
        y=y+2*z//j
        z=z*a*a//(b*b)
    return y
def step(i,j):
    b=np.minimum(N-i-j,2*N-5*(i+j)) # 2ND
    a=np.maximum(0,b-4*j)
    return wlog(a,b),b
def ab(i):
    lo=(ell4(i+1)//4)
    hi=min((N-i)//5,(2*N-5*i)//9)
    j=np.arange(lo,hi+1,dtype=np.int64)
    assert len(j)<4000 and (j>4400).all()
    low,DL=step(i+1,j+1)
    high,DU=step(i,j)
    assert ((DL>0)&(DU>0)).all()
    low=np.where(4*j>=ell4(i),low,0)
    credit=4*(N-i-1)*low*(H//B)//(DL*(j+1))
    debit=-(-4*(N-i)*(high+100)*(H//B)//(DU*j))
    assert (debit<2*10**9).all()
    hiK=k0(i+1,True)-F(int(credit.sum()),H)
    loK=k0(i,False)-F(int(debit.sum()),H)
    assert K<loK<=hiK<4
    # Upper g for b=0 and for all three choices by positive linear formula.
    # j+1 may approach 1/5 from above; still on the unbent part.
    pts=j>=i
    v=j[pts]+1
    e=N-i-1
    assert ((5*v<=e+10)&(2*v>0)).all()
    wt=-( -2*B*v//e )
    lf=4*B*v*(e-v)//e//e
    debit=debit[pts]
    assert (wt<=B).all() and (lf<=B).all()
    y0=int((-(-wt*debit//B)).sum())
    y1=int((lf*debit//B).sum())
    # Rounding outward: use y0 - b*y1 only when 2u-bf stays positive.
    # v range begins at ell, e*(.12)<v, b<=.56.
    assert (25*v>=3*e).all()
    return loK,hiK,F(y0,H),F(y1,H),int(credit.sum()),int(credit[j+1<=i].sum()),len(j)
def central(i,k):
    r=k/K-1
    R=ce(r*Q)
    assert 0<R<=Q//4
    p=F(rho_int(i,N,R),Q)
    E=exphi(R)-100
    z=F(2*(E-Q),E+Q)
    return K*(1+p),K*(1+z)
def moving(i):
    j=fl(st(i))-3*M
    t=min(S1,up(d(i)*M,i))-3*M
    if j>=t:return F(0),F(0)
    return F(fup[t]-fup[j],Q), 2*(F(flo[t]-flo[j],Q)-F(d(i),N-i)*F(fu1[t]-fu1[j],Q))
def tail(i,b):
    u=F(d(i)*M,S1*(N-i))
    l=F(i,N-i)
    if b: l=max(l,1-F(1,2)/b)
    if u<=l:return F(0)
    z=(1-l)/(1-u)
    return K*(2*F(loghi(z.numerator,z.denominator),Q)-4*b*(u-l))

def old(i):
    j=i+1
    if j*500<=69*N:
        if 15*j<=2*N:r=max(3*M,up((3*N-5*j)*M,2*N-10*j))
        else:r=up((9*N-15*j)*M,4*N-15*j)
        ci=F(N-j,d(j))
    else:
        r=3*M;ci=F(7*(N-j),4*N-7*j)
    p=central(i,2*ci*(1+F(gu[r-3*M],Q)))[0]
    if 500*i<69*N:
        l=fl(max(F(3*M),F((3*N-5*i)*M,2*N-10*i))) if 15*i<=2*N else (9*N-15*i)*M//(4*N-15*i)
        t=min(4*M,up(d(i)*M,i))
    else:l=3*M;t=min(4*M,up((4*N-7*i)*M,7*i))
    if t>l:p+=F(fup[t-3*M]-fup[l-3*M],Q)
    if 25*i<3*N:p+=K*2*F(loghi(20*(N-2*i),17*N-15*i),Q)
    return p
modes=['M','I','II']
xis=[21,19,15]
l4={}
if '--l4' in sys.argv:
    sys.path.insert(0,str(ROOT/'round96'/'literature'))
    import right_min
    print('L4 sha:',hashlib.sha256(Path(right_min.__file__).read_bytes()).hexdigest())
    l4={m:right_min.costs(m) for m in modes}
def main():
    V=[75,60,55,50,45,40]
    bills={v:[0]*(8+2*len(l4)) for v in V}
    kmin,kmax=4,0
    cnt=0
    events={v:[0,0] for v in V}
    for i in range(N//75,N//7):
        a,b,m0,m1,r,rev,ct=ab(i);cnt+=ct
        kmin=min(a,kmin);kmax=max(b,kmax)
        if i in [560,840,1680,2800,3780,5250,5880]:
            print('x, k*_low, k*_up:',i/N,float(a),float(b))
        n0,n1=central(i,b); v0,v1=moving(i)
        A=n0+v0+m0; B1=n1+v1+m1
        opts={l:ceilQ(A-l*B1+tail(i,l)) for l in (F(0),F('.54'),F('.55'),F('.56'))}
        def price(cost):
            return min(opts[0],*(v+l*cost for l,v in opts.items()))
        ref=old(i)
        def simple(cost):
            return F('.55')*cost+F('.9')*F(N-i-1,d(i+1))+F('.028357322')
        C=F('4.563423663')
        vals=[ref,opts[0]]
        for a in xis:
            vals.extend([simple(C),price(C)] if (i+1)*a<=N else [ref,opts[0]])
        for m in l4:
            j=1000*i//N
            if j<len(l4[m]):
                C=F(l4[m][j],10**6)
                vals.extend([simple(C),price(C)])
            else: vals.extend([ref,opts[0]])
        vals=[ce(y*H) for y in vals]
        for v in V:
            if i<up(N,v):continue
            events[v]=[q+N*y//((i+1)*(N-i-1)) for q,y in zip(events[v],[r,rev])]
        for v in V:
            if i<N//v:continue
            bills[v]=[y+z for y,z in zip(bills[v],vals)]
    print('v-cells',cnt,'k* range',float(kmin),float(kmax))
    for v in V:
        print('true strip lower milliardths, incl. reversed subpart:',v,*[q//1000 for q in events[v]])
        vals=[display(F(4*y,N*H),9) for y in bills[v]]
        print(v,*['%s/%s'%(x,z) for x,z in zip(vals[0::2],vals[1::2])])
    return bills
def sample():
    # Exact support, with repetitions allowed; not a limiting estimate.
    X=1<<20
    f=np.arange(2*X+4,dtype=np.int32)
    for q in range(2,1450):
        if f[q]==q: np.minimum(f[q*q::q],q,out=f[q*q::q])
    for h in [-2,2]:
        a=0
        for p in [3,5,7]:
            m=np.arange(X//p+1,2*X//p+1,dtype=np.int64)
            m=m[f[m*p+h]==m*p+h]
            q=f[m]
            # Tests by monotonicity: enough to find the last eligible q.
            lo=hi=1
            while ((p*(lo+1))**5<=X or (p*(lo+1)**4)**5<=X**3):lo+=1
            while (p*(hi+1)**5<=X and p**5*(hi+1)**9<=X**2):hi+=1
            z=(q>lo)&(q<=hi); r=int((z&(q<p)).sum())
            assert 1<=lo<=hi and int(z.sum())==int((q>lo).sum()-(q>hi).sum())
            a+=r
            print('actual h,p,lo,hi,semi,strip,reversed',h,p,lo,hi,int((q==m).sum()),int(z.sum()),r)
        assert a>0
if __name__=='__main__':sample(); main()
