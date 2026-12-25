"""《矩阵分析》第 1–9 章 ipywidgets 实时交互滑块实验库。

全部采用静谧墨蓝单一色系，在 JupyterLab 中运行单元格即可实时拖动参数探索几何与谱性质。
"""

from __future__ import annotations

import os
import numpy as np
from scipy.linalg import expm, solve_sylvester
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

from .theme import PALETTE, INK_BLUE_CMAP, INK_DIVERGING_CMAP, apply_theme, style_axes


def _slider(desc: str, val: float, mn: float, mx: float, step: float = 0.1, *, integer: bool = False):
    """创建统一静谧墨蓝风格的紧凑滑块。"""
    cls = widgets.IntSlider if integer else widgets.FloatSlider
    return cls(
        value=val,
        min=mn,
        max=mx,
        step=step,
        description=desc,
        continuous_update=True,
        layout=widgets.Layout(width="255px"),
        style={"description_width": "72px", "handle_color": PALETTE["primary"]},
    )


def _mount(controls_rows: list[list[widgets.Widget]], plot_fn, ctrl_dict: dict[str, widgets.Widget]) -> None:
    """组装紧凑控件面板与实时绘图区；在离线预渲染模式下输出默认参数静态图以避免未激活占位文本。"""
    if os.environ.get("MV_STATIC_PREVIEW") == "1":
        defaults = {k: w.value for k, w in ctrl_dict.items()}
        plot_fn(**defaults)
        return None

    out = widgets.interactive_output(plot_fn, ctrl_dict)
    rows = [widgets.HBox(r, layout=widgets.Layout(gap="12px")) for r in controls_rows]
    panel = widgets.VBox(
        rows + [out],
        layout=widgets.Layout(
            border="1px solid #DCE6F0",
            border_radius="10px",
            padding="12px 14px",
            background_color="#FFFFFF",
            margin="6px 0 10px 0",
        ),
    )
    display(panel)
    return None


# =============================================================================
# 第 1 章交互：实时拖动 2×2 矩阵元素观察网格形变与特征方向
# =============================================================================

def interactive_linear_transform():
    """第 1 章交互：调节 2×2 矩阵 A 的四个元素，实时观察变换、特征向量与行列式。"""
    a11 = _slider("a11", 1.5, -2.5, 2.5, 0.1)
    a12 = _slider("a12", 0.6, -2.5, 2.5, 0.1)
    a21 = _slider("a21", 0.4, -2.5, 2.5, 0.1)
    a22 = _slider("a22", 1.1, -2.5, 2.5, 0.1)

    def _draw(a11, a12, a21, a22):
        apply_theme()
        A = np.array([[a11, a12], [a21, a22]], dtype=float)
        th = np.linspace(0, 2 * np.pi, 140)
        circ = np.vstack([np.cos(th), np.sin(th)])
        ell = A @ circ
        eigvals, eigvecs = np.linalg.eig(A)

        fig, ax = plt.subplots(figsize=(6.2, 4.2), dpi=105)
        lim = max(2.8, float(np.max(np.abs(ell))) * 1.18)
        style_axes(ax, xlim=(-lim, lim), ylim=(-lim, lim), equal=True)

        # 变换后的粗网格
        t = np.linspace(-2, 2, 25)
        for c in [-1.5, -1.0, -0.5, 0.5, 1.0, 1.5]:
            l1 = A @ np.vstack([t, np.full_like(t, c)])
            l2 = A @ np.vstack([np.full_like(t, c), t])
            ax.plot(l1[0], l1[1], color=PALETTE["grid"], lw=0.9, zorder=1)
            ax.plot(l2[0], l2[1], color=PALETTE["grid"], lw=0.9, zorder=1)

        ax.plot(circ[0], circ[1], color=PALETTE["light"], ls="--", lw=1.1, label="单位圆")
        ax.plot(ell[0], ell[1], color=PALETTE["primary"], lw=2.2, label=r"$A(\mathbb{S}^1)$")
        ax.quiver([0, 0], [0, 0], [A[0, 0], A[0, 1]], [A[1, 0], A[1, 1]],
                  angles="xy", scale_units="xy", scale=1, color=PALETTE["mid"], width=0.011, label=r"基像 $Ae_1, Ae_2$")

        real_info = []
        for i in range(2):
            if abs(eigvals[i].imag) < 1e-7:
                v = eigvecs[:, i].real
                v = v / (np.linalg.norm(v) + 1e-12) * eigvals[i].real
                ax.plot([-lim * eigvecs[0, i].real, lim * eigvecs[0, i].real],
                        [-lim * eigvecs[1, i].real, lim * eigvecs[1, i].real],
                        color=PALETTE["deep"], ls=":", lw=1.1, alpha=0.6)
                ax.quiver([0], [0], [v[0]], [v[1]], angles="xy", scale_units="xy", scale=1,
                          color=PALETTE["deep"], width=0.015, zorder=6)
                real_info.append(f"{eigvals[i].real:.2f}")
            else:
                real_info.append(f"{eigvals[i].real:.2f}{eigvals[i].imag:+.2f}i")

        ax.set_title(
            rf"$\det(A)={np.linalg.det(A):.2f}$,  $\mathrm{{tr}}(A)={np.trace(A):.2f}$,  $\lambda = ({real_info[0]},\ {real_info[1]})$",
            fontsize=10.2,
        )
        ax.legend(loc="lower right", fontsize=8.3)
        fig.tight_layout()
        plt.show()

    return _mount([[a11, a12], [a21, a22]], _draw, {"a11": a11, "a12": a12, "a21": a21, "a22": a22})


# =============================================================================
# 第 2 章交互：Jordan 块幂次演化调节
# =============================================================================

def interactive_jordan_power():
    """第 2 章交互：调节特征值 λ 与幂次 k，观察 Jordan 块 J_2^k 与对角块 D^k 的差异。"""
    lam = _slider("特征值 λ", 0.88, 0.50, 1.20, 0.02)
    k = _slider("幂次 k", 6, 1, 20, 1, integer=True)

    def _draw(lam, k):
        apply_theme()
        ks = np.arange(0, 21)
        d_norm = np.abs(lam) ** ks
        j_norms = [np.linalg.norm(np.array([[lam ** m, m * (lam ** max(m - 1, 0)) if m > 0 else 0.0], [0.0, lam ** m]]), 2) for m in ks]

        th = np.linspace(0, 2 * np.pi, 140)
        circ = np.vstack([np.cos(th), np.sin(th)])
        Jk = np.array([[lam ** k, k * (lam ** (k - 1))], [0.0, lam ** k]])
        Dk = np.diag([lam ** k, lam ** k])

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.6), dpi=105)
        cj = Jk @ circ
        cd = Dk @ circ
        lim = max(1.6, float(np.max(np.abs(cj))) * 1.15)
        style_axes(ax1, xlim=(-lim, lim), ylim=(-lim * 0.72, lim * 0.72), equal=False)
        ax1.plot(circ[0], circ[1], color=PALETTE["grid"], ls="--", lw=1.0, label="单位圆")
        ax1.plot(cd[0], cd[1], color=PALETTE["mid_light"], lw=1.8, label=r"$D^k(\mathbb{S}^1)$")
        ax1.plot(cj[0], cj[1], color=PALETTE["deep"], lw=2.2, label=r"$J_2^k(\mathbb{S}^1)$")
        ax1.set_title(rf"$k={k}$ 时超对角剪切项 $= {Jk[0,1]:.2f}$")
        ax1.legend(loc="upper right", fontsize=8.2)

        style_axes(ax2, xlim=(0, 20), ylim=(0, max(j_norms) * 1.15), equal=False, origin_axes=False)
        ax2.plot(ks, d_norm, color=PALETTE["mid_light"], ls="--", lw=1.6, label=r"$\|D^k\|_2$")
        ax2.plot(ks, j_norms, color=PALETTE["primary"], lw=2.2, label=r"$\|J_2^k\|_2$")
        ax2.plot([k], [j_norms[k]], "o", color=PALETTE["deep"], ms=7)
        ax2.set_xlabel(r"幂次 $k$")
        ax2.set_title(r"算子 2-范数演化曲线")
        ax2.legend(loc="upper right", fontsize=8.3)
        fig.tight_layout()
        plt.show()

    return _mount([[lam, k]], _draw, {"lam": lam, "k": k})


# =============================================================================
# 第 3 章交互：Rayleigh 商实时角度与对称矩阵参数探索
# =============================================================================

def interactive_rayleigh():
    """第 3 章交互：调节实对称矩阵与测试角 θ，实时查看 Rayleigh 商与特征值界。"""
    a = _slider("a11", 2.5, -1.0, 4.0, 0.1)
    b = _slider("a12=a21", 0.9, -2.0, 2.0, 0.1)
    d = _slider("a22", 1.3, -1.0, 4.0, 0.1)
    deg = _slider("角度 θ°", 35, 0, 360, 5, integer=True)

    def _draw(a, b, d, deg):
        apply_theme()
        A = np.array([[a, b], [b, d]], dtype=float)
        w, _ = np.linalg.eigh(A)
        th = np.radians(deg)
        x = np.array([np.cos(th), np.sin(th)])
        rq = float(x @ A @ x)

        ts = np.linspace(0, 2 * np.pi, 200)
        vals = [float(np.array([np.cos(t), np.sin(t)]) @ A @ np.array([np.cos(t), np.sin(t)])) for t in ts]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.5), dpi=105)
        ax_vec = A @ x
        lim = max(1.6, abs(w[0]), abs(w[1])) * 1.25
        style_axes(ax1, xlim=(-lim, lim), ylim=(-lim, lim), equal=True)
        ax1.plot(np.cos(ts), np.sin(ts), color=PALETTE["light"], ls="--", lw=1.0)
        ax1.quiver([0], [0], [x[0]], [x[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["mid"], width=0.014, label=r"$x$")
        ax1.quiver([0], [0], [ax_vec[0]], [ax_vec[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.015, label=r"$Ax$")
        ax1.set_title(rf"$\lambda_{{\min}}={w[0]:.2f},\ \lambda_{{\max}}={w[1]:.2f}$")
        ax1.legend(loc="lower right", fontsize=8.3)

        style_axes(ax2, xlim=(0, 360), ylim=(w[0] - 0.5, w[1] + 0.5), equal=False, origin_axes=False)
        ax2.plot(np.degrees(ts), vals, color=PALETTE["primary"], lw=2.0)
        ax2.axhline(w[0], color=PALETTE["mid_light"], ls="--", lw=1.0)
        ax2.axhline(w[1], color=PALETTE["deep"], ls="--", lw=1.0)
        ax2.plot([deg], [rq], "o", color=PALETTE["deep"], ms=7.5)
        ax2.set_xlabel(r"$\theta$（度）")
        ax2.set_title(rf"当前 Rayleigh 商 $R(x) = {rq:.3f}$")
        fig.tight_layout()
        plt.show()

    return _mount([[a, b], [d, deg]], _draw, {"a": a, "b": b, "d": d, "deg": deg})


# =============================================================================
# 第 4 章交互：截断 SVD 低秩矩阵图像压缩实验
# =============================================================================

def interactive_svd_compress():
    """第 4 章交互：拖动保留奇异值个数 k，体验截断 SVD 的低秩逼近与能量集中现象。"""
    # 构造一幅富有层次的 80×80 几何解析灰度矩阵（零外部图片依赖）
    y, x = np.mgrid[-2.2:2.2:80j, -2.2:2.2:80j]
    r = np.hypot(x, y)
    img = (
        0.55 * np.exp(-0.55 * r**2) * np.cos(3.2 * r)
        + 0.35 * np.sin(2.4 * x) * np.cos(1.8 * y)
        + 0.40 * ((np.abs(x + 0.6) < 0.7) & (np.abs(y - 0.5) < 0.5)).astype(float)
    )
    U, s, Vt = np.linalg.svd(img, full_matrices=False)
    total_energy = float(np.sum(s**2))

    k_sl = _slider("截断秩 k", 4, 1, 25, 1, integer=True)

    def _draw(k):
        apply_theme()
        rec = (U[:, :k] * s[:k]) @ Vt[:k, :]
        energy = float(np.sum(s[:k] ** 2) / total_energy * 100.0)
        ratio = (k * (img.shape[0] + img.shape[1] + 1)) / img.size * 100.0

        fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.2), dpi=105)
        axes[0].imshow(img, cmap=INK_BLUE_CMAP)
        axes[0].set_title("原始矩阵（秩 80）")
        axes[0].axis("off")

        axes[1].imshow(rec, cmap=INK_BLUE_CMAP)
        axes[1].set_title(rf"秩-{k} 逼近（能量 {energy:.1f}%）")
        axes[1].axis("off")

        style_axes(axes[2], xlim=(0.5, 25.5), ylim=(0, s[0] * 1.12), equal=False, origin_axes=False)
        xs = np.arange(1, 26)
        axes[2].bar(xs[:k], s[:k], color=PALETTE["primary"], width=0.72)
        axes[2].bar(xs[k:], s[k:25], color=PALETTE["light"], width=0.72)
        axes[2].set_xlabel("奇异值序号")
        axes[2].set_title(rf"存储量仅占原矩阵 {ratio:.1f}%")
        fig.tight_layout()
        plt.show()

    return _mount([[k_sl]], _draw, {"k": k_sl})


# =============================================================================
# 第 5 章交互：Lp 范数单位球与算子 2-范数探索
# =============================================================================

def interactive_lp_norm():
    """第 5 章交互：实时拖动 p 值查看单位球形状与指定向量的范数大小。"""
    p_sl = _slider("指数 p", 2.0, 0.5, 12.0, 0.1)
    x1 = _slider("x1", 0.8, -1.5, 1.5, 0.1)
    x2 = _slider("x2", 0.6, -1.5, 1.5, 0.1)

    def _draw(p, x1, x2):
        apply_theme()
        th = np.linspace(0, 2 * np.pi, 320)
        cx, cy = np.cos(th), np.sin(th)
        r = (np.abs(cx) ** p + np.abs(cy) ** p) ** (-1.0 / p)
        nrm = (abs(x1) ** p + abs(x2) ** p) ** (1.0 / p)

        fig, ax = plt.subplots(figsize=(5.8, 4.0), dpi=105)
        style_axes(ax, xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), equal=True)
        ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=PALETTE["grid"], ls="--", lw=1.0)
        ax.plot(cx, cy, color=PALETTE["light"], ls=":", lw=1.0)
        ax.plot(r * cx, r * cy, color=PALETTE["primary"], lw=2.3, label=rf"$\|x\|_{{{p:.1f}}} = 1$")
        ax.quiver([0], [0], [x1], [x2], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.015)
        ax.set_title(rf"$p={p:.1f}$    $\|({x1:.1f}, {x2:.1f})\|_p = {nrm:.3f}$")
        ax.legend(loc="lower right", fontsize=8.5)
        fig.tight_layout()
        plt.show()

    return _mount([[p_sl], [x1, x2]], _draw, {"p": p_sl, "x1": x1, "x2": x2})


# =============================================================================
# 第 6 章交互：矩阵指数 e^(At) 泰勒截断与精确解对比
# =============================================================================

def interactive_matrix_exp():
    """第 6 章交互：调节截断阶数 N 与时刻 T，直观查看泰勒部分和逼近 e^(At) 的收敛速度。"""
    n_sl = _slider("展开阶数 N", 5, 1, 16, 1, integer=True)
    t_sl = _slider("终止时刻 T", 2.2, 0.5, 4.0, 0.1)

    def _draw(N, T):
        apply_theme()
        A = np.array([[-0.3, -1.5], [1.5, -0.3]], dtype=float)
        x0 = np.array([1.2, 0.0])
        ts = np.linspace(0, T, 100)
        exact = np.array([expm(A * t) @ x0 for t in ts])
        approx = []
        for t in ts:
            S = np.eye(2)
            term = np.eye(2)
            for k in range(1, N + 1):
                term = term @ (A * t) / k
                S = S + term
            approx.append(S @ x0)
        approx = np.array(approx)
        err = np.linalg.norm(approx[-1] - exact[-1])

        fig, ax = plt.subplots(figsize=(6.0, 4.0), dpi=105)
        style_axes(ax, xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), equal=True)
        ax.plot(exact[:, 0], exact[:, 1], color=PALETTE["deep"], lw=2.3, label=r"精确 $e^{At}x_0$")
        ax.plot(approx[:, 0], approx[:, 1], color=PALETTE["mid"], ls="--", lw=1.9, label=rf"{N} 阶部分和")
        ax.plot(x0[0], x0[1], "o", color=PALETTE["deep"], ms=5.5)
        ax.set_title(rf"$T={T:.1f},\ N={N}$    端点误差 $= {err:.2e}$")
        ax.legend(loc="lower left", fontsize=8.5)
        fig.tight_layout()
        plt.show()

    return _mount([[n_sl, t_sl]], _draw, {"N": n_sl, "T": t_sl})


# =============================================================================
# 第 7 章交互：调节特征值实部 α 与虚部 ω 探索微分方程相轨线形态
# =============================================================================

def interactive_ode_system():
    """第 7 章交互：调节实部 α 与角频率 ω，实时观察 dx/dt = Ax 相图与时间响应。"""
    alpha = _slider("实部 α", -0.35, -1.2, 0.8, 0.05)
    omega = _slider("虚部 ω", 1.30, 0.0, 2.5, 0.1)

    def _draw(alpha, omega):
        apply_theme()
        A = np.array([[alpha, -omega], [omega, alpha]], dtype=float)
        ts = np.linspace(0, 4.5, 160)
        x0 = np.array([1.2, 0.3])
        traj = np.array([expm(A * t) @ x0 for t in ts])

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.6), dpi=105)
        lim = max(1.8, min(5.0, float(np.max(np.abs(traj))) * 1.15))
        style_axes(ax1, xlim=(-lim, lim), ylim=(-lim, lim), equal=True)
        gx, gy = np.meshgrid(np.linspace(-lim * 0.9, lim * 0.9, 9), np.linspace(-lim * 0.9, lim * 0.9, 9))
        u, v = A[0, 0] * gx + A[0, 1] * gy, A[1, 0] * gx + A[1, 1] * gy
        mag = np.hypot(u, v) + 1e-6
        ax1.quiver(gx, gy, u / mag, v / mag, color=PALETTE["grid"], scale=22, width=0.004)
        ax1.plot(traj[:, 0], traj[:, 1], color=PALETTE["primary"], lw=2.1)
        ax1.plot(x0[0], x0[1], "o", color=PALETTE["deep"], ms=6)
        ax1.set_title(rf"相平面：$\lambda = {alpha:.2f} \pm {omega:.2f}\mathrm{{i}}$")

        style_axes(ax2, xlim=(0, 4.5), ylim=(-lim, lim), equal=False, origin_axes=False)
        ax2.axhline(0, color=PALETTE["grid"], lw=0.9)
        ax2.plot(ts, traj[:, 0], color=PALETTE["deep"], lw=2.0, label=r"$x_1(t)$")
        ax2.plot(ts, traj[:, 1], color=PALETTE["mid"], ls="--", lw=1.8, label=r"$x_2(t)$")
        ax2.set_xlabel(r"时间 $t$")
        ax2.set_title("分量时间响应曲线")
        ax2.legend(loc="upper right", fontsize=8.4)
        fig.tight_layout()
        plt.show()

    return _mount([[alpha, omega]], _draw, {"alpha": alpha, "omega": omega})


# =============================================================================
# 第 8 章交互：伪逆 A^+ 求解超定最小二乘多项式拟合
# =============================================================================

def interactive_least_squares():
    """第 8 章交互：用 Moore-Penrose 伪逆 x = A^+ b 求解多项式最小二乘拟合与残差。"""
    rng = np.random.default_rng(42)
    xs = np.linspace(-2.0, 2.0, 14)
    base_y = 0.45 * xs**2 - 0.6 * xs + 0.5
    noise_unit = rng.normal(0.0, 1.0, size=xs.size)

    deg_sl = _slider("多项式阶", 2, 1, 6, 1, integer=True)
    noise_sl = _slider("观测噪声", 0.35, 0.0, 1.0, 0.05)

    def _draw(deg, noise):
        apply_theme()
        ys = base_y + noise * noise_unit
        A = np.vander(xs, N=deg + 1, increasing=True)
        A_pinv = np.linalg.pinv(A)
        coeff = A_pinv @ ys
        y_hat = A @ coeff
        res_norm = np.linalg.norm(ys - y_hat)

        x_fine = np.linspace(-2.2, 2.2, 180)
        y_fine = np.vander(x_fine, N=deg + 1, increasing=True) @ coeff

        fig, ax = plt.subplots(figsize=(6.8, 3.8), dpi=105)
        style_axes(ax, xlim=(-2.2, 2.2), ylim=(-1.5, 4.5), equal=False, origin_axes=False)
        for xi, yi, yhi in zip(xs, ys, y_hat):
            ax.plot([xi, xi], [yi, yhi], color=PALETTE["light"], lw=1.2, zorder=2)
        ax.scatter(xs, ys, color=PALETTE["deep"], s=34, zorder=5, label="观测样本 $b$")
        ax.plot(x_fine, y_fine, color=PALETTE["primary"], lw=2.2, zorder=4, label=r"伪逆解 $x^* = A^+b$")
        ax.set_title(rf"{deg} 次最小二乘拟合    残差 $\|b - Ax^*\|_2 = {res_norm:.3f}$")
        ax.legend(loc="upper left", fontsize=8.4)
        fig.tight_layout()
        plt.show()

    return _mount([[deg_sl, noise_sl]], _draw, {"deg": deg_sl, "noise": noise_sl})


# =============================================================================
# 第 9 章交互：Kronecker 积与 Sylvester 方程特征值分布探索
# =============================================================================

def interactive_kronecker():
    """第 9 章交互：调节矩阵参数，观察 A⊗B 结构与 Sylvester 方程唯一解条件 λ_i(A)+λ_j(B)≠0。"""
    s_sl = _slider("偏移量 s", 0.0, -3.5, 2.5, 0.25)

    def _draw(s):
        apply_theme()
        A = np.array([[2.0 + s, 0.8], [0.0, 1.0 + s]])
        B = np.array([[-1.5, 0.5], [0.0, 2.0]])
        K = np.kron(A, B)
        S_op = np.kron(np.eye(2), A) + np.kron(B.T, np.eye(2))
        eigs_sum = np.linalg.eigvals(S_op).real
        min_gap = float(np.min(np.abs(eigs_sum)))

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.5), dpi=105)
        vmax = float(np.max(np.abs(K))) + 1e-6
        ax1.imshow(K, cmap=INK_DIVERGING_CMAP, vmin=-vmax, vmax=vmax)
        ax1.set_xticks([])
        ax1.set_yticks([])
        ax1.axhline(1.5, color=PALETTE["deep"], lw=1.4)
        ax1.axvline(1.5, color=PALETTE["deep"], lw=1.4)
        for r in range(4):
            for c in range(4):
                v_disp = 0.0 if abs(K[r, c]) < 1e-12 else K[r, c]
                tc = PALETTE["white"] if v_disp > vmax * 0.52 else PALETTE["deep"]
                ax1.text(c, r, f"{v_disp:.1f}", ha="center", va="center", fontsize=8.5, color=tc, fontweight="bold")
        ax1.set_title(r"$A \otimes B$ 数值热力结构")

        style_axes(ax2, xlim=(-4.5, 5.5), ylim=(-0.6, 0.6), equal=False, origin_axes=True)
        ax2.scatter(eigs_sum, np.zeros_like(eigs_sum), s=70, color=PALETTE["deep"], zorder=5)
        ax2.scatter([0], [0], s=85, facecolors="none", edgecolors=PALETTE["mid"], lw=1.8, zorder=4)
        status = "无唯一解（奇异）" if min_gap < 1e-6 else rf"有唯一解（$\min|\lambda_i+\mu_j|={min_gap:.2f}$）"
        ax2.set_title(rf"Sylvester 算子特征值：{status}", fontsize=9.6)
        ax2.set_yticks([])
        fig.tight_layout()
        plt.show()

    return _mount([[s_sl]], _draw, {"s": s_sl})
