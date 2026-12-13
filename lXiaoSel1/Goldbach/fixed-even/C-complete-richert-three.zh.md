# C　第三个最小坐标与纯二、三因子的一条充分判据

接 [Richert 权稿](C-complete-richert.zh.md)，所有定义、区间与极限量词不变。这里证明
\[
 \boxed{\mathcal J(|T|,|T|)
 \le \frac{1878045973870971905273}{4500000000000000000000}
 <.41735.}\tag{1}
\]
与 [正部稿](C-complete-positive.zh.md) 的 \(2\mathcal S(T)<.33728\) 合用，得到同一偶数序列公共子列极限上的条件结论
\[
 \boxed{\mathcal J(C,C)\ge.9994s^2\quad\Longrightarrow\quad G>.0004,}
 \qquad s=2+4\log2-\pi^2/6.\tag{2}
\]
确实 [半径稿](C-complete-half.zh.md) 等式 (6) 给
\[
 G=\mathcal J(C,C)-s^2+(4-s)^2-2\mathcal S(T)-\mathcal J(T,T).
\]
用 \(3.12765465<s<3.12765466\)，有 \((4-s)^2-.0006s^2-.33728-.41735>.0004\)。此处 \(C\) 仅含二、三因子阶，非负。若对任意偶数序列的公共极限均有 (2) 前件，就能推出对一切充分大偶数在对称中段有真素数表示。**尚未证明这个双合数下界**。本稿也未将 (2) 的前件降至 \(96.9\%\)。

## 1　保持模型上界，改变行中的第三个坐标

仍取 \(X=.09,Y=.065,\epsilon=.001,\ a(w)=(X/w-1)_+,\ b_0(w)=(Y/w-1)_+\)。令 \(t,u,v\) 依次为最小、次小、第三小坐标。对至少 5 个坐标的向量，定义
\[
 h_3(t,u,v)^{-1}
 =1+\sum_{w\in\{t,u,v\}}a(w)
 +\sum_{\substack{w,w'\in\{t,u,v\}\\w<w'}}b_0(w)b_0(w').
\]
若有相同值则按位置计重。其余阶数取 \(h_3=0\)。该权在三个坐标上均非减，在同一行上不大于前稿的 \(h=h_2\)。点态上界 \(h_3^{-1}\le1+\sum_i a(u_i)+\sum_{i<j}b_0(u_i)b_0(u_j)\) 不变，故
\[
 \int_{T\ne0} T^2/h_3\,d\nu\le B=352539817/10800000000.
\]
只须给出对每个固定分离左侧盒的真实右行上界
\(\int h_3\,d\mu\le A=12.7852518210456\)。符号、归一、乘积 BV、平方自由和互素处理、线性筛 \(U\)、加权标记 \(R\) 及向正测度的延拓均按前稿第 1 节。下文使用的第三标记也只有固定个数，所有指定乘积进入同一个模数，未用超出 \(1/2\) 的水平。

## 2　两个外段

- \(t\le\epsilon\) 由 \(h_3\le h_2\) 原样保留前稿的 \(.563\epsilon(2+\log(Y/\epsilon))/Y^2\)。
- \(t\ge X\) 时 \(h_3=1\)。在所有坐标取 \(\sum_w(.32-w)_+\ge5\cdot.32-1=.6\)。任意指定一枚这样的 \(w\)，余下至少四枚仍有最低门槛 \(X\)。在格 \(l<w\le r\) 内标记该枚后，按前稿 (3) 再做一次所有可标记因子的加权上筛，或用其中的直接粗数界。因此该段上界为
\[
 \frac1{.6}\sum_{[l,r]\subset[X,.32]}
 (.32-l)\log(r/l)\ R(1/2-r,X,l,4).
\]
各格宽 \(1/14000\)。这里第一标记不限定为最小。二次标记要求与第一枚不同，每组标记可以有顺序，BV 重数仍有界。

## 3　中间段按次小坐标分开

取 \(\epsilon<t\le X\) 的一个格 \(l<t\le r\)，宽 \(\delta=1/14000\)。

**在 \(u\ge Y\) 上**，用 \(h_2(r,u)\) 的上阶梯，按前稿第 2 节的正增量上界。首格左端改为 \(\max(l,Y)\)，第一格前高仍为 0。每个门槛 \(z\) 的质量用 \(\log(r/l)R(1/2-r,z,l,4)\)。

**在 \(u<Y\) 上**，令 \(j-\delta<u\le j\)，\(r\le j\le Y\)。此处 \(r,j\) 都是实际坐标上端。指定最小、次小两枚，成本先付 \(\log(r/l)\log(j/(j-\delta))\)，剩余水平取 \(q=1/2-r-j\ge.37\)。对第三枚的尾部 \(v\ge w\) 用 \(U(q,w)\)。令 \(H(w)=h_3(r,j,w)\)，\(w\ge j\)，则 \(H(X)=h_2(r,j)\)。当 \(v<j\) 时只需按 \(H(j)\) 计，但尚需控制该段质量。为此用如下统一写法，不能将其漏掉。
\[
 \int h_3\ \le H(j)U(q,j-\delta)+\int_j^X H'(w)U(q,w)\,dw. \tag{3}
\]
式中已省去先付的两个对数因子。分部积分给
\[
 H(X)U(q,X)+\int_j^X H(w)(-\partial_w U(q,w))\,dw
 +H(j)\{U(q,j-\delta)-U(q,j)\}.
\]
由于在这里 \(q/X>4\)，分段负导数至多为 \(.563/w^2\)，而 \(q/j>5\)。因此代价至多
\[
 H(X)U(q,X)+.563\int_j^X H(w)\frac{dw}{w^2}
 +.563 H(j)\frac{\delta}{j(j-\delta)} . \tag{4}
\]
此末项若省略，会在第三坐标小于次小坐标的格上端时低估成本。

在 \(w\in[j,Y]\) 上，
\[
 D=Y^2+(X-Y)(r+j),\ \alpha=(X-2Y)rj+Y^2(r+j),\
 \beta=D+rj-Y(r+j),\qquad H(w)=\frac{rjw}{\alpha+\beta w}.
\]
在 \(w\in[Y,X]\) 上改取 \(\alpha'=Xrj,\ \beta'=D-rj\)。对任意同段的 \(p\le s\)，有
\[
 \int_p^s H(w)\frac{dw}{w^2}
 =\frac{rj}{\alpha}\log\frac{s(\alpha+\beta p)}{p(\alpha+\beta s)}.
\]
各段 \(\alpha>0\)。故只需对数的单侧整数界。

## 4　整数复算

以下代码独立包含前稿的体积递推、线性筛和对数证书。因 \(K=14000<2^{14}\)，每个 \(M\log n\) 的误差仍不超过 \(315\)。对 (4) 中可能超过查表范围的正有理数 \(n/d\ge1\)，取 \(k=\lfloor\log_2(n/d)\rfloor,\ w=\lceil (K/2)n/(2^k d)\rceil\le K\)，用 \(\log(w/(K/2))+k\log2\) 上界。脚本中 \(r,j,x,y\) 为放大 \(K\) 倍的整数坐标，变量 `s` 是 (4) 各项的整数上界之和。最终按双侧对称加权 Cauchy 得 (1)。

```python
from fractions import Fraction as F
K, M = 14000, 10**13
def up(a,b):
    return (a+b-1)//b
O, E = [0]*(8*K+1), [0]*(8*K+1)
for i in range(K,2*K+1):
    O[i] = M
for i in range(2*K,8*K):
    O[i+1] = O[i]+up(E[i+1-K],i-K)
    E[i+1] = E[i]+up(O[i+1-K],i-K)
assert 1000*O[4*K] <= 1148*M and 10000*O[5*K] <= 14075*M
assert all(2000*K*max(O[i+1],E[i+1])<=563*i*M for i in range(5*K,8*K))

def logred(n,d):
    return sum(2*M*(n-d)**j//(j*(n+d)**j) for j in range(1,40,2))
L=[0]
for i in range(1,K+1):
    j=i.bit_length()-1
    L.append(j*logred(2,1)+logred(i,2**j))
def lu(i,j):
    assert i>0 and j>0
    return L[i]-L[j]+315

x,y,e=1260,910,14
def row(q,z,l,m):
    ans=max(up(K*M*(c*q+d*z),1000*z*q) for c,d in
            ((563,0),(519,220),(296,1112),(0,2000)))
    for delta in (0,840,1680,2520):
        b=q-delta
        den=m*b-K+l
        if den<=0 or b<=z:
            continue
        p=z
        num=0
        for r,c,d in ((q-5*z,563,0),(q-4*z,519,220),
                      (q-3*z,296,1112),(b,0,2000)):
            r=min(r,b)
            if r<=p:
                continue
            h=b*lu(r,p)
            num+=c*q*(h+(p-r)*M)+d*z*(h+(delta*lu(q-r,q-p) if delta else 0))
            p=r
        ans=min(ans,up(K*num,1000*z*q*den))
    return ans

def lratio(n,d):
    assert n>=d>0
    j=(n//d).bit_length()-1
    w=up(n*(K//2),d*(2**j))
    return lu(w,K//2)+j*lu(2,1)

b=4480
part0=sum((b+1-i)*lu(i,i-1)*row(K//2-i,x,i-1,4)
          for i in range(x+1,b+1))
base=up(part0,(5*b-K)*M)
small=up(563*e*K*(2*M+lu(y,e)),1000*y*y)
total=base+small
for r in range(e+1,x+1):
    prev=cost=0
    for z in range(max(r-1,y),x):
        v=z+1
        den=x*(v+r)-r*v
        height=up(M*r*v,den)
        cost+=(height-prev)*row(K//2-r,z,r-1,4)
        prev=height
    for j in range(r,y+1):
        q=K//2-r-j
        d=y*y+(x-y)*(r+j)
        a=(x-2*y)*r*j+y*y*(r+j)
        c=d+r*j-y*(r+j)
        a1=x*r*j
        c1=d-r*j
        G=lratio(y*(a+c*j),j*(a+c*y))
        H=lratio(x*(a1+c1*y),y*(a1+c1*x))
        U=max(563*q,519*q+220*x)
        s=up(M*K*U*r*j,1000*x*q*d)
        s+=up(K*563*r*j*G,1000*a)
        s+=up(K*563*H,1000*x)
        s+=up(M*K*563*r*j,1000*(a+c*j)*(j-1))
        cost+=lu(j,j-1)*s
    total+=up(cost*lu(r,r-1),M*M)
X,Y=F(x,K),F(y,K)
B=(F(13347,10**6)+F(182,100)*X**2-F(14,6)*X**3+
   F(39,12)*X**4+64*Y**3*(F(5,12)-F(7,108)-Y/8))
print(base,small,total,M,B,F(total,M)*B)
assert F(total,M)*B < F(41735,100000)
```

运行结果中的前两项分别是外段的整数上界，第三项为总行上界的分子。

```text
14499356527782 8227645048442 127852518210456 10000000000000 352539817/10800000000 1878045973870971905273/4500000000000000000000
```
