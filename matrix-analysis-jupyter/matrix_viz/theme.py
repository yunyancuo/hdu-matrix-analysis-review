"""静谧墨蓝单一色系学术绘图主题与动画渲染样式。"""

from __future__ import annotations

import base64
import io
import re
import uuid
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image

# 静谧墨蓝单一色族（白底 × 普鲁士蓝 / 冷灰蓝明度层次）
PALETTE = {
    "white": "#FFFFFF",
    "bg_tint": "#F5F8FB",
    "bg_soft": "#EBF1F7",
    "grid": "#E2EBF3",
    "light": "#C2D2E3",
    "mid_light": "#8CA6C2",
    "mid": "#4E7296",
    "primary": "#1F446E",
    "deep": "#0D223A",
    "ink": "#162230",
    "muted": "#5C6E80",
}

# 单一墨蓝连续色谱（供曲面、热力图、矩阵色块与 SVD 图像展示）
INK_BLUE_CMAP = LinearSegmentedColormap.from_list(
    "quiet_ink_blue",
    [
        (0.00, "#FFFFFF"),
        (0.22, "#E7EFF7"),
        (0.50, "#9AB3CE"),
        (0.78, "#3B628A"),
        (1.00, "#0D223A"),
    ],
)

# 双向对称单色灰度-墨蓝谱（负数用淡雾冷灰，正数用普鲁士深蓝，保持同一色相系）
INK_DIVERGING_CMAP = LinearSegmentedColormap.from_list(
    "quiet_ink_div",
    [
        (0.00, "#D8E3EE"),
        (0.42, "#F5F8FB"),
        (0.50, "#FFFFFF"),
        (0.68, "#829FBE"),
        (1.00, "#0D223A"),
    ],
)


def apply_theme() -> None:
    """配置全局 Matplotlib 静谧墨蓝学术排版风格与中文字体。"""
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": [
                "Noto Sans SC",
                "Microsoft YaHei",
                "SimHei",
                "DejaVu Sans",
            ],
            "axes.unicode_minus": False,
            "mathtext.fontset": "stix",
            "figure.facecolor": PALETTE["white"],
            "axes.facecolor": PALETTE["white"],
            "axes.edgecolor": PALETTE["light"],
            "axes.linewidth": 0.9,
            "axes.labelcolor": PALETTE["ink"],
            "axes.titlecolor": PALETTE["deep"],
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.titlepad": 10,
            "axes.labelsize": 10,
            "xtick.color": PALETTE["muted"],
            "ytick.color": PALETTE["muted"],
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.75,
            "grid.linestyle": "-",
            "legend.frameon": True,
            "legend.facecolor": PALETTE["white"],
            "legend.edgecolor": PALETTE["grid"],
            "legend.fontsize": 8.8,
            "savefig.facecolor": PALETTE["white"],
            "savefig.dpi": 140,
            "figure.dpi": 110,
            "animation.embed_limit": 40.0,
        }
    )


def style_axes(
    ax: plt.Axes,
    *,
    xlim: tuple[float, float] | None = None,
    ylim: tuple[float, float] | None = None,
    equal: bool = True,
    origin_axes: bool = True,
    grid: bool = True,
) -> plt.Axes:
    """统一坐标轴极简学术外观。"""
    ax.set_facecolor(PALETTE["white"])
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(PALETTE["light"])
        ax.spines[spine].set_linewidth(0.85)
    ax.tick_params(colors=PALETTE["muted"], width=0.75, length=3)
    if grid:
        ax.grid(True, color=PALETTE["grid"], linewidth=0.7, zorder=0)
    if origin_axes:
        ax.axhline(0, color=PALETTE["light"], linewidth=1.0, zorder=1)
        ax.axvline(0, color=PALETTE["light"], linewidth=1.0, zorder=1)
    if xlim is not None:
        ax.set_xlim(*xlim)
    if ylim is not None:
        ax.set_ylim(*ylim)
    if equal:
        ax.set_aspect("equal", adjustable="box")
    return ax


def _compress_embedded_pngs(jshtml: str, colors: int = 64) -> str:
    """将单一墨蓝色系动画帧量化为高保真调色板 PNG，显著减小 Notebook 体积且保持矢量级锐度。"""
    pattern = re.compile(r"data:image/png;base64,([^\"']+)")

    def _repl(match: re.Match[str]) -> str:
        b64_clean = re.sub(r"[\\\s]+", "", match.group(1))
        raw = base64.b64decode(b64_clean)
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        q = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        buf = io.BytesIO()
        q.save(buf, format="PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

    return pattern.sub(_repl, jshtml)


def render_jshtml(anim, *, fps: int = 16, title: str | None = None):
    """将 FuncAnimation 包装为单一墨蓝色系控制条的交互式 HTML 对象。"""
    from IPython.display import HTML

    uid = f"mv-{uuid.uuid4().hex[:8]}"
    jshtml = _compress_embedded_pngs(anim.to_jshtml(fps=fps, default_mode="loop"))
    plt.close(anim._fig)

    header_html = (
        f'<div class="mv-title">{title}</div>' if title else ""
    )
    html = f"""
<div id="{uid}" class="mv-anim-wrap">
  <style>
    #{uid}.mv-anim-wrap {{
      background: #FFFFFF;
      border: 1px solid #DCE6F0;
      border-radius: 10px;
      padding: 14px 16px 12px;
      margin: 8px 0 12px;
      text-align: center;
      font-family: "Noto Sans SC", "Microsoft YaHei", sans-serif;
    }}
    #{uid} .mv-title {{
      font-size: 13.5px;
      font-weight: 600;
      color: #0D223A;
      letter-spacing: 0.02em;
      margin-bottom: 6px;
    }}
    #{uid} .animation {{
      display: inline-block;
      max-width: 100%;
    }}
    #{uid} img {{
      max-width: 100%;
      height: auto;
      border-radius: 4px;
    }}
    #{uid} .anim-controls {{
      margin-top: 8px;
    }}
    #{uid} .anim-buttons {{
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 4px;
      margin-top: 4px;
    }}
    #{uid} .anim-buttons button {{
      background: #F5F8FB;
      color: #1F446E;
      border: 1px solid #C8D7E6;
      border-radius: 6px;
      padding: 4px 10px;
      font-size: 12px;
      cursor: pointer;
      transition: background 0.15s ease, color 0.15s ease;
    }}
    #{uid} .anim-buttons button:hover {{
      background: #1F446E;
      color: #FFFFFF;
      border-color: #1F446E;
    }}
    #{uid} input[type="range"] {{
      accent-color: #1F446E;
      width: min(460px, 85%);
      margin: 4px 0;
    }}
    #{uid} form.anim-state {{
      margin-top: 6px;
      font-size: 11.5px;
      color: #5C6E80;
    }}
    #{uid} form.anim-state input {{
      accent-color: #1F446E;
      margin: 0 3px 0 10px;
    }}
  </style>
  {header_html}
  {jshtml}
</div>
"""
    return HTML(html)


def notebook_css():
    """返回简洁克制的静谧墨蓝 Notebook 排版增强样式（可选在首单元加载）。"""
    from IPython.display import HTML

    return HTML(
        """
<style>
  .jp-RenderedMarkdown h1, .rendered_html h1 {
    color: #0D223A;
    border-bottom: 1.5px solid #D4E0EC;
    padding-bottom: 0.32em;
    letter-spacing: 0.01em;
  }
  .jp-RenderedMarkdown h2, .rendered_html h2 {
    color: #173659;
    margin-top: 1.4em;
  }
  .jp-RenderedMarkdown h3, .rendered_html h3 {
    color: #244C77;
  }
  .jp-RenderedMarkdown blockquote, .rendered_html blockquote {
    border-left: 3px solid #1F446E;
    background: #F5F8FB;
    color: #1E3247;
    padding: 0.65em 1em;
    border-radius: 0 6px 6px 0;
  }
  .jp-RenderedMarkdown table, .rendered_html table {
    border-collapse: collapse;
    font-size: 0.94em;
  }
  .jp-RenderedMarkdown th, .rendered_html th {
    background: #EFF4F9 !important;
    color: #0D223A !important;
    border-bottom: 1.5px solid #B7CADC !important;
  }
  .jp-RenderedMarkdown details, .rendered_html details {
    background: #F7FAFC;
    border: 1px solid #DCE6F0;
    border-radius: 8px;
    padding: 0.55em 0.95em;
    margin: 0.65em 0;
  }
  .jp-RenderedMarkdown summary, .rendered_html summary {
    color: #1F446E;
    font-weight: 600;
    cursor: pointer;
  }
</style>
"""
    )
