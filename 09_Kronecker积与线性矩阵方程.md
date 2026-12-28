# 第 9 章 Kronecker 积与线性矩阵方程

> **考点权重**：🔴 高频必考（课堂划重点明确要求：**§9.1 Kronecker 积定义与基础证明**、**§9.2 纯量对矩阵求导**，叠加本校历年高频的直积特征值/秩/行列式、列展开 $\mathrm{cs}(AXB)$ 及 Sylvester 方程唯一解判定）  
> **前置知识**：[第 1 章：线性方程组](./01_线性空间与线性变换.md) · [第 2 章：Jordan 标准形](./02_λ矩阵与Jordan标准形.md) · [第 6 章：$e^{At}$](./06_矩阵函数.md)  
> **教材范围**：《矩阵分析（第3版）》p.259–274（§9.1 – §9.5）  
> **本章核心问题**：遇到未知数是矩阵的代数方程（比如控制论大名鼎鼎的 **Sylvester 方程 $AX + XB = C$** 和 **Lyapunov 方程 $AX + XA^{\mathrm{H}} = C$**）怎么解？核心思想是**“降维打击”——把未知矩阵 $X$ 拉直成一列长向量 $\mathrm{cs}(X)$，把矩阵方程瞬间变成本科就会解的普通线性方程组 $Gx = c$！**  
> **关联章节**：[总目录](./00_总目录与复习路线图.md)

---

## 一、本章知识全景图

```mermaid
flowchart LR
    A["§9.1 Kronecker 积 A⊗B<br/>(混合乘积律 (A⊗B)(C⊗D)=AC⊗BD<br/>迹/秩/行列式/逆/转置)"] --> B["§9.2 矩阵对矩阵求导 DA/DB<br/>(乘积法则 + 二次型梯度 2AX)"]
    A --> C["§9.3 直积与直和的特征值<br/>A⊗B → λᵣμₛ<br/>A⊗Eₙ + Eₘ⊗B → λᵣ+μₛ"]
    A --> D["§9.4 行展开 rs(A) & 列展开 cs(A)<br/>核心公式: cs(ABC) = (Cᵀ⊗A)cs(B)"]
    C --> E["§9.5 Sylvester 矩阵方程 AX+XB=C<br/>唯一解 ⇔ λᵢ(A)+λⱼ(B)≠0"]
    D --> E
```

---

## 二、由浅入深精讲

### §9.1 Kronecker 积（直积）的定义与运算律（教材 p.259–264）🔴 必考（定义与基础证明）

> **课堂划重点标注**：老师强调首要掌握 Kronecker 积定义，并能基于定义独立完成基础性质证明（如本校 10 年考 6 次的 $(A\otimes B)(C\otimes D)=AC\otimes BD$）。

#### 💡 白话直觉
普通矩阵乘法 $AB$ 要求“左列等于右行”，限制太死；**Kronecker 积 $A_{m\times n} \otimes B_{p\times q}$** 完全不挑尺寸！它的造法像盖印章：**把矩阵 $A$ 当作大框架，把 $A$ 里的每一个数字 $a_{ij}$ 都替换成一个整块 $a_{ij} B$**，最终得到一个 $mp \times nq$ 的大块头矩阵：
$$A \otimes B = \begin{bmatrix} a_{11}B & a_{12}B & \cdots & a_{1n}B \\ a_{21}B & a_{22}B & \cdots & a_{2n}B \\ \vdots & \vdots & & \vdots \\ a_{m1}B & a_{m2}B & \cdots & a_{mn}B \end{bmatrix}_{mp\times nq}$$

#### 📐 九条黄金性质（定理 9.1.1–9.1.10，p.260–264）🔴 必背！
1. **双线性与结合律**：$k(A\otimes B) = (kA)\otimes B = A\otimes(kB)$；$(A+B)\otimes C = A\otimes C + B\otimes C$；$(A\otimes B)\otimes C = A\otimes(B\otimes C)$；$E_m \otimes E_n = E_{mn}$。
2. 🔥 **灵魂公式——混合乘积律（定理 9.1.1，p.260）**：只要 $AC$ 和 $BD$ 能相乘，就有：
   $$(A \otimes B)(C \otimes D) = (AC) \otimes (BD)$$
   > （几乎所有 Kronecker 积的证明题，第 1 步都是用这条混合乘积律！）
3. **转置、共轭转置、求逆（⚠️ 全部不换顺序！）**（定理 9.1.2, 9.1.4，p.261）：
   $$(A\otimes B)^{\mathrm{T}} = A^{\mathrm{T}}\otimes B^{\mathrm{T}}, \qquad (A\otimes B)^{\mathrm{H}} = A^{\mathrm{H}}\otimes B^{\mathrm{H}}, \qquad (A\otimes B)^{-1} = A^{-1}\otimes B^{-1}$$
4. **保持优良结构（定理 9.1.3，p.261）**：若 $A, B$ 同为对称 / Hermite / 正规 / 酉 / 正交 / 上三角 / 对角矩阵，则 $A\otimes B$ 也保持同类性质！
5. **迹、秩、行列式（定理 9.1.5, 9.1.6, 9.1.8，p.261–263）**：
   - **迹**：$\mathrm{tr}(A \otimes B) = \mathrm{tr}(A) \cdot \mathrm{tr}(B)$；
   - **秩**：$\mathrm{rank}(A \otimes B) = \mathrm{rank}(A) \cdot \mathrm{rank}(B)$；
   - **行列式**（设 $A$ 为 $m$ 阶，$B$ 为 $p$ 阶，⚠️ **阶数交叉做指数！**）：
     $$|A \otimes B| = |A|^p \cdot |B|^m$$
     > **防错检验**：把 $A = 2E_2$（$m=2$）、$B = E_3$（$p=3$）代进去：$A\otimes B = 2E_6$，行列式是 $2^6 = (2^2)^3 \cdot 1^2 = |A|^3 |B|^2$！一验就稳！
6. **虽不交换，但永远正交相似（定理 9.1.9–9.1.10，p.263–264）**：
   一般 $A\otimes B \neq B\otimes A$，但存在置换矩阵 $P$ 使 $P^{\mathrm{T}}(A\otimes B)P = B\otimes A$，因此 **$A\otimes B \sim B\otimes A$**！

---

### §9.2 函数矩阵对矩阵的导数（教材 p.264–270）🔴 必考

> **课堂划重点提权标注**：本节原易被误认为选学，但老师在考前划重点中两次明确点名“**纯量对矩阵的求导**”与 [第 7 章 §7.1 矩阵函数对纯量求导](./07_函数矩阵与矩阵微分方程.md) 为两大核心求导考点，且直接对应本校高频填空真题，务必熟练背诵下方三大梯度公式。

#### 💡 白话直觉
把 $A_{m\times n}$ 对矩阵 $B_{p\times q}$ 的每个元素 $b_{kl}$ 求偏导得到一个 $m\times n$ 矩阵 $\frac{\partial A}{\partial b_{kl}}$，再把这 $pq$ 块按 $B$ 的形状排成一个 $mp\times nq$ 大矩阵，记作 $\frac{\mathrm{D}A}{\mathrm{D}B}$。

#### 📐 常用求导速查表（p.265–270）
- **乘积求导（式 9.2.4，p.265）**：$\dfrac{\mathrm{D}(AB)}{\mathrm{D}C} = \dfrac{\mathrm{D}A}{\mathrm{D}C}(E_q\otimes B) + (E_p\otimes A)\dfrac{\mathrm{D}B}{\mathrm{D}C}$（$C$ 为 $p\times q$ 阵）；
- **转置交换（p.267）**：$\left(\dfrac{\mathrm{D}A}{\mathrm{D}B}\right)^{\mathrm{T}} = \dfrac{\mathrm{D}A^{\mathrm{T}}}{\mathrm{D}B^{\mathrm{T}}}$；
- **三大必背梯度公式（例 9.2.2, 9.2.3, 9.2.5, 9.2.6，p.267–270）**：
  1. 线性函数 $f(X) = \alpha^{\mathrm{T}} X$：$\dfrac{\mathrm{D}f}{\mathrm{D}X} = \alpha$，$\dfrac{\mathrm{D}f}{\mathrm{D}X^{\mathrm{T}}} = \alpha^{\mathrm{T}}$；
  2. 二次型 $f(X) = X^{\mathrm{T}} A X$：$\dfrac{\mathrm{D}f}{\mathrm{D}X} = (A + A^{\mathrm{T}})X$（当 $A$ 对称时为 **$2AX$**）；
  3. 矩阵迹函数 $f(X) = \mathrm{tr}(X X^{\mathrm{T}}) = \|X\|_F^2$：$\dfrac{\mathrm{D}f}{\mathrm{D}X} = 2X$。

---

### §9.3 Kronecker 积与和的特征值（教材 p.270–271）🔴 必考！

设 $A \in C^{m\times m}$ 的特征值为 $\lambda_1,\dots,\lambda_m$（对应特征向量 $x_r$），$B \in C^{n\times n}$ 的特征值为 $\mu_1,\dots,\mu_n$（对应特征向量 $y_s$）：
1. **二元矩阵多项式（定理 9.3.1，p.270）**：对 $f(A, B) = \sum_{i,j} c_{ij} A^i \otimes B^j$，其 $mn$ 个特征值为：
   $$f(\lambda_r, \mu_s) \qquad (r=1,\dots,m;\ s=1,\dots,n)$$
   对应特征向量为 $x_r \otimes y_s$！
2. **两大考试必背特例（推论 1 & 2，p.271）**：
   - **Kronecker 积 $A \otimes B$**：特征值为两两**相乘** **$\lambda_r \mu_s$**；
   - **Kronecker 和 $A \otimes E_n + E_m \otimes B$**：特征值为两两**相加** **$\lambda_r + \mu_s$**！

---

### §9.4 – §9.5 矩阵列展开与线性矩阵代数方程（教材 p.271–274）🔴 必考！

#### 💡 白话直觉
怎样把方程 $A X B = C$ 里的未知矩阵 $X$ 解放出来？把 $X$ 的每一列按顺序从上到下首尾相接拉成一根长列向量 $\mathrm{cs}(X)$（Column Stack，很多文献也叫 $\mathrm{vec}(X)$），借助 Kronecker 积，就能把左右夹击 $X$ 的两个矩阵 $A, B$ 全部搬到 $\mathrm{cs}(X)$ 的**左边**！

#### 📐 超级拉直公式（定理 9.4.1，p.271–272）
- **列展开拉直公式（最常用！）**：
  $$\mathrm{cs}(A X B) = (B^{\mathrm{T}} \otimes A)\,\mathrm{cs}(X)$$
  - **三推论速记**：
    - $\mathrm{cs}(AX) = \mathrm{cs}(AXE_n) = (E_n \otimes A)\,\mathrm{cs}(X)$；
    - $\mathrm{cs}(XB) = \mathrm{cs}(E_m XB) = (B^{\mathrm{T}} \otimes E_m)\,\mathrm{cs}(X)$；
    - $\mathrm{cs}(AX + XB) = (E_n \otimes A + B^{\mathrm{T}} \otimes E_m)\,\mathrm{cs}(X)$！
- **行展开拉直公式**：$\mathrm{rs}(A X B) = \mathrm{rs}(X)\,(A^{\mathrm{T}} \otimes B)$。

#### 📐 两大经典矩阵方程唯一解判据（定理 9.5.1–9.5.4，p.273–274）

1. **一般 Sylvester 方程 $\sum_{j=1}^p A_j X B_j = C$（定理 9.5.1）**：
   列展开等价于 $G x = c$，其中 $G = \sum_{j=1}^p (B_j^{\mathrm{T}} \otimes A_j)$，$x=\mathrm{cs}(X),\ c=\mathrm{cs}(C)$。
   - 有解 $\iff \mathrm{rank}(G, c) = \mathrm{rank}(G)$；有唯一解 $\iff \det G \neq 0$。
2. **标准 Sylvester 方程 $A X + X B = C$（定理 9.5.2–9.5.3，p.273–274）**：
   - 系数阵为 $G = E_n \otimes A + B^{\mathrm{T}} \otimes E_m$，因 $B^{\mathrm{T}}$ 与 $B$ 特征值相同，$G$ 的特征值恰为 $\lambda_i(A) + \lambda_j(B)$！
   - **有唯一解的充要条件**：
     $$\lambda_i(A) + \lambda_j(B) \neq 0 \qquad (\forall i=1,\dots,m;\ j=1,\dots,n)$$
   - **齐次方程 $AX + XB = 0$ 有非零解的充要条件**：存在某对 $(i,j)$ 使 $\lambda_i(A) + \lambda_j(B) = 0$（特例：$AX = XA$ 对应 $B=-A$，因 $\lambda_i - \lambda_i = 0$ 必有非零解！）。
   - **稳定性积分显式解（定理 9.5.3，p.274）**：若 $A, B$ 的所有特征值**实部全小于 $0$**，则 $AX+XB=C$ 不仅有唯一解，且可显式表示为：
     $$X = -\int_0^\infty e^{At} C e^{Bt}\,\mathrm{d}t$$
3. **离散 Stein 方程 $X + A X B = C$（定理 9.5.4，p.274）**：
   - 列展开为 $(E_n\otimes E_m + B^{\mathrm{T}}\otimes A)\,\mathrm{cs}(X) = \mathrm{cs}(C)$；
   - **有唯一解的充要条件**：$\lambda_i(A)\mu_j(B) \neq -1\ (\forall i, j)$！

---

## 三、高频易错雷区与易混淆辨析

| 雷区编号 | 高频踩坑点（考试真实失分点） | 正解与防坑口诀 |
| :---: | :--- | :--- |
| ⚠️ 1 | **写拉直公式 $\mathrm{cs}(AXB)$ 时，把 $(B^{\mathrm{T}}\otimes A)$ 写反成 $(A\otimes B^{\mathrm{T}})$ 或漏掉转置** | **口诀：“右转置站左，左原样站右”**：$\mathrm{cs}(AXB) = (B^{\mathrm{T}} \otimes A)\,\mathrm{cs}(X)$！（可用 $1\times 2$ 小例子验算。） |
| ⚠️ 2 | **把 $(A\otimes B)^{\mathrm{T}}$ 或 $(A\otimes B)^{-1}$ 错写成 $B^{\mathrm{T}}\otimes A^{\mathrm{T}}$ 或 $B^{-1}\otimes A^{-1}$** | Kronecker 积的转置、共轭转置、求逆**全部保持原顺序**，千万别跟普通矩阵乘法的“倒序穿脱”搞混！ |
| ⚠️ 3 | **算 $|A_{m\times m}\otimes B_{p\times p}|$ 时把阶数写反成 $|A|^m |B|^p$** | 正确公式是**交叉阶数**：$|A|^p \cdot |B|^m$！记法：$A$ 的每个特征值 $\lambda_i$ 要和 $B$ 的 $p$ 个特征值各乘一次，所以 $\lambda_i$ 出现 $p$ 次！ |
| ⚠️ 4 | **把 Sylvester 方程 $AX - XB = C$ 套用 $\lambda_i + \lambda_j \neq 0$** | 注意符号！$AX - XB = C$ 等价于 $AX + X(-B) = C$，此时充要条件是 **$\lambda_i(A) \neq \lambda_j(B)$**（即 $A$ 与 $B$ 无公共特征值）！ |

---

## 四、查阅与考前速通区

### 1. 关键术语双语速查

| 中文术语 | English Term | 一句话大白话 |
| :--- | :--- | :--- |
| Kronecker 积（直积） | Kronecker Product | $a_{ij}$ 乘整块 $B$ 拼出的 $mp\times nq$ 分块阵 $A\otimes B$ |
| Kronecker 和 | Kronecker Sum | $A\otimes E_n + E_m\otimes B$，特征值是两两之和 |
| 列展开 / 行展开 | Column / Row Vectorization | 把矩阵按列（或行）拉直成一维向量 $\mathrm{cs}(A)$ / $\mathrm{rs}(A)$ |
| Sylvester 矩阵方程 | Sylvester Matrix Equation | 线性矩阵方程 $AX + XB = C$ |

### 2. 本章必背公式清单
- 混合乘积律：$(A\otimes B)(C\otimes D) = (AC)\otimes(BD)$
- 不变顺序：$(A\otimes B)^{\mathrm{T}}=A^{\mathrm{T}}\otimes B^{\mathrm{T}}$，$(A\otimes B)^{-1}=A^{-1}\otimes B^{-1}$
- 特征量：$\mathrm{tr}(A\otimes B)=\mathrm{tr}(A)\mathrm{tr}(B)$，$\mathrm{rank}(A\otimes B)=\mathrm{rank}(A)\mathrm{rank}(B)$，$|A_{m\times m}\otimes B_{p\times p}|=|A|^p |B|^m$
- 特征值：$A\otimes B \to \lambda_r\mu_s$；$A\otimes E_n + E_m\otimes B \to \lambda_r+\mu_s$
- 列展开：$\mathrm{cs}(AXB) = (B^{\mathrm{T}}\otimes A)\,\mathrm{cs}(X)$
- 唯一解：$AX+XB=C \iff \lambda_i(A)+\lambda_j(B)\neq 0$；$X+AXB=C \iff \lambda_i(A)\mu_j(B)\neq -1$

### 3. 考前分层自测题（点击展开详解）

1. **【基础计算】** 设 $A = \begin{bmatrix}1&2\\0&3\end{bmatrix}$，$B = \begin{bmatrix}2&1\\1&2\end{bmatrix}$，求：(1) $\det(A\otimes B)$ 与 $\mathrm{tr}(A\otimes B)$；(2) $A\otimes B$ 与 $A\otimes E_2 + E_2\otimes B$ 的全部特征值。

<details>
<summary>👉 点击查看参考详解</summary>

1. 先算各自基本量：
   - $A$：$m=2$，$|A|=3$，$\mathrm{tr}(A)=4$，特征值 $\lambda_1=1,\ \lambda_2=3$；
   - $B$：$p=2$，$|B|=3$，$\mathrm{tr}(B)=4$，特征值 $\mu_1=3,\ \mu_2=1$。
2. $\det(A\otimes B) = |A|^2 |B|^2 = 3^2 \times 3^2 = 81$；$\mathrm{tr}(A\otimes B) = 4 \times 4 = 16$。
3. 特征值：
   - $A\otimes B$（两两相乘）：$1\times 3=3,\ 1\times 1=1,\ 3\times 3=9,\ 3\times 1=3$，即 $\{1, 3, 3, 9\}$；
   - $A\otimes E_2 + E_2\otimes B$（两两相加）：$1+3=4,\ 1+1=2,\ 3+3=6,\ 3+1=4$，即 $\{2, 4, 4, 6\}$。
</details>

2. **【典型应用】** 求解线性矩阵方程 $AX + XB = C$，其中 $A = \begin{bmatrix}1&0\\1&2\end{bmatrix},\ B = \begin{bmatrix}2&1\\0&3\end{bmatrix},\ C = \begin{bmatrix}3&1\\4&6\end{bmatrix}$。

<details>
<summary>👉 点击查看参考详解</summary>

1. **先判唯一性**：$\lambda(A)=\{1, 2\}$，$\lambda(B)=\{2, 3\}$，任意 $\lambda_i(A)+\lambda_j(B) \ge 3 \neq 0$，必有**唯一解**！
2. **列展开拉直**：$(E_2\otimes A + B^{\mathrm{T}}\otimes E_2)\,\mathrm{cs}(X) = \mathrm{cs}(C)$，其中：
   - $E_2\otimes A = \begin{bmatrix}1&0&0&0\\1&2&0&0\\0&0&1&0\\0&0&1&2\end{bmatrix}$，$B^{\mathrm{T}}\otimes E_2 = \begin{bmatrix}2&0&0&0\\0&2&0&0\\1&0&3&0\\0&1&0&3\end{bmatrix}$；
   - 相加得下三角系数阵 $G = \begin{bmatrix}3&0&0&0\\1&4&0&0\\1&0&4&0\\0&1&1&5\end{bmatrix}$，$\mathrm{cs}(C) = \begin{bmatrix}3\\4\\1\\6\end{bmatrix}$！
3. **逐行前代口算（下三角超快！）**：
   - $3x_{11} = 3 \Rightarrow x_{11} = 1$；
   - $x_{11} + 4x_{21} = 4 \Rightarrow x_{21} = \frac{3}{4}$；
   - $x_{11} + 4x_{12} = 1 \Rightarrow x_{12} = 0$；
   - $x_{21} + x_{12} + 5x_{22} = 6 \Rightarrow 5x_{22} = \frac{21}{4} \Rightarrow x_{22} = \frac{21}{20}$。
4. 还原矩阵：$X = \begin{bmatrix}1 & 0 \\ \frac{3}{4} & \frac{21}{20}\end{bmatrix}$（代入 $AX+XB$ 验算恰好等于 $C$！）。
</details>
