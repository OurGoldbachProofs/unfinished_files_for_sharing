"""LD56. Exact checks of the algebra, not distribution/theorems. Python 3 stdlib."""
from math import comb, prod
from collections import Counter

def finite(X=80000):
    sp=list(range(X+1))
    for p in range(2,X+1):
        if sp[p]==p:
            for m in range(p*p,X+1,p):
                if sp[m]==m:
                    sp[m]=p
    a=[None,{}]
    for n in range(2,X+1):
        p=sp[n];t=a[n//p].copy();t[p]=t.get(p,0)+1
        a.append(t)
    psi=[int(j>7) for j in sp];psi[1]=1
    mom=[]
    big=0
    for s in range(1,4):
        u=[0]*(X+1);d=[0]*(X+1);y=[0]*(X+1)
        for n in range(1,X+1):
            u[n]=prod(((-1)**e)*comb(s,e) if p<=7 else 0 for p,e in a[n].items())
            d[n]=prod(comb(s+e-1,e) for e in a[n].values())
        for j in range(1,X+1):
            if not u[j]:continue
            for i in range(1,X//j+1):y[i*j]+=u[j]*d[i]
            pref=1
            for p in sorted((p for p in a[j] if p>2),reverse=True):
                if a[j][p]>1:break
                pref*=p
                if pref>9:
                    assert u[pref]==-s*u[pref//p]
                    assert u[j]==u[pref]*u[j//pref]
                    big+=1;break
        assert all(y[n]==psi[n]*d[n] for n in range(1,X+1))
        mom.append(y)
    assert big
    print("moments / first crossings",3*X,big)
    for h in [-2,2]:
        c=Counter()
        for n in range(X//2+1,X-1,2):
            m=n+h;A=a[m]
            if not psi[m] or max(A.values())>1:continue
            r=len(A);c[r]+=1
            assert 6*(r==1)==18*mom[0][m]-9*mom[1][m]+2*mom[2][m]-6*{4:6,5:36,6:150}.get(r,0)
        print("real shift / coarse squarefree rows",h,sum(c.values()),sorted(c.items()))
    # Probe main-term model on signed packets via exact CRT, without sampling primes.
    cnt=0
    for t in [1,3,5,7]:
        for h in [-2,2]:
            B=t*3*5*7*11
            rows=[n for n in range(1,B+1) if all((n+h)%p for p in (3,5,7,11))]
            for p in [3,5,7]:
                for q in [3,5,7]:
                    r=t*p*q;g=r
                    for ell in 3,5,7:
                        if r%ell==0:g=g//ell*(ell-1)
                    # bracketing q,p atoms separately; allow common factors.
                    if B%r:continue
                    assert sum(n%r==0 and n%11==0 for n in rows)*g*10==len(rows)
                    cnt+=1
    print("ordered model checks",cnt)

def tuples(n,m,r):
    if r==1:
        if n>=m:yield (n,)
        return
    for a in range(m,n//r+1):
        for xs in tuples(n-a,a,r-1):yield (a,)+xs

def split():
    assert [18-9*2**j+2*3**j for j in range(1,7)]==[6,0,0,36,216,900]
    c=Counter()
    for k in (4,5,6):
        for row in tuples(1000,166,k):
            c[k]+=1
            sums={0}
            for t in row:sums.update([x+t for x in sums if x+t<=500])
            # 2 delta=2e-4, sum indices measured in thousandths
            if 500 in sums:c['wall']+=1;continue
            if k==4:
                x,y,z,v=row
                if v>500:
                    assert 3*x<=499 and 625000-750*x>=500500
                    c['Fouvry']+=1;continue
                if x+y+z<=610:s,t=x,y+z;key='4a'
                elif x+v>500:s,t=x,v;key='4b'
                else:
                    s,t=y,z
                    assert 500<s+t<557 and s<=t and t<=3*s
                    c['4c']+=1;continue
            elif k==5:
                x,y,z,b,v=row
                if x+y+z>500:s,t=x,y+z;key='5a'
                elif x+y+b>500:s,t=x,y+b;key='5b'
                else:s,t=b,v;key='5c'
            else:s,t=row[3],row[4]+row[5];key='6a'
            assert 500<s+t<=610 and 4*s+t<=1270 and t<=445,(row,s,t)
            c[key]+=1
    assert all(c[x]>0 for x in ['Fouvry','4a','4b','4c','5a','5b','5c','6a','wall'])
    print('closed shape grid',dict(c))

if __name__=="__main__":
    finite()
    split()