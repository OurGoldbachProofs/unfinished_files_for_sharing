"""R93r-C. Run ordinary mode or --replay to recompute the R=6000 mesh. Pure rational outside the signed 64-bit integer mesh."""
import sys, subprocess
from pathlib import Path
from hashlib import sha256
assert __debug__
replay='--replay' in sys.argv
sys.argv=sys.argv[:1]
from fractions import Fraction as F
from functools import lru_cache
@lru_cache(None)
def lower6(K=512):
    M=10**5;Z=10**15
    def up(v):
        return (v.numerator*Z+v.denominator-1)//v.denominator
    @lru_cache(None)
    def log(x):
        y=(x-1)/(x+1)
        a=2*sum(y**(2*j+1)/(2*j+1) for j in range(24))
        return F(int(a*Z),Z),F(up(a+2*y**49/(49*(1-y*y))),Z)
    c=[int(M*(1+1/(1+F(i,K))-log(1+F(i,K))[1])) for i in range(1,2*K+1)]
    lo=hi=su=f=g=w=0
    for j in range(1,2*K+1):
        x=2+F(j,K)
        a,b=log(x-1)
        fn=int(Z*a/x);gn=up(b/x)
        lo+=f+fn; hi+=g+gn
        f,g=fn,gn
        d=F(j,12*K**3)
        Il=F(lo,2*Z*K)-2*d
        Ih=F(hi,2*Z*K)+2*d
        wn=up(Ih/(x+1));su+=w+wn;w=wn
        J=F(su,2*Z*K)+d
        s=x+2
        c.append(max(0,int(M*(s/(s-1)*(1+Il)-log(s-1)[1]-J))))
    for i in range(1,len(c)):
        c[i]=min(c[i-1],c[i])
    assert all(0<=x<=2*M for x in c)
    return c+[0]
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from switch93 import *
def receipt(rows):
    assert len(rows)==27
    extra=[F(z-a,10**15) for z,a in zip(rows,[third]+prev['R3'][:26])]
    gm=fm=F(0)
    for j in range(27):
        u=min(F(j+279,1000),F('.3045'))
        wt=(u-F(j+278,1000))/(u*(1-u))
        fm+=wt*max(0,extra[j])
        z=(1-3*u)/(1-u)
        if j<7:
            loglo=sum(z**n/n for n in range(1,25))
            assert loglo<logu((1-2*u)/u)
            gm+=loglo*wt*max(0,extra[j])
    print('directed',show(fm),show(gm),show(fm+gm))
    c=F('.278')
    strip2=2*logu(c*(2-5*t0)/(t0*(2-5*c)))
    left2=K1*(m3(c)[1]-m3(a)[0]+logu(a*(1-c)/(c*(1-a))))
    print('strip/left two products',show(strip2),show(left2))
    for beta in ['.3045','.304501','.304502','.304503','.304505']:
        g=prev['T']-strip2-left2-F(3,20)-price(b,True,1)-price(F(beta),False,1)
        print(beta,show(g),show(g+gm+fm))
        if beta=='.3045':assert g+gm+fm>F('.00003149')
        if beta=='.304502':assert g+gm+fm>F('.00000097')
    assert fm>F('.00034656283065') and gm>F('.00002268642130')

cert="""278 86686476143153 79235311
279 86597988895893 79231576
280 86504989118932 79214801
281 86421063363421 79211272
282 86356943836794 79207287
283 86312797905362 79225421
284 86280311593033 79257992
285 86247843191441 79300685
286 86203183826270 79360685
287 86133022718142 79430272
288 86027185473152 79511771
289 85881982056452 79593343
290 85691233209587 79664241
291 85449852196133 79724470
292 85154074678378 79773023
293 84801396082861 79808709
294 84390683509751 79833175
295 83922161341100 79840314
296 83397377947280 79832738
297 82819296393632 79802279
298 82192475079445 79751818
299 81523257026753 79672476
300 80819980244116 79567497
301 80092954699557 79428644
302 79352343812052 79268725
303 78606295000192 79091643
304 78166272881165 79003755"""
records=[list(map(int,x.split())) for x in cert.splitlines()]
assert [x[0] for x in records]==list(range(278,305))
c=lower6()
assert len(c)==2049 and c[1023]==23472 and c[1535]==3284 and c[2047]==310
assert all(c[i]>=c[i+1]>=0 for i in range(2048))
if replay:
    here=Path(__file__).resolve().parent
    assert sha256((here/'Cusp93.cs').read_bytes()).hexdigest()=='9770a5dc97aa30ad79c60b495519a4b48c6da995c8a444a6316edc2670c41a68'
    cmd="Add-Type -Path ./Cusp93.cs -CompilerOptions '/optimize+';[Cusp93]::Run(6000,278,305,[Console]::ReadLine())"
    out=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,cwd=here,input=','.join(map(str,c))+'\n')
    assert out.splitlines()==cert.splitlines()
print('R=6000 positive cells',sum(x[2] for x in records))
receipt([x[1] for x in records])

