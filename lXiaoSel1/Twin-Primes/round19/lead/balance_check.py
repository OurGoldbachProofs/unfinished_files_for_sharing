"""Directed rational arithmetic for R19. Run without -O."""
from fractions import Fraction as F

def logs(x):
    t=(x-1)/(x+1)
    assert 0<=t<1
    p=2*sum(t**(2*j+1)/(2*j+1) for j in range(36))
    return p,p+2*t**73/(73*(1-t*t))

a=F('.265')
# R6 axis_check: integrate log z/(1+z) after y=1-1/z.
h=1-a/(1-2*a)
z=b=s=F(0)
for j in range(1,61):
    z+=F(1,j)
    b=(z+b)/2
    s+=b*h**(j+1)/(j+1)
c3=(s,s+h**62/(1-h))
c2=logs((1-a)/a)
r=F('.26346')
# r_* grows with c2, decreases with c3
pstar=2*c2[0]/(1+c2[0]+c3[1])-1
assert r-pstar < F('.300')
K=(1+r)*(1+c3[0])-(1-r)*c2[1]
q=logs(F(14,11))[1]
paid=(1-r)*F(7,3)*q
assert 4*q<F('.96465') and F(10,3)*q<F('.80388')
assert paid<F('.41446') and K-paid>F('.220825')
T=F('.87048')
assert (1-r)*T/2-F('.320021')>F('.00055')
cut=list(map(F,['.450','.455','.460','.465','.468']))
w=list(map(F,['.030','.023','.015','.0075','.003',0]))
mass=F(0)
for t,u,v in zip(cut,w,w[1:]):
    cap=F(10,3)*logs((1-t)/t)[1]
    mass+=(u-v)*(1-cap/T)
assert mass>F('.0105979') and 2*mass/(4+w[0])>F('.00525')
old=T-F('.320021')-F('.01')-cap
assert old>F('.1132')
cost=F(2)/F('.598')
assert cost*(cost-2)<F('4.496595')
for key,value in [('cap.old',4*q),('cap.new',F(10,3)*q),('baseline',K),
        ('paid',paid),('remaining_budget',K-paid),('r_bias',r-pstar),
        ('twin_if_pass',(1-r)*T/2-F('.320021')),('retained',old),
        ('transport',mass),('conditional_factor',2*mass/(4+w[0])),
        ('switched_floor_needed',cost*(cost-2))]:
    print(key, float(value))
