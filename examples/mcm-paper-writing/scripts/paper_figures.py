"""Matplotlib style and figure export helpers for a paper project."""

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path

import matplotlib as mpl
from cycler import cycler
from matplotlib import font_manager
from matplotlib.figure import Figure

PALETTE = ("#0072B2", "#D55E00", "#009E73", "#CC79A7", "#5A5A5A", "#E69F00")
CJK_FAMILIES = (
    "Noto Sans CJK SC",
    "Source Han Sans SC",
    "Microsoft YaHei",
    "PingFang SC",
    "SimHei",
    "WenQuanYi Zen Hei",
)


def _find_family(candidates: Sequence[str]) -> str:
    for family in candidates:
        properties = font_manager.FontProperties(family=[family])
        try:
            font_manager.findfont(properties, fallback_to_default=False)
        except ValueError:
            continue
        return family
    raise ValueError(
        f"No installed font found among {', '.join(candidates)}. "
        "Install a suitable font or set font_family to an installed family."
    )


@contextmanager
def paper_style(
    *, language: str = "en", font_family: str | None = None
) -> Iterator[None]:
    """Apply figure defaults locally, restoring rcParams on exit."""
    if language not in ("en", "zh"):
        raise ValueError("language must be 'en' or 'zh'.")

    candidates = CJK_FAMILIES if language == "zh" else ("DejaVu Sans",)
    family = _find_family((font_family,) if font_family else candidates)
    with mpl.rc_context(
        {
            "font.family": [family],
            "font.size": 9,
            "axes.labelsize": 9,
            "axes.titlesize": 10,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.unicode_minus": language != "zh",
            "axes.prop_cycle": cycler(color=PALETTE),
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "legend.frameon": False,
            "lines.linewidth": 1.5,
            "figure.constrained_layout.use": True,
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "pdf.fonttype": 42,
            "svg.fonttype": "path",
        }
    ):
        yield


def save_figure(
    figure: Figure,
    stem: str | Path,
    *,
    formats: Sequence[str] = ("pdf", "png"),
    dpi: int = 300,
) -> tuple[Path, ...]:
    """Save to an extensionless path stem, preserving the figure dimensions."""
    supported = {"pdf", "png", "svg"}
    requested_formats = tuple(formats)
    if not requested_formats or any(fmt not in supported for fmt in requested_formats):
        raise ValueError("formats must contain one or more of: pdf, png, svg.")
    if len(set(requested_formats)) != len(requested_formats):
        raise ValueError("formats must be unique.")
    if dpi <= 0:
        raise ValueError("dpi must be positive.")

    target = Path(stem)
    target.parent.mkdir(parents=True, exist_ok=True)
    outputs = tuple(
        target.with_name(f"{target.name}.{fmt}") for fmt in requested_formats
    )
    for output, fmt in zip(outputs, requested_formats):
        figure.savefig(output, format=fmt, dpi=dpi)
    return outputs
