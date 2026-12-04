"""Figures 2-4 of the December 2026 revision (Prof. Ebada's manuscript,
paper/Revised_Manuscript_Ebada_2026-12.docx). Figure 1 is unchanged and is
not produced here.

Every plotted value is read from a results file in outputs/; nothing is
typed in. For each value the script prints the file and the line it was
read from, and checks that the number on that line equals the parsed JSON
value, so a printed file:line is guaranteed to hold the plotted number.

  Figure 2  supplied vs realised corroboration
            outputs/dec033_protocol/analysis_result.json
              annotation_rates.{docred,docred_named,biored};
              arms.*/deepseek/document.g2_verified_share
  Figure 3  F1 gap (R3 minus no aggregation) for the eight Table 1 arms
            outputs/dec033_protocol/analysis_result.json  arms.*.gap_R3, gap_R3_ci
  Figure 4  precision difference from R2 at tau = 0.88, datasets A and B
            outputs/dec026_aggregation_rules/product{657,200}_metrics_summary.json
              (observed: precision of the rule minus precision of R2, fixed_tau_0.88)
            outputs/dec026_aggregation_rules/product{657,200}_bootstrap_ci_fixed_tau.json
              (95% percentile interval)

Output: paper/figures/Figure_{2,3,4}.pdf (vector, TrueType fonts embedded)
        and Figure_{2,3,4}.png (300 dpi).

Usage: python -m scripts.make_revision_figures
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT_DIR = Path("paper/figures")
DEC033 = Path("outputs/dec033_protocol/analysis_result.json")
DEC026 = Path("outputs/dec026_aggregation_rules")
DATASETS = {"A": "product657", "B": "product200"}

WIDTH_IN = 9.0 / 2.54  # single column, about 9 cm
plt.rcParams.update({
    # elsarticle's default text font is Computer Modern; matplotlib ships it.
    "font.family": "serif",
    "font.serif": ["cmr10"],
    "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True,
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7.5,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "pdf.fonttype": 42,  # embed TrueType fonts
    "ps.fonttype": 42,
    "savefig.dpi": 300,
})


# ---------------------------------------------------------------- reading --

_NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
SOURCES: list[tuple[str, str, float, str]] = []  # (figure, label, value, file:line)


def read(path: Path, keys: list, figure: str, label: str) -> float:
    """Value at `keys` in a pretty-printed JSON file, with the line it is on.

    Keys are located by scanning forward from the previous key's line, so
    each must be the next occurrence of that key inside its parent; an int
    key indexes a list printed one element per line. The number on the
    located line is compared with the parsed value before it is used."""
    data = json.loads(path.read_text(encoding="utf-8"))
    lines = path.read_text(encoding="utf-8").splitlines()
    value, pos = data, -1
    for k in keys:
        if isinstance(k, int):
            value = value[k]
            pos = pos + 1 + k
            continue
        value = value[k]
        needle = json.dumps(k) + ":"
        pos = next(i for i in range(pos + 1, len(lines)) if needle in lines[i])
    text = lines[pos].split(":", 1)[1] if not isinstance(keys[-1], int) else lines[pos]
    on_line = float(_NUM.search(text).group(0))
    if on_line != float(value):
        raise AssertionError(f"{path}:{pos + 1} holds {on_line}, JSON value is {value}")
    ref = f"{path.as_posix()}:{pos + 1}"
    SOURCES.append((figure, label, float(value), ref))
    return float(value)


def math(s: str) -> str:
    """Typeset a numeric label in the math font, so minus signs are true minus signs."""
    s = s.replace("-", "{-}").replace("+", "{+}")  # unary signs, not binary operators
    return "$" + s.replace(" ", r"\ ").replace("%", r"\%") + "$"


def save(fig, name: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(OUT_DIR / f"{name}.png", bbox_inches="tight", pad_inches=0.02, dpi=300)
    plt.close(fig)


def style_axes(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)


# --------------------------------------------------------------- figure 2 --

def figure_2() -> None:
    f = "Figure 2"
    corpora = [("DocRED", "docred"), ("BioRED", "biored")]
    supplied = {c: read(DEC033, ["annotation_rates", key], f, f"{c} supplied (annotation rate)")
                for c, key in corpora}
    # Facts whose two entities are both named in 2+ sentences of the document
    # (src/dec033_protocol.fact_sentences, basis "comention"; any sentence,
    # not only gold evidence sentences).
    named = read(DEC033, ["annotation_rates", "docred_named"], f,
                 "DocRED supplied, both entities named in 2+ sentences")
    realised = {c: read(DEC033, ["arms", f"{key}/deepseek/document", "g2_verified_share"], f,
                        f"{c} realised (DeepSeek-V3.2, document, corroborated share)")
                for c, key in corpora}

    styles = {"supplied": ("0.82", None, "Supplied by annotations"),
              "named": ("white", "/////", "Supplied, both entities named"),
              "realised": ("0.15", None, "Realised by best extractor")}
    bars = {"DocRED": [("supplied", supplied["DocRED"]), ("named", named),
                       ("realised", realised["DocRED"])],
            "BioRED": [("supplied", supplied["BioRED"]), ("realised", realised["BioRED"])]}

    fig, ax = plt.subplots(figsize=(WIDTH_IN, 1.9))
    h = 0.3
    ys = {"DocRED": 1.15, "BioRED": 0.0}
    seen = set()
    for c, y in ys.items():
        n = len(bars[c])
        for i, (kind, val) in enumerate(bars[c]):
            yy = y + h * ((n - 1) / 2 - i)
            colour, hatch, lab = styles[kind]
            ax.barh(yy, 100 * val, height=h, color=colour, edgecolor="black",
                    linewidth=0.5, hatch=hatch, label=None if kind in seen else lab)
            seen.add(kind)
            # Supplied rates to one decimal, realised to two, as in the text.
            digits = 2 if kind == "realised" else 1
            ax.text(100 * val + 0.8, yy, math(f"{100 * val:.{digits}f}%"),
                    va="center", ha="left", fontsize=7)
    ax.set_yticks(list(ys.values()), list(ys.keys()))
    ax.set_xlim(0, 60)
    ax.set_ylim(-0.5, 1.75)
    ax.set_xlabel("Gold facts corroborated by two or more sentences (%)")
    style_axes(ax)
    # In the empty band between the DocRED and BioRED bars.
    ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.57), frameon=False,
              fontsize=6.8, handlelength=1.2, borderaxespad=0.1)
    save(fig, "Figure_2")


# --------------------------------------------------------------- figure 3 --

ARMS = [("docred", "llama", "sentence"), ("docred", "deepseek", "sentence"),
        ("docred", "llama", "document"), ("docred", "deepseek", "document"),
        ("biored", "llama", "sentence"), ("biored", "deepseek", "sentence"),
        ("biored", "llama", "document"), ("biored", "deepseek", "document")]
MODEL = {"llama": "Llama-3.1-8B", "deepseek": "DeepSeek-V3.2"}


def figure_3() -> None:
    f = "Figure 3"
    rows = []
    for corpus, model, unit in ARMS:
        key = f"{corpus}/{model}/{unit}"
        point = read(DEC033, ["arms", key, "gap_R3"], f, f"{key} gap")
        lo = read(DEC033, ["arms", key, "gap_R3_ci", 1], f, f"{key} CI lower")
        hi = read(DEC033, ["arms", key, "gap_R3_ci", 2], f, f"{key} CI upper")
        docs = read(DEC033, ["arms", key, "docs"], f, f"{key} documents")
        rows.append((corpus, model, unit, point, lo, hi, int(docs)))

    fig, ax = plt.subplots(figsize=(WIDTH_IN - 0.1, 2.7), layout="constrained")
    xmin, xmax = -0.22, 0.012
    y, yticks, ylabels, labels = 0.0, [], [], []
    for corpus in ("docred", "biored"):
        yticks.append(y)
        ylabels.append(r"$\mathbf{DocRED}$" if corpus == "docred" else r"$\mathbf{BioRED}$")
        y -= 0.9
        for c, model, unit, point, lo, hi, docs in rows:
            if c != corpus:
                continue
            ci_bar(ax, y, point, lo, hi, marker="o", filled=unit == "document")
            # Label on the side of the interval with room for it; a white box
            # keeps the zero line from running through a label that reaches it.
            left = point > -0.09
            t = ax.text(lo - 0.004 if left else hi + 0.004, y,
                        math(f"{point:.3f} [{lo:.3f}, {hi:.3f}]"),
                        va="center", ha="right" if left else "left", fontsize=6.3,
                        bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
            labels.append((t, point, y))
            label = f"{MODEL[model]}, {unit}"
            if docs != max(r[6] for r in rows if r[0] == corpus):
                label += f" ({docs} docs)"
            yticks.append(y)
            ylabels.append(label)
            y -= 1.0
        y -= 0.25
    ax.axvline(0, color="black", linewidth=0.5, zorder=0)
    ax.set_yticks(yticks, ylabels)
    ax.set_xlim(xmin, xmax)
    ax.set_xticks([-0.20, -0.15, -0.10, -0.05, 0.0])
    ax.set_ylim(y + 0.5, 0.5)
    ax.set_xlabel(r"F1 gap: aggregated (R3) minus no aggregation")
    style_axes(ax)
    # A label that would touch the zero line or the y axis moves above its
    # interval, centred on the point.
    fig.canvas.draw()
    to_data = ax.transData.inverted()
    for t, point, ty in labels:
        (x0, _), (x1, _) = to_data.transform(t.get_window_extent())
        if x1 > -0.003 or x0 < xmin:
            t.set_position((point, ty + 0.46))
            t.set_horizontalalignment("center")
    save(fig, "Figure_3")


def ci_bar(ax, y, point, lo, hi, marker, filled) -> None:
    ax.plot([lo, hi], [y, y], color="black", linewidth=0.8, solid_capstyle="butt")
    for x in (lo, hi):
        ax.plot([x, x], [y - 0.13, y + 0.13], color="black", linewidth=0.6)
    ax.plot(point, y, marker=marker, markersize=3.6, color="black",
            markerfacecolor="black" if filled else "white", markeredgewidth=0.7, zorder=3)


# --------------------------------------------------------------- figure 4 --

RULES = [("R1_max_merge", "R1 (max-merge)"), ("R3_source_count", "R3 (distinct sources)")]


def figure_4() -> dict:
    f = "Figure 4"
    rows, verdict = [], {}
    for ds, stem in DATASETS.items():
        summary = DEC026 / f"{stem}_metrics_summary.json"
        ci = DEC026 / f"{stem}_bootstrap_ci_fixed_tau.json"
        p_r2 = read(summary, ["R2_published", "fixed_tau_0.88", "precision"], f,
                    f"{ds} R2 precision at tau 0.88")
        for rule, name in RULES:
            p = read(summary, [rule, "fixed_tau_0.88", "precision"], f,
                     f"{ds} {rule} precision at tau 0.88")
            lo = read(ci, [rule, "precision", "ci_lower_2.5pct"], f, f"{ds} {rule} - R2 CI lower")
            hi = read(ci, [rule, "precision", "ci_upper_97.5pct"], f, f"{ds} {rule} - R2 CI upper")
            rows.append((ds, name, p - p_r2, lo, hi))
            verdict[(ds, rule)] = (p - p_r2, lo, hi)

    fig, ax = plt.subplots(figsize=(WIDTH_IN, 2.0), layout="constrained")
    yticks, ylabels, y = [], [], 0.0
    for ds, name, d, lo, hi in rows:
        square = name.startswith("R1")
        ci_bar(ax, y, d, lo, hi, marker="s" if square else "o", filled=not square)
        # Label above the interval, starting at its lower end, so no label
        # crosses the zero line or the axis.
        ax.text(lo, y + 0.42, math(f"{d:+.3f} [{lo:.3f}, {hi:.3f}]"),
                va="center", ha="left", fontsize=6.3)
        yticks.append(y)
        ylabels.append(f"Dataset {ds}: {name.split(' ')[0]} $-$ R2")
        y -= 1.15 if square else 1.5
    ax.axvline(0, color="black", linewidth=0.5, zorder=0)
    ax.set_yticks(yticks, ylabels)
    ax.set_xlim(-0.65, 0.45)
    ax.set_xticks([-0.6, -0.4, -0.2, 0.0, 0.2, 0.4])
    ax.set_ylim(y + 0.9, 0.85)
    ax.set_xlabel(r"Precision difference from R2 at $\tau = 0.88$")
    style_axes(ax)
    save(fig, "Figure_4")
    return verdict


# ------------------------------------------------------------------- main --

def main() -> None:
    figure_2()
    figure_3()
    verdict = figure_4()
    print(f"{'figure':9} {'value':>12}  source  label")
    for fig, label, value, ref in SOURCES:
        print(f"{fig:9} {value:12.6f}  {ref}  {label}")
    print("\nFigure 4 caption check (observed difference, 95% CI):")
    for (ds, rule), (d, lo, hi) in verdict.items():
        excl = lo > 0 or hi < 0
        print(f"  {ds} {rule:16} {d:+.4f} [{lo:+.4f}, {hi:+.4f}]  excludes zero: {excl}")
    r1_loses = all(verdict[(ds, "R1_max_merge")][0] < 0 for ds in DATASETS)
    r3_gains = all(verdict[(ds, "R3_source_count")][0] > 0 and verdict[(ds, "R3_source_count")][1] > 0
                   for ds in DATASETS)
    print(f"  R1 loses precision on both datasets: {r1_loses}")
    print(f"  R3 gains on both with both intervals excluding zero: {r3_gains}")
    print("wrote", sorted(p.name for p in OUT_DIR.glob("Figure_*")))


if __name__ == "__main__":
    main()
