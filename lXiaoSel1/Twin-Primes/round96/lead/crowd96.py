"""R96c. Directed occupancy caps by row; finite and model checks."""
from fractions import Fraction as F
import hashlib,sys
from pathlib import Path
for path,sha in [('quantile96.py','caa479fa71db1fc117378122f976003f76283fbe585140544803bc531c278c90'),
                 ('third96.py','c65772434b26428bb1df9a8d8714318d833d5567554cb76f8d7258138b2743bc')]:
    assert hashlib.sha256(Path(__file__).with_name(path).read_bytes()).hexdigest()==sha
assert __debug__
from quantile96 import R,D,Q,idx,K,row,np
FL=F('3.233')
def ceil(x):
    return -(-x.numerator//x.denominator)
def atanh_log(i):
    a=F(R-3*i,R-i)
    assert 0<a<F(1,2)
    z=2*sum(a**j/j for j in range(1,22,2))
    return z.numerator*D//z.denominator,ceil(D*(z+2*a**23/(23*(1-a*a))))
def model():
    all1=all2=ct=rows=0
    maxloss=F()
    low=[0,0,0]; high=[0,0,0]
    digest=hashlib.sha256()
    for i in range(idx(206),idx(250)):
        j,k,h,s,t=row(i)
        o=np.maximum(h-s,0)
        assert 0<=o.min()<=o.max()<2*10**14 and 0<=s.min()<=s.max()<2*10**14
        loss=int((-((-o)//j)-((-o)//(k-2))).sum())
        lo,hi=atanh_log(i+1)[0],atanh_log(i)[1]
        maxloss=max(maxloss,F(loss,lo))
        assert loss<=(K-FL)*lo
        mass=-((-s*R)//(i*j*(k-2)))
        w0=(8*(i+1)**2*Q+R*R-1)//(R*R)
        w1=(np.minimum(4*(i+1)*R-6*(i+1)**2,8*(i+1)*(j+1)-2*np.maximum(0,R-2*k)**2)*Q+R*R-1)//(R*R)
        assert mass.max()<10**8 and 0<w0<=w1.min()<=w1.max()<Q
        cost=[int(((mass*w+Q-1)//Q).sum()) for w in (w0,w1)]
        for l in range(max(idx(375),(R-i-3)//2+1),(R-i)//2+1):
            surcharge=ceil((F(10,3)-K)*R*D/(i*l*(R-i-l-2)))
            cost[0]+=ceil(F(surcharge*w0,Q))
            cost[1]+=ceil(F(surcharge*(4*(i+1)*R-6*(i+1)**2),R*R))
        all1+=cost[0]
        all2+=cost[1]
        ct+=len(j);rows+=1
        digest.update(('%d:%d:%d:%d:%d:%d\n'%(i,lo,hi,loss,*cost)).encode('ascii'))
        if '--table' in sys.argv: print('row',i,lo,hi,loss,*cost)
        for case,(value,freq) in enumerate([(1,1),(2,F(1,2)),(2,1)]):
            low[case]+=int(8*freq*i*max(0,(value-4)*D+FL*lo)/(R*(R-i)))
            high[case]+=ceil(8*freq*(i+1)*max(F(),(value-4)*D+FL*hi)/(R*(R-i-1)))
    print('rows,cells,digest',rows,ct,digest.hexdigest())
    assert (rows,ct,digest.hexdigest())==(792,2250864,'805ab2d68478242c2967757efb869c65aa670a2723749d94ec406ac24fb3d752')
    assert (all1,all2)==(170267201150,249463880492)
    assert F(maxloss)<F('.007313')
    assert low==[6138191585468,41016836447210,82033672894835]
    assert high==[6187384310295,41105519882677,82211039764972]
    print('upper units / 1e15 min,full:',all1,all2)
    print('max relative discount up / 1e15:',ceil(D*maxloss))
    for name,a,b in zip(['uniform','alternating','even layer only'],low,high):
        print('model',name,'1e15 units:',a,b,'net>=',a-all1)
    for source in ['3.85059995','3.810736939','3.812963778','3.815389952','3.820260035']:
        for price in ['.66913022357346','.66885842356613']:
            bill=F(source)-F('.371881891')-F(price)
            print(source,price,'raw,min,full x1e8',*(int((bill-F(z,D))*10**8) for z in [0,all1,all2]))
def true_rows():
    # Exact integer observations only, no asymptotic errors estimated on this X.
    n=24
    X=2**n
    prime=bytearray(b'\x01')*(2*X+3)
    prime[:2]=b'\x00'*2
    for j in range(2,2**(n//2+1)):
        if prime[j]:
            prime[j*j::j]=b'\x00'*len(prime[j*j::j])
    for p in range(2,2**(n//4)+1):
        if not prime[p] or p**500<=X**103:continue
        a,b=X//p,2*X//p
        count=[sum(1 for q in range(a+1,b+1) if prime[q] and prime[p*q+h]) for h in (2,-2)]
        print('actual integer row X=2^24, p, +2, -2',p,*count)
if __name__=='__main__':
    model()
    if '--rows' in sys.argv: true_rows()
