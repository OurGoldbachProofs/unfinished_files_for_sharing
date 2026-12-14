"""R93b. Exact prime-grid checks only. Standard library; no external input."""
import hashlib
from itertools import product

def run(p):
    I = range(p)
    G = range(1, p)
    U = range(2, p)
    inv = [pow(i,p-2,p) for i in I]
    def cube(x, y, i, j, k, r, s):
        return sum((-1)**(3-a-b-c) * (x-j*b+k*c)**r * (y+i*a+j*b+k*c)**s
                   for a,b,c in product(range(2),repeat=3)) % p
    def affine(x, h, t, flag):
        # y=1, x+1 and x+1+h nonzero
        return sum((-1)**(a+b) * ((x-t*b) if flag else 1) *
                   inv[(x+1+a*h)%p] for a,b in product(range(2),repeat=2)) % p
    def toric(x, h, t, flag):
        def F(x,y):
            z = inv[(x-y)%p]
            return x*z*z if flag else (x+y)*z
        return sum((-1)**(a+b)*F(x*t**b,h**a*t**b)
                   for a,b in product(range(2),repeat=2)) % p
    for i,j,k in product(G,repeat=3):
        a = cube(0,1,i,j,k,3,1)
        assert (cube(1,1,i,j,k,3,1)-a)%p == (-6*i*j*k)%p != 0
        assert (cube(1,1,i,j,k,2,2)-cube(0,1,i,j,k,2,2))%p == 0
    for i,j in product(G, repeat=2):
        X = [x for x in I if (x+1)%p and (x+1+i)%p]
        assert not any(affine(x,i,j,False) for x in X)
        assert len({affine(x,i,j,True) for x in X})>1
    for i,j in product(U,repeat=2):
        X = [x for x in U if x!=i]
        assert not any(toric(x,i,j,False) for x in X)
        assert len({toric(x,i,j,True) for x in X})>1
    def F(x,y,flag):
        # additional AS factors at x+y and x-y are identical in both cases
        return ((x**3*y if flag else x*x*y*y)
                -inv[12%p]*((x+y)**4+(x-y)**4))%p
    def gram(flag):
        hist = [0]*p
        table = [[F(x,y,flag) for y in I] for x in I]
        for a,b in product(table,repeat=2):
            d = [(u-v)%p for u,v in zip(a,b)]
            for i,j in product(d,repeat=2): hist[(i-j)%p]+=1
        assert len(set(hist[1:]))==1 and sum(hist)==p**4
        return hist[0]-hist[1] # unnormalized trace
    a,b = gram(True),gram(False)
    assert a==p**3 + p*(p-1)**2 and b==p**4
    for x,y in product(I,repeat=2):
        assert (F(x,y,False)-F(x,0,False)-F(0,y,False))%p==0
    return p,(p-1)**3,(p-1)**2,(p-2)**2,a,b

if __name__ == '__main__':
    rows=[run(p) for p in (11,13,17,19,23,29)]
    for r in rows: print(*r)
    print(hashlib.sha256(repr(rows).encode('ascii')).hexdigest())
