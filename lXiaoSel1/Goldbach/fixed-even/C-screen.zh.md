# C　截图高分题能由哪些已裁决声明推出

**北京时间之外，本页一律用纽约当地时间（EST）。** 2026-12-12 01:48 的主站公开回读中三题仍为 open。以下是按照公开已裁决子题给出的数学推论，与服务器是否验收一个完整母题分开。没有读取在途证明，未申请认领、注册 AW、提交证明或做 Lean 重放。

## 1　两条母题与一条剩余

给定整数 $x\ge 10^{12}$，$3\le q\le105$，$0\le a<q$ 且 $(a,q)=1$。写
$$
 E_q(x,a)=\left|\sum_{n\le x,\ n\equiv a\pmod q}\Lambda(n)-x/\varphi(q)\right|,
 \qquad T(x)=x/(3360\log x).
$$

| 截图里的公开题面 | 精确范围 | 已有输入能给出的结论 |
|---|---|---|
| [26b6](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-26b6cafdb6d41fa76cbd3c17) | 奇 $q\le51$，$E_q\le T-\log x$ | 25 个模数由三个互斥分支覆盖 |
| [92a44](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-92a44ec356e7ed586ba15e5c) | 偶 $q\le105$，$E_q\le T$ | 51 个模数全部覆盖，26 个为四的倍数，其余 25 个由上项提升 |
| [cb0](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-cb0cf2fd017d6e1359261f2b) | 奇素 $q\le105$，$E_q\le T$ | 题面要求双侧误差。$q\le51$ 已覆盖。更大的 12 个奇素数未由本表覆盖 |

**第一步。** 所有 $3\le q\le51$ 的奇模，要么是素数，要么是合数且是素数幂，要么不是素数幂。分别代入 [2cc7d5](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-2cc7d5494c890b16a605349e)、[0ad539](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-0ad539d62a93ecfbfe274a9d)、[1e6f86](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-1e6f865cb896baafce502f88)，三者都是相同的 $T-\log x$。这里补齐了初筛表未列出的两个合数分支。

**第二步。** 当 $4\mid q$，直接用 [7f711c](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-7f711c3212f9c97c8f16ab2b)。否则对偶模写 $q=2m$，则 $3\le m\le51$ 且 $m$ 为奇数。因 $a$ 为奇数，模 $2m$ 的原类恰为模 $m$ 的 $a\bmod m$ 类中的奇数，且 $\varphi(2m)=\varphi(m)$。被删掉的偶数中非零权仅来自 $2^j$，$j\ge1$，总量至多 $\lfloor\log_2 x\rfloor\log 2\le\log x$。三角不等式给 $E_{2m}(x,a)\le E_m(x,a\bmod m)+\log x\le T(x)$。这里的奇偶特指模数与整数的奇偶性，无需辨别 $N-p$ 分解中的因子数奇偶。

**第三步。** [6e0f1b](https://www.goldbach.tech/api/v1/tasks/L-goldbach-cut-6e0f1bf5168b5b9e6f14218d) 直接给出所有奇合数 $q\le105$ 的 $\psi$ 界，故无需从 $\theta$ 重做素数幂误差。去重后这个输入组合覆盖 103 个模数中的 91 个。剩余为
$$
53,\ 59,\ 61,\ 67,\ 71,\ 73,\ 79,\ 83,\ 89,\ 97,\ 101,\ 103.
$$
共 924 个既约剩余类，每类仍要求对**所有** $x\ge10^{12}$。不能把 924 当作有限次测点后已经证明。这里的余项只描述上述五项已裁决输入的覆盖，不声称这些模数在全世界或全站都没有证明。

## 2　给 C 线究竟带来什么

这三题控制每个单独进展中带权素数及素数幂的总量。可以拿来估有限个分母处指数和的主项和误差。对二元哥德巴赫，需要对同一 $N$ 的互补位置 $p$ 和 $N-p$ 同时落在素数上给正下界。即便 103 个模数都补齐，靠这一层资料也没有给出该相关估计。见[真权对角检验](C-diagonal.zh.md)和[小分母投影检验](C-project.zh.md)。

有来源的子题快照 · 截图五题正文 · 逐模核对脚本 · 脚本输出。脚本把 AI4S 主站声明的哈希和逐字正文与此前本机平台记录核对，五个前提另检查有正式提交号。该检查没有编译 Lean 或重新核查依赖公理。

主台显示分数及研究接口的 points 有出入，故本表按题号、声明和裁决配对。截图另外两项及完整反射、乘子和例外集任务的边界见初筛表。
