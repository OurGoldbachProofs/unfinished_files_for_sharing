"""R93e. Exact finite checks of the Gram, additive transform and obstructions."""
from collections import Counter
from itertools import product


def sample(p, form, eps, curve):
    pts = list(product(range(p), repeat=2))
    pins = [a for a in pts if curve(*a) % p == 0]
    q = lambda x: form(*x) % p
    H = lambda x, y: q((x[0]-y[0], x[1]-y[1]))
    dist = {x: [H(a,x) for a in pts] for x in pins}
    for x in pins:
        counts = Counter(dist[x])
        assert all(counts[t] == p+eps*(p*(t==0)-1) for t in range(p))
    n = m = 0
    for x, y in product(pins, repeat=2):
        h = H(x,y)
        for r in range(1,p):  # xi/eta; eta=1 suffices up to multiplication by a unit
            counts = Counter((v-r*u)%p for u,v in zip(dist[x],dist[y]))
            if r == 1:
                assert all(counts[t] == (p*p*(t==0) if x==y else p) for t in range(p))
            else:
                c = (-r*h*pow(1-r,-1,p))%p
                assert all(counts[t] == p+eps*(p*(t==c)-1) for t in range(p))
                assert c == -h*pow(pow(r,-1,p)-1,-1,p)%p
            n += 1
        for t in range(p):
            W = Counter((-t*s-h*pow(s,-1,p))%p for s in range(1,p))
            if t == 0:
                assert all(W[b] == ((p-1)*(b==0) if not h else int(b!=0)) for b in range(p))
            else:
                assert W == Counter((s+t*h*pow(s,-1,p))%p for s in range(1,p))
            m += 1
    return len(pins), n, m


if __name__ == '__main__':
    G=K=0
    for p in (2,7,11,13,17):
        curves = [lambda x,y: y*y-x**3-2*x-1, lambda x,y: (x-y)*(y-x*x)]
        forms = [(lambda x,y:x*y,1)]
        if p>2:
            forms.append((lambda x,y:x*x+y*y,1 if p%4==1 else -1))
        else:
            forms.append((lambda x,y:x*x+x*y+y*y,-1))
        for i,(Q,eps) in enumerate(forms):
            for j,C in enumerate(curves):
                count,n,m = sample(p,Q,eps,C)
                G+=n
                K+=m
                print(p, i, j, eps, count, n, m)
        # Isotropic and non-isotropic lines in split coordinates.
        for z in range(p):
            assert {((x-z)*(0-0))%p for x in range(p)} == {0}
            if p>2:
                assert len({((x-z)*(x-z))%p for x in range(p)}) == (p+1)//2
    print("all Gram slices",G,"Fourier blocks",K)
