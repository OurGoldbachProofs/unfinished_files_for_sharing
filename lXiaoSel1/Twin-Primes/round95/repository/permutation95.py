"""R95r-C: rational constants, two actual dyad examples, pinned source calls.
No Lean build.  --source reads immutable local public Git blobs, no fetch.
"""
from fractions import Fraction as F
from pathlib import Path
from math import prod,isqrt,gcd
from hashlib import sha1,sha256
from subprocess import check_output
import os,sys
assert __debug__
def source():
    git=Path(os.environ['TP_MAIN_RO'])
    pin='b7915e0f7172b5a939700f953cc5a8b577d6841e'
    z='SieveParity/Z9UnconditionalType1Clearance'
    g='Goldbach/'
    checks=[
     (z,'4e7e9621b5247bbf2146ee5e1563bcdcb62eac59',{108:'(N : ℝ) / 4'}),
     (z+'/Stratification','4f10c1a699e7b54362d04e54f6af016ef2594807',{1184:'def H_band',1204:'m * (2 * L) ≤ N',1502:'H_small_pointwise_bound',1513:'omitted_euler_moebius_sw_Ioc'}),
     (z+'/LargeSieveCore','309f8752f8fc2f21dd2abad14e186cf3ec2af48f',{78:'lemma sharp_large_sieve_Ioc',87:'Conjectures.Goldbach.SharpMultiplicativeLargeSieve',100:'ArithmeticFunction.moebius',1013:'lemma dyadic_q_block_bound',1094:'Step 1:',1121:'Cauchy-Schwarz',1217:'sharp_large_sieve_Ioc',1248:'sharp_large_sieve_Ioc',1735:'theorem H_large_L2_bound',1973:'dyadic_q_block_bound'}),
     (g+'SharpMultiplicativeLargeSieve','c2b3cf620e6c65a93920d5ee4433a4ae9ec5cf6c',{36:'theorem sharp',55:'rational_frequency_separation',70:'separated_additive_sieve',77:'primitive_character_energy_le',85:'Conjectures.Goldbach.SharpMultiplicativeLargeSieve'}),
     (g+'RoughFifthMass','9960cad303aaa1851fecf7cbd3cfa39abf3d7d63',{40977:'theorem rational_frequency_separation',41071:'theorem primitive_gauss_norm_sq',41168:'theorem primitive_character_energy_le',41186:'primitive_character_gauss_expansion'}),
     (g+'SelbergSharpLargeSieve','2724c02cfefdd8b8e777b8b2b913dacc935613e8',{1199:'theorem separated_additive_sieve',1208:'sieve_dual_energy_bound',1212:'finite_matrix_duality'})]
    for filename,expected,marks in checks:
        b=check_output(['git','-C',str(git),'show',pin+':lean/Conjectures/'+filename+'.lean'],env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==expected
        lines=b.decode('utf-8').splitlines()
        for line,needle in marks.items():
            assert needle in lines[line-1], (filename,line,needle,lines[line-1])
        print('pin',filename,expected[:10],len(marks))
if '--source' in sys.argv:source()
def primes(n):
    a=bytearray(b'\1')*(n+1);a[0]=a[1]=0
    for d in range(2,isqrt(n)+1):
        if a[d]:a[d*d::d]=bytes((n-d*d)//d+1)
    return a
X=2**20
a=primes(2*X+2)
sr=2*prod(1-F(1,(p-1)**2) for p in range(3,10001) if a[p])*F(9999,10000)
assert sr>F('1.32')
def log_bounds(y):
    t=(y-1)/(y+1)
    val=2*sum(t**i/i for i in range(1,41,2))
    return val,val+2*t**41/(41*(1-t*t))
gamma=sum(F(1,j) for j in range(1,4097))-12*log_bounds(F(2))[0]
assert gamma<log_bounds(F('1.782'))[0]
assert log_bounds(F(139,61))[1]<F('.824')
cost=4*F('1.782')/F('1.32')*F('.824')/5000
assert cost==F('.00088992')
assert sha256(Path(__file__).with_name('late95.py').read_bytes()).hexdigest().startswith('f84f9ea9')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import late95
base=late95.common('.305')
assert base-cost>F('.00004666')
print('full / debit / retained',late95.show(base),late95.show(cost),late95.show(base-cost))
for h in [-2,2]:
    outer=[p for p in range(71,128) if a[p]]
    assert min(outer)**200>X**61 and min(outer)**3<X
    survive=hit=raw=pay=0; cells=0
    axis=[7,11,13,17,19]
    H=1+sum(F(1,p-2) for p in axis)
    for m in outer:
        classes=[i for i in range(15) if gcd(i*(i*m+h),15)==1]
        assert len(classes)==3
        for n in range(X//m+1,2*X//m+1):
            if not a[n]:continue
            raw+=1
            target=n*m+h
            ok=gcd(target,15)==1
            assert ok==(n%15 in classes)
            assert ok or not a[target]
            if not ok:continue
            survive+=1;hit+=a[target]
            pay+=(1-sum(F(p-1,p-2) for p in axis if target%p==0)/H)**2
    main=F(survive,1)/H
    assert pay>=hit and pay!=main
    # exact local average of the Selberg square in independent unit coordinates
    mean=0
    for mask in range(1<<len(axis)):
        g=prod(F(1 if mask>>i&1 else p-2,p-1) for i,p in enumerate(axis))
        mean+=g*(1-sum(F(p-1,p-2) for i,p in enumerate(axis) if mask>>i&1)/H)**2
    assert mean==1/H
    print(h,'rows, pairs, survive, hits, square, square-low',len(outer),raw,survive,hit,pay,pay-main)
    for q1,q2,q3 in [(101,103,107),(101,101,101),(23,37,89)]:
        qs=(q1,q2,q3)
        W=7*11*13
        rho=prod(1-F(len(set(n%p for n in qs)),p-1) for p in [7,11,13])
        actual=sum(gcd(m*prod(m*n+h for n in qs),W)==1 for m in range(W))
        assert actual==rho*6*10*12
print('local collision rows checked')
