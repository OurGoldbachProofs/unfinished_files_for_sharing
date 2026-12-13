"""Exact count classification and interior examples for five-odd.md."""
from fractions import Fraction as F
from itertools import product,combinations
cases = {
 (1,0,2): ([120,440,440],-2),
 (0,2,1): ([280,280,440],-2),
 (4,0,1): ([142]*4+[432],-2),
 (3,2,0): ([F(1000,7)]*3+[F(2000,7)]*2,4),
 (7,0,0): ([F(1000,7)]*7,-20)
}
seen=set()
for i,j,k in product(range(11),range(4),range(3)):
    if i+j+k<3 or (i+j+k)%2==0:continue
    low=max(i*98,i*137*(i>=2),F(424*i,3)*(i>=3))
    if low+274*j+424*k>1000 or i*151+j*301+k*500<1000:continue
    seen.add((i,j,k))
    x,expected=cases[i,j,k]
    assert sum(x)==1000 and len(x)==i+j+k
    hist=[]
    for u in range(len(x)+1):
        sums=list(map(sum,combinations(x,u)))
        assert all(t==0 or 98<t<151 or 274<t<301 or t>424 for t in sums)
        assert 500 not in sums
        hist.append(sum(t<500 for t in sums))
    assert sum((-1)**a*count for a,count in enumerate(hist))==expected
    print((i,j,k),hist,expected)
assert seen==set(cases)
