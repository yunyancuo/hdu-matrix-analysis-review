# 第 2 章 $\lambda$-矩阵与矩阵的 Jordan 标准形

> **考点权重**：🔴 绝对核心（期末必考计算大题 + 证明题，通常占卷面 15%–20%，更是第 5 章级数敛散性与第 6 章矩阵函数的发动机！）  
> **前置知识**：[第 1 章：相似变换、特征值与代数/几何重数](./01_线性空间与线性变换.md)  
> **教材范围**：《矩阵分析（第3版）》p.55–92（§2.1 – §2.4）  
> **本章核心问题**：不是所有方阵都能相似对角化（特征向量不够用怎么办？）——**如何给任意复方阵找到最接近对角阵的“标准证件照”（Jordan 标准形），并求出对应的过渡矩阵 $P$？**  
> **关联章节**：[总目录](./00_总目录与复习路线图.md) · 向下赋能 [第 5 章：矩阵幂级数](./05_范数_序列与级数.md) · [第 6 章：矩阵函数](./06_矩阵函数.md)

---

## 一、本章知识全景图

```mermaid
flowchart TD
    A["§2.1 λ-矩阵与初等变换<br/>(多项式矩阵、可逆⇔det为非零常数)"] --> B["Smith 标准形<br/>diag(d₁,...,dᵣ,0,...,0), dᵢ|dᵢ₊₁"]
    B --> C["行列式因子 Dₖ(λ) & 不变因子 dₖ(λ)<br/>dₖ = Dₖ / Dₖ₋₁"]
    C --> D["§2.2 复数域分解 → 初等因子<br/>(λ - λᵢ)^k"]
    D --> E["矩阵相似终极充要条件<br/>A~B ⇔ λE-A ≃ λE-B ⇔ 同初等因子"]
    E --> F["§2.3 Jordan 标准形 J<br/>每个初等因子 ↔ 一个 Jordan 块"]
    F --> G1["方法1：初等因子法"]
    F --> G2["方法2：秩法 rank(λᵢE-A)^k"]
    F --> H["求相似变换矩阵 P<br/>(AP = PJ 递推链)"]
    F --> I["应用：算 A^k、解微分方程、证 A~Aᵀ"]
    C --> J["§2.4 有理标准形 F (选学)<br/>每个非常数不变因子 ↔ 一个友矩阵"]
```

---

## 二、由浅入深精讲

### §2.1 $\lambda$-矩阵与 Smith 标准形（教材 p.55–66）

#### 💡 白话直觉
为了判断两个数字矩阵 $A, B$ 是否相似（$P^{-1}AP=B$），直接猜 $P$ 太难了。数学家绕了个神仙弯：去研究它们的**特征矩阵 $\lambda E - A$**（元素是 $\lambda$ 的多项式，统称 $\lambda$-矩阵）。就像数字矩阵可以用初等变换化成 $\begin{bmatrix}E_r&0\\0&0\end{bmatrix}$ 一样，$\lambda$-矩阵也可以用初等变换化成对角阵——只不过对角线上不再全是 $1$，而是一串**前一个能整除后一个**的首一多项式 $d_1(\lambda) \mid d_2(\lambda) \mid \dots \mid d_r(\lambda)$，这就是 **Smith 标准形**！

#### 📐 严格定义与关键边界（p.55–66）
1. **$\lambda$-矩阵可逆的充要条件（定理 2.1.1，p.56）**：
   $$n \text{ 阶 } \lambda\text{-矩阵 } A(\lambda) \text{ 可逆} \iff \det A(\lambda) = c \neq 0 \quad (\text{非零常数！})$$
   > **边界警示**：$A(\lambda)=\begin{bmatrix}\lambda & 1 \\ 1 & \lambda\end{bmatrix}$ 的秩为 $2$（满秩），但 $\det A(\lambda)=\lambda^2-1$ 不是常数，所以它**不可逆**！（逆矩阵里会出现分式 $\frac{1}{\lambda^2-1}$，不再是多项式矩阵！）
2. **三种初等变换（定义 2.1.4，p.56）**：
   - (1) 互换两行（列）；
   - (2) 某行（列）乘以**非零常数 $c$**（⚠️ 绝不能乘含 $\lambda$ 的多项式！）；
   - (3) 某行（列）乘以**多项式 $\varphi(\lambda)$** 加到另一行（列）。
3. **Smith 标准形与唯一性（定理 2.1.4, 2.1.6，p.58, 65）**：
   任意非零 $\lambda$-矩阵都唯一等价于
   $$A(\lambda) \simeq \mathrm{diag}(d_1(\lambda), d_2(\lambda), \dots, d_r(\lambda), 0, \dots, 0)$$
   其中 $d_k(\lambda)$ 首项系数为 $1$，且满足整除链 $d_1(\lambda) \mid d_2(\lambda) \mid \dots \mid d_r(\lambda)$。$d_k(\lambda)$ 称为**不变因子**。
4. **行列式因子与不变因子的黄金桥梁（式 2.1.4–2.1.5，p.65）**：
   - **$k$ 阶行列式因子 $D_k(\lambda)$**：$A(\lambda)$ 所有 $k$ 阶子式的首一最大公因式（$D_0(\lambda)\equiv 1$）；
   - 换算公式：
     $$D_k(\lambda) = d_1(\lambda)d_2(\lambda)\cdots d_k(\lambda), \qquad d_k(\lambda) = \frac{D_k(\lambda)}{D_{k-1}(\lambda)}$$
   - **重要推论（p.65）**：对 $n$ 阶特征矩阵 $\lambda E - A$，必有 $D_n(\lambda) = |\lambda E - A|$（特征多项式），且所有不变因子的乘积就是特征多项式！

#### 🛠️ 化 Smith 标准形的“降次三招”（p.60–63）
1. **有非零常数元素**：立刻换到左上角 $(1,1)$，化成 $1$，把第 1 行第 1 列其余元素全消成 $0$（例 2.1.2, 2.1.5）；
2. **所有元素有公因子**：把公因子移到左上角，再消行列（例 2.1.3）；
3. **既无常数又无公因子**：通过行/列加减做**多项式带余除法**强行造出更低次元素甚至常数（例 2.1.4）；
4. **对角阵还不是 Smith 标准形时**（如 $\mathrm{diag}(\lambda(\lambda+1), \lambda, (\lambda+1)^2)$，例 2.1.6）：别忘了满足 $d_i\mid d_{i+1}$！或者直接用下一节的**初等因子反推法**秒杀，根本不用苦做初等变换！

---

### §2.2 初等因子与矩阵相似条件（教材 p.66–75）🔴 必考

#### 💡 白话直觉
不变因子是一整串混合在一起的多项式（比如 $(\lambda-2)^5(\lambda-3)^3$），看不清每个特征值的“零件结构”。把每个非常数的不变因子在复数域 $\mathbf{C}$ 上拆成最彻底的**一次因式方幂**，拆出来的每一个零件就叫**初等因子**！

#### 📐 双向转换大法（考场必会！）
1. **不变因子 $\Longrightarrow$ 初等因子**：把每个 $d_k(\lambda)$ 在 $\mathbf{C}$ 上因式分解为互不相同的一次因式方幂的乘积，扔掉常数 $1$，剩下的所有方幂（重数保留！）就是全部初等因子。
   - 例（p.67）：不变因子为 $1,\, 1,\, (\lambda-2)^5(\lambda-3)^3,\, (\lambda-2)^5(\lambda-3)^4(\lambda+2)$
   - 初等因子为：$(\lambda-2)^5,\, (\lambda-3)^3,\, (\lambda-2)^5,\, (\lambda-3)^4,\, (\lambda+2)$。
2. **初等因子 $\Longrightarrow$ 不变因子**（例 2.2.1, 2.2.4，p.68, 74）——**“从底向上取最大幂”口诀**：
   - 先确定秩 $r$（对 $n$ 阶数字矩阵 $A$，特征矩阵满秩 $r=n$，且所有初等因子次数之和 $= n$）；
   - 把初等因子按不同根 $\lambda_i$ 分组，每组从大到小排；
   - 取每组**最大的那个**乘起来就是 $d_n(\lambda)$（顺便记住：**$d_n(\lambda)$ 就是第 6 章的最小多项式 $\psi_A(\lambda)$！**）；
   - 再取每组**次大的**乘起来就是 $d_{n-1}(\lambda)$，某组取空了就补 $1$；
   - 直到配齐 $n$ 个不变因子（前面缺的全补 $1$）。
3. **分块对角阵神器（定理 2.2.3–2.2.4，p.71）**：
   若 $A(\lambda) = \mathrm{diag}(B_1(\lambda),\dots,B_t(\lambda))$，则 **$A(\lambda)$ 的全部初等因子 = 各子块 $B_i(\lambda)$ 初等因子的并集**！
   > ⚠️ **注意**：对不变因子**不能**直接合并，必须先拆成初等因子合并，再反推不变因子！
4. **数字矩阵相似的终极判定（定理 2.2.5–2.2.7，p.73–74）**：
   $$A \sim B \iff (\lambda E - A) \simeq (\lambda E - B) \iff A, B \text{ 有相同不变因子} \iff A, B \text{ 有相同初等因子}$$

---

### §2.3 矩阵的 Jordan 标准形（教材 p.75–86）🔴 绝对必考大题！

#### 💡 白话直觉
$n_i$ 阶 **Jordan 块**长这样：主对角线全是 $\lambda_i$，紧挨着主对角线的**超对角线（上方一斜行）全是 $1$**，其余全是 $0$：
$$J_i(\lambda_i) = \begin{bmatrix} \lambda_i & 1 & & \\ & \lambda_i & \ddots & \\ & & \ddots & 1 \\ & & & \lambda_i \end{bmatrix}_{n_i\times n_i}$$
- 它的初等因子**恰好只有一个**：$(\lambda - \lambda_i)^{n_i}$（例 2.2.2，p.71）。
- 所以：**每一个初等因子 $(\lambda-\lambda_i)^{n_i}$ 一一对应一个 $n_i$ 阶 Jordan 块 $J_i(\lambda_i)$**！
- 当且仅当所有初等因子都是一次式时，所有 Jordan 块都是 $1$ 阶，Jordan 标准形退化为对角阵（定理 2.3.2，p.76）！

#### 🛠️ 求 Jordan 标准形 $J$ 的三大流派（按考场最快优先级排序！）

##### 🌟 流派一：秩法（最快、最不容易算错！教材 §2.3 三，p.80–82）
设 $n$ 阶矩阵 $A$ 的特征多项式为 $|\lambda E - A| = \prod (\lambda - \lambda_i)^{p_i}$。对每个特征值 $\lambda_i$：
1. 依次计算矩阵幂的秩（直到秩不再下降为止）：
   $$S_0 = n,\quad S_1 = \mathrm{rank}(\lambda_i E - A),\quad S_2 = \mathrm{rank}(\lambda_i E - A)^2,\ \dots,\ S_l = \mathrm{rank}(\lambda_i E - A)^l = S_{l+1}$$
2. **套用三条铁律（例 2.3.6，p.82）**：
   - $\lambda_i$ 对应的 **Jordan 块总个数** $= q_i = n - S_1$（等于几何重数！）；
   - $\lambda_i$ 对应的 **最大块阶数** $= l$（秩首次不再下降的幂次！）；
   - **阶数 $\ge k$ 的块数** $= S_{k-1} - S_k$；
   - **阶数恰好为 $k$ 的块数** $= (S_{k-1} - S_k) - (S_k - S_{k+1}) = S_{k-1} - 2S_k + S_{k+1}$！
3. **3 阶矩阵秒杀特例**：
   - 3 重特征值 $\lambda_0$（$p=3$）：只需算 $S_1 = \mathrm{rank}(\lambda_0 E - A)$！
     - $S_1 = 0 \Rightarrow$ 3 个 1 阶块（对角阵）；
     - $S_1 = 1 \Rightarrow$ 2 个块 $\Rightarrow$ 必为 $2$ 阶 + $1$ 阶；
     - $S_1 = 2 \Rightarrow$ 1 个块 $\Rightarrow$ 必为 1 个 $3$ 阶块！
   - 2 重特征值 $\lambda_0$ + 1 个单根 $\lambda_1$：只需算 $q = 3 - \mathrm{rank}(\lambda_0 E - A)$，$q=2$ 对角化，$q=1$ 则是 2 阶 Jordan 块！

##### 🌟 流派二：行列式因子 / 初等变换法（适合含参数或小阶矩阵，p.76）
对 $\lambda E - A$ 做初等变换化 Smith 标准形，或直接算 $D_n, D_{n-1}, \dots$ 求初等因子。

##### 🌟 流派三：特征多项式 + 几何重数反推（选择题/填空题，例 2.3.4，p.80）
记住三条性质（注 1，p.79）：
1. 每个 Jordan 块恰好贡献 **1 个**线性无关特征向量；
2. $\lambda_i$ 对应的 Jordan 块**个数** $=$ 几何重数 $q_i$；
3. $\lambda_i$ 对应的所有 Jordan 块**阶数之和** $=$ 代数重数 $p_i$。

---

#### 🛠️ 期末高频难点：求相似变换矩阵 $P$ 使 $P^{-1}AP = J$（p.76–80）

把 $P^{-1}AP = J$ 改写为 **$AP = PJ$**，把 $P$ 按列分块，对应每个 $n_i$ 阶 Jordan 块 $J_i(\lambda_i)$ 的列向量为 $(X_{i1}, X_{i2}, \dots, X_{i,n_i})$，展开得 **Jordan 链方程组（式 2.3.6，p.79）**：
$$\begin{cases} (\lambda_i E - A) X_{i1} = 0 & (X_{i1}\text{ 是普通特征向量}) \\ (\lambda_i E - A) X_{i2} = -X_{i1} & (X_{i2}\text{ 是 2 级广义特征向量}) \\ \quad \vdots \\ (\lambda_i E - A) X_{i,n_i} = -X_{i,n_i-1} & \end{cases}$$

> 🔥 **防坑绝技（解决例 2.3.3，p.77–78 的“无解危机”）**：  
> 当特征值 $\lambda_i$ 对应**不止一个 Jordan 块**（即特征子空间维数 $\ge 2$，比如一个 1 阶块 + 一个 2 阶块）时，**千万不要随便挑一个特征向量当 $X_{i1}$！** 否则解 $(\lambda_i E - A)X_{i2} = -X_{i1}$ 很可能无解！  
> **两种 100% 避坑解法**：
> - **方法 A（倒推法——最推荐！）**：先解 $(\lambda_i E - A)^2 X = 0$，找一个**不在** $N(\lambda_i E - A)$ 里的解向量，直接令它为链尾 $X_{i2}$！然后**顺手算** $X_{i1} = (A - \lambda_i E)X_{i2}$，这样 $X_{i1}$ 天生保证有解且绝不会错！最后再从 $N(\lambda_i E - A)$ 中补一个与 $X_{i1}$ 线性无关的特征向量给 1 阶块！
> - **方法 B（待定系数法——教材例 2.3.3 用法）**：先求出 $(\lambda_i E - A)X = 0$ 的基础解系 $\xi, \eta$，令 $X_2 = k_1\xi + k_2\eta$，代入增广矩阵 $[\lambda_i E - A \mid -X_2]$，利用“有解 $\Leftrightarrow$ 系数阵与增广阵同秩”反解出 $k_1, k_2$ 的比例，再解出 $X_3$，最后补上与 $X_2$ 无关的 $X_1$。

#### 📝 教材经典例题复盘：求 $A^{100}$（例 2.3.9，p.84–85）
- 核心公式（$d$ 阶 Jordan 块的 $k$ 次幂，式 5.4.1 / 6.1.4）：
  $$J_i(\lambda_i)^k = \begin{bmatrix} \lambda_i^k & C_k^1 \lambda_i^{k-1} & C_k^2 \lambda_i^{k-2} & \cdots & C_k^{d-1}\lambda_i^{k-d+1} \\ & \lambda_i^k & C_k^1 \lambda_i^{k-1} & \cdots & \vdots \\ & & \ddots & \ddots & C_k^1 \lambda_i^{k-1} \\ & & & & \lambda_i^k \end{bmatrix}$$
- 例 2.3.9 中 $A \sim J = \begin{bmatrix}2&1&0\\0&2&0\\0&0&4\end{bmatrix}$，于是 $J^{100} = \begin{bmatrix}2^{100}&100\cdot 2^{99}&0\\0&2^{100}&0\\0&0&4^{100}\end{bmatrix}$，再算 $A^{100} = P J^{100} P^{-1}$ 即可！

#### 📝 必背证明题模板：证明任一方阵 $A \sim A^{\mathrm{T}}$（例 2.3.11，p.86）
1. 设 $A \sim J = \mathrm{diag}(J_1,\dots,J_r)$，则 $P^{-1}AP = J \Rightarrow P^{\mathrm{T}} A^{\mathrm{T}} (P^{\mathrm{T}})^{-1} = J^{\mathrm{T}} = \mathrm{diag}(J_1^{\mathrm{T}},\dots,J_r^{\mathrm{T}})$，即 $A^{\mathrm{T}} \sim J^{\mathrm{T}}$；
2. 对每个 $d$ 阶 Jordan 块 $J_i$，取反对角线全为 $1$ 的置换矩阵 $P_i = \begin{bmatrix}&&1\\&\cdot^{\cdot^\cdot}&\\1&&\end{bmatrix}$，易验 $P_i^{-1}=P_i$ 且 $P_i J_i P_i = J_i^{\mathrm{T}}$，故 $J_i^{\mathrm{T}} \sim J_i$；
3. 由相似传递性：$A^{\mathrm{T}} \sim J^{\mathrm{T}} \sim J \sim A$。（另解：$\lambda E - A^{\mathrm{T}} = (\lambda E - A)^{\mathrm{T}}$ 与 $\lambda E - A$ 有完全相同的各阶行列式因子 $D_k(\lambda)$，一行秒证！）

---

### §2.4 矩阵的有理标准形（教材 p.86–90）🟢 选学/进阶

#### 💡 白话直觉
Jordan 标准形虽然最简，但可能需要引入**复数**（因为特征值可能是复数）。如果只允许在原有数域（比如实数域/有理数域）里做相似变换，就不用拆成初等因子，而是直接按**非常数不变因子**构造分块对角阵——每块是一个**友矩阵（Companion Matrix）**，称为有理标准形（Frobenius 标准形）。

#### 📐 构造规则（定理 2.4.1，p.87）
设 $A$ 的非常数不变因子为 $\varphi_1(\lambda),\dots,\varphi_k(\lambda)$，其中首一多项式 $\varphi_i(\lambda) = \lambda^{n_i} + a_{i1}\lambda^{n_i-1} + \dots + a_{i,n_i-1}\lambda + a_{i,n_i}$，则 $A \sim F = \mathrm{diag}(C_1,\dots,C_k)$，其中友矩阵 $C_i$ 的**次对角线全为 $1$，最后一列从上到下依次为 $-a_{i,n_i},\ -a_{i,n_i-1},\ \dots,\ -a_{i1}$**（常数项的相反数在右上角，一次项在下面……）：
$$C_i = \begin{bmatrix} 0 & 0 & \cdots & 0 & -a_{i,n_i} \\ 1 & 0 & \cdots & 0 & -a_{i,n_i-1} \\ 0 & 1 & \ddots & \vdots & \vdots \\ \vdots & & \ddots & 0 & -a_{i2} \\ 0 & 0 & \cdots & 1 & -a_{i1} \end{bmatrix}$$
求变换矩阵 $Q$ 使 $Q^{-1}AQ = F$：分别求 $P^{-1}AP=J$ 与 $M^{-1}FM=J$，则 $Q = P M^{-1}$（p.87–88）。

---

## 三、高频易错雷区与易混淆辨析

| 雷区编号 | 高频踩坑点（考试真实失分点） | 正解与防坑口诀 |
| :---: | :--- | :--- |
| ⚠️ 1 | **把“特征多项式相同”或“特征值与秩相同”当成矩阵相似的充要条件** | **大错特错！** 反例：$\begin{bmatrix}1&0\\0&1\end{bmatrix}$ 与 $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ 特征多项式、秩、迹、行列式全相同，但不相似！相似充要条件是**初等因子相同**（或 Jordan 形相同）。 |
| ⚠️ 2 | **做 $\lambda$-矩阵初等变换时，把某行乘以 $\lambda$（或 $\lambda-1$）** | **严禁！** 初等倍乘变换只能乘**非零常数 $c$**！乘 $\lambda$ 会改变行列式因子，导致不变因子全错！ |
| ⚠️ 3 | **求 $P$ 时把递推方程符号写反：写成 $(A-\lambda E)X_2 = -X_1$** | 牢记 $AP=PJ \Rightarrow AX_2 = X_1 + \lambda X_2$，移项得 **$(A-\lambda E)X_2 = +X_1$**，或者 **$(\lambda E - A)X_2 = -X_1$**！符号差一个负号就会导致 $P^{-1}AP$ 超对角线变成 $-1$！ |
| ⚠️ 4 | **Jordan 块的超对角线是 $+1$，还是次对角线是 $+1$？友矩阵的系数怎么排？** | 教材严格约定：**Jordan 块是上三角**（$+1$ 在主对角线**上方**）；**友矩阵**是次对角线（主对角线**下方**）为 $1$，最后一列从上到下按**升幂**排（$-a_n$ 在最上，$-a_1$ 在最下）。 |
| ⚠️ 5 | **特征子空间维数 $\ge 2$ 时随意选特征向量导致后续方程无解** | 牢记**倒推法**：先从 $N((\lambda E-A)^2) \setminus N(\lambda E-A)$ 选 $X_2$，再令 $X_1=(A-\lambda E)X_2$，一步到位永不无解！ |

---

## 四、查阅与考前速通区

### 1. 关键术语双语速查

| 中文术语 | English Term | 一句话大白话 |
| :--- | :--- | :--- |
| $\lambda$-矩阵（多项式矩阵） | $\lambda$-Matrix (Polynomial Matrix) | 元素是 $\lambda$ 的多项式的矩阵，如 $\lambda E - A$ |
| Smith 标准形 | Smith Normal Form | $\lambda$-矩阵经初等变换化成的整除链对角阵 |
| 行列式因子 | Determinantal Divisors | 所有 $k$ 阶子式的首一最大公因式 $D_k(\lambda)$ |
| 不变因子 | Invariant Factors | Smith 标准形对角线上的多项式 $d_k(\lambda)=D_k/D_{k-1}$ |
| 初等因子 | Elementary Divisors | 不变因子在复数域拆到底的各一次因式方幂 |
| Jordan 标准形 | Jordan Canonical Form | 任意复方阵在相似变换下的最简准对角形式 |
| 有理标准形 | Rational (Frobenius) Canonical Form | 不依赖复数开根号、用友矩阵拼出的相似标准形 |

### 2. 本章必背公式清单
- 行列式因子与不变因子：$D_k(\lambda) = d_1\cdots d_k$，$d_k(\lambda) = D_k(\lambda)/D_{k-1}(\lambda)$
- 秩法求 $\lambda_i$ 的 Jordan 块：总块数 $n-S_1$；阶数 $\ge k$ 块数 $S_{k-1}-S_k$；恰为 $k$ 阶块数 $S_{k-1}-2S_k+S_{k+1}$
- Jordan 链：$AX_{i1}=\lambda_i X_{i1},\ AX_{i,m}=X_{i,m-1}+\lambda_i X_{i,m}$
- Jordan 块幂次：$(J_i^k)_{r,r+l} = C_k^l \lambda_i^{k-l}$

### 3. 考前分层自测题（点击展开详解）

1. **【基础】** 已知 $n$ 阶矩阵 $A$ 的初等因子为 $\lambda,\ \lambda^3,\ (\lambda+1)^3$，求 $A$ 的阶数、不变因子、Jordan 标准形和有理标准形。（教材习题 2-11，p.92）

<details>
<summary>👉 点击查看参考详解</summary>

- **阶数**：次数之和 $1 + 3 + 3 = 7$，故 $A$ 是 $7$ 阶方阵。
- **不变因子**（从 $d_7$ 倒推，共 7 个）：
  - $\lambda$ 组：$\lambda^3,\ \lambda$；$(\lambda+1)$ 组：$(\lambda+1)^3$。
  - $d_7(\lambda) = \lambda^3(\lambda+1)^3$
  - $d_6(\lambda) = \lambda$
  - $d_1 = d_2 = d_3 = d_4 = d_5 = 1$
- **Jordan 标准形**：$J = \mathrm{diag}\!\left(0,\ \begin{bmatrix}0&1&0\\0&0&1\\0&0&0\end{bmatrix},\ \begin{bmatrix}-1&1&0\\0&-1&1\\0&0&-1\end{bmatrix}\right)$。
- **有理标准形**：两个非常数不变因子 $d_6=\lambda$（对应 1 阶友阵 $[0]$）和 $d_7 = \lambda^6+3\lambda^5+3\lambda^4+\lambda^3$（对应 6 阶友阵，最后一列从上到下为 $0,0,0,-1,-3,-3$）。
</details>

2. **【进阶计算】** 用矩阵秩的方法求 $A = \begin{bmatrix}3&-1&-3&1\\-1&3&1&-3\\3&-1&-3&1\\-1&3&1&-3\end{bmatrix}$ 的 Jordan 标准形。（教材习题 2-8(3)，p.91）

<details>
<summary>👉 点击查看参考详解</summary>

1. 观察行向量：第 1、3 行相同，第 2、4 行相同，且第 1 行 + 第 2 行 = $(2,2,-2,-2)$，容易算出 $A^2 = 0$？验证一下！
   - 算 $A^2$ 第 1 行第 1 列：$3\cdot 3 + (-1)(-1) + (-3)(3) + 1(-1) = 9+1-9-1 = 0$！
   - 算 $A^2$ 第 1 行第 2 列：$3(-1)+(-1)(3)+(-3)(-1)+1(3) = -3-3+3+3 = 0$！
   - 惊喜发现 **$A^2 = 0$**！
2. 既然 $A^2 = 0$，则 $A$ 的特征值全为 $0$（$|\lambda E - A| = \lambda^4$），且最大 Jordan 块阶数 $\le 2$。
3. 算秩：$S_0 = 4$；$S_1 = \mathrm{rank}(0\cdot E - A) = \mathrm{rank}(A) = 2$（第 1、2 行线性无关）；$S_2 = \mathrm{rank}(A^2) = 0$。
4. 块数分布：
   - 总块数 $= 4 - 2 = 2$ 块；
   - 阶数 $\ge 2$ 的块数 $= S_1 - S_2 = 2 - 0 = 2$ 块！
   - 故 $J$ 由**两个 2 阶零特征值 Jordan 块**组成：
     $$J = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$
（是不是比算 4 阶特征行列式快了十倍？！）
</details>

3. **【经典证明】** 设 $A \neq 0$ 且 $A^k = 0\ (k \ge 2)$，证明：$A$ 不能与对角矩阵相似。（教材习题 2-4，p.91）

<details>
<summary>👉 点击查看参考详解</summary>

**反证法**：假设 $A$ 可相似对角化，即存在可逆矩阵 $P$ 使 $P^{-1}AP = \Lambda = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$。
- 两边取 $k$ 次幂：$P^{-1}A^k P = \Lambda^k = \mathrm{diag}(\lambda_1^k,\dots,\lambda_n^k)$；
- 因 $A^k = 0$，故 $\lambda_i^k = 0 \Rightarrow \lambda_i = 0\ (i=1,\dots,n)$，即 $\Lambda = 0$；
- 从而 $A = P\Lambda P^{-1} = 0$，与已知 $A \neq 0$ 矛盾！故 $A$ 不可对角化。
（**一句话秒记**：非零幂零阵永远不能对角化；相反，$A^k=E$ 或 $A^2=A$ 的矩阵必可对角化，见习题 2-5、2-6！）
</details>
