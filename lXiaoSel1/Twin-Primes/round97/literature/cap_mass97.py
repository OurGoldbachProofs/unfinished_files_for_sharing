"""R97-L17. Exact finite identities, not a test of a growing X error."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
from math import prod

counts=[0]*5

@lru_cache(None)
def parts(x):
    for_test={}
    for i in range(1,(1<<len(x))-1):
        a=tuple(t for r,t in enumerate(x) if i>>r&1)
        b=tuple(t for r,t in enumerate(x) if not i>>r&1)
        for_test[a,b]=for_test.get((a,b),0)+1
    return tuple((a,b,c) for (a,b),c in for_test.items())

@lru_cache(None)
def mixed(x,u):
    if not x:return max(0,u)
    return mixed(x[1:],u)-mixed(x[1:],u-8*x[0])

def run(N,C,lists):
    R=2**C
    def H(x):return 2**sum(min(i,C) for i in x)
    @lru_cache(None)
    def rec(x):
        assert 2*sum(x)<N
        g=F(4*x[0]*(N-x[0]) if len(x)==1 else
            8*x[0]*x[1] if len(x)==2 else 0,N*N)
        sig=g
        pos=partial=g*H(x)
        counts[0]+=1
        for a,b,c in parts(x):
            u=N-2*sum(a)
            W=F(mixed(b,u),u)**2
            assert W<=4**len(b)
            if 8*sum(b)<u:
                assert W==(F(8*b[0],u)**2 if len(b)==1 else 0)
                counts[1]+=1
            if not W:continue
            sa,pa,qa=rec(a)
            sig-=c*W*sa
            pos+=c*W*pa*H(b)
            partial+=c*W*qa*(H(b) if u>=2*C else 1)
            if u<2*C:counts[2]+=1
            if u>=2*C>N-2*sum(x):counts[3]+=1
        assert abs(sig)*H(x)<=pos and partial<=pos<=R*partial
        if pos>partial:counts[4]+=1
        if 2*sum(x)<=N-2*C:assert pos==partial
        marked=lambda a:prod(2**min(i,C)-1 for i in a)
        assert 1+marked(x)+sum(c*marked(a) for a,b,c in parts(x))==H(x)
        assert all((2**min(i,C)-1)*C<=R*min(i,C) for i in x)
        return sig,pos,partial
    for x in lists:
        if 2*sum(x)<N:rec(x)

run(81,6,(x for j in range(1,7) for x in cwr([1,2,3,5,8,13,18,29,35,39],j)))
run(123,11,[(1,1,2,3,5,8,13,21,6),(1,2,4,6,8,9,10,11,9)])
assert all(counts)
assert 16*(1-F(3,4)**4)/12==F(175,192)
assert 40*F(1,4)-3*F(16,5)==F(2,5)
assert F(1,4)+2*F(1,3)==F(11,12)<1
print('lists, small-s, late steps, crossing steps, strict omission:',*counts)
print('kernel 175/192, margin 2/5, exponent 11/12')
