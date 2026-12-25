"""《矩阵分析》全书核心概念动态教学动画库（第 1–9 章，共 12 个动画）。

全部采用静谧墨蓝单一色系，返回可暂停、单步、调速的 HTML5 交互播放器对象。
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import expm
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Arc, Polygon, Rectangle

from .theme import (
    PALETTE,
    INK_BLUE_CMAP,
    INK_DIVERGING_CMAP,
    apply_theme,
    style_axes,
    render_jshtml,
)


def _ease(u: float) -> float:
    """平滑缓动函数（余弦插值），让几何过渡自然舒展。"""
    u = float(np.clip(u, 0.0, 1.0))
    return 0.5 - 0.5 * np.cos(np.pi * u)


def _grid_lines(bound: float = 2.0, step: float = 0.5, pts: int = 41):
    """生成二维规则参考网格线段集。"""
    coords = np.arange(-bound, bound + 1e-9, step)
    t = np.linspace(-bound, bound, pts)
    lines = []
    for c in coords:
        lines.append(np.vstack([t, np.full_like(t, c)]))
        lines.append(np.vstack([np.full_like(t, c), t]))
    return lines


# =============================================================================
# 第 1 章：线性空间、基变换、特征方向与秩-零度定理
# =============================================================================

def anim_linear_transform(
    A: np.ndarray | None = None,
    *,
    frames: int = 42,
    fps: int = 16,
):
    """第 1 章动画 1：线性变换网格形变与特征向量方向不变性。"""
    apply_theme()
    if A is None:
        A = np.array([[1.6, 0.7], [0.5, 1.2]], dtype=float)
    A = np.asarray(A, dtype=float)
    I2 = np.eye(2)

    eigvals, eigvecs = np.linalg.eig(A)
    real_mask = np.abs(eigvals.imag) < 1e-8
    real_vals = eigvals[real_mask].real
    real_vecs = eigvecs[:, real_mask].real

    base_lines = _grid_lines(bound=2.0, step=0.5, pts=33)
    theta = np.linspace(0, 2 * np.pi, 120)
    unit_circle = np.vstack([np.cos(theta), np.sin(theta)])
    square = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]], dtype=float)

    fig, (ax_geo, ax_info) = plt.subplots(
        1, 2, figsize=(8.8, 4.0), dpi=100, gridspec_kw={"width_ratios": [1.55, 1.0]}
    )
    style_axes(ax_geo, xlim=(-3.2, 3.2), ylim=(-3.0, 3.0), equal=True)
    ax_geo.set_title("线性变换网格形变与特征方向")

    # 静态淡网格作为参照
    for ln in base_lines:
        ax_geo.plot(ln[0], ln[1], color=PALETTE["grid"], lw=0.7, zorder=1)
    ax_geo.plot(unit_circle[0], unit_circle[1], color=PALETTE["light"], ls="--", lw=1.0, zorder=1)

    # 动态网格与图形元素
    grid_artists = [
        ax_geo.plot([], [], color=PALETTE["mid_light"], lw=0.85, alpha=0.65, zorder=2)[0]
        for _ in base_lines
    ]
    poly_sq = Polygon(square.T, closed=True, facecolor=PALETTE["primary"], alpha=0.14, edgecolor=PALETTE["primary"], lw=1.3, zorder=3)
    ax_geo.add_patch(poly_sq)
    circ_line, = ax_geo.plot([], [], color=PALETTE["primary"], lw=1.8, zorder=4)

    # 特征直线参考
    for i in range(len(real_vals)):
        v = real_vecs[:, i]
        v = v / np.linalg.norm(v)
        ax_geo.plot(
            [-3.2 * v[0], 3.2 * v[0]],
            [-3.2 * v[1], 3.2 * v[1]],
            color=PALETTE["mid"],
            ls=":",
            lw=1.1,
            alpha=0.8,
            zorder=2,
        )

    # 基向量与特征向量箭头
    quiv_e1 = ax_geo.quiver([0], [0], [1], [0], angles="xy", scale_units="xy", scale=1, color=PALETTE["mid"], width=0.011, zorder=5)
    quiv_e2 = ax_geo.quiver([0], [0], [0], [1], angles="xy", scale_units="xy", scale=1, color=PALETTE["mid_light"], width=0.011, zorder=5)
    eig_quivs = []
    for i in range(len(real_vals)):
        v = real_vecs[:, i] / np.linalg.norm(real_vecs[:, i])
        q = ax_geo.quiver([0], [0], [v[0]], [v[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.014, zorder=6)
        eig_quivs.append((q, v))

    txt_stage = ax_geo.text(
        -3.0, 2.68, "", fontsize=9.2, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )

    # 右图：面积缩放 det(M(t)) 与模长伸缩曲线
    ts = np.linspace(0, 1, 100)
    dets = [np.linalg.det((1 - _ease(s)) * I2 + _ease(s) * A) for s in ts]
    style_axes(ax_info, xlim=(-0.03, 1.05), ylim=(min(0.0, min(dets) - 0.3), max(dets) + 0.4), equal=False, origin_axes=False)
    ax_info.set_title(r"面积缩放因子 $\det(M_t)$")
    ax_info.set_xlabel(r"变换进度 $t$")
    ax_info.set_ylabel(r"$\det((1-t)E + tA)$")
    ax_info.axhline(1.0, color=PALETTE["light"], ls="--", lw=0.9)
    ax_info.plot(ts, dets, color=PALETTE["light"], lw=1.4)
    det_trace, = ax_info.plot([], [], color=PALETTE["primary"], lw=2.2)
    det_dot, = ax_info.plot([], [], "o", color=PALETTE["deep"], ms=6.5, zorder=5)
    det_label = ax_info.text(0.05, max(dets) + 0.12, "", fontsize=9.0, color=PALETTE["primary"])

    # 停顿帧以便观察起点与终点
    schedule = np.concatenate([np.zeros(4), np.linspace(0, 1, frames - 12), np.ones(8)])

    def update(frame: int):
        raw_t = schedule[frame]
        s = _ease(raw_t)
        M = (1.0 - s) * I2 + s * A
        for art, ln in zip(grid_artists, base_lines):
            tln = M @ ln
            art.set_data(tln[0], tln[1])
        poly_sq.set_xy((M @ square).T)
        tc = M @ unit_circle
        circ_line.set_data(tc[0], tc[1])
        quiv_e1.set_UVC([M[0, 0]], [M[1, 0]])
        quiv_e2.set_UVC([M[0, 1]], [M[1, 1]])
        for q, v in eig_quivs:
            mv = M @ v
            q.set_UVC([mv[0]], [mv[1]])

        d_val = np.linalg.det(M)
        txt_stage.set_text(rf"$t = {raw_t:.2f}$    $\det = {d_val:.2f}$")
        mask = ts <= raw_t + 1e-9
        det_trace.set_data(ts[mask], np.array(dets)[mask])
        det_dot.set_data([raw_t], [d_val])
        det_label.set_text(rf"$\det(A) = {np.linalg.det(A):.2f}$")
        return grid_artists + [poly_sq, circ_line, quiv_e1, quiv_e2, txt_stage, det_trace, det_dot, det_label]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(schedule), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title="线性变换与特征向量不变方向演示")


def anim_kernel_range(*, frames: int = 40, fps: int = 15):
    """第 1 章动画 2：秩-零度定理——奇异矩阵将平面压扁到值域 R(A)，核空间 N(A) 坍缩至原点。"""
    apply_theme()
    A = np.array([[0.8, 0.4], [0.4, 0.2]], dtype=float)  # 秩为 1，R(A)=span(2,1), N(A)=span(1,-2)
    I2 = np.eye(2)
    base_lines = _grid_lines(bound=2.0, step=0.5, pts=25)

    # 核空间上的采样点
    k_vals = np.linspace(-1.6, 1.6, 7)
    n_dir = np.array([1.0, -2.0]) / np.sqrt(5.0)
    null_pts = np.outer(n_dir, k_vals)

    r_dir = np.array([2.0, 1.0]) / np.sqrt(5.0)

    fig, ax = plt.subplots(figsize=(6.8, 4.2), dpi=100)
    style_axes(ax, xlim=(-2.6, 2.6), ylim=(-2.2, 2.2), equal=True)
    ax.set_title(r"奇异变换压扁过程：$\dim N(A) + \dim R(A) = 1 + 1 = 2$")

    # 核空间与值域参考线
    ax.plot([-3 * r_dir[0], 3 * r_dir[0]], [-3 * r_dir[1], 3 * r_dir[1]], color=PALETTE["primary"], lw=2.2, alpha=0.25, label=r"值域 $R(A)$")
    ax.plot([-3 * n_dir[0], 3 * n_dir[0]], [-3 * n_dir[1], 3 * n_dir[1]], color=PALETTE["deep"], ls="--", lw=1.3, alpha=0.65, label=r"核空间 $N(A)$")

    grid_arts = [ax.plot([], [], color=PALETTE["mid_light"], lw=0.85, alpha=0.75)[0] for _ in base_lines]
    null_sc = ax.scatter(null_pts[0], null_pts[1], s=38, color=PALETTE["deep"], zorder=6, label=r"$N(A)$ 内向量坍缩至 $0$")
    info = ax.text(-2.45, 1.85, "", fontsize=9.2, color=PALETTE["deep"], fontweight="bold")
    ax.legend(loc="lower right", framealpha=0.95)

    schedule = np.concatenate([np.zeros(4), np.linspace(0, 1, frames - 12), np.ones(8)])

    def update(frame: int):
        t = schedule[frame]
        s = _ease(t)
        M = (1 - s) * I2 + s * A
        for art, ln in zip(grid_arts, base_lines):
            tln = M @ ln
            art.set_data(tln[0], tln[1])
        p = M @ null_pts
        null_sc.set_offsets(p.T)
        info.set_text(rf"进度 $t = {t:.2f}$    当前面积比例 = ${np.linalg.det(M):.2f}$")
        return grid_arts + [null_sc, info]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(schedule), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title="秩-零度定理几何演示：核空间坍缩与值域降维")


# =============================================================================
# 第 2 章：λ-矩阵与 Jordan 标准形
# =============================================================================

def anim_jordan_vs_diag(*, lam: float = 0.85, frames: int = 44, fps: int = 15):
    """第 2 章动画：对角块 vs 2 阶 Jordan 块的幂次剪切演化与瞬态增长。"""
    apply_theme()
    theta = np.linspace(0, 2 * np.pi, 140)
    circle = np.vstack([np.cos(theta), np.sin(theta)])
    grid = _grid_lines(bound=1.2, step=0.4, pts=21)

    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.45), dpi=100, gridspec_kw={"width_ratios": [1, 1.15, 1.15]})
    ax_d, ax_j, ax_curve = axes

    style_axes(ax_d, xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), equal=True)
    ax_d.set_title(rf"可对角化 $D^k$ ($\lambda={lam}$)")
    ax_d.plot(circle[0], circle[1], color=PALETTE["light"], ls="--", lw=1.0)
    d_grid = [ax_d.plot([], [], color=PALETTE["mid_light"], lw=0.7, alpha=0.55)[0] for _ in grid]
    d_circ, = ax_d.plot([], [], color=PALETTE["primary"], lw=2.0)

    style_axes(ax_j, xlim=(-2.8, 2.8), ylim=(-1.7, 1.7), equal=False)
    ax_j.set_title(rf"2 阶 Jordan 块 $J_2^k$ (剪切偏斜)")
    ax_j.plot(circle[0], circle[1], color=PALETTE["light"], ls="--", lw=1.0)
    ax_j.axhline(0, color=PALETTE["deep"], ls=":", lw=1.1, alpha=0.65)
    j_grid = [ax_j.plot([], [], color=PALETTE["mid_light"], lw=0.7, alpha=0.55)[0] for _ in grid]
    j_circ, = ax_j.plot([], [], color=PALETTE["deep"], lw=2.1)
    j_txt = ax_j.text(-2.6, 1.38, "", fontsize=8.8, color=PALETTE["deep"], fontweight="bold")

    ks = np.linspace(0, 14, 140)
    diag_term = lam ** ks
    shear_term = ks * (lam ** np.maximum(ks - 1, 0))
    # 修正 k<1 处的平滑连续幂定义: J^k = [[lam^k, k*lam^(k-1)], [0, lam^k]]
    shear_term = ks * (lam ** (ks - 1))

    style_axes(ax_curve, xlim=(0, 14), ylim=(0, max(shear_term) * 1.15), equal=False, origin_axes=False)
    ax_curve.set_title(r"超对角项 $k\lambda^{k-1}$ 瞬态增长")
    ax_curve.set_xlabel(r"幂次 $k$")
    ax_curve.plot(ks, diag_term, color=PALETTE["mid_light"], ls="--", lw=1.4, label=r"对角项 $\lambda^k$")
    ax_curve.plot(ks, shear_term, color=PALETTE["light"], lw=1.2)
    c_trace, = ax_curve.plot([], [], color=PALETTE["primary"], lw=2.2, label=r"剪切项 $k\lambda^{k-1}$")
    c_dot, = ax_curve.plot([], [], "o", color=PALETTE["deep"], ms=6)
    ax_curve.legend(loc="upper right", fontsize=8.2)

    k_sched = np.concatenate([np.zeros(3), np.linspace(0, 14, frames - 7), np.full(4, 14.0)])

    def update(frame: int):
        k = k_sched[frame]
        Dk = np.array([[lam ** k, 0.0], [0.0, lam ** k]])
        Jk = np.array([[lam ** k, k * (lam ** (k - 1))], [0.0, lam ** k]])

        for a_d, a_j, ln in zip(d_grid, j_grid, grid):
            ld = Dk @ ln
            lj = Jk @ ln
            a_d.set_data(ld[0], ld[1])
            a_j.set_data(lj[0], lj[1])

        cd = Dk @ circle
        cj = Jk @ circle
        d_circ.set_data(cd[0], cd[1])
        j_circ.set_data(cj[0], cj[1])
        j_txt.set_text(rf"$k = {k:.1f}$   $k\lambda^{{k-1}} = {Jk[0,1]:.2f}$")

        m = ks <= k + 1e-9
        c_trace.set_data(ks[m], shear_term[m])
        c_dot.set_data([k], [Jk[0, 1]])
        return d_grid + j_grid + [d_circ, j_circ, j_txt, c_trace, c_dot]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(k_sched), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title="Jordan 块与对角阵幂次演化对比")


# =============================================================================
# 第 3 章：Gram-Schmidt 正交化与 Rayleigh 商极值原理
# =============================================================================

def anim_gram_schmidt(*, frames: int = 44, fps: int = 14):
    """第 3 章动画 1：Gram-Schmidt 正交化三步动态“扳直”过程。"""
    apply_theme()
    a1 = np.array([2.2, 0.65])
    a2 = np.array([1.25, 1.85])
    u1 = a1 / np.linalg.norm(a1)
    proj = np.dot(a2, u1) * u1
    b2 = a2 - proj
    u2 = b2 / np.linalg.norm(b2)

    fig, ax = plt.subplots(figsize=(6.8, 4.3), dpi=100)
    style_axes(ax, xlim=(-0.5, 2.7), ylim=(-0.4, 2.3), equal=True)
    ax.set_title("Gram–Schmidt 标准正交化几何过程")

    # 原始斜交基浅色参照
    ax.quiver([0], [0], [a1[0]], [a1[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["light"], width=0.011, zorder=2)
    ax.quiver([0], [0], [a2[0]], [a2[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["light"], width=0.011, zorder=2)
    ax.text(a1[0] + 0.05, a1[1] - 0.14, r"$\alpha_1$", color=PALETTE["muted"], fontsize=10)
    ax.text(a2[0] + 0.06, a2[1] + 0.04, r"$\alpha_2$", color=PALETTE["muted"], fontsize=10)

    # 单位圆参考
    th = np.linspace(0, np.pi / 1.4, 80)
    ax.plot(np.cos(th), np.sin(th), color=PALETTE["grid"], ls=":", lw=1.0, zorder=1)

    q1 = ax.quiver([0], [0], [a1[0]], [a1[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["primary"], width=0.013, zorder=5)
    q2 = ax.quiver([0], [0], [a2[0]], [a2[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.013, zorder=5)
    proj_line, = ax.plot([], [], color=PALETTE["mid"], ls="--", lw=1.4, zorder=4)
    drop_line, = ax.plot([], [], color=PALETTE["mid_light"], ls=":", lw=1.2, zorder=3)
    stage_txt = ax.text(
        -0.4, 2.02, "", fontsize=9.2, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )
    angle_txt = ax.text(1.75, 2.02, "", fontsize=9.0, color=PALETTE["primary"])

    def update(frame: int):
        # 4 个阶段：0-11 单位化 a1->u1；12-23 投影与减去投影 a2->b2；24-35 单位化 b2->u2；36-43 定格展示
        if frame < 12:
            s = _ease(frame / 11.0)
            v1 = (1 - s) * a1 + s * u1
            v2 = a2.copy()
            proj_line.set_data([], [])
            drop_line.set_data([], [])
            stage_txt.set_text(r"步骤 1：单位化 $\alpha_1 \to u_1$")
        elif frame < 24:
            s = _ease((frame - 12) / 11.0)
            v1 = u1
            v2 = a2 - s * proj
            proj_line.set_data([0, proj[0]], [0, proj[1]])
            drop_line.set_data([a2[0], v2[0]], [a2[1], v2[1]])
            stage_txt.set_text(r"步骤 2：减去投影 $\beta_2 = \alpha_2 - \langle\alpha_2, u_1\rangle u_1$")
        elif frame < 36:
            s = _ease((frame - 24) / 11.0)
            v1 = u1
            v2 = (1 - s) * b2 + s * u2
            proj_line.set_data([0, proj[0]], [0, proj[1]])
            drop_line.set_data([a2[0], b2[0]], [a2[1], b2[1]])
            stage_txt.set_text(r"步骤 3：单位化 $\beta_2 \to u_2$，构成标准正交基")
        else:
            v1, v2 = u1, u2
            proj_line.set_data([0, proj[0]], [0, proj[1]])
            drop_line.set_data([a2[0], b2[0]], [a2[1], b2[1]])
            stage_txt.set_text(r"完成：$\langle u_1, u_2\rangle = 0,\ \|u_1\|=\|u_2\|=1$")

        q1.set_UVC([v1[0]], [v1[1]])
        q2.set_UVC([v2[0]], [v2[1]])
        cos_ang = np.clip(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)), -1.0, 1.0)
        deg = np.degrees(np.arccos(cos_ang))
        angle_txt.set_text(rf"夹角 $= {deg:.1f}^\circ$")
        return [q1, q2, proj_line, drop_line, stage_txt, angle_txt]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=frames, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title="Gram–Schmidt 正交化与正交投影演示")


def anim_rayleigh_quotient(
    A: np.ndarray | None = None,
    *,
    frames: int = 48,
    fps: int = 16,
):
    """第 3 章动画 2：实对称 / Hermite 矩阵的 Rayleigh 商在单位圆上的极值扫描。"""
    apply_theme()
    if A is None:
        A = np.array([[2.6, 0.9], [0.9, 1.4]], dtype=float)
    A = np.asarray(A, dtype=float)
    w, V = np.linalg.eigh(A)
    lam_min, lam_max = w[0], w[1]

    thetas = np.linspace(0, 2 * np.pi, 240)
    rayleigh_vals = [
        float(np.array([np.cos(t), np.sin(t)]) @ A @ np.array([np.cos(t), np.sin(t)]))
        for t in thetas
    ]
    ell = A @ np.vstack([np.cos(thetas), np.sin(thetas)])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.8), dpi=100, gridspec_kw={"width_ratios": [1.05, 1.25]})

    lim = max(lam_max, 1.5) * 1.2
    style_axes(ax1, xlim=(-lim, lim), ylim=(-lim, lim), equal=True)
    ax1.set_title(r"单位向量 $x(\theta)$ 与像向量 $Ax(\theta)$")
    ax1.plot(np.cos(thetas), np.sin(thetas), color=PALETTE["light"], ls="--", lw=1.1, label="单位圆")
    ax1.plot(ell[0], ell[1], color=PALETTE["mid_light"], lw=1.2, alpha=0.8, label=r"像椭圆 $Ax$")
    for i in range(2):
        v = V[:, i]
        ax1.plot([-lim * v[0], lim * v[0]], [-lim * v[1], lim * v[1]], color=PALETTE["grid"], ls=":", lw=1.2)
    qx = ax1.quiver([0], [0], [1], [0], angles="xy", scale_units="xy", scale=1, color=PALETTE["mid"], width=0.014, label=r"$x$")
    qax = ax1.quiver([0], [0], [A[0, 0]], [A[1, 0]], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.015, label=r"$Ax$")
    ax1.legend(loc="lower right", fontsize=8.0)

    style_axes(ax2, xlim=(0, 2 * np.pi), ylim=(lam_min - 0.45, lam_max + 0.55), equal=False, origin_axes=False)
    ax2.set_title(r"Rayleigh 商 $R(x) = x^{\mathrm{T}}Ax / x^{\mathrm{T}}x$")
    ax2.set_xlabel(r"方向角 $\theta$")
    ax2.set_xticks([0, np.pi / 2, np.pi, 1.5 * np.pi, 2 * np.pi])
    ax2.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax2.axhline(lam_max, color=PALETTE["deep"], ls="--", lw=1.0, alpha=0.75)
    ax2.axhline(lam_min, color=PALETTE["mid"], ls="--", lw=1.0, alpha=0.75)
    ax2.text(0.12, lam_max + 0.08, rf"$\lambda_{{\max}} = {lam_max:.2f}$", fontsize=8.5, color=PALETTE["deep"])
    ax2.text(0.12, lam_min - 0.25, rf"$\lambda_{{\min}} = {lam_min:.2f}$", fontsize=8.5, color=PALETTE["mid"])
    ax2.plot(thetas, rayleigh_vals, color=PALETTE["light"], lw=1.2)
    r_trace, = ax2.plot([], [], color=PALETTE["primary"], lw=2.2)
    r_dot, = ax2.plot([], [], "o", color=PALETTE["deep"], ms=6.5, zorder=5)
    r_txt = ax2.text(3.75, lam_max + 0.22, "", fontsize=9.0, color=PALETTE["deep"], fontweight="bold")

    ang_sched = np.linspace(0, 2 * np.pi, frames, endpoint=False)

    def update(frame: int):
        th = ang_sched[frame]
        x = np.array([np.cos(th), np.sin(th)])
        ax_vec = A @ x
        rq = float(x @ ax_vec)
        qx.set_UVC([x[0]], [x[1]])
        qax.set_UVC([ax_vec[0]], [ax_vec[1]])
        mask = thetas <= th + 1e-9
        r_trace.set_data(thetas[mask], np.array(rayleigh_vals)[mask])
        r_dot.set_data([th], [rq])
        r_txt.set_text(rf"$R(x) = {rq:.2f}$")
        return [qx, qax, r_trace, r_dot, r_txt]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=frames, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title="Rayleigh 商极值原理演示：特征值即上下界")


# =============================================================================
# 第 4 章：SVD 奇异值分解三步几何拆解
# =============================================================================

def anim_svd_geometry(
    A: np.ndarray | None = None,
    *,
    frames: int = 54,
    fps: int = 16,
):
    """第 4 章动画：SVD A = U Σ V^T 三步几何舞（旋转 → 伸缩 → 旋转）。"""
    apply_theme()
    if A is None:
        A = np.array([[1.65, 0.85], [0.45, 1.35]], dtype=float)
    A = np.asarray(A, dtype=float)
    U, s_vals, Vt = np.linalg.svd(A)
    # 保证纯旋转便于展示角度插值（如有反射则调整符号）
    if np.linalg.det(Vt) < 0:
        Vt[1, :] *= -1
        U[:, 1] *= -1
    if np.linalg.det(U) < 0:
        U[:, 1] *= -1
        s_vals_signed = np.array([s_vals[0], -s_vals[1]])
    else:
        s_vals_signed = s_vals.copy()

    def _rot(ang: float) -> np.ndarray:
        c, s = np.cos(ang), np.sin(ang)
        return np.array([[c, -s], [s, c]])

    ang_vt = float(np.arctan2(Vt[1, 0], Vt[0, 0]))
    ang_u = float(np.arctan2(U[1, 0], U[0, 0]))

    theta = np.linspace(0, 2 * np.pi, 160)
    circle = np.vstack([np.cos(theta), np.sin(theta)])
    v1, v2 = Vt[0, :], Vt[1, :]
    final_ell = A @ circle

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=100)
    lim = max(s_vals[0], 1.4) * 1.25
    style_axes(ax, xlim=(-lim, lim), ylim=(-lim * 0.88, lim * 0.88), equal=True)
    ax.plot(circle[0], circle[1], color=PALETTE["grid"], ls="--", lw=1.0, label="初始单位圆")
    ax.plot(final_ell[0], final_ell[1], color=PALETTE["light"], ls=":", lw=1.2, label=r"目标椭圆 $A(\mathbb{S}^1)$")

    ell_line, = ax.plot([], [], color=PALETTE["primary"], lw=2.3, zorder=4)
    ell_fill = Polygon(circle.T, closed=True, facecolor=PALETTE["primary"], alpha=0.10, edgecolor="none", zorder=2)
    ax.add_patch(ell_fill)
    q1 = ax.quiver([0], [0], [v1[0]], [v1[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["deep"], width=0.015, zorder=6)
    q2 = ax.quiver([0], [0], [v2[0]], [v2[1]], angles="xy", scale_units="xy", scale=1, color=PALETTE["mid"], width=0.013, zorder=6)

    lbl1 = ax.text(0, 0, "", fontsize=9.5, color=PALETTE["deep"], fontweight="bold", zorder=7)
    lbl2 = ax.text(0, 0, "", fontsize=9.5, color=PALETTE["mid"], fontweight="bold", zorder=7)
    stage_box = ax.text(
        -lim + 0.15, lim * 0.72, "", fontsize=9.6, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )
    ax.legend(loc="lower right", fontsize=8.3)

    # 分段：0-15 旋转 V^T；16-31 伸缩 Σ；32-47 旋转 U；48-53 定格
    def update(frame: int):
        if frame < 16:
            p = _ease(frame / 15.0)
            M = _rot(p * ang_vt)
            stage_box.set_text(r"第 1 步：旋转 $V^{\mathrm{T}}$（将右奇异向量对齐坐标轴）")
            l1, l2 = r"$v_1$", r"$v_2$"
        elif frame < 32:
            p = _ease((frame - 16) / 15.0)
            S_t = np.diag([1 + p * (s_vals_signed[0] - 1), 1 + p * (s_vals_signed[1] - 1)])
            M = S_t @ _rot(ang_vt)
            stage_box.set_text(rf"第 2 步：沿轴伸缩 $\Sigma = \mathrm{{diag}}({s_vals[0]:.2f}, {s_vals[1]:.2f})$")
            l1, l2 = r"$\sigma_1 e_1$", r"$\sigma_2 e_2$"
        elif frame < 48:
            p = _ease((frame - 32) / 15.0)
            M = _rot(p * ang_u) @ np.diag(s_vals_signed) @ _rot(ang_vt)
            stage_box.set_text(r"第 3 步：旋转 $U$（落位输出空间主轴）")
            l1, l2 = r"$\sigma_1 u_1$", r"$\sigma_2 u_2$"
        else:
            M = A
            stage_box.set_text(r"完成：$A = U\Sigma V^{\mathrm{T}}$ 精确重合")
            l1, l2 = r"$\sigma_1 u_1$", r"$\sigma_2 u_2$"

        pts = M @ circle
        ell_line.set_data(pts[0], pts[1])
        ell_fill.set_xy(pts.T)
        w1 = M @ v1
        w2 = M @ v2
        q1.set_UVC([w1[0]], [w1[1]])
        q2.set_UVC([w2[0]], [w2[1]])
        lbl1.set_position((w1[0] * 1.08, w1[1] * 1.08))
        lbl1.set_text(l1)
        lbl2.set_position((w2[0] * 1.12, w2[1] * 1.12))
        lbl2.set_text(l2)
        return [ell_line, ell_fill, q1, q2, lbl1, lbl2, stage_box]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=frames, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"奇异值分解 SVD 三步几何分解：$A = U\Sigma V^{\mathrm{T}}$")


# =============================================================================
# 第 5 章：Lp 范数单位球形变 & 谱半径决定 A^k 敛散性
# =============================================================================

def anim_lp_unit_balls(*, frames: int = 44, fps: int = 15):
    """第 5 章动画 1：p-范数单位球从 p=1 → p=2 → p=∞ 的连续几何演化。"""
    apply_theme()
    theta = np.linspace(0, 2 * np.pi, 360)
    cx, cy = np.cos(theta), np.sin(theta)

    # 关键 p 值序列：0.7 -> 1 -> 2 -> 6 -> 30(近无穷)
    p_vals = np.concatenate([
        np.linspace(0.65, 1.0, 8),
        np.linspace(1.0, 2.0, 12),
        np.linspace(2.0, 8.0, 14),
        np.geomspace(8.0, 60.0, 10),
    ])

    fig, ax = plt.subplots(figsize=(6.4, 4.3), dpi=100)
    style_axes(ax, xlim=(-1.45, 1.45), ylim=(-1.35, 1.35), equal=True)
    ax.set_title(r"$L_p$ 向量范数单位球 $\|x\|_p = 1$ 连续演化")

    # 静置参照：L1 菱形、L2 圆、L∞ 正方形
    ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=PALETTE["grid"], ls="--", lw=1.0, label=r"$L_1$ 菱形")
    ax.plot(cx, cy, color=PALETTE["light"], ls=":", lw=1.1, label=r"$L_2$ 单位圆")
    ax.plot([1, -1, -1, 1, 1], [1, 1, -1, -1, 1], color=PALETTE["grid"], ls="-.", lw=1.0, label=r"$L_\infty$ 正方形")

    ball_line, = ax.plot([], [], color=PALETTE["primary"], lw=2.4, zorder=5)
    ball_poly = Polygon(np.zeros((3, 2)), closed=True, facecolor=PALETTE["primary"], alpha=0.12, edgecolor="none", zorder=3)
    ax.add_patch(ball_poly)
    p_txt = ax.text(
        -1.36, 1.12, "", fontsize=10.0, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )
    ax.legend(loc="lower right", fontsize=8.3)

    def update(frame: int):
        p = float(p_vals[frame])
        r = (np.abs(cx) ** p + np.abs(cy) ** p) ** (-1.0 / p)
        xs, ys = r * cx, r * cy
        ball_line.set_data(xs, ys)
        ball_poly.set_xy(np.column_stack([xs, ys]))
        if p >= 45:
            label = r"$p \to \infty$（$L_\infty$ 正方形）"
        elif abs(p - 1.0) < 0.05:
            label = r"$p = 1.00$（$L_1$ 菱形）"
        elif abs(p - 2.0) < 0.06:
            label = r"$p = 2.00$（$L_2$ 欧氏圆）"
        elif p < 1.0:
            label = rf"$p = {p:.2f} < 1$（非凸，非范数）"
        else:
            label = rf"$p = {p:.2f}$"
        p_txt.set_text(label)
        return [ball_line, ball_poly, p_txt]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(p_vals), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"$L_p$ 范数单位球形变：$L_1 \subset L_2 \subset L_\infty$")


def anim_spectral_radius_convergence(*, steps: int = 24, fps: int = 8):
    """第 5 章动画 2：谱半径 ρ(A) < 1 / = 1(Jordan块) / > 1 决定 A^k 敛散性对比。"""
    apply_theme()
    c, s = np.cos(0.48), np.sin(0.48)
    R = np.array([[c, -s], [s, c]])
    mats = [
        (0.84 * R, r"$\rho(A) = 0.84 < 1$：收敛至 $0$"),
        (np.array([[1.0, 0.25], [0.0, 1.0]]), r"$\rho(A) = 1$ 含 2 阶块：发散"),
        (1.09 * R, r"$\rho(A) = 1.09 > 1$：发散"),
    ]
    x0s = [np.array([1.0, 0.6]), np.array([-0.8, 0.9]), np.array([0.4, -1.0])]

    trajs = []
    for M, _ in mats:
        m_trajs = []
        for x0 in x0s:
            pts = [x0]
            cur = x0.copy()
            for _ in range(steps):
                cur = M @ cur
                pts.append(cur.copy())
            m_trajs.append(np.array(pts))
        trajs.append(m_trajs)

    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.35), dpi=100)
    lims = [1.5, 4.2, 4.2]
    lines_all, dots_all, texts_all = [], [], []
    shades = [PALETTE["deep"], PALETTE["primary"], PALETTE["mid"]]

    for idx, (ax, (_, title), lim) in enumerate(zip(axes, mats, lims)):
        style_axes(ax, xlim=(-lim, lim), ylim=(-lim, lim), equal=True)
        ax.set_title(title, fontsize=10.0)
        ls_grp, dt_grp = [], []
        for j in range(len(x0s)):
            ln, = ax.plot([], [], color=shades[j], lw=1.6, alpha=0.85)
            dt, = ax.plot([], [], "o", color=shades[j], ms=5.0)
            ls_grp.append(ln)
            dt_grp.append(dt)
        lines_all.append(ls_grp)
        dots_all.append(dt_grp)
        texts_all.append(ax.text(-lim * 0.92, lim * 0.80, "", fontsize=8.8, color=PALETTE["deep"], fontweight="bold"))

    def update(frame: int):
        k = min(frame, steps)
        artists = []
        for i in range(3):
            for j in range(len(x0s)):
                pts = trajs[i][j][: k + 1]
                lines_all[i][j].set_data(pts[:, 0], pts[:, 1])
                dots_all[i][j].set_data([pts[-1, 0]], [pts[-1, 1]])
                artists.extend([lines_all[i][j], dots_all[i][j]])
            texts_all[i].set_text(rf"$k = {k}$")
            artists.append(texts_all[i])
        return artists

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=steps + 6, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"矩阵序列 $x_k = A^k x_0$ 敛散性三态对比")


# =============================================================================
# 第 6 章：矩阵指数 e^(At) 泰勒级数逐项逼近
# =============================================================================

def anim_matrix_exp_taylor(
    A: np.ndarray | None = None,
    *,
    max_n: int = 14,
    fps: int = 5,
):
    """第 6 章动画：矩阵指数 e^(At) 的泰勒多项式部分和逐项逼近过程。"""
    apply_theme()
    if A is None:
        A = np.array([[-0.35, -1.55], [1.55, -0.35]], dtype=float)
    A = np.asarray(A, dtype=float)
    x0 = np.array([1.2, 0.2])
    ts = np.linspace(0, 2.8, 120)

    exact_traj = np.array([expm(A * t) @ x0 for t in ts])

    # 预先计算 0..max_n 阶部分和轨迹及 t=2.8 处误差
    approx_trajs = []
    errs = []
    exact_end = expm(A * ts[-1])
    for n in range(1, max_n + 1):
        pts = []
        for t in ts:
            S = np.eye(2)
            term = np.eye(2)
            for k in range(1, n + 1):
                term = term @ (A * t) / k
                S = S + term
            pts.append(S @ x0)
        approx_trajs.append(np.array(pts))

        S_end = np.eye(2)
        term = np.eye(2)
        for k in range(1, n + 1):
            term = term @ (A * ts[-1]) / k
            S_end = S_end + term
        errs.append(float(np.linalg.norm(S_end - exact_end, ord="fro")))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.8), dpi=100, gridspec_kw={"width_ratios": [1.15, 1.1]})
    style_axes(ax1, xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), equal=True)
    ax1.set_title(r"$e^{At}x_0$ 精确轨迹 vs 泰勒部分和 $S_N(t)x_0$")
    ax1.plot(exact_traj[:, 0], exact_traj[:, 1], color=PALETTE["deep"], lw=2.3, label=r"精确 $e^{At}x_0$")
    ax1.plot(x0[0], x0[1], "o", color=PALETTE["deep"], ms=5.5)
    ap_line, = ax1.plot([], [], color=PALETTE["mid"], ls="--", lw=1.9, label=r"部分和 $S_N(t)x_0$")
    ax1.legend(loc="lower left", fontsize=8.3)
    n_txt = ax1.text(
        -1.58, 1.38, "", fontsize=9.4, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )

    ns = np.arange(1, max_n + 1)
    style_axes(ax2, xlim=(0.5, max_n + 0.5), ylim=(min(errs) * 0.3, max(errs) * 2.0), equal=False, origin_axes=False)
    ax2.set_yscale("log")
    ax2.set_title(r"端点逼近误差 $\|S_N(T) - e^{AT}\|_F$")
    ax2.set_xlabel(r"展开阶数 $N$")
    ax2.plot(ns, errs, color=PALETTE["light"], lw=1.3)
    err_line, = ax2.plot([], [], "-o", color=PALETTE["primary"], lw=2.0, ms=5.0)
    err_cur, = ax2.plot([], [], "o", color=PALETTE["deep"], ms=7.5, zorder=6)

    sched = list(range(max_n)) + [max_n - 1] * 4

    def update(frame: int):
        idx = sched[frame]
        n = idx + 1
        pts = approx_trajs[idx]
        ap_line.set_data(pts[:, 0], pts[:, 1])
        n_txt.set_text(rf"阶数 $N = {n}$    误差 $= {errs[idx]:.2e}$")
        err_line.set_data(ns[: n], errs[: n])
        err_cur.set_data([n], [errs[idx]])
        return [ap_line, n_txt, err_line, err_cur]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(sched), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"矩阵指数 $e^{At} = \sum_{k=0}^\infty \frac{(At)^k}{k!}$ 级数收敛演示")


# =============================================================================
# 第 7 章：常系数微分方程组 dx/dt = Ax 四类相平面实时流动
# =============================================================================

def anim_ode_phase_portrait(*, frames: int = 44, fps: int = 16):
    """第 7 章动画：四种特征值结构下的线性系统相轨线与状态粒子流动。"""
    apply_theme()
    systems = [
        (np.array([[-1.2, 0.0], [0.0, -0.45]]), r"稳定节点 ($\lambda_1 < \lambda_2 < 0$)"),
        (np.array([[-0.35, -1.3], [1.3, -0.35]]), r"稳定焦点 ($\alpha < 0,\ \omega \neq 0$)"),
        (np.array([[0.0, -1.4], [1.4, 0.0]]), r"中心周期轨道 ($\lambda = \pm \mathrm{i}\omega$)"),
        (np.array([[0.65, 0.0], [0.0, -0.85]]), r"鞍点 ($\lambda_1 > 0 > \lambda_2$)"),
    ]

    angles = np.linspace(0, 2 * np.pi, 10, endpoint=False)
    inits_std = [np.array([1.55 * np.cos(a), 1.55 * np.sin(a)]) for a in angles]
    inits_saddle = [
        np.array([0.22, 1.6]), np.array([-0.22, 1.6]),
        np.array([0.22, -1.6]), np.array([-0.22, -1.6]),
        np.array([0.45, 1.5]), np.array([-0.45, -1.5]),
        np.array([0.0, 1.6]), np.array([0.0, -1.6]),
    ]

    ts = np.linspace(0, 2.8, frames)
    all_trajs = []
    for idx, (A, _) in enumerate(systems):
        inits = inits_saddle if idx == 3 else inits_std
        t_list = []
        for x0 in inits:
            pts = np.array([expm(A * t) @ x0 for t in ts])
            t_list.append(pts)
        all_trajs.append(t_list)

    gx, gy = np.meshgrid(np.linspace(-1.7, 1.7, 9), np.linspace(-1.7, 1.7, 9))
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 6.4), dpi=96)
    axes_flat = axes.ravel()

    line_groups, dot_groups = [], []
    for idx, (ax, (A, title)) in enumerate(zip(axes_flat, systems)):
        style_axes(ax, xlim=(-1.9, 1.9), ylim=(-1.9, 1.9), equal=True)
        ax.set_title(title, fontsize=10.2)
        u = A[0, 0] * gx + A[0, 1] * gy
        v = A[1, 0] * gx + A[1, 1] * gy
        mag = np.hypot(u, v) + 1e-6
        ax.quiver(gx, gy, u / mag, v / mag, color=PALETTE["grid"], scale=22, width=0.004, zorder=1)

        lgrp, dgrp = [], []
        for pts in all_trajs[idx]:
            ax.plot(pts[:, 0], pts[:, 1], color=PALETTE["bg_soft"], lw=1.0, zorder=2)
            ln, = ax.plot([], [], color=PALETTE["primary"], lw=1.45, alpha=0.85, zorder=3)
            dt, = ax.plot([], [], "o", color=PALETTE["deep"], ms=4.2, zorder=5)
            lgrp.append(ln)
            dgrp.append(dt)
        line_groups.append(lgrp)
        dot_groups.append(dgrp)

    def update(frame: int):
        artists = []
        tail = max(0, frame - 14)
        for i in range(4):
            for ln, dt, pts in zip(line_groups[i], dot_groups[i], all_trajs[i]):
                ln.set_data(pts[tail : frame + 1, 0], pts[tail : frame + 1, 1])
                dt.set_data([pts[frame, 0]], [pts[frame, 1]])
                artists.extend([ln, dt])
        return artists

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=frames, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"常系数线性微分方程组 $\dot{x} = Ax$ 四类相轨线流动演示")


# =============================================================================
# 第 8 章：广义逆 A+ 的双几何本质（最佳最小二乘 & 极小范数）
# =============================================================================

def anim_pseudoinverse_projection(*, frames: int = 46, fps: int = 15):
    """第 8 章动画：左图演示超定最小二乘正交投影，右图演示欠定极小范数解。"""
    apply_theme()
    # 左：A = [[2],[1]], b = [1, 2]^T，最优投影点在 R(A) 上
    a_col = np.array([2.0, 1.0])
    b_vec = np.array([0.8, 2.0])
    x_ls = float((a_col @ b_vec) / (a_col @ a_col))
    b_hat = x_ls * a_col

    # 右：欠定方程 x1 + 2*x2 = 3，A = [[1, 2]]，伪逆解 x* = A^+ b = [0.6, 1.2]^T
    x_mn = np.array([0.6, 1.2])
    null_dir = np.array([-2.0, 1.0]) / np.sqrt(5.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.1), dpi=100)

    # 左图：超定无解，残差最短 = 正交投影
    style_axes(ax1, xlim=(-0.5, 3.1), ylim=(-0.4, 2.5), equal=True)
    ax1.set_title(r"超定无解：最小二乘即正交投影 $AA^+b$")
    s_line = np.linspace(-0.2, 1.6, 50)
    ax1.plot(s_line * a_col[0], s_line * a_col[1], color=PALETTE["mid"], lw=2.0, label=r"列空间 $R(A)$")
    ax1.plot(b_vec[0], b_vec[1], "o", color=PALETTE["deep"], ms=7, zorder=6)
    ax1.text(b_vec[0] + 0.10, b_vec[1] + 0.06, r"$b$", color=PALETTE["deep"], fontsize=10.5, fontweight="bold")
    ax1.plot(b_hat[0], b_hat[1], "s", color=PALETTE["primary"], ms=6, alpha=0.55, zorder=4)
    ax1.text(b_hat[0] + 0.08, b_hat[1] - 0.22, r"$AA^+b$", color=PALETTE["primary"], fontsize=9.2)

    cur_pt1, = ax1.plot([], [], "o", color=PALETTE["primary"], ms=7.5, zorder=7)
    res_line, = ax1.plot([], [], color=PALETTE["deep"], ls="--", lw=1.8, zorder=5)
    txt1 = ax1.text(
        -0.38, 2.15, "", fontsize=8.8, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )
    ax1.legend(loc="lower right", fontsize=8.2)

    # 右图：欠定多解，伪逆解 = 距原点最近
    style_axes(ax2, xlim=(-1.4, 2.6), ylim=(-0.4, 2.6), equal=True)
    ax2.set_title(r"欠定多解：伪逆解 $x^* = A^+b$ 范数最小")
    t_line = np.linspace(-1.8, 1.8, 60)
    sol_pts = x_mn[:, None] + np.outer(null_dir, t_line)
    ax2.plot(sol_pts[0], sol_pts[1], color=PALETTE["mid"], lw=2.0, label=r"解流形 $Ax=b$")
    ax2.plot(x_mn[0], x_mn[1], "s", color=PALETTE["primary"], ms=6, alpha=0.55)
    ax2.text(x_mn[0] + 0.08, x_mn[1] + 0.14, r"$A^+b$", color=PALETTE["primary"], fontsize=9.5, fontweight="bold")
    th = np.linspace(0, 2 * np.pi, 120)
    r_min = np.linalg.norm(x_mn)
    ax2.plot(r_min * np.cos(th), r_min * np.sin(th), color=PALETTE["light"], ls=":", lw=1.1)

    cur_pt2, = ax2.plot([], [], "o", color=PALETTE["primary"], ms=7.5, zorder=7)
    norm_line, = ax2.plot([], [], color=PALETTE["deep"], ls="--", lw=1.8, zorder=5)
    txt2 = ax2.text(
        -1.3, 2.25, "", fontsize=8.8, color=PALETTE["deep"], fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg_tint"], edgecolor=PALETTE["light"]),
    )
    ax2.legend(loc="lower right", fontsize=8.2)

    # 扫描后回落并定格在唯一最优点
    u_scan = np.concatenate([
        np.linspace(-0.7, 0.7, 26),
        np.linspace(0.7, 0.0, 12),
        np.zeros(8),
    ])

    def update(frame: int):
        u = float(u_scan[frame])
        # 左图
        cand_b = (x_ls + u * 0.75) * a_col
        err = np.linalg.norm(b_vec - cand_b)
        cur_pt1.set_data([cand_b[0]], [cand_b[1]])
        res_line.set_data([b_vec[0], cand_b[0]], [b_vec[1], cand_b[1]])
        mark1 = "（正交极小）" if abs(u) < 1e-3 else ""
        txt1.set_text(rf"残差 $\|b - Ax\|_2 = {err:.3f}${mark1}")

        # 右图
        cand_x = x_mn + (u * 1.6) * null_dir
        nrm = np.linalg.norm(cand_x)
        cur_pt2.set_data([cand_x[0]], [cand_x[1]])
        norm_line.set_data([0.0, cand_x[0]], [0.0, cand_x[1]])
        mark2 = "（极小范数）" if abs(u) < 1e-3 else ""
        txt2.set_text(rf"模长 $\|x\|_2 = {nrm:.3f}${mark2}")
        return [cur_pt1, res_line, txt1, cur_pt2, norm_line, txt2]

    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=len(u_scan), interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"Moore–Penrose 伪逆 $A^+$ 双重几何最优性演示")


# =============================================================================
# 第 9 章：Kronecker 积 A ⊗ B 逐块缩放平铺动画
# =============================================================================

def anim_kronecker_tiling(
    A: np.ndarray | None = None,
    B: np.ndarray | None = None,
    *,
    fps: int = 3,
):
    """第 9 章动画：Kronecker 积 A ⊗ B 按元素 a_ij 逐块缩放平铺 B 的过程。"""
    apply_theme()
    if A is None:
        A = np.array([[2, -1], [1, 3]], dtype=float)
    if B is None:
        B = np.array([[1, 2], [0, 1]], dtype=float)
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    m, n = A.shape
    p, q = B.shape
    K = np.kron(A, B)
    vmax = float(np.max(np.abs(K))) + 1e-9

    fig = plt.figure(figsize=(9.2, 3.8), dpi=100)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 1.85], wspace=0.28)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_k = fig.add_subplot(gs[0, 2])

    for ax, M, title in [(ax_a, A, r"矩阵 $A$"), (ax_b, B, r"矩阵 $B$")]:
        ax.imshow(M, cmap=INK_DIVERGING_CMAP, vmin=-vmax, vmax=vmax)
        ax.set_title(title)
        ax.set_xticks([])
        ax.set_yticks([])
        for r in range(M.shape[0]):
            for c in range(M.shape[1]):
                val = M[r, c]
                tc = PALETTE["white"] if val > vmax * 0.52 else PALETTE["deep"]
                ax.text(c, r, f"{val:g}", ha="center", va="center", fontsize=11, fontweight="bold", color=tc)

    highlight_a = Rectangle((-0.5, -0.5), 1, 1, fill=False, edgecolor=PALETTE["deep"], lw=2.6, zorder=6)
    ax_a.add_patch(highlight_a)

    ax_k.set_title(r"$A \otimes B$（逐块填入 $a_{ij}B$）")
    ax_k.set_xticks([])
    ax_k.set_yticks([])
    display_k = np.full_like(K, np.nan)
    im_k = ax_k.imshow(np.zeros_like(K), cmap=INK_DIVERGING_CMAP, vmin=-vmax, vmax=vmax)

    # 分块分割线
    for r in range(1, m):
        ax_k.axhline(r * p - 0.5, color=PALETTE["deep"], lw=1.6)
    for c in range(1, n):
        ax_k.axvline(c * q - 0.5, color=PALETTE["deep"], lw=1.6)

    highlight_k = Rectangle((-0.5, -0.5), q, p, fill=False, edgecolor=PALETTE["deep"], lw=2.8, zorder=6)
    ax_k.add_patch(highlight_k)

    k_texts = [
        [ax_k.text(c, r, "", ha="center", va="center", fontsize=10, fontweight="bold") for c in range(n * q)]
        for r in range(m * p)
    ]
    note_txt = fig.suptitle("", fontsize=10.5, color=PALETTE["deep"], fontweight="bold", y=0.98)

    order = [(i, j) for i in range(m) for j in range(n)]
    total_frames = len(order) + 3

    def update(frame: int):
        step = min(frame, len(order) - 1)
        cur_i, cur_j = order[step]
        highlight_a.set_xy((cur_j - 0.5, cur_i - 0.5))
        highlight_k.set_xy((cur_j * q - 0.5, cur_i * p - 0.5))

        mat_show = np.zeros_like(K)
        for idx_s in range(step + 1):
            ii, jj = order[idx_s]
            blk = A[ii, jj] * B
            mat_show[ii * p : (ii + 1) * p, jj * q : (jj + 1) * q] = blk
            for dr in range(p):
                for dc in range(q):
                    val = blk[dr, dc]
                    rr, cc = ii * p + dr, jj * q + dc
                    tc = PALETTE["white"] if val > vmax * 0.52 else PALETTE["deep"]
                    k_texts[rr][cc].set_text(f"{val:g}")
                    k_texts[rr][cc].set_color(tc)

        for idx_s in range(step + 1, len(order)):
            ii, jj = order[idx_s]
            for dr in range(p):
                for dc in range(q):
                    k_texts[ii * p + dr][jj * q + dc].set_text("")

        im_k.set_data(mat_show)
        if frame < len(order):
            note_txt.set_text(rf"填入第 ({cur_i+1}, {cur_j+1}) 块：$a_{{{cur_i+1}{cur_j+1}}} B = ({A[cur_i,cur_j]:g}) B$")
        else:
            note_txt.set_text(r"$A \otimes B$ 全部填充完成")
        return [im_k, highlight_a, highlight_k, note_txt] + [t for row in k_texts for t in row]

    fig.subplots_adjust(top=0.82, bottom=0.06, left=0.04, right=0.96)
    anim = FuncAnimation(fig, update, frames=total_frames, interval=1000 / fps, blit=False)
    return render_jshtml(anim, fps=fps, title=r"Kronecker 积 $A \otimes B$ 分块缩放平铺演示")
