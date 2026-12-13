"""R4b: exact rational derivative and log checks. No primality experiment."""
from fractions import Fraction as Q

def log_interval(y):
    assert y >= 1
    r = (y-1)/(y+1)
    b = 7
    lo = 2*sum(r**(2*j+1)/(2*j+1) for j in range(b))
    hi = lo+2*r**(2*b+1)/((2*b+1)*(1-r*r))
    return lo,hi

def J(D,s):
    x = D/s
    assert 2 <= x <= 3
    a,b = log_interval(x-1)
    return tuple(2*x*(x/(x-1)-k)/D**3 for k in (b,a))

lower = [53,56,60,63]
upper = [125,118,111,104]
h = Q(1,160)
for j in range(4):
    s = Q(3,20)+j*h
    t = Q(1,5)-j*h
    assert J(Q(9,20),s)[0] >= lower[j]
    assert J((1-t)/2,t)[1] <= upper[j]
assert J(Q(17,40),Q(7,40))[0] >= 84
credit = sum((2*j+1)*lower[j]*h*h/2 for j in range(4))
debit = sum((2*j+1)*upper[j]*h*h/4 for j in range(4))
assert credit == Q('0.0187890625')
assert credit-debit == Q('0.00158203125')
assert credit-debit > Q('0.00158')
extra = Q(2,101)*2/Q('.417')*(2*Q('.009')/Q('.417'))
assert extra > Q('.0040995')
strong = Q(10,3)-42*Q('.018')**2-extra
assert strong < Q('3.31563')
print('credit >=',credit,'credit - debit >=',credit-debit,'extra >',extra)
print('(.205,.207] upper <', strong,'<',Q('3.31563'))
