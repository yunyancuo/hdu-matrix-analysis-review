"""为第 00–09 章生成静谧墨蓝单一色系的高清学术知识结构导图。"""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

from .theme import PALETTE, apply_theme


def _draw_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    emphasis: str = "normal",
) -> None:
    """绘制单色墨蓝圆角节点卡片。"""
    if emphasis == "primary":
        fc, ec, lw = PALETTE["primary"], PALETTE["deep"], 1.3
        tc, sc = PALETTE["white"], "#DCE7F2"
    elif emphasis == "highlight":
        fc, ec, lw = PALETTE["bg_soft"], PALETTE["primary"], 1.35
        tc, sc = PALETTE["deep"], PALETTE["mid"]
    else:
        fc, ec, lw = PALETTE["bg_tint"], PALETTE["light"], 1.05
        tc, sc = PALETTE["deep"], PALETTE["muted"]

    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=3,
    )
    ax.add_patch(patch)

    if subtitle:
        ax.text(
            x,
            y + h * 0.19,
            title,
            ha="center",
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color=tc,
            zorder=4,
        )
        ax.text(
            x,
            y - h * 0.21,
            subtitle,
            ha="center",
            va="center",
            fontsize=8.2,
            color=sc,
            zorder=4,
        )
    else:
        ax.text(
            x,
            y,
            title,
            ha="center",
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color=tc,
            zorder=4,
        )


def _draw_arrow(
    ax: plt.Axes,
    p1: tuple[float, float],
    p2: tuple[float, float],
    *,
    dashed: bool = False,
    rad: float = 0.0,
    label: str = "",
) -> None:
    """绘制细墨蓝连接箭头。"""
    arrow = FancyArrowPatch(
        p1,
        p2,
        arrowstyle="-|>,head_length=5.5,head_width=3.2",
        connectionstyle=f"arc3,rad={rad}",
        color=PALETTE["mid"] if not dashed else PALETTE["mid_light"],
        linewidth=1.15,
        linestyle="--" if dashed else "-",
        shrinkA=2.0,
        shrinkB=2.8,
        zorder=4,
    )
    ax.add_patch(arrow)
    if label:
        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2
        ax.text(
            mx,
            my + 0.12,
            label,
            ha="center",
            va="center",
            fontsize=7.6,
            color=PALETTE["mid"],
            bbox=dict(
                boxstyle="round,pad=0.14",
                facecolor=PALETTE["white"],
                edgecolor="none",
                alpha=0.92,
            ),
            zorder=5,
        )


def _init_canvas(width: float, height: float, xlim: tuple[float, float], ylim: tuple[float, float]):
    apply_theme()
    fig, ax = plt.subplots(figsize=(width, height), dpi=175)
    fig.patch.set_facecolor(PALETTE["white"])
    ax.set_facecolor(PALETTE["white"])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def _save(fig: plt.Figure, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, bbox_inches="tight", pad_inches=0.16, facecolor=PALETTE["white"])
    plt.close(fig)
    return out_path


def build_ch00_map(out_path: Path) -> Path:
    """全书 9 章底层逻辑全景图。"""
    fig, ax = _init_canvas(11.2, 5.7, (0, 12.2), (0, 6.4))

    nodes = {
        "C1": (6.1, 5.65, 5.4, 0.86, "第 1 章  线性空间与线性变换", "空间 · 基与坐标 · 变换矩阵 · 不变子空间", "primary"),
        "C2": (3.1, 4.25, 4.6, 0.86, r"第 2 章  $\lambda$-矩阵与 Jordan 标准形", r"Smith 标准形 · 初等因子 · 最简相似形 $J$", "highlight"),
        "C3": (9.1, 4.25, 4.6, 0.86, "第 3 章  内积空间与 Hermite 矩阵", "Schmidt 正交化 · 正规酉对角化 · Rayleigh 商", "highlight"),
        "C5": (2.25, 2.75, 3.8, 0.86, "第 5 章  范数、序列与级数", r"算子范数 · 谱半径 $\rho(A)$ · 幂级数敛散", "normal"),
        "C6": (6.1, 2.75, 3.3, 0.86, "第 6 章  矩阵函数", r"最小多项式 · $e^{At}$ · $\sin A,\ \cos A$", "highlight"),
        "C4": (9.95, 2.75, 3.8, 0.86, "第 4 章  矩阵分解", "满秩 · QR · SVD · 极分解 · 谱分解", "highlight"),
        "C7": (2.3, 1.08, 3.8, 0.86, "第 7 章  函数矩阵与微分方程", r"应用一：$\mathrm{d}x/\mathrm{d}t = Ax + f(t)$", "normal"),
        "C9": (6.1, 1.08, 3.3, 0.86, "第 9 章  Kronecker 积与方程", r"应用三：$AX + XB = C$ 列展开", "normal"),
        "C8": (9.9, 1.08, 3.8, 0.86, "第 8 章  矩阵的广义逆", r"应用二：伪逆 $A^+$ 与最小二乘解", "normal"),
    }
    for _, (x, y, w, h, t, s, emp) in nodes.items():
        _draw_box(ax, x, y, w, h, t, s, emp)

    _draw_arrow(ax, (4.8, 5.22), (3.5, 4.68))
    _draw_arrow(ax, (7.4, 5.22), (8.7, 4.68))
    _draw_arrow(ax, (2.5, 3.82), (2.25, 3.18))
    _draw_arrow(ax, (4.0, 3.82), (5.35, 3.18))
    _draw_arrow(ax, (7.7, 3.82), (3.45, 3.21), rad=-0.03)
    _draw_arrow(ax, (9.55, 3.82), (9.95, 3.18))
    _draw_arrow(ax, (4.15, 2.75), (4.45, 2.75))
    _draw_arrow(ax, (8.05, 2.75), (7.75, 2.75))
    _draw_arrow(ax, (5.3, 2.32), (2.95, 1.51))
    _draw_arrow(ax, (6.1, 2.32), (6.1, 1.51))
    _draw_arrow(ax, (9.92, 2.32), (9.9, 1.51))
    _draw_arrow(ax, (6.1, 5.22), (6.1, 3.18), dashed=True)

    return _save(fig, out_path)


def build_ch01_map(out_path: Path) -> Path:
    """第 1 章知识全景图。"""
    fig, ax = _init_canvas(11.4, 4.7, (0, 12.6), (0, 5.0))
    boxes = [
        (1.55, 2.5, 2.5, 0.92, "§1.1 线性空间", "8 条运算律 · 线性相关", "primary"),
        (4.75, 3.8, 2.9, 0.86, "§1.2 基、坐标与过渡矩阵", r"$\beta = \alpha P,\quad X = PY$", "highlight"),
        (4.75, 1.2, 2.9, 0.86, "§1.3 子空间与直和", "交 / 和 · 维数公式 · 直和", "highlight"),
        (8.05, 4.15, 2.7, 0.78, r"§1.7 $n$ 维空间同构", "维数相同即同构", "normal"),
        (8.05, 2.65, 2.8, 0.84, "§1.4 / §1.6 映射与变换", r"$B = Q^{-1}AP\ /\ P^{-1}AP$", "highlight"),
        (8.05, 1.10, 2.8, 0.84, "§1.5 值域与核空间", r"$\dim N(A) + \dim R(A) = n$", "normal"),
        (11.15, 3.60, 2.45, 0.84, "§1.8 特征值与向量", r"代数重数 $\geq$ 几何重数", "normal"),
        (11.15, 2.28, 2.45, 0.84, "§1.9 不变子空间", "准对角 · 根子空间", "normal"),
        (11.15, 0.96, 2.45, 0.84, "§1.10 相似对角化", r"$p_i = q_i$ · $AB = BA$", "highlight"),
    ]
    for b in boxes:
        _draw_box(ax, *b)

    _draw_arrow(ax, (2.80, 2.75), (3.30, 3.65))
    _draw_arrow(ax, (2.80, 2.25), (3.30, 1.35))
    _draw_arrow(ax, (6.20, 3.96), (6.70, 4.12))
    _draw_arrow(ax, (6.20, 3.55), (6.65, 2.86))
    _draw_arrow(ax, (6.20, 1.18), (6.65, 1.14))
    _draw_arrow(ax, (8.05, 2.23), (8.05, 1.52))
    _draw_arrow(ax, (9.45, 2.86), (9.92, 3.50))
    _draw_arrow(ax, (11.15, 3.18), (11.15, 2.70))
    _draw_arrow(ax, (11.15, 1.86), (11.15, 1.38))
    return _save(fig, out_path)


def build_ch02_map(out_path: Path) -> Path:
    """第 2 章知识全景图。"""
    fig, ax = _init_canvas(11.0, 5.2, (0, 11.8), (0, 5.6))
    boxes = [
        (5.9, 4.95, 5.6, 0.84, r"§2.1 $\lambda$-矩阵与初等变换", r"多项式矩阵 · 可逆 $\Leftrightarrow$ $\det$ 为非零常数", "primary"),
        (5.9, 3.72, 5.6, 0.82, "Smith 标准形与不变因子", r"$\mathrm{diag}(d_1,\dots,d_r,0,\dots,0),\quad d_k = D_k / D_{k-1}$", "highlight"),
        (3.25, 2.42, 4.7, 0.82, "§2.2 初等因子与相似充要条件", r"$A \sim B \Leftrightarrow \lambda E - A \simeq \lambda E - B \Leftrightarrow$ 同初等因子", "highlight"),
        (9.15, 2.42, 3.9, 0.82, r"§2.4 有理标准形 $F$（选学）", "非常数不变因子对应友矩阵块", "normal"),
        (3.25, 1.05, 4.7, 0.86, r"§2.3 Jordan 标准形 $J$ 与变换阵 $P$", r"初等因子法 / 秩法 · $AP = PJ$ 递推链", "primary"),
        (9.15, 1.05, 3.9, 0.86, "核心落地应用", r"计算 $A^k$ · 矩阵函数 · 证 $A \sim A^{\mathrm{T}}$", "normal"),
    ]
    for b in boxes:
        _draw_box(ax, *b)
    _draw_arrow(ax, (5.9, 4.53), (5.9, 4.13))
    _draw_arrow(ax, (4.85, 3.31), (3.65, 2.83))
    _draw_arrow(ax, (7.05, 3.31), (8.75, 2.83), dashed=True)
    _draw_arrow(ax, (3.25, 2.01), (3.25, 1.48))
    _draw_arrow(ax, (5.60, 1.05), (7.20, 1.05))
    return _save(fig, out_path)


def build_ch03_map(out_path: Path) -> Path:
    """第 3 章知识全景图。"""
    fig, ax = _init_canvas(11.0, 5.4, (0, 12.0), (0, 5.8))
    boxes = [
        (6.0, 5.15, 5.8, 0.82, "§3.1 欧氏空间与酉空间", r"内积 · 度量矩阵 $G$ · Cauchy-Schwarz 不等式", "primary"),
        (6.0, 3.92, 4.8, 0.80, "§3.2 标准正交基与 Schmidt 正交化", "将任意线性无关组化为标准正交基", "highlight"),
        (3.0, 2.62, 4.4, 0.82, r"§3.3 酉矩阵 $U$ 与酉变换", r"$U^{\mathrm{H}}U = E$ · 保长保角 · Householder / Givens", "normal"),
        (9.0, 2.62, 4.4, 0.82, "§3.4 幂等阵与正交投影", r"$P^2 = P,\ P^{\mathrm{H}} = P,\ P_S = U_1 U_1^{\mathrm{H}}$", "normal"),
        (3.0, 1.30, 4.4, 0.86, "§3.5–§3.7 Schur 引理与正规矩阵", r"$A^{\mathrm{H}}A = AA^{\mathrm{H}} \Leftrightarrow U^{\mathrm{H}}AU = \Lambda$", "highlight"),
        (9.0, 1.30, 4.6, 0.86, "§3.8–§3.11 Hermite、正定与 Rayleigh 商", "实特征值 · 唯一正定平方根 · 极小极大原理", "highlight"),
    ]
    for b in boxes:
        _draw_box(ax, *b)
    _draw_arrow(ax, (6.0, 4.74), (6.0, 4.32))
    _draw_arrow(ax, (4.8, 3.52), (3.3, 3.03))
    _draw_arrow(ax, (7.2, 3.52), (8.7, 3.03))
    _draw_arrow(ax, (3.0, 2.21), (3.0, 1.73))
    _draw_arrow(ax, (5.2, 1.30), (6.7, 1.30))
    _draw_arrow(ax, (9.0, 2.21), (9.0, 1.73), dashed=True)
    return _save(fig, out_path)


def build_ch04_map(out_path: Path) -> Path:
    """第 4 章五大矩阵分解全景图。"""
    fig, ax = _init_canvas(11.6, 5.2, (0, 12.8), (0, 5.6))
    _draw_box(ax, 6.4, 4.95, 3.8, 0.78, r"待分解矩阵 $A$", "按矩阵结构选择最优拆解路径", "primary")
    decomps = [
        (1.35, 3.05, 2.30, 1.12, "§4.1 满秩分解", "$A = BC$\n只做初等行变换", "highlight"),
        (3.88, 3.05, 2.30, 1.12, "§4.2 QR / UR", "$A = UR$（唯一）\nSchmidt 正交化", "normal"),
        (6.40, 3.05, 2.35, 1.12, "§4.3 奇异值 SVD", "$A = U\\Sigma V^{\\mathrm{H}}$\n任意 $m\\times n$ 矩阵", "highlight"),
        (8.92, 3.05, 2.30, 1.12, "§4.4 极分解", "$A = H_1 U = U H_2$\n由 SVD 直接导出", "normal"),
        (11.45, 3.05, 2.30, 1.12, "§4.5 谱分解", "$A = \\sum \\lambda_j G_j$\n正规 / 单纯方阵", "highlight"),
    ]
    for d in decomps:
        _draw_box(ax, *d)
        _draw_arrow(ax, (6.4, 4.56), (d[0], 3.61))

    _draw_box(
        ax,
        3.88,
        1.00,
        5.2,
        0.86,
        "直通第 8 章：Moore–Penrose 伪逆",
        r"$A^+ = C^{\mathrm{H}}(CC^{\mathrm{H}})^{-1}(B^{\mathrm{H}}B)^{-1}B^{\mathrm{H}} = V\Sigma^+U^{\mathrm{H}}$",
        "normal",
    )
    _draw_box(
        ax,
        10.2,
        1.00,
        4.4,
        0.86,
        "直通第 6 章：矩阵函数计算",
        r"$f(A) = \sum f(\lambda_j) G_j$",
        "normal",
    )

    _draw_arrow(ax, (1.35, 2.49), (2.7, 1.43), dashed=True, label="满秩求伪逆")
    _draw_arrow(ax, (6.40, 2.49), (5.0, 1.43), dashed=True, label="SVD 求伪逆")
    _draw_arrow(ax, (11.45, 2.49), (10.6, 1.43), dashed=True, label="谱分解求 f(A)")
    return _save(fig, out_path)


def build_ch05_map(out_path: Path) -> Path:
    """第 5 章知识全景图。"""
    fig, ax = _init_canvas(11.0, 5.2, (0, 11.8), (0, 5.6))
    boxes = [
        (3.15, 4.85, 4.5, 0.84, r"§5.1 向量范数 $\|x\|$", r"3 条公理 · $p$-范数 · 有限维等价性", "primary"),
        (8.65, 4.85, 4.5, 0.84, r"§5.2 矩阵范数 $\|A\|$", "增加乘法相容性 · Frobenius 范数", "normal"),
        (5.90, 3.45, 6.2, 0.88, "§5.3 诱导范数（算子范数）与谱半径", r"$\|A\|_1$ 列和 · $\|A\|_\infty$ 行和 · $\|A\|_2 = \sigma_{\max}$ · $\rho(A) \leq \|A\|$", "highlight"),
        (2.75, 2.00, 4.2, 0.82, "扰动可逆定理", r"$\|A\| < 1 \Rightarrow E \pm A$ 可逆", "normal"),
        (9.05, 2.00, 4.2, 0.82, r"§5.6 矩阵测度 $\mu(A)$", "估计特征值实部上下界", "normal"),
        (5.90, 0.88, 6.6, 0.86, "§5.4 – §5.5 矩阵序列与幂级数敛散性", r"$A^k \to 0 \Leftrightarrow \rho(A) < 1$ · 临界 $\rho(A) = R$ 查 Jordan 块", "primary"),
    ]
    for b in boxes:
        _draw_box(ax, *b)
    _draw_arrow(ax, (5.40, 4.85), (6.40, 4.85))
    _draw_arrow(ax, (3.65, 4.43), (4.85, 3.89))
    _draw_arrow(ax, (8.15, 4.43), (6.95, 3.89))
    _draw_arrow(ax, (4.35, 3.01), (3.05, 2.41))
    _draw_arrow(ax, (7.45, 3.01), (8.75, 2.41), dashed=True)
    _draw_arrow(ax, (5.90, 3.01), (5.90, 1.31))
    return _save(fig, out_path)


def build_ch06_map(out_path: Path) -> Path:
    """第 6 章矩阵函数全景图。"""
    fig, ax = _init_canvas(11.4, 5.2, (0, 12.4), (0, 5.6))
    _draw_box(
        ax,
        6.2,
        4.95,
        7.2,
        0.84,
        r"§6.1 Hamilton-Cayley 定理与最小多项式 $\psi_A(\lambda)$",
        r"$D(A) = 0$ · $\psi_A(\lambda) = d_n(\lambda)$ · 影谱上取值决定 $f(A) = p(A)$",
        "primary",
    )

    methods = [
        (1.65, 3.00, 2.70, 1.08, "方法 1：Jordan 表示", "$f(A) = P\\,f(J)\\,P^{-1}$\n通用标准形式", "normal"),
        (4.68, 3.00, 2.80, 1.08, "方法 2：待定系数法", "$p(x) = \\sum a_k x^k$\n考场最高效首选", "highlight"),
        (7.72, 3.00, 2.80, 1.08, "方法 3：拉格朗日内插", "Lagrange-Sylvester\n按特征值分项插值", "normal"),
        (10.75, 3.00, 2.70, 1.08, "方法 4：幂级数法", "$\\rho(A) < R$ 展开\n反求矩阵级数和", "normal"),
    ]
    for m in methods:
        _draw_box(ax, *m)
        _draw_arrow(ax, (6.2, 4.53), (m[0], 3.54))

    _draw_box(
        ax,
        6.2,
        1.05,
        7.0,
        0.86,
        "§6.5 核心落地函数与性质",
        r"矩阵指数 $e^{At}$ · 三角函数 $\sin At,\ \cos At$ · $AB = BA$ 可乘性",
        "highlight",
    )
    for m in methods:
        _draw_arrow(ax, (m[0], 2.46), (6.2, 1.48))
    return _save(fig, out_path)


def build_ch07_map(out_path: Path) -> Path:
    """第 7 章函数矩阵与微分方程全景图。"""
    fig, ax = _init_canvas(11.2, 4.0, (0, 12.2), (0, 4.3))
    boxes = [
        (2.1, 2.15, 3.5, 1.16, "§7.1 函数矩阵微积分", "逐元求导与积分\n乘积保序 · 逆矩阵求导", "primary"),
        (6.45, 3.30, 4.3, 0.90, "§7.2 函数向量线性相关性", "Gram 矩阵（充要） vs Wronski（充分）", "normal"),
        (6.45, 1.15, 4.3, 0.96, "§7.3 齐次矩阵微分方程", r"$\mathrm{d}X/\mathrm{d}t = AX \Rightarrow X(t) = e^{A(t-t_0)}C$", "highlight"),
        (10.45, 1.15, 3.0, 0.96, "§7.4 非齐次向量方程", "常数变易公式\n齐次解 + 卷积特解", "highlight"),
    ]
    for b in boxes:
        _draw_box(ax, *b)
    _draw_arrow(ax, (3.85, 2.45), (4.30, 3.15))
    _draw_arrow(ax, (3.85, 1.85), (4.30, 1.25))
    _draw_arrow(ax, (8.60, 1.15), (8.95, 1.15))
    return _save(fig, out_path)


def build_ch08_map(out_path: Path) -> Path:
    """第 8 章广义逆全景图。"""
    fig, ax = _init_canvas(11.2, 5.2, (0, 12.2), (0, 5.6))
    _draw_box(
        ax,
        6.1,
        4.95,
        8.2,
        0.82,
        "Penrose–Moore 四大方程",
        r"(1) $AXA = A$    (2) $XAX = X$    (3) $(AX)^{\mathrm{H}} = AX$    (4) $(XA)^{\mathrm{H}} = XA$",
        "primary",
    )
    mid = [
        (2.20, 3.35, 3.2, 0.86, r"§8.1 广义逆 $A^- = A\{1\}$", "相容方程组通解", "normal"),
        (6.10, 3.35, 3.2, 0.86, r"自反逆 $A_r^- = A\{1,2\}$", r"$\mathrm{rank}(A^-) = \mathrm{rank}(A)$", "normal"),
        (10.00, 3.35, 3.2, 0.86, "最小二乘 / 极小范数逆", r"$A\{1,3\}$  /  $A\{1,4\}$", "normal"),
    ]
    for m in mid:
        _draw_box(ax, *m)
        _draw_arrow(ax, (6.1, 4.54), (m[0], 3.78))

    _draw_box(
        ax,
        6.1,
        1.95,
        7.2,
        0.84,
        r"§8.2 Moore–Penrose 伪逆 $A^+ = A\{1,2,3,4\}$（唯一）",
        r"$x^* = A^+b$ 为矛盾方程组唯一最佳最小二乘解",
        "highlight",
    )
    for m in mid:
        _draw_arrow(ax, (m[0], 2.92), (6.1, 2.37))

    methods = [
        (2.4, 0.72, 3.2, 0.74, "满秩分解法", r"$A = BC \Rightarrow A^+ = C^+ B^+$", "normal"),
        (6.1, 0.72, 3.2, 0.74, "奇异值分解法", r"$A = U\Sigma V^{\mathrm{H}} \Rightarrow A^+ = V\Sigma^+ U^{\mathrm{H}}$", "normal"),
        (9.8, 0.72, 3.2, 0.74, r"$A^{\mathrm{H}}A$ 谱分解法", "投影阵求逆叠加", "normal"),
    ]
    for m in methods:
        _draw_box(ax, *m)
        _draw_arrow(ax, (6.1, 1.53), (m[0], 1.09))
    return _save(fig, out_path)


def build_ch09_map(out_path: Path) -> Path:
    """第 9 章 Kronecker 积与矩阵方程全景图。"""
    fig, ax = _init_canvas(11.2, 4.5, (0, 12.2), (0, 4.7))
    boxes = [
        (2.3, 2.35, 3.9, 1.18, r"§9.1 Kronecker 积 $A \otimes B$", "$(A\\otimes B)(C\\otimes D) = AC\\otimes BD$\n迹 · 秩 · 行列式 · 逆与转置", "primary"),
        (6.45, 3.75, 3.7, 0.86, "§9.2 矩阵对矩阵求导", r"乘积法则 · 二次型梯度 $2AX$", "normal"),
        (6.45, 2.35, 3.7, 0.86, "§9.3 直积与直和特征值", r"$A\otimes B \to \lambda_r\mu_s$ · 直和 $\to \lambda_r + \mu_s$", "highlight"),
        (6.45, 0.95, 3.7, 0.86, "§9.4 行展开与列展开", r"$\mathrm{cs}(ABC) = (C^{\mathrm{T}} \otimes A)\,\mathrm{cs}(B)$", "highlight"),
        (10.35, 1.65, 3.2, 1.14, "§9.5 Sylvester 方程", "$AX + XB = C$\n唯一解 $\\Leftrightarrow \\lambda_i(A) + \\lambda_j(B) \\neq 0$", "primary"),
    ]
    for b in boxes:
        _draw_box(ax, *b)
    _draw_arrow(ax, (4.25, 2.75), (4.60, 3.65), dashed=True)
    _draw_arrow(ax, (4.25, 2.35), (4.60, 2.35))
    _draw_arrow(ax, (4.25, 1.95), (4.60, 1.05))
    _draw_arrow(ax, (8.30, 2.25), (8.75, 1.85))
    _draw_arrow(ax, (8.30, 1.05), (8.75, 1.45))
    return _save(fig, out_path)


def generate_all_maps(assets_dir: str | Path) -> list[Path]:
    """一键生成第 00–09 章共 10 张高清知识结构导图。"""
    out = Path(assets_dir)
    builders = [
        ("ch00.png", build_ch00_map),
        ("ch01.png", build_ch01_map),
        ("ch02.png", build_ch02_map),
        ("ch03.png", build_ch03_map),
        ("ch04.png", build_ch04_map),
        ("ch05.png", build_ch05_map),
        ("ch06.png", build_ch06_map),
        ("ch07.png", build_ch07_map),
        ("ch08.png", build_ch08_map),
        ("ch09.png", build_ch09_map),
    ]
    return [fn(out / name) for name, fn in builders]
