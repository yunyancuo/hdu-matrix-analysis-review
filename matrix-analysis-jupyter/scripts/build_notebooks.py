"""将 13 篇《矩阵分析》Markdown 笔记重构为静谧墨蓝互动 Jupyter Notebook。

核心能力：
1. 完整保留原始笔记全部数学定义、定理、推导、例题、速查表、模拟卷与真题详解；
2. 彻底清除彩色原生 Emoji、冗余工具宣传小字与裸露 Mermaid 源码，替换为高清墨蓝导图；
3. 按知识点自然拆分 Markdown 单元，并在对应小节下方穿插嵌入动态演示动画、
   ipywidgets 实时滑块实验与 Python 符号/数值验算代码单元。
"""

from __future__ import annotations

import re
from pathlib import Path
import nbformat as nbf

OUT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = OUT_DIR.parent


# ---------------------------------------------------------------------------
# 一、Markdown 洁净排版引擎（严守单一墨蓝极简学术风，无彩色 Emoji）
# ---------------------------------------------------------------------------

def clean_markdown(text: str, filename: str) -> str:
    """净化原始 Markdown：去除彩色 Emoji、冗余工具小字、转换内部链接并替换 Mermaid。"""
    text = text.replace("\r\n", "\n")

    # 1. 第 00 章头部冗余工具宣传语与使用提示精简
    if filename.startswith("01_"):
        text = text.replace("(-5, 4, 4)^{\\mathrm{T}}", "(-5, 4, 6)^{\\mathrm{T}}")
        text = text.replace("(-5,4,4)^{\\mathrm{T}}", "(-5,4,6)^{\\mathrm{T}}")
    if filename.startswith("00_"):
        text = re.sub(
            r"> \*\*适用工具\*\*：[^\n]*\n?", "", text
        )
        text = re.sub(
            r"> \*\*编写方法论\*\*：[^\n]*\n?", "", text
        )
        text = re.sub(
            r"> 使用提示：[^\n]*\n\n?", "", text
        )
        # 去掉总目录表里无法在 Jupyter 渲染的复选框列
        text = text.replace(
            "| 进度 | 章节笔记 | 教材页码 | 考试权重 | 一句话核心主旨 | 高频必考大题 |",
            "| 章节笔记 | 教材页码 | 考试权重 | 一句话核心主旨 | 高频必考大题 |",
        )
        text = text.replace(
            "| :---: | :--- | :---: | :---: | :--- | :--- |",
            "| :--- | :---: | :---: | :--- | :--- |",
        )
        text = re.sub(r"^\|\s*-\s*\[\s*\]\s*\|", "|", text, flags=re.M)

    # 2. 替换 Mermaid 代码块为高清静谧墨蓝知识导图
    ch_prefix = filename[:2]
    if ch_prefix.isdigit() and int(ch_prefix) <= 9:
        img_md = f"![本章知识结构全景图](./assets/maps/ch{ch_prefix}.png)"
        text = re.sub(r"```mermaid[\s\S]*?```", img_md, text)

    # 3. 内部 .md 链接统一转换为 .ipynb 链接
    text = re.sub(r"\]\(\./([^)]+?)\.md(#[^)]*)?\)", r"](./\1.ipynb\2)", text)

    # 4. 语义化清除彩色原生 Emoji（保护全部数学与排版符号）
    replacements = [
        ("#### 💡 白话直觉", "#### 直观理解"),
        ("#### 💡 ", "#### "),
        ("#### 📐 ", "#### "),
        ("#### 🛠️ ", "#### "),
        ("#### 📝 ", "#### "),
        ("#### ⚠️ ", "#### "),
        ("#### 🔥 ", "#### "),
        ("<summary>👉 点击查看参考详解</summary>", "<summary>展开参考详解</summary>"),
        ("<summary>👉 ", "<summary>"),
        ("👉 ", ""),
        ("👉", ""),
        ("🔴 绝对必考大题！", "（绝对必考大题）"),
        ("🔴 绝对必考！", "（绝对必考）"),
        ("🔴 必考大题！", "（必考大题）"),
        ("🔴 必考大题", "（必考大题）"),
        ("🔴 必考工具", "（必考工具）"),
        ("🔴 高频必考", "高频必考"),
        ("🔴 必考（定义与基础证明）", "（必考：定义与基础证明）"),
        ("🔴 必考！", "（必考）"),
        ("🔴 必考", "（必考）"),
        ("🔴 绝对核心", "绝对核心"),
        ("🔴 核心基础", "核心基础"),
        ("🔴 核心", "（核心）"),
        ("🔴 高频重点", "高频重点"),
        ("🔴 高频计算", "（高频计算）"),
        ("🔴 高频考点", "（高频考点）"),
        ("🔴 高频", "（高频）"),
        ("🔴 证明必背！", "（证明必背）"),
        ("🟡 求导核心", "求导核心"),
        ("🟡 中频应用", "中频应用"),
        ("🟡 中频考点", "（中频考点）"),
        ("🟡 证明高频", "（证明高频）"),
        ("🟢 延伸重点", "延伸重点"),
        ("🟢 了解/考前可略", "（了解 / 考前可略）"),
        ("🟢 选学/进阶", "（选学 / 进阶）"),
        ("🟢 选学/机器学习常考", "（选学 / 进阶）"),
        ("🔥🔥 压轴必刷", "压轴必刷"),
        ("🔥 考前必刷", "考前必刷"),
        ("🔥 考前模考", "考前模考"),
        ("🔥 **", "**"),
        ("🔥 ", ""),
        ("🔥", ""),
        ("🌟 **", "**"),
        ("🌟 ", ""),
        ("🌟", ""),
        ("🏆 ", ""),
        ("🎯 ", ""),
        ("📘", ""),
        ("📝 ", ""),
        ("🧭 ", ""),
        ("⚡ ", ""),
        ("🚨 ", ""),
        ("💡 **", "**"),
        ("💡 ", ""),
        ("🛠️ ", ""),
        ("📐 ", ""),
        ("（⚠️ ", "（注意："),
        ("| ⚠️ ", "| "),
        ("⚠️ ", "注意："),
        ("⚠️", "注意："),
        ("**❌ 错**", "**错**"),
        ("**✅ 对**", "**对**"),
        ("- ✅ **", "- **"),
        ("- ❌ **", "- **"),
        ("✅ **", "**"),
        ("❌ ", ""),
        ("✅ ", ""),
        ("✅", "是"),
        ("❌", "否"),
        ("★首选", "（首选）"),
        ("★最常用", "（最常用）"),
        ("\ufe0f", ""),
        ("🔴 ", ""),
        ("🔴", ""),
        ("🟡 ", ""),
        ("🟡", ""),
        ("🟢 ", ""),
        ("🟢", ""),
    ]
    for old, new in replacements:
        text = text.replace(old, new)

    # 5. 修复偶发多余空格与括号
    text = re.sub(r"^(#{1,4})\s+", r"\1 ", text, flags=re.M)
    text = text.replace("（（", "（").replace("））", "）")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def split_markdown_sections(text: str) -> list[str]:
    """按水平分隔线 `---` 与二级标题将长篇笔记优雅拆分为节奏合理的 Markdown 单元格。"""
    raw_blocks = re.split(r"\n---\n", text)
    chunks: list[str] = []
    for blk in raw_blocks:
        blk = blk.strip()
        if not blk:
            continue
        # 若块内有多个 ### § 节，进一步按节切分以便精准穿插演示动画
        sub = re.split(r"(?=\n### §)", blk)
        for s in sub:
            s = s.strip()
            if s:
                chunks.append(s)
    return chunks


# ---------------------------------------------------------------------------
# 二、各章节穿插代码单元定义（初始化 + 动画 + 滑块交互 + Python 验算）
# ---------------------------------------------------------------------------

INIT_CODE = """import numpy as np
import sympy as sp
from scipy import linalg
import matrix_viz as mv

mv.apply_theme()
mv.notebook_css()
"""

# 映射规则：key 为章节前缀 ("00".."12")，value 为列表 [(匹配锚点子串或 None=文末, [code_or_md_specs])]
# 每个 spec 为 ("md", text) 或 ("code", code_str)
CHAPTER_INJECTIONS: dict[str, list[tuple[str | None, list[tuple[str, str]]]]] = {
    "00": [
        (
            None,
            [
                ("md", "### 环境与可视化模块自检\n\n运行下方单元格，确认数值计算、符号推理与静谧墨蓝动画模块工作正常。"),
                (
                    "code",
                    """import sys
import numpy as np
import scipy
import sympy as sp
import matplotlib
import ipywidgets
import matrix_viz as mv

print(f"Python     : {sys.version.split()[0]}")
print(f"NumPy      : {np.__version__}")
print(f"SciPy      : {scipy.__version__}")
print(f"SymPy      : {sp.__version__}")
print(f"Matplotlib : {matplotlib.__version__}")
print(f"ipywidgets : {ipywidgets.__version__}")
print("matrix_viz : 已加载（静谧墨蓝单一色系主题）")
""",
                ),
            ],
        ),
    ],
    "01": [
        (
            "### §1.4 – §1.7",
            [
                ("md", "#### 动态演示：奇异变换与秩-零度定理"),
                (
                    "code",
                    """# 动画演示：秩为 1 的变换将二维平面压扁到一维值域 R(A)，核空间 N(A) 坍缩至原点
import matrix_viz as mv

mv.anim_kernel_range()
""",
                ),
                ("md", "#### 代码验算：例 1.2.5 泰勒基过渡矩阵与例 1.5.2 核空间坐标还原"),
                (
                    "code",
                    """# 1. 例 1.5.2：先求 Ax = 0 的坐标解，再乘基矩阵还原为原空间向量
import sympy as sp

alpha = sp.Matrix([[-1, 1, 0], [1, 0, 1], [1, -1, 1]])  # 列为旧基 alpha_1, alpha_2, alpha_3
A_map = sp.Matrix([[1, 1, -1], [0, 1, 2]])
coord_null = A_map.nullspace()[0]
real_null = alpha * coord_null
print("坐标空间 N(A) 基向量:", list(coord_null))
print("还原后的原空间核基向量:", list(real_null))

# 2. 习题 1-15：已知 alpha 基下矩阵 A，求自然基下矩阵 B = Q A Q^{-1}
Q = alpha
A_ex = sp.Matrix([[1, 0, -1], [1, 1, 0], [-1, 2, 3]])
B_ex = Q * A_ex * Q.inv()
print("\\n自然基下矩阵 B = Q A Q^{-1}:")
sp.pprint(B_ex)
print("验算迹相等: tr(A) =", A_ex.trace(), ", tr(B) =", B_ex.trace())
""",
                ),
            ],
        ),
        (
            "### §1.8 – §1.10",
            [
                ("md", "#### 动态演示：线性变换网格形变与特征向量不变方向"),
                (
                    "code",
                    """# 修改下方 2×2 矩阵 A 可观察不同线性变换的网格形变与特征方向
import numpy as np
import matrix_viz as mv

A_demo = np.array([[1.6, 0.7], [0.5, 1.2]])
mv.anim_linear_transform(A_demo)
""",
                ),
                ("md", "#### 交互实验：实时拖动矩阵元素观察特征向量与行列式"),
                (
                    "code",
                    """# 在 JupyterLab 中拖动四个元素滑块，实时观察单位圆像、特征值与特征方向
import matrix_viz as mv

mv.interactive_linear_transform()
""",
                ),
            ],
        ),
    ],
    "02": [
        (
            "### §2.3",
            [
                ("md", "#### 动态演示：对角阵与 2 阶 Jordan 块的幂次剪切对比"),
                (
                    "code",
                    """# 对比 D^k 与 J_2^k：尽管谱半径同为 0.85 < 1，Jordan 块因缺少特征方向先出现剪切瞬态增长
import matrix_viz as mv

mv.anim_jordan_vs_diag(lam=0.85)
""",
                ),
                ("md", "#### 交互实验：调节特征值与幂次观察 Jordan 块范数演化"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_jordan_power()
""",
                ),
                ("md", "#### 符号验算：精确计算 Jordan 标准形 $J$ 与相似变换矩阵 $P$"),
                (
                    "code",
                    """# 使用 SymPy 精确求解 Jordan 标准形并验证 P^{-1} A P = J
import sympy as sp

A = sp.Matrix([
    [1,  2, 0],
    [0,  2, 0],
    [-2, -2, 1],
])
P, J = A.jordan_form()
print("Jordan 标准形 J =")
sp.pprint(J)
print("\\n相似变换矩阵 P =")
sp.pprint(P)
print("\\n验证 P^{-1} A P == J:", P.inv() * A * P == J)
""",
                ),
            ],
        ),
    ],
    "03": [
        (
            "### §3.2",
            [
                ("md", "#### 动态演示：Gram–Schmidt 标准正交化“扳直”过程"),
                (
                    "code",
                    """import matrix_viz as mv

mv.anim_gram_schmidt()
""",
                ),
            ],
        ),
        (
            "### §3.11",
            [
                ("md", "#### 动态演示：Hermite / 实对称矩阵的 Rayleigh 商极值扫描"),
                (
                    "code",
                    """import numpy as np
import matrix_viz as mv

A_sym = np.array([[2.6, 0.9], [0.9, 1.4]])
mv.anim_rayleigh_quotient(A_sym)
""",
                ),
                ("md", "#### 交互实验：实时调节对称矩阵与单位向量角度"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_rayleigh()
""",
                ),
                ("md", "#### 代码验算：Hermite 矩阵酉对角化与正交投影矩阵验证"),
                (
                    "code",
                    """# 构造复 Hermite 矩阵（模拟卷填空第 3 题）验证特征值全实与酉对角化
import numpy as np
from scipy import linalg

H = np.array([[2, 1 + 1j], [1 - 1j, 3]], dtype=complex)
eigvals, U = linalg.eigh(H)
print("是否 Hermite 矩阵:", np.allclose(H, H.conj().T))
print("特征值（必为实数）:", np.round(eigvals, 6))
print("验证 U^H U = E:", np.allclose(U.conj().T @ U, np.eye(2)))
print("验证 U^H H U = diag(lambda):", np.allclose(U.conj().T @ H @ U, np.diag(eigvals)))

# 验证正交投影矩阵 P_S = U_1 U_1^H 满足 P^2 = P 且 P^H = P
u1 = U[:, [0]]
P_proj = u1 @ u1.conj().T
print("投影阵幂等且 Hermite:", np.allclose(P_proj @ P_proj, P_proj) and np.allclose(P_proj.conj().T, P_proj))
""",
                ),
            ],
        ),
    ],
    "04": [
        (
            "### §4.3",
            [
                ("md", "#### 动态演示：奇异值分解 SVD 三步几何分解（旋转 → 伸缩 → 旋转）"),
                (
                    "code",
                    """# 修改 A 可观察任意 2×2 矩阵的 SVD 三步几何动作
import numpy as np
import matrix_viz as mv

A_svd = np.array([[1.65, 0.85], [0.45, 1.35]])
mv.anim_svd_geometry(A_svd)
""",
                ),
                ("md", "#### 交互实验：截断 SVD 低秩逼近与奇异值能量集中"),
                (
                    "code",
                    """# 拖动截断秩 k，观察前几个主奇异值如何捕获绝大部分矩阵能量
import matrix_viz as mv

mv.interactive_svd_compress()
""",
                ),
            ],
        ),
        (
            "### §4.5",
            [
                ("md", "#### 代码验算：一套脚本校验满秩分解、QR、SVD、极分解与谱分解"),
                (
                    "code",
                    """import numpy as np
import sympy as sp
from scipy import linalg

# 1. 满秩分解 A = B C（SymPy 精确行最简）
A_fr = sp.Matrix([[1, 1, 0], [1, 0, 1], [2, 1, 1]])
rref_mat, pivots = A_fr.rref()
B = A_fr[:, list(pivots)]
C = rref_mat[:len(pivots), :]
print("满秩分解验证 B * C == A:", B * C == A_fr)

# 2. 正线上三角 QR 分解（确保 R 主对角元全正）
A_qr = np.array([[1.0, 1.0], [1.0, 0.0], [0.0, 1.0]])
Q, R = linalg.qr(A_qr, mode="economic")
signs = np.sign(np.diag(R))
Q, R = Q * signs, (signs[:, None]) * R
print("QR 分解验证 Q R == A:", np.allclose(Q @ R, A_qr), "  R 对角元:", np.round(np.diag(R), 4))

# 3. 正规矩阵谱分解 A = sum(lambda_j G_j) 验证
A_sp = np.array([[3.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 3.0]])
w, V = linalg.eigh(A_sp)
Gs = [np.outer(V[:, i], V[:, i].conj()) for i in range(len(w))]
print("谱分解完备性 sum(G_j) == E:", np.allclose(sum(Gs), np.eye(3)))
print("谱分解重构 sum(lambda_j G_j) == A:", np.allclose(sum(wi * Gi for wi, Gi in zip(w, Gs)), A_sp))
""",
                ),
            ],
        ),
    ],
    "05": [
        (
            "### §5.1",
            [
                ("md", "#### 动态演示：$L_p$ 范数单位球连续形变"),
                (
                    "code",
                    """import matrix_viz as mv

mv.anim_lp_unit_balls()
""",
                ),
                ("md", "#### 交互实验：调节指数 $p$ 与向量坐标观察范数变化"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_lp_norm()
""",
                ),
            ],
        ),
        (
            "### §5.4 – §5.5",
            [
                ("md", "#### 动态演示：谱半径 $\\rho(A)$ 决定矩阵序列 $A^k$ 敛散性"),
                (
                    "code",
                    """# 同屏对比 ρ(A)<1、ρ(A)=1(含2阶Jordan块发散)、ρ(A)>1 三种状态
import matrix_viz as mv

mv.anim_spectral_radius_convergence()
""",
                ),
                ("md", "#### 代码验算：算子范数、Frobenius 范数与谱半径不等式"),
                (
                    "code",
                    """import numpy as np
from scipy import linalg

A = np.array([[1.0, -2.0, 0.0], [3.0, 0.0, -1.0]])
print(f"列和范数 ||A||_1   = {linalg.norm(A, 1):.4f}")
print(f"行和范数 ||A||_inf = {linalg.norm(A, np.inf):.4f}")
print(f"谱范数   ||A||_2   = {linalg.norm(A, 2):.4f}")
print(f"F-范数   ||A||_F   = {linalg.norm(A, 'fro'):.4f}")

# 方阵谱半径恒不超过任意相容范数
M = np.array([[0.4, 0.7], [-0.2, 0.5]])
rho = np.max(np.abs(linalg.eigvals(M)))
print(f"\\n谱半径 ρ(M) = {rho:.4f} <= ||M||_2 = {linalg.norm(M, 2):.4f} <= ||M||_F = {linalg.norm(M, 'fro'):.4f}")
""",
                ),
            ],
        ),
    ],
    "06": [
        (
            "### §6.4",
            [
                ("md", "#### 动态演示：矩阵指数 $e^{At}$ 泰勒级数部分和逐项逼近"),
                (
                    "code",
                    """import numpy as np
import matrix_viz as mv

A_exp = np.array([[-0.35, -1.55], [1.55, -0.35]])
mv.anim_matrix_exp_taylor(A_exp)
""",
                ),
                ("md", "#### 交互实验：调节展开阶数 $N$ 与时刻 $T$ 对比截断误差"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_matrix_exp()
""",
                ),
                ("md", "#### 符号与数值验算：最小多项式法求 $e^{At}$ 并与 `expm` 交叉核对"),
                (
                    "code",
                    """# 模拟卷第 5 题矩阵：A 特征值为 3（二重），最小多项式 (x-3)^2
import numpy as np
import sympy as sp
from scipy import linalg

t = sp.symbols("t", real=True)
A_sym = sp.Matrix([[2, 1], [-1, 4]])
E2 = sp.eye(2)
# 多项式表示：e^{At} = e^{3t} E + t e^{3t} (A - 3E)
exp_At_poly = sp.exp(3 * t) * E2 + t * sp.exp(3 * t) * (A_sym - 3 * E2)
print("最小多项式法解析解 e^{At} =")
sp.pprint(sp.simplify(exp_At_poly))

# 在 t = 0.5 处与 SciPy 数值 Padé 逼近对比
val_poly = np.array(exp_At_poly.subs(t, 0.5).evalf(), dtype=float)
val_scipy = linalg.expm(np.array([[2.0, 1.0], [-1.0, 4.0]]) * 0.5)
print("\\n与 scipy.linalg.expm 最大绝对误差:", np.max(np.abs(val_poly - val_scipy)))
""",
                ),
            ],
        ),
    ],
    "07": [
        (
            "### §7.3 – §7.4",
            [
                ("md", "#### 动态演示：常系数微分方程组 $\\dot{x} = Ax$ 四类典型相轨线"),
                (
                    "code",
                    """import matrix_viz as mv

mv.anim_ode_phase_portrait()
""",
                ),
                ("md", "#### 交互实验：拖动特征值实部与虚部切换相平面流态"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_ode_system()
""",
                ),
                ("md", "#### 符号验算：用常数变易公式精确求解非齐次线性微分方程组"),
                (
                    "code",
                    """import sympy as sp

t, tau = sp.symbols("t tau", real=True)
A = sp.Matrix([[2, 1], [-1, 4]])
x0 = sp.Matrix([1, 0])
f_tau = sp.Matrix([0, sp.exp(3 * tau)])

exp_At = (A * t).exp()
exp_A_diff = (A * (t - tau)).exp()
x_sol = sp.simplify(exp_At * x0 + sp.integrate(exp_A_diff * f_tau, (tau, 0, t)))

print("唯一解 x(t) =")
sp.pprint(x_sol)

# 直接代回原微分方程验算 dx/dt == A x + f(t)
lhs = sp.diff(x_sol, t)
rhs = sp.simplify(A * x_sol + f_tau.subs(tau, t))
print("\\n代回方程验证 dx/dt == A x + f(t):", sp.simplify(lhs - rhs) == sp.zeros(2, 1))
print("初值验证 x(0) == x0:", x_sol.subs(t, 0) == x0)
""",
                ),
            ],
        ),
    ],
    "08": [
        (
            "### §8.3",
            [
                ("md", "#### 动态演示：伪逆 $A^+$ 的双重几何最优性（正交投影与极小范数）"),
                (
                    "code",
                    """import matrix_viz as mv

mv.anim_pseudoinverse_projection()
""",
                ),
                ("md", "#### 交互实验：基于伪逆 $x^* = A^+b$ 的多项式最小二乘拟合"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_least_squares()
""",
                ),
                ("md", "#### 符号验算：满秩分解公式求精确伪逆 $A^+$ 并校验 Penrose 四方程"),
                (
                    "code",
                    """# 模拟卷第 6 题矩阵 A 与右端向量 b
import sympy as sp

A = sp.Matrix([[1, 1, 0], [1, 0, 1], [2, 1, 1]])
b = sp.Matrix([1, 2, 0])

rref_mat, piv = A.rref()
B = A[:, list(piv)]
C = rref_mat[:len(piv), :]
A_plus = sp.simplify(C.H * (C * C.H).inv() * (B.H * B).inv() * B.H)

print("Moore-Penrose 伪逆 A^+ =")
sp.pprint(A_plus)
print("\\n验证 Penrose 四大方程:")
print("  (1) A A^+ A == A      :", A * A_plus * A == A)
print("  (2) A^+ A A^+ == A^+  :", A_plus * A * A_plus == A_plus)
print("  (3) (A A^+)^H == A A^+:", (A * A_plus).H == A * A_plus)
print("  (4) (A^+ A)^H == A^+ A:", (A_plus * A).H == A_plus * A)
print("\\n唯一最佳最小二乘解 x* = A^+ b =", list(A_plus * b))
""",
                ),
            ],
        ),
    ],
    "09": [
        (
            "### §9.1",
            [
                ("md", "#### 动态演示：Kronecker 积 $A \\otimes B$ 逐块缩放平铺过程"),
                (
                    "code",
                    """import numpy as np
import matrix_viz as mv

A_k = np.array([[2, -1], [1, 3]])
B_k = np.array([[1, 2], [0, 1]])
mv.anim_kronecker_tiling(A_k, B_k)
""",
                ),
            ],
        ),
        (
            "### §9.4 – §9.5",
            [
                ("md", "#### 交互实验：调节矩阵偏移观察 Sylvester 方程奇异临界点"),
                (
                    "code",
                    """import matrix_viz as mv

mv.interactive_kronecker()
""",
                ),
                ("md", "#### 代码验算：列展开公式 $\\mathrm{cs}(ABC) = (C^{\\mathrm{T}} \\otimes A)\\,\\mathrm{cs}(B)$ 与 Sylvester 方程"),
                (
                    "code",
                    """import numpy as np
from scipy import linalg

rng = np.random.default_rng(7)
A = rng.integers(-3, 4, size=(2, 2)).astype(float)
B = rng.integers(-3, 4, size=(2, 3)).astype(float)
C = rng.integers(-3, 4, size=(3, 2)).astype(float)

# 列展开（Fortran 顺序按列拉直）
cs = lambda M: M.reshape(-1, order="F")
lhs = cs(A @ B @ C)
rhs = np.kron(C.T, A) @ cs(B)
print("验证 cs(ABC) == (C^T ⊗ A) cs(B):", np.allclose(lhs, rhs))

# 求解 Sylvester 方程 A_s X + X B_s = C_s
A_s = np.array([[2.0, 1.0], [0.0, 3.0]])
B_s = np.array([[1.0, 0.0], [0.0, 4.0]])
C_s = np.array([[5.0, 2.0], [1.0, 7.0]])
X_scipy = linalg.solve_sylvester(A_s, B_s, C_s)
# 用列展开等价线性方程组求解对比
coef = np.kron(np.eye(2), A_s) + np.kron(B_s.T, np.eye(2))
X_vec = linalg.solve(coef, cs(C_s)).reshape((2, 2), order="F")
print("验证列展开解与 solve_sylvester 一致:", np.allclose(X_scipy, X_vec))
print("残差 ||A X + X B - C||_F =", linalg.norm(A_s @ X_vec + X_vec @ B_s - C_s, "fro"))
""",
                ),
            ],
        ),
    ],
    "10": [
        (
            None,
            [
                ("md", "## 六、考场高频矩阵性质一键体检工具\n\n输入任意复/实方阵，一键核验正规性、Hermite 性、正定性、幂等性、特征值、谱半径、条件数与常用范数。"),
                (
                    "code",
                    """import numpy as np
from scipy import linalg

def inspect_matrix(A: np.ndarray) -> None:
    \"\"\"快速检验常见特殊矩阵结构与谱参数。\"\"\"
    A = np.asarray(A, dtype=complex)
    n, m = A.shape
    print(f"形状: {n}×{m}   秩: {np.linalg.matrix_rank(A)}")
    print(f"||A||_1 = {linalg.norm(A, 1):.4f}   ||A||_2 = {linalg.norm(A, 2):.4f}   ||A||_inf = {linalg.norm(A, np.inf):.4f}   ||A||_F = {linalg.norm(A, 'fro'):.4f}")
    if n == m:
        eigs = linalg.eigvals(A)
        print("特征值:", np.round(eigs, 4))
        print(f"谱半径 ρ(A) = {np.max(np.abs(eigs)):.4f}   迹 = {np.trace(A):.4f}   行列式 = {linalg.det(A):.4f}")
        is_herm = np.allclose(A, A.conj().T)
        is_norm = np.allclose(A.conj().T @ A, A @ A.conj().T)
        is_unit = np.allclose(A.conj().T @ A, np.eye(n))
        is_idem = np.allclose(A @ A, A)
        is_pd = is_herm and bool(np.all(linalg.eigvalsh(A) > 1e-10))
        print(f"Hermite={is_herm} | 正规={is_norm} | 酉阵={is_unit} | 幂等={is_idem} | 正定={is_pd}")

inspect_matrix(np.array([[3, -1, 0], [-1, 2, -1], [0, -1, 3]]))
""",
                ),
            ],
        ),
    ],
    "11": [
        (
            None,
            [
                ("md", "## 五、模拟卷 6 道计算大题 Python 精确验算\n\n运行下方单元格，一键复核全卷计算大题结果。"),
                (
                    "code",
                    """import numpy as np
import sympy as sp

# 第 1 题：Jordan 标准形与变换矩阵 P
A1 = sp.Matrix([[1, 2, 0], [0, 2, 0], [-2, -2, 1]])
P1 = sp.Matrix([[2, 0, -1], [1, 0, 0], [-6, 2, 0]])
J1 = sp.Matrix([[2, 0, 0], [0, 1, 1], [0, 0, 1]])
print("[第 1 题] P1^{-1} A1 P1 == J1:", P1.inv() * A1 * P1 == J1)

# 第 2 题：谱分解 A2 = G1 + 3 G2 + 4 G3
A2 = sp.Matrix([[3, -1, 0], [-1, 2, -1], [0, -1, 3]])
G1 = sp.Rational(1, 6) * sp.Matrix([[1, 2, 1], [2, 4, 2], [1, 2, 1]])
G2 = sp.Rational(1, 2) * sp.Matrix([[1, 0, -1], [0, 0, 0], [-1, 0, 1]])
G3 = sp.Rational(1, 3) * sp.Matrix([[1, -1, 1], [-1, 1, -1], [1, -1, 1]])
print("[第 2 题] 谱分解与完备性:", (G1 + G2 + G3 == sp.eye(3)) and (G1 + 3 * G2 + 4 * G3 == A2))

# 第 3 题：完全 SVD
A3 = np.array([[1.0, 0.0, 1.0], [0.0, 1.0, 0.0]])
U3 = np.eye(2)
S3 = np.array([[np.sqrt(2), 0.0, 0.0], [0.0, 1.0, 0.0]])
V3 = np.array([[1 / np.sqrt(2), 0.0, 1 / np.sqrt(2)], [0.0, 1.0, 0.0], [1 / np.sqrt(2), 0.0, -1 / np.sqrt(2)]])
print("[第 3 题] 完全 SVD 重构:", np.allclose(U3 @ S3 @ V3.T, A3) and np.allclose(V3.T @ V3, np.eye(3)))

# 第 4 题：矩阵幂级数 Jordan 结构验证
A4 = sp.Matrix([[-2, 1, -1], [0, 1, 0], [1, 1, 0]])
_, J4 = A4.jordan_form()
print("[第 4 题] Jordan 块特征值结构:", [J4[i, i] for i in range(3)], "超对角元:", [J4[0, 1], J4[1, 2]])

# 第 5 题：非齐次微分方程组唯一解验证
t = sp.symbols("t")
A5 = sp.Matrix([[2, 1], [-1, 4]])
x5 = sp.exp(3 * t) * sp.Matrix([1 - t + t**2 / 2, t**2 / 2])
f5 = sp.Matrix([0, sp.exp(3 * t)])
print("[第 5 题] 微分方程解精确成立:", sp.simplify(sp.diff(x5, t) - (A5 * x5 + f5)) == sp.zeros(2, 1))

# 第 6 题：伪逆与唯一最佳最小二乘解
A6 = sp.Matrix([[1, 1, 0], [1, 0, 1], [2, 1, 1]])
b6 = sp.Matrix([1, 2, 0])
A6_plus = sp.Rational(1, 9) * sp.Matrix([[1, 1, 2], [5, -4, 1], [-4, 5, 1]])
x6 = A6_plus * b6
print("[第 6 题] 伪逆与最优解匹配 numpy.pinv:", np.allclose(np.array(A6_plus, dtype=float), np.linalg.pinv(np.array(A6, dtype=float))), "  x* =", list(x6))
""",
                ),
            ],
        ),
    ],
    "12": [
        (
            None,
            [
                ("md", "## 五、本校历年真题核心大题 Python 精确验算\n\n核对 2022 A、2019 B、2019 A 与 2018 A 核心代表真题。"),
                (
                    "code",
                    """import sympy as sp

# 1. 2022 A 第 9 题：sum_{k=1}^infty k A^{k-1} = (E - A)^{-2}
A_2022 = sp.Matrix([[sp.Rational(9, 10), 1], [0, sp.Rational(8, 10)]])
S_2022 = (sp.eye(2) - A_2022).inv() ** 2
print("[2022 A 第 9 题] 幂级数和 =")
sp.pprint(S_2022)

# 2. 2018 A 第 2 题：最小多项式 (lambda-1)^2 与微分方程解
t = sp.symbols("t")
A_2018 = sp.Matrix([[5, 0, 8], [3, 1, 6], [-2, 0, -3]])
print("\\n[2018 A 第 2 题] (A-E)^2 == 0:", (A_2018 - sp.eye(3)) ** 2 == sp.zeros(3))
x_2018 = sp.simplify((A_2018 * t).exp() * sp.Matrix([1, 1, 1]))
print("[2018 A 第 2 题] 解 x(t) =", list(x_2018))

# 3. 2018 A 第 5 题：验证 n=3..10 时 A^n == A^{n-2} + A^2 - E
A_hc = sp.Matrix([[1, 0, 0], [1, 0, 1], [0, 1, 0]])
ok_hc = all(A_hc**n == A_hc**(n - 2) + A_hc**2 - sp.eye(3) for n in range(3, 11))
print("[2018 A 第 5 题] 归纳递推恒等式 (n=3..10):", ok_hc)

# 4. 2019 B 第 2 题：Jordan 相似变换验证
A_19b = sp.Matrix([[3, 1, -1], [1, 2, -1], [2, 1, 0]])
P_19b = sp.Matrix([[0, 1, 0], [1, 0, 1], [1, 1, 0]])
J_19b = sp.Matrix([[1, 0, 0], [0, 2, 1], [0, 0, 2]])
print("[2019 B 第 2 题] P^{-1} A P == J:", P_19b.inv() * A_19b * P_19b == J_19b)

# 5. 2019 A 填空 2：高次多项式降次验证
A_19a = sp.Matrix([[1, -sp.Rational(1, 2), -3], [0, -sp.Rational(1, 2), -sp.Rational(1, 2)], [0, 0, 1]])
res_19a = 2 * A_19a**10 - 5 * A_19a**9 + A_19a**8 + 2 * A_19a**7 - 2 * A_19a
print("\\n[2019 A 填空 2] 2A^10 - 5A^9 + A^8 + 2A^7 - 2A =")
sp.pprint(res_19a)
""",
                ),
            ],
        ),
    ],
}


def build_notebook(md_path: Path, out_path: Path) -> None:
    """将单篇 Markdown 重构为结构清晰、带主题初始化与动态演示的 .ipynb。"""
    ch_key = md_path.name[:2]
    raw = md_path.read_text(encoding="utf-8")
    cleaned = clean_markdown(raw, md_path.name)
    sections = split_markdown_sections(cleaned)

    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }
    nb.metadata["language_info"] = {
        "name": "python",
        "version": "3.12",
    }

    cells = []
    # 首块标题与概览
    if sections:
        cells.append(nbf.v4.new_markdown_cell(sections[0]))
    # 紧接初始化与静谧墨蓝样式单元格
    cells.append(nbf.v4.new_code_cell(INIT_CODE.strip()))

    injections = CHAPTER_INJECTIONS.get(ch_key, [])
    used_injections: set[int] = set()

    for sec in sections[1:]:
        cells.append(nbf.v4.new_markdown_cell(sec))
        # 检查是否命中穿插锚点
        for idx, (anchor, specs) in enumerate(injections):
            if idx in used_injections or anchor is None:
                continue
            if anchor in sec:
                for kind, content in specs:
                    if kind == "md":
                        cells.append(nbf.v4.new_markdown_cell(content.strip()))
                    else:
                        cells.append(nbf.v4.new_code_cell(content.strip()))
                used_injections.add(idx)

    # 追加末尾（anchor=None 或未命中锚点）的代码单元
    for idx, (anchor, specs) in enumerate(injections):
        if idx in used_injections:
            continue
        for kind, content in specs:
            if kind == "md":
                cells.append(nbf.v4.new_markdown_cell(content.strip()))
            else:
                cells.append(nbf.v4.new_code_cell(content.strip()))

    nb.cells = cells
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        nbf.write(nb, f)


def main() -> None:
    md_files = sorted(SRC_DIR.glob("[0-9][0-9]_*.md"))
    for md in md_files:
        out = OUT_DIR / (md.stem + ".ipynb")
        build_notebook(md, out)
        print(f"Built: {out.name}")


if __name__ == "__main__":
    main()
