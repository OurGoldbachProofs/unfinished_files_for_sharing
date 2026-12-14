"""R94r-B. Rational constants and exact dyadic examples; no Lean run."""
from fractions import Fraction as F
import io,sys,contextlib
from math import isqrt
from pathlib import Path
from subprocess import check_output
from hashlib import sha256
assert __debug__
sources='--source' in sys.argv
sys.argv=sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import lift94 as base
def logEdge(y):
    w=(y-1)/(y+1)
    assert 0<w<F(1,100)
    m=5
    low=2*sum(w**(2*i+1)/(2*i+1) for i in range(m))
    return low,low+2*w**(2*m+1)/((2*m+1)*(1-w*w))
def coeff(i):
    t=F(9,20)+F(i,4000)
    T=t+F(1,4000)
    a=F(2,5)*(1+t)
    b=F(224,100000)-F(133,2000)*(t-F(9,20)) if i<80 else 0
    d=a+b-F(2,10**6)
    z=a-T-10*b-F(25,10**6)
    assert 0<z<d
    c=d*max(F(0),d-5*z)**4/(480*z**5) if i<80 else 0
    return t,T,d,z,c,2*(1+c)/d
K=[]
lo=hi=0
for i in range(160):
    t,T,d,z,c,k=coeff(i)
    a,b=logEdge(T*(1-t)/(t*(1-T)))
    K.append(k);lo+=k*a;hi+=k*b
    if i in (0,40,79,80,159):
        print(i,*map(base.show,(t,T,d,z,c,k)))
print('min, max',base.show(min(K)),base.show(max(K)),K.index(max(K)))
print('full',base.show(lo),base.show(hi),'split',base.show(hi/6))
# Another actual shape admitted by RectangleDistribution, not an assertion for every factorization.
t,q,r,s=map(F,('.46','.459','.072','.055'))
shape=(q,t/2+q/2+4*(r+s)-s/2,t+q/2+F(5,2)*(r+s)-s/4)
print('shape q, spectral terms, total',*map(base.show,shape+(q+r+s,)))
assert q+F(1,2*10**7)<t and s+F(1,2*10**7)<1-2*t and max(shape[1:])+F(1,2*10**7)<1
for beta in ('.3045','.3046','.3047','.304734'):
    budget=base.signed(beta)+base.add4()
    print(beta,base.show(budget),'after 1/200,1/1000,1/50000',*[base.show(budget-hi/j) for j in (200,1000,50000)])
def sieve(n):
    a=bytearray([1])*(n+1);a[0]=a[1]=0
    for i in range(2,isqrt(n)+1):
        if a[i]:a[i*i::i]=b'\0'*((n-i*i)//i+1)
    return a
X=10**6
a=sieve(2*X)
Ndet=removed=rows=allr=0
S=X**9;T=X**49
for p in range(2,isqrt(2*X)+1):
    if not a[p] or p**20<S or p**100>T:continue
    rows+=1
    J=[q for q in range(X//p+1,2*X//p+1) if a[q]]
    Q=[q for q in J if a[q*p-2]]
    predicted=[1 if q*p-X<=X//200 else 0 for q in Q]
    remove=sum(predicted)
    allr+=len(J); Ndet+=len(Q);removed+=remove
print('finite only',X,rows,allr,Ndet,removed)

def general_log(y):
    w=(y-1)/(y+1)
    assert 0<w<F(2,5)
    m=24
    low=2*sum(w**(2*i+1)/(2*i+1) for i in range(m))
    return low,low+2*w**(2*m+1)/((2*m+1)*(1-w*w))
a,b=general_log(F(6955,3045))
c,d=general_log(F(55*49,45*51))
new=4*(b-c)+hi
old=4*a
z=base.signed('.3045')+base.add4()
print('old lower, new upper, saving lower, balance',*map(base.show,(old,new,old-new,z-new/900)))
assert z>F('.0035822107273') and old>F('3.3037') and new<F('3.207105388') and z-new/900>F('.00001876')
assert z-old/900<0
assert hi<F('.545927134') and hi/6<F('.090987856') and max(K)<F('3.436289') and K[0]==max(K)
assert (rows,allr,Ndet,removed)==(55,10501,921,3)
if sources:
    c='b7915e0f7172b5a939700f953cc5a8b577d6841e'
    path=here_repo=Path(os.environ['TP_MAIN_RO'])
    core='lean/Conjectures/TwinPrimes/'
    sd='RedTeamSplitSwitchUpper/'
    marks=[
      ('BalancedSwitchBand0568','209524150bddc07209a1710586640e52bcac24f6',21,'OrdinaryBand.half_count'),
      ('BlueBalancedSwitchLower','f157fcf150040aec018f956feeeec90c385db1b9',186,'theorem half_count'),
      ('DIBound00','350e63f39d900e4ce02ee5d51bd663ab72bdf592',86,'def correctedKSq'),
      ('DIBound02','ae8ff8d6d19d87e3db4831366a79e5f5d6b4ad27',917,'theorem physical_classical_bound_M0'),
      ('Disp','fb7e623eba78801b6ca4303f3dd30e57c67d56ad',8,'dyadicHighDistribution'),
      ('DispDyadic','e812e36ddba598c372b4d534b86a77770c2df93c',35,'smoothThree_power hspec'),
      ('DispRectOuter','a503b3a1b0a1cc6710d29731e7070462272251d8',143,'norm_lowRect_shape'),
      ('ETwoDI','2ae09b3349a2b05cdfdc51984a6b1ef82729860a',55,'diCost'),
      ('FinishShape','6dd6e4ada191b5c9ac569a23cfbaba2fd0ccd953',26,'log X)^4'),
      ('Rect','df43269b33ea8c1e8d4d2bb4b23bf9e0f7951d39',8,'rectangleDistribution ETwo.spectralInput'),
      ('SieveFinal','dc51042dcdbe14327d31217ce2914d4f96c17cb2',472,'((R+1)^2+5)'),
      ('SieveNumbers','9a5990d206b994ee8406868ab1c89a11bc4bfeae',22,'def theta'),
      ('SieveRemainder','15da1344fc8778d92cb8e9f6691182a9a4b81089',678,'(err : ℝ)'),
      ('Spectral','cdb051640a6dbf9f8efa9992f336f6c465b75875',272,'physical_classical_bound_M0')]
    import os
    from hashlib import sha1
    for i,(name,pin,line,frag) in enumerate(marks):
        source=core+('' if i<2 else sd)+name+'.lean'
        b=check_output(['git','-C',str(path),'show',c+':'+source],env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==pin
        assert frag in b.decode('utf-8').splitlines()[line-1]
    print('Pinned Git objects and line fragments checked:',len(marks))
