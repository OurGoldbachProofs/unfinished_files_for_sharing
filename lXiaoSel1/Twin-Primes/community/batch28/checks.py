"""Finite sanity checks, NOT analytic estimates. Run with py -3 -X utf8 -B."""
from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter
from math import gcd,isqrt,sqrt,cos,sin,log,pi,fsum
from cmath import exp

def placement():
    # Test all vertex data in §3; convexity in each stated affine inequality
    # and the analytic argument, not the sample points, do the real work.
    T=600000; D=T*611//1000; a=2*D-T; b=(2*T-2*D)//3
    assert not (2*T-2*D)%3
    cases=tests=0
    for P,Q,R in product((19510,19512),(12999,13001),(9499,9501)):
        p,q,r=(x*6 for x in (P,Q,R))
        d=D-p-q-r; v=T-D-p
        assert 2*r<d<v<p and d<3*r and a<q+r<b and D-q-r>T//3
        assert p+q+3*r>=T*61006//100000
        assert p+q+3*r>max(T-2*p,(5*T-3*(p-q))//8)
        spans=[]
        for labels in product(range(3),repeat=3):
            l,m,z=[sum(t for k,t in zip(labels,(p,q,r)) if k==j) for j in range(3)]
            spans.append((l,l+min(F(m+d-a,2), F(3*(b-m),2), F(3*(b-a),8))))
            if a<=m<=b:
                spans.append((l,l+d+min(F(m-a,2),F(3*(b-m),2))))
            spans.append((l+max(0,m+d-b),l+min(d,m+d-a)))
            tests+=1
        edge=0
        gaps=[]
        for left,right in sorted(spans):
            if left>right: continue
            if left>edge and edge<T//3: gaps.append((edge,min(T//3,left)))
            edge=max(right,edge)
        assert gaps==[(v,p)] and edge>=T//3,(gaps,v,p)
        for u in (v,(v+p)//2,p):
            i=(a-p,b-p);j=(D-u-r-b,D-u-r-a)
            assert i[0]<27*T//1000<i[1] and j[0]<=i[1]
            assert 96*T//1000<min(j[1],D-u-p-r) and r<96*T//1000
            assert u>=q
            cases+=1
    print('prefix',tests,'assignments,',cases,'adaptive endpoints/interiors')

def geometry():
    cents=pairs=0
    for K in range(1,65):
        points={}
        N=4*K; X=N*N
        for m in range(1,K+1):
            b=F(1,m*N)-F(2,X)
            base={F(a,4*m) for a in range(4*m) if gcd(a,4*m)==1}
            if m%2:
                rot={(a+F(1,4))%1 for a in base}
                assert rot=={F(a,k) for k in (m,2*m) for a in range(k) if gcd(a,k)==1}
                base|=rot
            for c in base:
                assert c not in points
                points[c]=b
        image=Counter(4*c%1 for c in points)
        assert image==Counter({F(a,q):4 for q in range(1,K+1) for a in range(q) if gcd(a,q)==1})
        xs=sorted(points)
        for t,u in zip(xs,xs[1:]+[xs[0]+1]):
            x,y=(4*t%1).denominator,(4*u%1).denominator
            gap=4*(u-t-points[t]-points[u%1])
            assert x+y>K and gap==F((K-x)*(K-y),K*K*x*y)>=0
            pairs+=1
        cents+=len(points)
    print('Farey 1..64',cents,'centres,',pairs,'cyclic gaps')

def ramps():
    # Test actual marked and unmarked combinatorial weights, including all
    # orderings, ties in exponents, both slopes, dyadic endpoint perturbations.
    U=7*10**7; ep=70   # epsilon=10^(-6), independent finite model
    z=U//7+50*ep; cm=3*U//7+2*ep; cp=U-cm
    cases=ceilmarks=inside=0
    def score(x,y,t):
        nonlocal inside
        if x>U//4:return 0
        w=max(0,min(2*ep,U+ep-x-2*y))
        if not w:return 0
        assert y<cm and (x+y)*1000<626*U
        if w<2*ep:inside+=1
        if 2*(x+y)<U:
            g=1 if t is None else int(t[0]<x<=t[1])+int(t[0]<y<=t[1])
            return w*(1 if y<=U//4 else 2)*g
        assert 2*(x+y)>U
        g=1 if t is None else (3 if t[1]==cm else int(t[0]<x<=t[1]))
        return 2*w*g
    for xi in range(143,251):
        for yi in range(xi,501):
            for offset in (0,1):
                x=xi*(U//1000); y=yi*(U//1000)
                triple=(x,y,U+offset-x-y)
                if x<=z or triple[2]<y or any(cm<=v<=cp for v in triple):continue
                for t in (None,(z,cm),(z,161*U//1000),(161*U//1000,170*U//1000),
                          (170*U//1000,206*U//1000)):
                    got=sum(score(a,b,t) for a,b,_ in permutations(triple))
                    want=1 if t is None else sum(t[0]<v<=t[1] for v in triple)
                    assert abs(got-4*ep*want)<=12*offset,(triple,t,got,want)
                    if t:ceilmarks+=1
                    cases+=1
    assert inside>0
    print('ramp',cases,'cases',ceilmarks,'marked,',inside,'strict ramp terms')

def angle():
    # Fourier inversion on multiplicative generators; deltas 1/2 and 2/3.
    ntests=0; best=0.; limiting=2*sqrt(2)*pi
    for p in range(47,402,2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)): continue
        n=p-1
        g=next(j for j in range(2,p) if len({pow(j,k,p) for k in range(n)})==n)
        rows=[pow(g,k,p) for k in range(n)]
        gr=[cos(4*pi*u/p) for u in rows]
        roots=[exp(2j*pi*i/n) for i in range(n)]
        hat=[sum(x*roots[-k*i%n] for i,x in enumerate(gr))/n for k in range(n)]
        assert max(map(abs,hat))<=sqrt(p)/n+1e-12
        for d in (2,3):
            keep=[k for k in range(0,n,2) if (n//gcd(k,n))**d>p]
            assert keep and n//2 not in keep
            pg={u:sum(hat[k]*roots[k*i%n] for k in keep) for i,u in enumerate(rows)}
            quad={u:(1 if p%4==1 else 1j)*(-1)**i for i,u in enumerate(rows)}
            second={u:quad[u]*pg[u] for u in rows}
            for a in (quad,second):
                assert abs(sum(a.values()))<1e-9
                assert all(abs(a[p-u]-a[u].conjugate())<1e-9 for u in rows)
            mass={u:(quad[u]*second[u].conjugate()).real/n for u in rows}
            cdf=V=0
            for u in range(1,p):
                cdf+=mass[u];V+=cdf*cdf/p
            assert abs(cdf)<1e-12 and V>0
            Q=fsum(cos(4*pi*u/p)*mass[u] for u in rows)
            if p<80:
                assert abs(V+fsum(abs(v-w)*mass[v]*mass[w] for v in rows for w in rows)/(2*p))<1e-12
            ratio=Q/sqrt(V)
            assert 0<ratio<=limiting+1e-9
            best=max(best,ratio);ntests+=1
    print('angle',ntests,'finite cases; maximum ratio %.10f; limit %.10f'%(best,limiting))

def gates():
    m=-1+log(839/161*54/46*17/83*397/103)/2
    raw=.405+.01825+2.30-2.221379366025-m
    energy=2*sqrt(2)*pi*sqrt(.004)+.152
    phase=sqrt(.5100)
    assert raw<.714507 and energy<.713986 and phase<.71415
    assert (.71457657136-energy)/1.5>.00039
    for s in range(8):
        got=sum((1+cos(2*pi*k/8))/8*exp(2j*pi*k*s/8) for k in range(8))
        assert abs(got-(1 if s==0 else .5 if s in (1,7) else 0))<1e-12
    print('conditional only: horizons %.12f %.12f %.12f'%(raw,energy,phase))

if __name__=='__main__':
    placement();geometry();ramps();angle();gates()
