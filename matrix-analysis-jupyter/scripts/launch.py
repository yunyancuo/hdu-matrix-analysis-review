"""《矩阵分析》JupyterLab 跨路径自适应启动器。

免疫 Windows 中文路径、括号 `(1)` 与控制台代码页问题，并自动信任目录内全部 Notebook。
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _trust_notebooks() -> None:
    """将当前目录内所有 .ipynb 标记为受信任，使预嵌入动画与样式打开即可直接生效。"""
    try:
        import nbformat
        from nbformat.sign import NotebookNotary

        notary = NotebookNotary()
        for nb_file in sorted(ROOT.glob("*.ipynb")):
            nb = nbformat.read(nb_file, as_version=4)
            notary.sign(nb)
    except Exception:
        pass


def main() -> int:
    os.chdir(ROOT)
    old_pp = os.environ.get("PYTHONPATH", "")
    os.environ["PYTHONPATH"] = f"{ROOT}{os.pathsep}{old_pp}" if old_pp else str(ROOT)

    if "--check" not in sys.argv:
        _trust_notebooks()

    entry = next(ROOT.glob("00_*.ipynb"), None)
    cmd = [
        sys.executable,
        "-m",
        "jupyterlab",
        f"--notebook-dir={ROOT}",
    ]
    if entry is not None:
        cmd.append(entry.name)

    if "--check" in sys.argv:
        print("ROOT :", ROOT)
        print("ENTRY:", entry.name if entry else "(none)")
        print("CMD  :", cmd)
        return 0

    try:
        return subprocess.call(cmd, cwd=str(ROOT))
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
