"""R86: least true prime factor in the shoulder of the .2 upper test.
Directed integer tables with rational log enclosures. No network or Lean.
"""
from fractions import Fraction as F
from pathlib import Path
from subprocess import check_output

def logtab(a,b):
    """Lower and upper units 1/Q for log((b+a)/(b-a))."""
    Q=10**23
    assert 0<=2*a<=b
    # T approximates Q*(a/b)^(2*i+1) from below to <2 units.
    T=Q*a//b
    s=0
    for i in range(30):
        s+=T//(2*i+1)
        T=T*a*a//(b*b)
    # At most 3 per step in half-log; omitted tail <=(T+2)/(61*(1-1/4)).
    return 2*s,2*(s+90+(T+2)*4//(61*3)+1),Q

def logs(r):
    a,b=r.numerator,r.denominator
    low,up,Q=logtab(a-b,a+b)
    return F(low,Q),F(up,Q)

def sys_table():
    # g(2+i/10000)=2*log(1+i/10000)/(2+i/10000)
    lo,hi=[],[]
    for i in range(20001):
        l,u,Q=logtab(i,20000+i)
        den=Q*(20000+i)
        lo.append(2*l*10000*10**7//den)
        hi.append(-(-2*u*10000*10**7//den) if i else 0)
    return '\n'.join(','.join(map(str,v)) for v in (lo,hi))+'\n'

def run_cs(R):
    cmd="Add-Type -Path ./Band86.cs -CompilerOptions '/optimize+'; [Band86]::Run(%d,[Console]::ReadLine(),[Console]::ReadLine())"%R
    data=check_output(['pwsh','-NoLogo','-NoProfile','-Command',cmd],input=sys_table(),text=True,cwd=Path(__file__).parent)
    return [tuple(map(int,l.split())) for l in data.splitlines() if l.strip()]

def calc(R):
    rows=run_cs(R)
    assert [k for k,n,z in rows]==list(range(R//5,202*R//1000))
    c=F(191,1000)
    Q=10**14
    lo=0
    for k,n,z in rows:
        v,V=F(k,R),F(k+1,R)
        d,D=(1-V)/2,(1-v)/2
        base=2*logs((d-c)/c)[0]/D
        s=int(Q*base)
        debit=0
        for i in range(191*R//1000,k+1):
            y,Y=F(i,R),F(i+1,R)
            b,B=1-V-Y,1-v-y
            assert b>2*Y and B<4*y
            Z=(1+logs((B-y)/y)[1])/b+max(B-3*y,0)**2/(12*y**3)
            f=-Q*F(3241,1000)*Z/i
            debit-=f.numerator//f.denominator
        integrand=s+z*(Q//10**10)-debit
        add=max(0,integrand)//(k+1)
        lo+=add
        print(k,n,z,s,debit,integrand,add)
    print('R,positive yz boxes,gain numerator,certified band/H (units 1e-14):',R,sum(n for k,n,z in rows),sum(z for k,n,z in rows),lo)
    print('W upper x 1e14 (ceil):',219809991345000-lo//2)
    return lo

if __name__=='__main__':
    assert calc(2000)==24278926265
    assert calc(20000)==66479366252
