"""R96: directed marked / unmarked prices; no reliance on floating arithmetic.
Use --corner to replay the new principal discount, --small for the finite atom checks.
"""
import sys, hashlib
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def pin(path,pre):
    assert hashlib.sha256((root/path).read_bytes()).hexdigest().startswith(pre)
pin('round95/lead/overlap95.py','b21abc3b')
pin('round96/lead/corner96.py','4a33449f')
sys.path.insert(0,str(root/"round95/lead"))
from overlap95 import adaptive,alpha,cut,np,R,D,Q,b,u,K,idx,row3,row4,old,PRICE,strip,show,mass,m3
assert __debug__ and (R,D,Q,b,u)==(18000,10**15,10**6,F('.206'),F(2,7))
assert (K+F(1011851410971,D))==F(1215623893230371,375000000000000)
CORNER=1781960523630549
if '--corner' in sys.argv:
    from corner96 import corner
    assert corner(60000)==(2146102,CORNER)
delta=CORNER//1000-1011851410971
print('updated corner improvement, /1e15:',delta)
base=int((F(10,3)-F(65011441946548,D)-K)*D)
assert F(base,D)==F(10,3)-F(65011441946548,D)-K
axis=np.zeros(R,dtype=np.int64)
for i in range(idx(278),idx(309)):
    t=row3[i*1000//R-279] if i>=idx(279) else 83944610933623
    axis[i]=max(0,14699938849160+t+row4[(i*2000//R)//5-111]-65011441946548-base)
shoulder=np.zeros(R,dtype=np.int64)
for i in range(idx(206),R//3):
    shoulder[i]=max(PRICE[i*1000//R-206],strip(i))
high=np.zeros(R,dtype=np.int64)
for j in range(idx(375),idx(397)+1):
    x=(K-F(2*R,R-j-1))*D
    high[j]=x.numerator//x.denominator
def row(i):
    j=np.arange(i+2,(R-i-3)//2+1,dtype=np.int64)
    k=R-i-j
    z=np.maximum(np.minimum(5*(R-j-1),2*R+3*j),np.minimum(5*(R-k),2*R+3*(k-2)))
    alt=np.maximum(old[z*1000//(5*R)]-base,0)
    # signed discounts relative to K
    raw=np.maximum(alt,np.maximum(np.maximum(axis[i],axis[j]),delta)+np.maximum(shoulder[i],shoulder[j]))
    mi=np.where(j<idx(375),np.maximum(alt,np.maximum(axis[j],delta)+shoulder[j]),high[j])
    mj=np.maximum(alt,delta+shoulder[i])
    raw=np.maximum(raw,mi)
    ci=(raw-mi) if i<idx(250) else j*0
    cj=np.where(j<idx(250),raw-mj,0)
    return j,k,raw,ci,cj
def money():
    lost={}
    count=save=sminus=cost1=cost2=cost3=0
    ms=0
    for i in range(idx(206),R//3):
        j,k,h,s,t=row(i)
        if not len(j):continue
        count+=len(j)
        assert (j+1<=k-2).all() and k.min()>R//3
        for r in [s,t,h]: assert 0<=r.min()<=r.max()<2*10**14
        ms=max(ms,int(s.max())) # zero for unused marks
        A=h*R//((i+1)*(j+1)*k)
        B=-((-s*R)//(i*j*(k-2)))
        C=-((-t*R)//(i*j*(k-2)))
        assert max(x.max() for x in [A,B,C])<10**8
        w=(8*i*j-2*np.maximum(R-2*(k-2),0)**2)*Q//(R*R)
        assert 0<w.min()<=w.max()<Q
        c=(30*Q+48)//49 if 7*(i+1)>2*R else 0
        wi=(4*(i+1)**2*Q+R*R-1)//(R*R)
        wj=(4*(j+1)**2*Q+R*R-1)//(R*R)
        save+=int((w*A//Q).sum())
        if F(i,R)<cut:
            debit=4*alpha*(i+1)*(R-i-1)*Q/(R*R)
            wc=np.maximum(w+(-debit.numerator//debit.denominator),0)
            lost[i]=int((w*A//Q-wc*A//Q).sum())
        sminus+=int((np.maximum(w-c,0)*A//Q).sum())
        cost1+=int(((wi*B+Q-1)//Q).sum())
        cost2+=int(((wj*C+Q-1)//Q).sum())
        if i<idx(250):
            # unretained diagonal boundary y>=3/8: K for unmarked, 10/3 for marked.
            for z in range(max(idx(375),(R-i-3)//2+1),(R-i)//2+1):
                surcharge=(F(10,3)-K)*R*D/(4*i*z*(R-i-z-2))
                cost3+=-(-surcharge.numerator//surcharge.denominator)
    print('max gap, cells, credits, debits /1e15:',ms,count,save,sminus,cost1,cost2,cost3)
    assert len(lost)==274
    debit=adaptive(lost)
    assert debit==F(28188554048133,D)
    print('fractional cost units, /1e15:',int(debit*D))
    fees=F(cost1+cost2+cost3,D)
    assert fees==F(86478849492,D)
    neutral=K*mass(b)[1]
    once=F(30,49)*(K*m3(u)[0]-F(3,20))
    low=F('.371881891')
    full=F('3.85059995')
    for h,c,credit in [('either',save,F(0)),('minus',sminus,once)]:
        cap=neutral-credit-F(c,D)
        floor=full-low-cap
        assert floor>F('2.80958783' if h=='either' else '2.80985963')
        assert floor-fees>F('2.80950135' if h=='either' else '2.80977315')
        print(h)
        show('raw cap',cap,True)
        show('adaptive cap',cap+fees,True)
        show('unmarked',floor)
        show('adaptive',floor-fees)
        show('LD33 V=75 unmarked',floor-full+F('3.79859526'))
        show('LD33 V=75 adaptive',floor-full+F('3.79859526')-fees)
    return count,save,sminus,cost1,cost2,cost3

def demo():
    # Build a potential from the antitone finite matching, including ties.
    vals=[207,214,222,243,247]
    vals=[F(n,1000) for n in vals]; weights=[2,1,6,3,4]
    xs=[v for v,t in zip(vals,weights) for _ in range(t)]
    links=list(zip(xs,xs[::-1]))
    g=[F()]
    for x,y in zip(vals,vals[1:]):
        grad=min(v for u,v in links if u==x)
        g.append(g[-1]+grad*(y-x))
    psi=[min(x*y-z for x,z in zip(vals,g)) for y in vals]
    w=[4*(s+t) for s,t in zip(g,psi)]
    assert all(0<=s<=4*x*x for x,s in zip(vals,w))
    assert all(s+t<=8*x*y for x,s in zip(vals,w) for y,t in zip(vals,w))
    q=sum(4*x*y for x,y in links)
    assert q==sum(s*t for s,t in zip(weights,w))
    a=sum(xs)/len(xs)
    earlier=sum(4*x*x-8*(x-F('.228'))**2 for x in xs)
    best=sum(4*x*x-8*(x-a)**2 for x in xs)
    print('model only; fixed, best parabola, optimal linked', earlier,best,q)
    assert earlier<best<q
    for n in range(2,103):
        sample=[b+F((j*j+7*n*j+8)%44,1000) for j in range(n)]
        sample.sort()
        vals=sorted(set(sample))
        links=list(zip(sample,sample[::-1]))
        g={b:F()}
        for x,y in zip([b]+vals,vals):
            grad=min([v for u,v in links if u==x],default=F(1,4))
            g[y]=g[x]+grad*(y-x)
        psi={y:min(x*y-g[x] for x in g) for y in vals}
        assert all(g[x]+psi[y]==x*y for x,y in links)
        assert sum(g[x]+psi[x] for x in sample)==sum(x*y for x,y in links)

if __name__=='__main__':
    if '--small' in sys.argv: demo()
    assert money()==(3935365,1969924423425,1600253915327,83047295499,924537221,2507016772)
