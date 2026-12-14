from fractions import Fraction as F
from functools import lru_cache
@lru_cache(None)
def upper7(K=512):
    M=10**5; Z=10**15
    def up(v):
        return (v.numerator*Z+v.denominator-1)//v.denominator
    @lru_cache(None)
    def log(x):
        y=(x-1)/(x+1)
        a=2*sum(y**(2*j+1)/(2*j+1) for j in range(24))
        return F(int(a*Z),Z),F(up(a+2*y**49/(49*(1-y*y))),Z)
    lo=hi=f=g=0
    Il=[0];Ih=[0]
    for j in range(1,4*K+1):
        x=2+F(j,K)
        a,b=log(x-1)
        fn=int(Z*a/x);gn=up(b/x)
        lo+=f+fn; hi+=g+gn
        f,g=fn,gn
        d=F(j,12*K**3)
        Il.append(F(lo,2*Z*K)-2*d)
        Ih.append(F(hi,2*Z*K)+2*d)
    c=[M]
    for j in range(1,2*K+1):
        x=2+F(j,K)
        c.append(int(M*(1+Il[j]-(x+1)/x*log(x-1)[1])))
    lo=hi=f=g=uu=w=0
    for j in range(1,2*K+1):
        x=4+F(j,K)
        d=F(j,12*K**3)
        fn=(Z*Il[j]/(x-1))//1; gn=up(Ih[j]/(x-1))
        lo+=f+fn; hi+=g+gn
        f,g=fn,gn
        Jl=F(lo,2*Z*K)-d
        Jh=F(hi,2*Z*K)+d
        wn=(Z*Jl/x)//1;uu+=w+wn;w=wn
        U=F(uu,2*Z*K)-d
        c.append(max(0,int(M*(1+Il[j+2*K]+U-(x+1)/x*(log(x-1)[1]+Jh)))))
    for i in range(1,len(c)):
        c[i]=min(c[i-1],c[i])
    assert all(0<=x<=M for x in c)
    return c+[0]

