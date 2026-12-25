"""批量预执行全部 13 册 Jupyter Notebook，并自动签名信任使动画与样式打开即生效。"""

from __future__ import annotations

import asyncio
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import nbformat
from nbformat.sign import NotebookNotary
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent


def _run_one(nb_path_str: str) -> tuple[str, float, float]:
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    os.environ["MV_STATIC_PREVIEW"] = "1"
    os.environ["PYTHONPATH"] = str(ROOT) + os.pathsep + os.environ.get("PYTHONPATH", "")

    p = Path(nb_path_str)
    t0 = time.time()
    nb = nbformat.read(p, as_version=4)
    client = NotebookClient(
        nb,
        timeout=240,
        kernel_name="python3",
        resources={"metadata": {"path": str(ROOT)}},
    )
    client.execute()
    nbformat.write(nb, p)
    return p.name, p.stat().st_size / 1024, time.time() - t0


def execute_all() -> None:
    nb_paths = [str(p) for p in sorted(ROOT.glob("*.ipynb"))]
    total_t0 = time.time()

    with ProcessPoolExecutor(max_workers=4) as pool:
        for name, size_kb, dt in pool.map(_run_one, nb_paths):
            print(f"Executed: {name:38s} | {size_kb:7.1f} KB | {dt:5.1f}s", flush=True)

    # 统一在主进程写入 Jupyter 本地信任库，避免并发写 sqlite 锁冲突
    notary = NotebookNotary()
    for p_str in nb_paths:
        nb = nbformat.read(p_str, as_version=4)
        notary.sign(nb)

    print(f"\nAll {len(nb_paths)} notebooks executed & trusted in {time.time() - total_t0:.1f}s.")


if __name__ == "__main__":
    execute_all()
