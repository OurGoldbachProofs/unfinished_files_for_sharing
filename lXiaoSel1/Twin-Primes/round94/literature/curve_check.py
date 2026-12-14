"""R94c. Small finite extension test; geometric and asymptotic claims are not inferred."""
from itertools import product
from collections import Counter
from math import comb


def run(p):
    # F_(p²) = F_p[theta]/(theta²-r), p odd.
    r=next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    F=list(product(range(p),repeat=2))
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def mul(a,b):return ((a[0]*b[0]+r*a[1]*b[1])%p,(a[1]*b[0]+a[0]*b[1])%p)
    def sub(a,b):return ((a[0]-b[0])%p,(a[1]-b[1])%p)
    def fr(a):return (a[0],-a[1]%p)
    def P(a):return sub(fr(a),a)
    def tr(a):return 2*a[0]%p
    roots={}
    for a in F:
        roots.setdefault(P(a),[]).append(a)
    ker=roots[(0,0)]
    assert len(ker)==p and len(roots)==p
    # Verify V_f=F_p on a full set of eligible coefficients in this extension.
    # [a(T^p-T)]=[(a^(1/p)-a)T] via partial-fraction reduction.
    assert {a for a in F if fr(a)==a}==set(ker)
    pw={a:[(1,0)] for a in F}
    for a in F:
        for j in range(p):
            pw[a].append(mul(pw[a][-1],a))
    def carry(x,y):
        v=(0,0)
        for j in range(1,p):
            v=sub(v,mul((comb(p,j)//p,0),mul(pw[x][j],pw[y][p-j])))
        return v
    # W_2(F_p) -> Z/p², (a,b) |-> a^p + p b.
    def lift(s):
        t=carry(s,fr(s))
        assert t[1]==0
        return (tr(s)**p+p*t[0])%(p*p)
    B={s:lift(s) for s in F}
    H={s:tr(mul(s,s)) for s in F}
    downstairs=Counter()
    upstairs=Counter()
    for x,y in product(F,repeat=2):
        s=add(x,y)
        assert (B[x]+B[y]-B[s])%(p*p)==p*tr(carry(x,y))
        # f=g=P, f'=x, g'=y. Phase F=(x+y)^2.
        for v in roots[add(P(x),P(y))]:
            downstairs[(H[s]-H[v])%p]+=1
        for e in ker:
            upstairs[e,(H[s]-H[add(s,e)])%p]+=1
    for e,j in product(ker,range(p)):
        assert upstairs[e,j]==(p**4*(j==0) if e==(0,0) else p**3)
    assert all(downstairs[j]==sum(upstairs[e,j] for e in ker) for j in range(p))
    assert downstairs[0]-downstairs[1]==p**4
    print(p,p*p,'Witt pairs',len(F)**2,'deck terms',downstairs.total(),'survivor',p**4)

if __name__=='__main__':
    for p in (3,5,7,11,13):
        run(p)
