"""Directed final arithmetic for the original .265 population. No X sample."""
from fractions import Fraction as f
assert __debug__
def log(q):
    assert f(1)<=q<=3
    t=(q-1)/(q+1)
    s=2*sum(t**(2*i+1)/(2*i+1) for i in range(36))
    return s,s+2*t**73/(73*(1-t*t))
def l(q): return log(q)[0]
def u(q): return log(q)[1]
c=L2=l(f(147,53)); U2=u(f(147,53))
# c3=int_1^(94/53) log(t)/(1+t) dt . 1-1/t substitution
# log(t)/(1+t) dt = -log(1-x)/((1-x)(2-x)) dx
x=f(41,94)
a=b=L3=f(0)
for i in range(1,80):
    a+=f(1,i)
    b=(b+a)/2
    L3+=b*x**(i+1)/(i+1)
U3=L3+x**81/(1-x) # b_i<=i
assert f('1.02014')<L2<U2<f('1.02014068')
assert f('.09750952')<L3<U3<f('.09750953')
L2,U2,L3,U3=map(f,('1.02014','1.02014068','.09750952','.09750953'))
T=f('0.8767367')
assert f('.8034209503919')+f('.05899573835789')+f('.01432004088461')>T
Z=f('.318693')
assert (f(10,3)-f('.06501144'))*U3 < Z
g,e=map(f,('3.09276','.11410901'))
F=g*U2+e
O=g*(1+U3)+e
J=g*(U2+U3)+e
N=f('3.37213')
b1=(1+L3)*T/((1+L3)*T+F)
b2=O/(O+T*L2)
p1=(1+L3)*T
p2=L2*T
print('P floor, G cap, F/O/J caps',*[float(s) for s in (T,Z,F,O,J)])
print('O,F floors, odd interval',*[float(s) for s in (p1,p2,b1,b2)])
assert F<f('3.26916') and O<f('3.50845') and J<f('3.570733')
assert b1>f('.2274') and b2<f('.79686')
assert p1>f('.96221') and p2>f('.89439')
gates=(T-Z-(T+J)/8,f('.19')*N-2*Z,f('.364')*T-Z)
print('sufficient thresholds A=.75, B=.595, semiprime=.636:',*[float(s) for s in gates])
print('saturation boundary A',float(1-2*(T-Z)/(T+J)))
assert gates[0]>f('.002109') and gates[1]>f('.003318') and gates[2]>f('.000439')
assert 1-2*(T-Z)/(T+J)<f('.749052')
assert T-2*Z>f('.23935') and 1-2*Z/T>f('.273')

