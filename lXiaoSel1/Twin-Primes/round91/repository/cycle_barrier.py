"""R91r-B. Exact rational certificate, no floating-point decisions."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations, permutations
from collections import defaultdict

def mass(n, a):
    # Uniform (n-1)-simplex: largest two have sum < a.
    b = a/2
    ok = sum((-1)**j*comb(n, j)*max(0, 1-j*b)**(n-1)
             for j in range(n+1))
    for j in range(n):
        term = ((n-1)*b*(1-a)**(n-2) if j == 1 else
                ((1-a)**(n-1)-max(0, 1-(j+1)*b)**(n-1))/(j-1))
        ok += n*(-1)**j*comb(n-1, j)*term
    assert 0 <= ok <= 1
    return ok

def cap(n,k):
    # Surjections at the uniform law, times 2^k-4.
    if k>n:return 0
    C=sum((-1)**j*comb(k,j)*(k-j)**n for j in range(k+1))
    S=[1]+[0]*k
    for i in range(1,n+1):
        S=[0]+[S[j-1]+j*S[j] for j in range(1,k+1)]
    assert C == factorial(k)*S[-1]
    return F((2**k-4)*C,k**n)

def interval(x,places=12):
    t=10**places
    return (x*t//1, -(-x*t//1))

def certify():
    # h5 and h6 are the binding constraints, not an optimality claim.
    a,b=cap(9,5),cap(10,5)
    c,d=cap(9,6),cap(10,6)
    A,B=2*(d-b)/(a*d-b*c),2*(a-c)/(a*d-b*c)
    assert min(A,B)>0
    rows=[A*cap(9,k)+B*cap(10,k) for k in range(2,11)]
    assert all(0<=v<=2 for v in rows) and rows[3]==rows[4]==2
    p,q=mass(9,F(49,100)),mass(10,F(49,100))
    D=2*(A*p+B*q)
    R=1/(1+D)
    print('A,B:', A,B,'; simplex:',p,q)
    print('row ceilings k=2..10 (times 10^12)', [interval(v) for v in rows])
    print('D,1-R,1-R^2 (times 10^12)',interval(D),interval(1-R),interval(1-R*R))
    assert D>F('0.14279') and 1-R>F('0.12495') and 1-R*R>F('.2342')
    return D

def exhaustive(values):
    # Test the signed identity before integration; distinct selected lists
    # are distinguished, not just their total. Supports can have collisions.
    n=len(values)
    assert sum(sorted(values)[-2:])*100 < 49*sum(values)
    den=sum(values)
    all_rows=defaultdict(lambda:[0,0,0])
    for pi in permutations(range(n)):
        todo=set(range(n)); v=[]
        while todo:
            i=next(iter(todo)); total=0
            while i in todo:
                total+=values[i]
                todo.remove(i); i=pi[i]
            v.append(total)
        k=len(v)
        for t in range(k+1):
            for A in combinations(v,t):
                if 100*sum(A)>51*den:continue
                row=all_rows[tuple(sorted(A))]
                row[0]+=1
                row[1]+=(-1)**k
                row[2]+=(-2)**k
    assert all(u>0 and v==w==0 for u,v,w in all_rows.values())
    return n,len(all_rows),sum(u for u,v,w in all_rows.values())

if __name__=='__main__':
    assert __debug__
    certify()
    for x in [(1,)*6,(1,2,2,2,2,2,3),(2,2,3,3,4,4,5,6)]:
        print('n, independent selected lists, occurrences:', exhaustive(x))

