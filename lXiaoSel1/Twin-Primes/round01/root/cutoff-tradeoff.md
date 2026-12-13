# R1 根线：粗糙阈值隔离与单向计数
固定 m∈[X,2X]，A(m)=1_{m+2 为素数}，D1 取 m 无 ≤X^α 素因子，P 是其中素数，C1=D1\P。设点计数 T=N(D1), C=N(C1), B=N(P)，恒等 T=C+B。给 C1 上界 c(X)，T 下界 l(X)，在无穷趋大区间上 l>c 就够。不必证明所有算法不可区分；用对照只是在重写 C=|C1|p(C1)，所以要检查对照和优势的合并有没有真正独立于待证结论的估计。上界对有害单向差 p(C1)−p(D0) 足够；严格余量必要，等号容许 B=0。
 
## 阈值取舍：干净的纯半素数壳与普通下筛不能直接兼得
取固定 α>1/3。对充分大 X，一个 >X^α 素因子的合数若有至少3个素因子（计重数），乘积 >X^{3α}>2X，矛盾。因此 C1 恰为 q r 两个素数之积。此时 C 的估计是双变量素数移位计数 qr+2，绝不能把独立密度估算当定理。
 
若仅用标准一维线性下筛计 p=m+2 的序列，在分布水平 D=X^θ 下，筛参数 s=log D/log z≈θ/α；通常 f(s)=0 当 s≤2。即使乐观借用 θ≤5/8，α>1/3 给 s<15/8<2。故仅靠这套下筛不能同时取纯半素数壳和正的 T 主项。不是对任何新筛法的不可能定理。Pascadi v2 §5 的线性筛权还有额外分解限制，5/8 不能当成无权通用 BV。
 
如果 1/4<α<5/16，α>1/4 给最多三个素因子，纯组合上只需处理 Ω=1、2、3；但真正可用的 θ_-(α)>2α 仍必须从原权重定理验清。普通 θ<1/2 情形无此区间，这就是用更高分布水平实际要争取的作用。
 
## 简化后的两个可证伪接口
D1 上 A-命中按 Ω 值计 B1,B2,B3。令 T=B1+B2+B3，W=Σ_A Ω=B1+2B2+3B3，S=Σ_A λ=−B1+B2−B3：
  B1=2T−W+B3=(T−S)/2−B3。
所以 W<2T 是足够而非必要的严格接口（加权须非负并保持定义），并不自动越过奇偶障碍。另一接口为给 S 与 B3 同时估计。两者都比笼统的“整个分布不可区分”精确，但仍缺新的固定移位算术输入。边界要记 Ω 计重数、2X端点常数和严格阈值。
 
主源：
- RCI B1 定义及门槛 https://raw.githubusercontent.com/OurGoldbachProofs/anon-manuscript/main/11-rci-hardness-implies-goldbach-and-hl/README.md
- Pascadi v2 §5 https://arxiv.org/html/2505.00653v2#S5
- 筛法奇偶障碍 Polymath8b §8 https://arxiv.org/abs/1407.4897


## Off-the-shelf positive baseline for total rough hits (not the RCI margin)
Choose α=27/100, θ=14/25<4/7, and D=X^θ. Then s=56/27>2, eventually all rough m≤2X have Ω≤3. On primes p∈(X+2,2X+2], sieve p−2 by odd primes ≤z=X^α. The progression residue is p≡2 (mod d), so d squarefree odd gives density 1/φ(d). Use the Iwaniec well-factorable lower linear-sieve weights and the Bombieri–Friedlander–Iwaniec fixed-residue theorem (A=2 residue, sign unrestricted, ε small with θ<4/7−ε), subtracting the progression formula at 2X+2 and X+2. The resulting error can be made o(X/log²X) for the finitely many factorable pieces with fixed sieve approximation parameters; the sieve main term is conventional f(θ/α) up to arbitrarily small fixed loss. With C2=∏_{p>2}(1−1/(p−1)^2), V(z)=∏_{2<p≤z}(1−1/(p−1))∼2 C2 e^{-γ}/log z. In the normalization 2C2 X/log²X the resulting coefficient (with arbitrarily small fixed loss) is e^{-γ} f(s)/α = (25/7)log(29/27) ≈0.25521. A conservative target >0.25 follows selecting nuisance parameters sufficiently small. This supplies only a baseline L for total prime/at-most-three-factor hits. It does not supply a matching C1 upper bound, and it does not reproduce the main manuscript's 1.34453t or its control ensemble. Before citing as canonical paper theorem, sieve lead should pin the standard well-factorable minorant theorem precisely and check constants/endpoint conventions.
