"""R82: integer directed lower bound on the marked discount. Python stdlib."""
from fractions import Fraction as F

R, Q = 20000, 10**14
aR = 161*R//1000
upper = F(362656751,10**8)-F(33040937948637,10**15)
old = F(10,3)-F(14699938849160+52407103242165+16631354715032+6285022905990,10**15)

def discount(i):
    d = 0
    for j in range(aR+1,5*R//24+1):
        t = max(min(5*(R-i-1-2*j),2*R+3*i-2*j),
                5*(5*R//8-i-1) if j <= i else 0)
        z = t-10*j
        if z <= 0:
            continue
        assert 0 < z and t < 15*j
        # lower Q*(4/rj)*[z/t + (z/t)^3/3 + ... + (z/t)^9/9]
        zz, tt = z*z, t*t
        poly = 315*tt**4+105*zz*tt**3+63*zz**2*tt**2+45*zz**3*tt+35*zz**4
        d += 20*R*Q*z*poly//(315*j*t**10)
    return F(d,Q)

def log_up(a,b):
    assert a>=b>0
    r = F(a-b,a+b)
    return 2*sum((r**j/j for j in range(1,43,2)),F(0))+2*r**43/(43*(1-r*r))

v={i:discount(i) for i in range(170*R//1000,206*R//1000)}
checks={(170,206):('3.240038','.001712824','.765070412','.264325221'),
        (176,179):('3.231026','.000257705','.066389820','.022920295'),
        (200,206):('3.239678','.000260146','.120024712','.041468822'),
        (170,200):('3.240038','.001452678','.645045701','.222856399')}
for lo,hi in checks:
    a,b = lo*R//1000,hi*R//1000
    d, pos=min((v[i],i) for i in range(a,b))
    gain=sum((old-upper+v[i])*F(R,(i+1)*(R-i)) for i in range(a,b))
    assert upper-d < old
    mass=log_up(hi*(1000-lo),lo*(1000-hi))
    cap=old*mass-gain
    pr,gl,ca,rr=map(F,checks[(lo,hi)])
    assert upper-d<pr and gain>gl and cap<ca and (cap-mass)/2<rr
    print(lo,hi,"min",int(d*Q),"at",pos,"price",float(upper-d),
          "gain",float(gain),"K*mass",float(old*mass),"cap",float(cap),
          "half residual",float((cap-mass)/2))

D_up=-1+(log_up(839,161)+log_up(54,46))/2+F('.333424')+F('.264325221')
assert D_up < F('.5033394')-F(3,2)*F('.0000104')
print("conditional D upper",float(D_up))

