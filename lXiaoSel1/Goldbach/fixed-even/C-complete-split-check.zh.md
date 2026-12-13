# C　截断扣权的有理下和证书

本证书用于 [两侧有符号判据](C-complete-split.zh.md)。沿用 [首次扣权](C-overlap.zh.md) 的单纯形坐标，但改用全部标记总和上的截断，绝不对同一整数重复扣去主权。

## 1　标记及积分

以下仅计算极限 \(\alpha=0\) 的固定形状。令 \(r=1/4,\ \gamma=1/100\)，把 \([.185,.240)\) 按宽 .001 分段。对标记 \(u\in[a,b)\)，令 \(d=(1/2-b)/2\)。主权 \(W\) 为完整补数平方权的极限形状 \(\Psi_r\)，\(V\) 为所有标记之和，每个标记给其余坐标的 \(\Psi_d\)。若总标记数为 \(s>0\)，逐点有
\[
 \min(W,\gamma V)\ge
 \sum_{\text{各标记 }u}\min(W/s,\gamma\Psi_d(\text{其余坐标})).
\]
因为右边同时至多 \(W\) 和 \(\gamma V\)。下界时还可以只收符合下述形状的标记，分母仍取**全部**标记数 \(s\)。

记 \(x=1-u\)。对总和 \(y\ge r\) 的 1 个或 2 个大坐标（大指至少 \(r\)），其合计密度为
\[
 A(y)=\frac{1+(\log((y-r)/r))_+}{y},
\]
其中 \(r\le y\le2r\) 时对数部分按 0 计。两坐标项来自 \(\int_r^{y/2}dt/(t(y-t))\)。每个标记的密度 \(du/u\)，只对标记之外的同类因子升序，无额外阶乘。

以下各项先提出 \(\gamma\)。余下计入的积分密度为 \(\min(W/(\gamma s),\Psi_d)\)。

1. 其余坐标全部大，收 1 个或 2 个。\(s=1,\ W=(u/r)^2>\gamma,\ \Psi_d=1\)，给 \(A(x)\)。
2. 恰有一个其余小坐标 \(t<r\)，再收 1 个或 2 个大坐标。此时 \(W=(u+t-r)_+^2/r^2,\ \Psi_d=\min(t,d)^2/d^2\)。乘 \(A(x-t)\,dt/t\)。
3. 恰有两个其余小坐标 \(t<v<r\)，再收 1 个或 2 个大坐标。只保留 \(t+v>d,\ x-t-v\ge r\)。因为 \(v>d/2>r-a\)，所以 \(u+v>r\)。直接展开有限差分得到
\[
 W=\frac{F^2}{r^2},\quad F=\max(-t,u-r,v-r,t+u+v-2r),\qquad
 \Psi_d=\frac{\min(t,d,t+v-d)^2}{d^2}.
\]
确实 \(F=t+u+v-2r+(r-t-v)_++(r-u-t)_+\)，把两个正部分别展开即为最大值。允许 \(v<d\)，这时仍有正的 \(\Psi_d\)。乘 \(A(x-t-v)\,dt\,dv/(tv)\)。所有额外大坐标都不可能是标记。

## 2　整数下和

对每段记上述三项之和的统一下界为 \(J_{ab}\)。取
\[
 t_0=\gamma\sum_{[a,b)}\frac{\log(b/a)}d,\qquad
 G_*=\gamma\sum_{[a,b)}J_{ab}\log(b/a).
\]
程序以 \(1/2000\) 为单位处理所有线性坐标，常数 \(D=10^{13}\) 是对数下界的精度。正对数用 \(2\sum_{j=1,3,\ldots,23}z^j/j\)，\(z=(x-1)/(x+1)\)。所有截断均向下。第 2、3 行的分母用格中最大值，正对数用最小自变量。第三行以互不重合的小格 \(t\in[i,i+1),v\in[j,j+1)\) 求下和，舍去 \(i=j\)。\(F\) 的上下界由四个仿射项分别求界，故 \(|F|\ge\max(0,\mathrm{lo},-\mathrm{hi})/2000\)。标记区间和各格对齐，因此 \(s\) 可精确计算。

最后对 \(J_{ab}-3/(4d)\) 按符号分别乘 \((b-a)/b\) 或 \((b-a)/a\)，给出 \(G_*-3t_0/4\) 的有理下界。\(t_0\) 的下界另用 \(\log(48/37)>22/85,\ d\le.157\)。实测输出为 **PASS 513274 18161549**，对应
\[
 .016<t_0<.0182,\qquad G_*-\tfrac34t_0>.000513.
\]
程序只用 Python 标准库。

```python
from fractions import Fraction as F
H=2000
R=H//4
D=10**13
L=370
U=480
step=2
den=100
def loglower(x):
    if x<=R:return 0
    z=F(x-R,x+R)
    return int(2*D*sum(z**j/j for j in range(1,24,2)))
A=[D+loglower(y-R) for y in range(H+1)]
gap=F(0)
total=F(0)
for a in range(L,U,step):
    b=a+step
    d=(2*R-b)//2
    assert a>d and b+2*d==2*R
    row1=A[H-b]*H//(H-a)
    row2=row3=0
    for i in range(1,R):
        w=min(i,d)**2
        s=1+(L<=i<U)
        low=max(0,a+i-R)
        c=min(w*R*R*s,den*low*low*d*d)
        row2+=A[H-b-i-1]*H*c//(d*d*R*R*s*(i+1)*(H-a-i))
        for j in range(max(d-i+1,i+1),R):
            if H-b-i-j-2<R:continue
            lo=max(-i-1,a-R,j-R,i+a+j-2*R)
            hi=max(-i,b-R,j+1-R,i+b+j+2-2*R)
            low=max(0,lo,-hi)
            ss=s+(L<=j<U)
            c=min(min(i,d,max(0,i+j-d))**2*R*R*ss,den*low*low*d*d)
            row3+=A[H-b-i-j-2]*H*c//(d*d*R*R*ss*(i+1)*(j+1)*(H-a-i-j))
    delta=F(row1+row2+row3,D)-F(3*H,4*d)
    gap+=delta*step/(b if delta>0 else a)/den
    total+=F(H*step,d*a*den)
assert gap>F(513,10**6) and total<F(182,10000)
assert F(22,85)*F(10,157)>F(16,1000)
e=F(513,10**6)
for t in [F(16,1000), F(182,10000)]:
    g=F(3,4)*t+e
    assert 4-t-F(133356,100000)*(3-g)>F(4,10**6)
    assert 4-t-F(1334,1000)*(3-g)+F(2,5)*(t-g)>F(8,10**5)
    assert 3*(F(8,9)-F(1,20000))*(3-g)-3*F(135,100)*(t-g)-(8-3*t)>F(3,10**5)
print("PASS", int(10**9*gap), int(10**9*total)+1)

```
