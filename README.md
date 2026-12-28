# HDU 研究生《工程矩阵论》期末复习笔记册

面向杭州电子科技大学研究生《工程矩阵论》课程的期末复习笔记册，对应教材为史荣昌、魏丰编著《矩阵分析（第 3 版）》（北京理工大学出版社，ISBN `978-7-5640-3189-3`）。

仓库包含两套内容一致的复习形态：

1. **Markdown 精讲笔记册（根目录）**：覆盖全书 9 章定义、定理、推导、解题模板、公式速查卡、期末综合模拟卷，以及 2008–2022 历年真题考点统计、2026 课堂考前划重点优先级校准（提权与减负标注）与逐题精讲，适合在 GitHub、Obsidian 或 Typora 中直接阅读。
2. **Jupyter 互动可视化笔记册（`matrix-analysis-jupyter/`）**：在完整保留文字与推导的基础上，配套第 00–09 章知识导图、12 个 HTML5 几何动态演示动画、9 组 `ipywidgets` 实时交互滑块，以及基于 NumPy / SciPy / SymPy 的符号与数值验算。

## 目录结构

| 编号 | 章节主题 | Markdown 笔记 | Jupyter 互动笔记 |
| :---: | :--- | :--- | :--- |
| 00 | 总目录与复习路线图 | [00_总目录与复习路线图.md](./00_总目录与复习路线图.md) | [00_总目录与复习路线图.ipynb](./matrix-analysis-jupyter/00_总目录与复习路线图.ipynb) |
| 01 | 线性空间与线性变换 | [01_线性空间与线性变换.md](./01_线性空间与线性变换.md) | [01_线性空间与线性变换.ipynb](./matrix-analysis-jupyter/01_线性空间与线性变换.ipynb) |
| 02 | $\lambda$-矩阵与 Jordan 标准形 | [02_λ矩阵与Jordan标准形.md](./02_λ矩阵与Jordan标准形.md) | [02_λ矩阵与Jordan标准形.ipynb](./matrix-analysis-jupyter/02_λ矩阵与Jordan标准形.ipynb) |
| 03 | 内积空间、正规矩阵与 Hermite 矩阵 | [03_内积空间_正规矩阵与Hermite矩阵.md](./03_内积空间_正规矩阵与Hermite矩阵.md) | [03_内积空间_正规矩阵与Hermite矩阵.ipynb](./matrix-analysis-jupyter/03_内积空间_正规矩阵与Hermite矩阵.ipynb) |
| 04 | 矩阵分解 | [04_矩阵分解.md](./04_矩阵分解.md) | [04_矩阵分解.ipynb](./matrix-analysis-jupyter/04_矩阵分解.ipynb) |
| 05 | 范数、序列与级数 | [05_范数_序列与级数.md](./05_范数_序列与级数.md) | [05_范数_序列与级数.ipynb](./matrix-analysis-jupyter/05_范数_序列与级数.ipynb) |
| 06 | 矩阵函数 | [06_矩阵函数.md](./06_矩阵函数.md) | [06_矩阵函数.ipynb](./matrix-analysis-jupyter/06_矩阵函数.ipynb) |
| 07 | 函数矩阵与矩阵微分方程 | [07_函数矩阵与矩阵微分方程.md](./07_函数矩阵与矩阵微分方程.md) | [07_函数矩阵与矩阵微分方程.ipynb](./matrix-analysis-jupyter/07_函数矩阵与矩阵微分方程.ipynb) |
| 08 | 矩阵的广义逆 | [08_矩阵的广义逆.md](./08_矩阵的广义逆.md) | [08_矩阵的广义逆.ipynb](./matrix-analysis-jupyter/08_矩阵的广义逆.ipynb) |
| 09 | Kronecker 积与线性矩阵方程 | [09_Kronecker积与线性矩阵方程.md](./09_Kronecker积与线性矩阵方程.md) | [09_Kronecker积与线性矩阵方程.ipynb](./matrix-analysis-jupyter/09_Kronecker积与线性矩阵方程.ipynb) |
| 10 | 考前救命公式速查卡与易错总表 | [10_考前救命公式速查卡与易错总表.md](./10_考前救命公式速查卡与易错总表.md) | [10_考前救命公式速查卡与易错总表.ipynb](./matrix-analysis-jupyter/10_考前救命公式速查卡与易错总表.ipynb) |
| 11 | 期末综合模拟卷与逐题详解 | [11_期末综合模拟卷与逐题详解.md](./11_期末综合模拟卷与逐题详解.md) | [11_期末综合模拟卷与逐题详解.ipynb](./matrix-analysis-jupyter/11_期末综合模拟卷与逐题详解.ipynb) |
| 12 | 本校历年真题考点大数据与原题精讲 | [12_本校历年真题考点大数据与原题精讲.md](./12_本校历年真题考点大数据与原题精讲.md) | [12_本校历年真题考点大数据与原题精讲.ipynb](./matrix-analysis-jupyter/12_本校历年真题考点大数据与原题精讲.ipynb) |

## 本地运行 Jupyter 互动笔记册

安装 Python 依赖（建议 Python 3.10+）：

```bash
pip install jupyterlab numpy scipy sympy matplotlib pillow ipywidgets nbformat nbclient
```

在 `matrix-analysis-jupyter/` 目录下启动：

```powershell
# Windows 一键启动（双击 一键打开笔记册.bat 亦可）
.\launch_jupyter.ps1
```

或跨平台直接启动：

```bash
cd matrix-analysis-jupyter
python scripts/launch.py
```

如需从根目录 Markdown 重新生成全部 Notebook 并预执行：

```bash
cd matrix-analysis-jupyter
python scripts/build_notebooks.py
python scripts/execute_notebooks.py
```
