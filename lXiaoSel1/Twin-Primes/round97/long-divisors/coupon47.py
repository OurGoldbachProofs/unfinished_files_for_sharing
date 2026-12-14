"""R97 LD47: exact finite kernels, plus a small shifted-integer normalization check."""
from collections import Counter
from itertools import permutations
from math import factorial, log, prod
from fractions import Fraction as F

def signed_subsets(masses):
    a=[(0,1)]
    for v in masses:
        a += [(x+v,-q) for x,q in a]
    return a

def group(m,perm):
    seen=set()
    out=[]
    for i in range(len(m)):
        if i in seen: continue
        s=0
        while i not in seen:
            s+=m[i]; seen.add(i); i=perm[i]
        out.append(s)
    return tuple(sorted(out))

def test(tags,m):
    # For each marking the full micro mass is 100; marks may already
    # have been grouped.  All listed marks fit even without further splitting.
    b=len(tags); B=sum(tags); S=sum(m); r=len(m); assert S+B==100
    assert B<53 and sum(sorted(tags+m)[-2:])<=46
    c=Counter(group(m,p) for p in permutations(range(r)))
    cap=53-B
    cells=[(i,j) for i in range(cap+1) for j in range(cap+1-i)]
    gram={z:[0]*len(cells) for z in (-1,-2)}
    vals=[0]*6
    for y,w in c.items():
        s=signed_subsets(y)
        H=[sum(q for v,q in s if v<=i) for i in range(S)]
        assert sum(H)==(S if len(y)==1 else 0)
        assert H==[(-1)**(len(y)+1)*h for h in H[::-1]]
        for z in gram:
            f=w*z**len(y)
            for u,(i,j) in enumerate(cells):gram[z][u]+=f*H[i]*H[j]
        for j in range(1,7):
            C=sum(q*(S-v)**j for v,q in s)
            assert C==sum(h*((S-i)**j-(S-i-1)**j) for i,h in enumerate(H))
            vals[j-1]+=w*((-2)**len(y)*2**b-4*(-1)**len(y))*C
    assert all(not any(v) for v in gram.values())
    for j in range(1,7):
        one=sum(x**j for x in m)
        two=sum((x+y)**j-x**j-y**j for i,x in enumerate(m) for y in m[:i])
        assert vals[j-1]==factorial(r-1)*((2**(b+1))*two+(4-2**(b+1))*one)
    return factorial(r),2*len(cells),len(vals)

def finite():
    # Exact artificial logarithmic weights L_p are multiplicity-aware
    # (not rounded to a purported prime-counting estimate).
    X=20000
    sp=list(range(2*X+3))
    for p in range(2,len(sp)):
        if sp[p]==p:
            for n in range(p*p,len(sp),p):
                if sp[n]==n:sp[n]=p
    def fac(n):
        while n>1:
            yield sp[n]
            n//=sp[n]
    for h in (-2,2):
        num=rep=0
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h:continue
            for t in (1,3,5,7,11,15,17,21,35,55,77):
                if n%t:continue
                mm=n//t; a=list(fac(mm)); u=list(sorted(set(a)))
                w=lambda p:p.bit_length()
                W=sum(map(w,a)); b=list(map(w,u)); rep+=len(a)!=len(u)
                subs=signed_subsets(b)
                # Inclusion/exclusion for collection vs exact ordered draws.
                state={0:1}
                for j in range(1,5):
                    new=Counter()
                    for y,c in state.items():
                        for i,v in enumerate(b):new[y|(1<<i)]+=v*c
                        new[y]+=(W-sum(b))*c
                    state=new
                    assert sum(w0*(W-v)**j for v,w0 in subs)==state[(1<<len(u))-1]
                # Actual log_n d, integrate by the intervals on the m axis.
                s=signed_subsets([log(p)/log(mm) for p in u])
                knots=sorted({0.,1.,*(min(x,1.) for x,q in s)})
                for j in (2,3,4):
                    V=sum(q*(1-x)**j for x,q in s)
                    val=0.
                    for c,d in zip(knots,knots[1:]):
                        # integral of (1-u)^(j-2) (u-x) on [c,d]
                        for x,q in s:
                            if x<=c:
                                val+=q*(j*(1-x)*((1-c)**(j-1)-(1-d)**(j-1))
                                          -(j-1)*((1-c)**j-(1-d)**j))
                    assert abs(V-val)<2.e-12
                num+=1
        print('h, rows, repeated',h,num,rep)

if __name__=='__main__':
    tests=[((),(15,16,17,18,14,20)),((18,),(14,15,16,17,20)),
           ((15,17),(14,16,18,20)),((13,14,15),(17,19,22)),
           ((9,),(9,10,11,12,14,16,19)),
           ((12,10),(5,7,9,11,13,15,18)), ((12,10,8),(5,7,9,10,11,13,15))]
    print('permutations, gram cells, collection tests',
          *map(sum,zip(*(test(tags,m) for tags,m in tests))))
    # exact caps and breakpoints
    v=F(1,21);b=F(475,1000)
    assert min((1+v)/2,(4-5*v)/7,(10-v)/19)==F(11,21)
    assert min(1-b,(4+5*b)/12,(10+b)/20)==F(52375,100000)
    assert F(189,100)*(F(10,7)-F(16,70)+4*(F(1,7)-F(1,75)))>F(32,10)
    assert 8*(F(1,7)-F(1,75))+F(63,100)*F(1128,1000)<F(176,100)
    finite()
