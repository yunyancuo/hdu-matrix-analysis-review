# 第 3 章 内积空间、正规矩阵与 Hermite 矩阵

> **考点权重**：🔴 绝对核心（全书篇幅最长、概念最丰富的一章，通常占期末卷面 18%–25%）  
> **前置知识**：[第 1 章：线性空间与相似对角化](./01_线性空间与线性变换.md) · 复数共轭与模  
> **教材范围**：《矩阵分析（第3版）》p.93–150（§3.1 – §3.11）  
> **本章核心问题**：给线性空间装上“尺子（长度）”和“量角器（夹角/正交）”之后，**什么矩阵能在“完美的正交坐标系”下变成对角阵（酉对角化）？实对称矩阵推广到复数域（Hermite 矩阵）有哪些神仙性质？**  
> **关联章节**：[总目录](./00_总目录与复习路线图.md) · 直接支撑 [第 4 章：QR、SVD、极分解与谱分解](./04_矩阵分解.md) · [第 5 章：2-范数与 F-范数](./05_范数_序列与级数.md)

---

## 一、本章知识全景图

```mermaid
flowchart TD
    A["§3.1 欧氏空间(实) & 酉空间(复)<br/>(内积、度量矩阵 G、Cauchy-Schwarz)"] --> B["§3.2 标准正交基 & Schmidt 正交化"]
    B --> C["§3.3 酉矩阵 U & 酉变换<br/>(UᴴU=E, 保长度/夹角, Householder/Givens)"]
    B --> D["§3.4 幂等矩阵 & 正交投影<br/>(A²=A, P_S = U₁U₁ᴴ, A=Aᴴ=A²)"]
    C --> E["§3.6 Schur 引理 & 正规矩阵<br/>(UᴴAU=上三角; 正规 ⇔ UᴴAU=Λ)"]
    E --> F["§3.5 / §3.7 伴随/对称/Hermite/正规变换"]
    E --> G["§3.8 Hermite 矩阵 & 二次型<br/>(Aᴴ=A, 特征值全实)"]
    G --> H["§3.9 正定 / 半正定 Hermite 矩阵<br/>(6等价条件 + 顺序主子式 + 唯一平方根)"]
    H --> I["§3.10 Hermite 矩阵偶同时对角化<br/>(TᴴAT=Λ, TᴴBT=E)"]
    G --> J["§3.11 Rayleigh 商<br/>(极小极大原理 + Weyl 特征值摄动)"]
```

---

## 二、由浅入深精讲

### §3.1 欧氏空间与酉空间（教材 p.93–98）

#### 💡 白话直觉
第 1 章的线性空间只有“伸缩”和“平移”，没法谈**长度**和**垂直**。引入**内积 $(\alpha, \beta)$** 后，空间瞬间有了几何直觉：
- 实数域带内积 $\to$ **欧氏空间（Euclidean Space）**；
- 复数域带内积 $\to$ **酉空间（Unitary Space）**。
- **为什么复内积必须加共轭？** 如果直接照搬实内积，设 $\alpha=(1,0)^{\mathrm{T}}$，则 $(\mathrm{i}\alpha, \mathrm{i}\alpha)=\mathrm{i}^2(\alpha,\alpha)=-1<0$，长度平方居然成了负数！所以复内积强制要求**共轭对称**，保证 $(\alpha,\alpha)=\sum |a_i|^2 \ge 0$！

#### 📐 教材核心定义与符号警示（p.93–98）
1. **酉空间内积的 4 条公理（定义 3.1.2，p.95）**：
   - (1) 共轭对称性：$(\alpha, \beta) = \overline{(\beta, \alpha)}$；
   - (2) **第一变元线性**：$(k\alpha, \beta) = k(\alpha, \beta)$；
   - (3) 加法分配律：$(\alpha+\beta, \nu) = (\alpha,\nu)+(\beta,\nu)$；
   - (4) 正定性：$(\alpha,\alpha) \ge 0$，且 $=0 \iff \alpha=0$。
   > 🚨 **本教材铁律（一定要看清！）**：史荣昌教材采用**第一线性、第二共轭线性**：$(\alpha, k\beta) = \bar{k}(\alpha, \beta)$！因此 $C^n$ 上的标准内积写作：
   > $$(\alpha, \beta) = \beta^{\mathrm{H}} \alpha = a_1\bar{b}_1 + a_2\bar{b}_2 + \dots + a_n\bar{b}_n \qquad (\text{例 3.1.6，p.95})$$
   > 而在 $C^{n\times n}$ 上常用内积为 $(A, B) = \mathrm{tr}(A B^{\mathrm{H}})$（或 $\mathrm{tr}(B^{\mathrm{H}}A)$，例 3.1.7，p.95）。
2. **度量矩阵（Gram 矩阵，p.96–98）**：
   在基 $\{\alpha_i\}$ 下，令 $g_{ij} = (\alpha_i, \alpha_j)$，则 $G=(g_{ij})$ 满足 $\overline{G^{\mathrm{T}}}=G$（即 $G^{\mathrm{H}}=G$ 是正定 Hermite 阵），且 $(\alpha, \beta) = X^{\mathrm{T}} G \bar{Y}$。若换基 $\alpha' = \alpha P$，度量矩阵满足 $B^{\mathrm{T}} = P^{\mathrm{H}} A^{\mathrm{T}} P$（定理 3.1.1，p.97）。
3. **长度、距离与两大不等式（定理 3.1.2，p.98）**：
   - 长度（模）：$\|\alpha\| = \sqrt{(\alpha,\alpha)}$；
   - **Cauchy-Schwarz 不等式**：$|(\alpha, \beta)| \le \|\alpha\|\cdot\|\beta\|$（等号成立 $\iff \alpha,\beta$ 线性相关）；
   - **三角不等式**：$\|\alpha+\beta\| \le \|\alpha\| + \|\beta\|$。

---

### §3.2 标准正交基与 Schmidt 正交化（教材 p.99–102）🔴 必考工具

#### 💡 白话直觉
斜坐标系里算内积要带一堆交叉项，**标准正交基**就是彼此垂直且长度为 1 的“完美直角坐标轴”，在这组基下度量矩阵就是单位阵 $E$。**Schmidt 正交化**的本质就像剥洋葱：每拿一个新向量 $\alpha_k$，就把它在前面已经搞定正交的方向 $\beta_1,\dots,\beta_{k-1}$ 上的投影全减掉，剩下的必然垂直于前面所有人！

#### 📐 核心公式（p.100–101）
设 $\alpha_1,\dots,\alpha_r$ 线性无关：
1. **正交化**：
   $$\beta_1 = \alpha_1, \qquad \beta_k = \alpha_k - \sum_{j=1}^{k-1} \frac{(\alpha_k, \beta_j)}{(\beta_j, \beta_j)} \beta_j \quad (k=2,\dots,r)$$
   > ⚠️ **复空间顺序防错**：分子是 $(\alpha_k, \beta_j) = \beta_j^{\mathrm{H}} \alpha_k$！**被投影的新向量 $\alpha_k$ 在前，已知正交向量 $\beta_j$ 在后！** 写反了会多出一个共轭符号，导致算出来不正交！
2. **单位化**：$\nu_k = \frac{\beta_k}{\|\beta_k\|}$。
3. **顺带技能（例 3.2.1，p.101）**：若某一步算出 $\beta_k = 0$，说明 $\alpha_k$ 可由前面向量线性表示，直接扔掉继续算下一个即可！

---

### §3.3 酉矩阵、正交矩阵与酉变换（教材 p.102–106）

#### 💡 白话直觉
**酉变换（实数域叫正交变换）**就是空间里的**刚体运动**（旋转、镜像反射）——物体怎么转怎么翻，**长度不变、距离不变、夹角不变**！

#### 📐 核心定理与特例（p.102–106）
1. **酉矩阵定义**：$U \in U^{n\times n} \iff U^{\mathrm{H}}U = UU^{\mathrm{H}} = E \iff U^{-1} = U^{\mathrm{H}} \iff$ 列（行）向量组是标准正交组（定理 3.3.1）。且 $|\det U| = 1$（实正交阵 $\det Q = \pm 1$）。
2. **酉变换的 4 个等价刻画（定理 3.3.3，p.104）**：
   $$\sigma \text{ 保内积 } (\sigma\alpha,\sigma\beta)=(\alpha,\beta) \iff \sigma \text{ 保长度 } \|\sigma\alpha\|=\|\alpha\| \iff \sigma \text{ 把标准正交基映成标准正交基} \iff \text{在标准正交基下矩阵为酉矩阵}$$
3. **两大工程高频酉矩阵（例 3.3.1–3.3.2，p.105–106）**：
   - **Householder 镜像矩阵**：设 $\alpha \in C^n,\ \alpha^{\mathrm{H}}\alpha = 1$，则 $H = E_n - 2\alpha\alpha^{\mathrm{H}}$ 既是**酉矩阵**又是 **Hermite 矩阵**（$H = H^{\mathrm{H}} = H^{-1}$），几何上表示关于以 $\alpha$ 为法向量的超平面的镜像反射！
   - **Givens 平面旋转矩阵**：在单位阵的 $(i,i),(i,j),(j,i),(j,j)$ 四个位置换成 $\begin{bmatrix}\cos\theta & \sin\theta \\ -\sin\theta & \cos\theta\end{bmatrix}$，是正交矩阵。

---

### §3.4 幂等矩阵与正交投影（教材 p.106–113）🔴 高频考点

#### 💡 白话直觉
- **投影（Projection）**：把空间里的点沿着某个方向拍扁到子空间 $S$ 上。拍一次已经躺在 $S$ 里了，再拍一次啥也不变——这就是**幂等性 $A^2 = A$**！
- **正交投影（Orthogonal Projection）**：不仅拍扁，而且是**垂直**拍扁（沿着正交补 $S_{\perp}$ 的方向拍到 $S$ 上）——除了幂等 $A^2=A$，还多了一个对称性 **$A^{\mathrm{H}} = A$**！

#### 📐 核心定理（p.107–113）
1. **幂等矩阵 $A^2 = A$ 的五大性质（定理 3.4.1–3.4.2，p.107）**：
   - 必可相似对角化为 $\begin{bmatrix}E_r & 0 \\ 0 & 0\end{bmatrix}$，特征值**只能是 $0$ 或 $1$**，且 **$\mathrm{rank}\,A = \mathrm{tr}\,A$**！
   - $E - A,\ A^{\mathrm{T}},\ A^{\mathrm{H}}$ 也都是幂等矩阵；
   - $N(A) = R(E-A),\ R(A) = N(E-A)$；
   - 空间直和分解：$C^n = R(A) \oplus N(A)$。
2. **四大基本子空间的正交和分解（定理 3.4.6，p.110）**（全书最重要几何图景之一！）：
   $$N(A) \stackrel{\perp}{\oplus} R(A^{\mathrm{H}}) = C^n, \qquad R(A) \stackrel{\perp}{\oplus} N(A^{\mathrm{H}}) = C^m$$
   > **实战技巧（例 3.4.2，p.110）**：求子空间 $T = \mathrm{span}\{\alpha_1,\dots,\alpha_r\}$ 的正交补 $T_{\perp}$？把 $\alpha_i$ 拼成列矩阵 $A=(\alpha_1,\dots,\alpha_r)$，解齐次方程组 **$A^{\mathrm{H}} X = 0$** 的基础解系就是 $T_{\perp}$ 的基！
3. **正交投影矩阵公式与充要条件（定理 3.4.8, 3.4.10，p.111–112）**：
   - 设 $S$ 有一组标准正交基组成列满秩次酉矩阵 $U_1 \in U_r^{n\times r}$（满足 $U_1^{\mathrm{H}}U_1 = E_r$），则向 $S$ 的正交投影矩阵为：
     $$P_S = U_1 U_1^{\mathrm{H}}$$
   - **正交投影矩阵的充要条件**：
     $$A \text{ 是正交投影矩阵} \iff A = A^{\mathrm{H}} = A^2 \iff \exists U_1\in U_r^{n\times r},\ A = U_1 U_1^{\mathrm{H}}$$

---

### §3.6 Schur 引理与正规矩阵（教材 p.115–125）🔴 绝对核心

#### 💡 白话直觉
第 2 章说“任何复方阵都相似于 Jordan 标准形”，但变换矩阵 $P$ 未必是酉矩阵（坐标系歪歪扭扭）。如果**强行要求变换矩阵必须是酉矩阵 $U$**（保距正交坐标系）：
- **保底承诺（Schur 引理）**：任意复方阵都能酉相似于一个**上三角矩阵**！
- **完美特权（正规矩阵）**：什么时候连上三角的非对角元都能全清零，直接变成**对角阵**？充要条件就是 $A$ 和自己的共轭转置可交换：**$A A^{\mathrm{H}} = A^{\mathrm{H}} A$**！

#### 📐 核心定理与黄金家族图（p.115–125）
1. **Schur 引理（定理 3.6.1，p.115）**：任意 $n$ 阶复方阵 $A$，存在酉矩阵 $U$ 使 $U^{\mathrm{H}}AU = R$（上三角阵，主对角线为 $A$ 的特征值）。
2. **Schur 不等式（定理 3.6.2，p.115）**：
   $$\sum_{i=1}^n |\lambda_i|^2 \le \sum_{i,j=1}^n |a_{ij}|^2 = \|A\|_F^2$$
   **等号成立的充要条件是 $A$ 为正规矩阵！**
3. **正规矩阵结构定理（定理 3.6.3，p.119）**：
   $$A A^{\mathrm{H}} = A^{\mathrm{H}} A \iff \exists U \in U^{n\times n},\ U^{\mathrm{H}} A U = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$$
   - **重要推论**：正规矩阵属于不同特征值的特征子空间**两两正交**（推论 3.6.3）；若 $Ax=\lambda x$，则 $A^{\mathrm{H}}x = \bar{\lambda}x$（推论 3.6.1）。
4. **正规矩阵大家族与特征值秒判法（定理 3.6.4，p.122）**：
   > 只要已知 **$A$ 是正规矩阵**，看特征值 $\lambda_i$ 就能一键定性：
   - **Hermite 矩阵** ($A^{\mathrm{H}}=A$) $\iff$ 特征值全是**实数**（$\lambda_i \in \mathbf{R}$）；
   - **反 Hermite 矩阵** ($A^{\mathrm{H}}=-A$) $\iff$ 特征值全是**纯虚数或 $0$**（$\mathrm{Re}\,\lambda_i = 0$）；
   - **酉矩阵** ($A^{\mathrm{H}}A=E$) $\iff$ 特征值**模全等于 $1$**（$|\lambda_i|=1$）。
   > ⚠️ **注意**：正规矩阵不止这三类！（反例：$\begin{bmatrix}1&-1\\1&1\end{bmatrix}$ 是正规阵，特征值 $1\pm\mathrm{i}$，三类都不属于。）
5. **同时酉对角化（定理 3.6.5，p.123）**：设 $A, B$ 都是正规矩阵，则 $A, B$ 可同时酉对角化 $\iff AB = BA$。

#### 🛠️ 期末必考计算模板：求酉矩阵 $U$ 使 $U^{\mathrm{H}}AU = \Lambda$（p.119–121）
1. **验正规**：先验 $A^{\mathrm{H}}=A$（或 $A^{\mathrm{H}}=-A$、或直接算 $AA^{\mathrm{H}}=A^{\mathrm{H}}A$）；
2. **求特征值**：解 $|\lambda E - A| = 0$ 得相异特征值 $\lambda_1,\dots,\lambda_s$；
3. **求特征向量并局部正交化**：对每个 $\lambda_i$，解 $(\lambda_i E - A)x=0$ 得基础解系；若 $\lambda_i$ 是重根（重数 $\ge 2$），**在当前特征子空间内部**用 Schmidt 正交化 + 单位化！（不同特征值的特征向量天生正交，**不用**跨特征值做 Schmidt！）；
4. **拼酉阵**：把所有单位正交特征向量按列拼成 $U$，注意列顺序与 $\Lambda$ 对角元顺序一一对应！

---

### §3.5 / §3.7 伴随变换与 Hermite / 正规变换（教材 p.113–115, 125–129）

- **伴随变换 $\mathscr{A}^{\mathrm{H}}$（定义 3.7.3，p.126–127）**：满足 $(\mathscr{A}\alpha, \beta) = (\alpha, \mathscr{A}^{\mathrm{H}}\beta)$，在标准正交基下的矩阵恰为 $A^{\mathrm{H}}$。
- **运算律（定理 3.7.5，p.127–128）**：$(k\mathscr{A})^{\mathrm{H}} = \bar{k}\mathscr{A}^{\mathrm{H}}$，$(\mathscr{A}\mathscr{B})^{\mathrm{H}} = \mathscr{B}^{\mathrm{H}}\mathscr{A}^{\mathrm{H}}$。
- **不变子空间正交补定理（定理 3.7.6，p.128）**：若 $W$ 是 $\mathscr{A}$ 的不变子空间，则 $W_{\perp}$ 是 $\mathscr{A}^{\mathrm{H}}$ 的不变子空间（特别地，对对称/Hermite/反对称变换，$W_{\perp}$ 仍是 $\mathscr{A}$ 的不变子空间！）。

---

### §3.8 – §3.10 Hermite 矩阵、正定性与矩阵偶（教材 p.129–144）🔴 核心

#### 💡 白话直觉
- **Hermite 矩阵（$A^{\mathrm{H}}=A$）**就是复数版的“实对称矩阵”：主对角元必为实数，关于主对角线对称的位置互为共轭复数。
- **正定 Hermite 矩阵**就是复数版的“正数”——不仅特征值全大于 $0$，而且就像正数有唯一的正平方根 $\sqrt{a}$ 一样，正定 Hermite 矩阵也有**唯一的正定平方根矩阵 $H$**（$A=H^2$），还能做唯一的 **Cholesky 分解 $A=R^{\mathrm{H}}R$**！

#### 📐 正定 / 半正定超级等价链（定理 3.9.1–3.9.4，p.134–138）🔴 证明题大杀器！
设 $A$ 为 $n$ 阶 **Hermite 矩阵**（实对称矩阵完全平行，把 $\mathrm{H}$ 换 $\mathrm{T}$）：

| 编号 | $A$ 正定（$X^{\mathrm{H}}AX > 0,\ \forall X\neq 0$）等价条件 | $A$ 半正定（$X^{\mathrm{H}}AX \ge 0$）等价条件 |
| :---: | :--- | :--- |
| (1) | 对任意可逆阵 $P$，$P^{\mathrm{H}}AP$ 正定 | 对任意可逆阵 $P$，$P^{\mathrm{H}}AP$ 半正定 |
| (2) | $A$ 的全部特征值 $\lambda_i > 0$ | $A$ 的全部特征值 $\lambda_i \ge 0$ |
| (3) | $\exists$ 可逆阵 $P$，$P^{\mathrm{H}}AP = E$ | $\exists$ 可逆阵 $P$，$P^{\mathrm{H}}AP = \begin{bmatrix}E_r&0\\0&0\end{bmatrix}$ |
| (4) | $\exists$ **可逆阵** $Q$，$A = Q^{\mathrm{H}}Q$ | $\exists$ 秩为 $r$ 的 $n$ 阶阵 $Q$，$A = Q^{\mathrm{H}}Q$ |
| (5) | $\exists$ **唯一正线上三角阵** $R$，$A = R^{\mathrm{H}}R$（Cholesky 分解） | — |
| (6) | **顺序主子式全大于 $0$**（定理 3.9.2，p.135） | ⚠️ **所有主子式**（不仅是顺序主子式！）$\ge 0$ |
| (7) | $\exists$ 唯一正定 Hermite 阵 $H$ 使 $A=H^2$（定理 3.9.4） | $\exists$ 唯一半正定 Hermite 阵 $H$ 使 $A=H^2$ |

- **负定判别（推论 3.9.1，p.136）**：顺序主子式**负、正相间**：$\Delta_1 < 0,\ \Delta_2 > 0,\ \Delta_3 < 0, \dots, (-1)^n \Delta_n > 0$。
- **Hermite 矩阵偶同时化标准形（§3.10，定理 3.10.1，p.139–141）**：
  已知 $A, B$ 均为 Hermite 矩阵且 **$B$ 正定**，求满秩矩阵 $T$ 使 $T^{\mathrm{H}}BT = E$ 且 $T^{\mathrm{H}}AT = \mathrm{diag}(\mu_1,\dots,\mu_n)$：
  1. **第一步（把 $B$ 变单位阵）**：求酉阵 $U_1$ 使 $U_1^{\mathrm{H}}BU_1 = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$，令 $T_1 = U_1\,\mathrm{diag}(\frac{1}{\sqrt{\lambda_1}},\dots,\frac{1}{\sqrt{\lambda_n}})$，则 $T_1^{\mathrm{H}}BT_1 = E$；
  2. **第二步（在 $T_1$ 下对角化 $A$）**：算 $S = T_1^{\mathrm{H}}AT_1$（必为 Hermite 阵），求酉阵 $T_2$ 使 $T_2^{\mathrm{H}}ST_2 = \mathrm{diag}(\mu_1,\dots,\mu_n)$；
  3. **合并**：令 $T = T_1 T_2$ 即可！其中 $\mu_i$ 是广义特征方程 $|\lambda B - A| = 0$ 的根。

---

### §3.11 Rayleigh 商与特征值界定（教材 p.144–147）🟡 证明高频

#### 💡 白话直觉
给你一个巨大的 Hermite 矩阵 $A$，算特征值很难，但随便代入一个非零向量 $X$ 算比值 $R(X) = \frac{X^{\mathrm{H}}AX}{X^{\mathrm{H}}X}$（就像能量除以质量），这个数**永远被夹在最小特征值 $\lambda_1$ 和最大特征值 $\lambda_n$ 之间**！

#### 📐 三大核心定理（p.144–147）
设 $A^{\mathrm{H}} = A$，特征值按升序排列 $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$：
1. **夹逼定理（定理 3.11.1，p.144）**：
   $$\lambda_1 = \min_{X\neq 0} R(X) \le R(X) \le \max_{X\neq 0} R(X) = \lambda_n$$
2. **Courant-Fischer 极小-极大原理（定理 3.11.4，p.146）**：
   $$\lambda_k = \min_{V_k} \max_{X\in V_k} R(X) = \max_{V_{n-k+1}} \min_{X\in V_{n-k+1}} R(X)$$
3. **Weyl 特征值摄动定理（定理 3.11.5，p.147）**：若 $A, B$ 均为 Hermite 矩阵，则对每个 $k=1,\dots,n$：
   $$\lambda_k(A) + \lambda_1(B) \le \lambda_k(A+B) \le \lambda_k(A) + \lambda_n(B)$$
   > **秒杀推论（例 3.11.1，p.147）**：若 $B$ 半正定（$\lambda_1(B)\ge 0$），则 $\lambda_k(A+B) \ge \lambda_k(A)$！

---

## 三、高频易错雷区与易混淆辨析

| 雷区编号 | 高频踩坑点（考试真实失分点） | 正解与防坑口诀 |
| :---: | :--- | :--- |
| ⚠️ 1 | **误用实内积规则算复内积，漏掉共轭！** | 记住 $C^n$ 上 $(\alpha,\beta) = \beta^{\mathrm{H}}\alpha$，算 $\|\alpha\|^2 = \sum |a_i|^2$（例如 $a_i = \mathrm{i}$ 时 $|a_i|^2 = 1$，**不是** $\mathrm{i}^2 = -1$！）。 |
| ⚠️ 2 | **把“半正定”误判为“顺序主子式全 $\ge 0$”** | **大错特错！** 反例：$A = \begin{bmatrix}0&0\\0&-1\end{bmatrix}$ 顺序主子式都是 $0 \ge 0$，但特征值是 $0,-1$，并不半正定！半正定要求**所有主子式** $\ge 0$（正定才只看顺序主子式）。 |
| ⚠️ 3 | **对 Hermite 矩阵做相似变换，忘记 $A^{\mathrm{H}}=A$ 必须在酉相似下才保持** | 一般相似 $P^{-1}AP$ 会破坏 Hermite 性！保持 Hermite 性的是**复相合** $C^{\mathrm{H}}AC$ 或**酉相似** $U^{\mathrm{H}}AU$。 |
| ⚠️ 4 | **以为“复矩阵特征值全为实数 $\Rightarrow$ 它是 Hermite 矩阵”** | **错！** 必须先有**正规矩阵**的前提！反例：$A=\begin{bmatrix}1&1\\0&1\end{bmatrix}$ 特征值全是实数 $1$，但它不是正规阵，更不是 Hermite 阵。 |
| ⚠️ 5 | **只说“$A^k=0 \Rightarrow A=0$”或“特征值全为 $0 \Rightarrow A=0$”** | 对一般矩阵错（如 $\begin{bmatrix}0&1\\0&0\end{bmatrix}$）；但对**正规矩阵 / Hermite 矩阵**绝对正确！（例 3.6.4，p.122；习题 3-30，p.150） |

---

## 四、查阅与考前速通区

### 1. 关键术语双语速查

| 中文术语 | English Term | 一句话大白话 |
| :--- | :--- | :--- |
| 欧氏空间 / 酉空间 | Euclidean / Unitary Space | 带内积的实线性空间 / 复线性空间 |
| 酉矩阵 / 次酉矩阵 | Unitary / Semi-unitary Matrix | $U^{\mathrm{H}}U=E$ 的方阵 / 列标准正交的长方阵 $U_r^{m\times r}$ |
| 幂等矩阵 | Idempotent Matrix | 满足 $A^2=A$ 的矩阵，对应一般斜投影 |
| 正交投影矩阵 | Orthogonal Projection Matrix | 满足 $A=A^{\mathrm{H}}=A^2$，垂直拍扁到子空间 |
| 正规矩阵 | Normal Matrix | 满足 $AA^{\mathrm{H}}=A^{\mathrm{H}}A$，恰为能酉对角化的全部矩阵 |
| Hermite 矩阵 | Hermitian Matrix | $A^{\mathrm{H}}=A$，复数域上的对称矩阵，特征值全实 |
| Rayleigh 商 | Rayleigh Quotient | 二次型比模方 $\frac{X^{\mathrm{H}}AX}{X^{\mathrm{H}}X}$，用来夹逼 Hermite 特征值 |

### 2. 本章必背公式清单
- 复内积与模：$(\alpha,\beta) = \beta^{\mathrm{H}}\alpha$，$\|\alpha\| = \sqrt{\alpha^{\mathrm{H}}\alpha}$，$|(\alpha,\beta)| \le \|\alpha\|\|\beta\|$
- 正交补与正交投影：$N(A)\stackrel{\perp}{\oplus}R(A^{\mathrm{H}})=C^n$；$P_S = U_1 U_1^{\mathrm{H}}$
- Schur 不等式：$\sum |\lambda_i|^2 \le \sum |a_{ij}|^2$（等号 $\iff$ 正规）
- Hermite 二次型：$f(X) = X^{\mathrm{H}}AX$；Rayleigh 商：$\lambda_1 \le \frac{X^{\mathrm{H}}AX}{X^{\mathrm{H}}X} \le \lambda_n$
- Weyl 摄动：$\lambda_k(A)+\lambda_1(B) \le \lambda_k(A+B) \le \lambda_k(A)+\lambda_n(B)$

### 3. 考前分层自测题（点击展开详解）

1. **【基础计算】** 验证 $A = \begin{bmatrix}0&\mathrm{i}&-1\\-\mathrm{i}&0&\mathrm{i}\\-1&-\mathrm{i}&0\end{bmatrix}$ 是正规矩阵，并求酉矩阵 $U$ 使 $U^{\mathrm{H}}AU$ 为对角阵。（教材例 3.6.3，p.121–122）

<details>
<summary>👉 点击查看参考详解</summary>

1. 验证：$A^{\mathrm{H}} = A$，是 Hermite 矩阵，必为正规矩阵。
2. 特征多项式：$|\lambda E - A| = \lambda^3 - 3\lambda - 2 = (\lambda+1)^2(\lambda-2)$，特征值 $\lambda_1=\lambda_2=-1,\ \lambda_3=2$。
3. $\lambda=-1$ 时，$(-E-A)x=0 \Rightarrow x_1+\mathrm{i}x_2-x_3=0$，得两个特征向量 $\alpha_1=(1,0,1)^{\mathrm{T}},\ \alpha_2=(0,1,\mathrm{i})^{\mathrm{T}}$。
   - **局部 Schmidt 正交化**（注意共轭内积！）：
     $(\alpha_2,\alpha_1) = \alpha_1^{\mathrm{H}}\alpha_2 = 1\cdot 0 + 0\cdot 1 + 1\cdot\mathrm{i} = \mathrm{i}$，$(\alpha_1,\alpha_1)=2$，
     故 $\beta_2 = \alpha_2 - \frac{\mathrm{i}}{2}\alpha_1 = (-\frac{\mathrm{i}}{2}, 1, \frac{\mathrm{i}}{2})^{\mathrm{T}}$，单位化得：
     $$\nu_1 = \left(\frac{1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}\right)^{\mathrm{T}}, \qquad \nu_2 = \left(-\frac{\mathrm{i}}{\sqrt{6}}, \frac{2}{\sqrt{6}}, \frac{\mathrm{i}}{\sqrt{6}}\right)^{\mathrm{T}}$$
4. $\lambda=2$ 时，$(2E-A)x=0 \Rightarrow x_1+x_3=0,\ x_2-\mathrm{i}x_3=0$，单位化得 $\nu_3 = \left(-\frac{1}{\sqrt{3}}, \frac{\mathrm{i}}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right)^{\mathrm{T}}$。
5. 令 $U = (\nu_1, \nu_2, \nu_3)$，则 $U^{\mathrm{H}}AU = \mathrm{diag}(-1,-1,2)$。
</details>

2. **【高频证明】** 设 $A, B$ 均为 Hermite 矩阵且 $A$ 正定，试证：$AB$ 与 $BA$ 的特征值都是实数。（教材习题 3-18，p.149）

<details>
<summary>👉 点击查看参考详解</summary>

**神技：正定平方根构造相似！**
- 因 $A$ 是正定 Hermite 矩阵，由定理 3.9.4 存在唯一正定 Hermite 阵 $H$（可逆且 $H^{\mathrm{H}}=H$）使 $A = H^2$；
- 于是 $AB = H^2 B = H (H B H) H^{-1} \sim H B H$；
- 检查 $H B H$ 的对称性：$(H B H)^{\mathrm{H}} = H^{\mathrm{H}} B^{\mathrm{H}} H^{\mathrm{H}} = H B H$，故 $H B H$ 是 Hermite 矩阵！
- Hermite 矩阵的特征值全为实数，而相似矩阵特征值相同，故 $AB$ 的特征值全为实数；
- 又 $BA = H^{-1} (H B H) H \sim H B H$，同理 $BA$ 特征值也全为实数！
</details>

3. **【经典证明】** 设 $A$ 是正定 Hermite 矩阵且 $A$ 是酉矩阵（$A\in U^{n\times n}$），试证：$A = E$。（教材习题 3-21，p.149）

<details>
<summary>👉 点击查看参考详解</summary>

- 因 $A$ 是 Hermite 矩阵，存在酉矩阵 $U$ 使 $U^{\mathrm{H}}AU = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$；
- 由 $A$ 正定，知每个特征值 $\lambda_i > 0$（正实数）；
- 由 $A$ 是酉矩阵，知每个特征值 $|\lambda_i| = 1$；
- 唯一既是正实数又满足模为 $1$ 的数只有 $\lambda_i = 1$！
- 故 $U^{\mathrm{H}}AU = E \Rightarrow A = U E U^{\mathrm{H}} = E$。
</details>
