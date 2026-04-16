"""
Generate illustrations 2 and 3 for "The Golden Rules of Refactoring":
  - 07_risk_value_matrix.png
  - 09_strangler_fig.png
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
import os

OUT = os.path.join(os.path.dirname(__file__), "illustrations")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.size": 18,
    "axes.titlesize": 22,
    "axes.labelsize": 20,
    "xtick.labelsize": 16,
    "ytick.labelsize": 16,
})

BG     = "#FAFAF8"
DARK   = "#1A1A2E"
GREEN  = "#2ECC71"
RED    = "#E74C3C"
BLUE   = "#3498DB"
ORANGE = "#E67E22"
GREY   = "#BDC3C7"
LGREY  = "#ECF0F1"
TEAL   = "#1ABC9C"

def base_fig(w=12, h=7):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.axis("off")
    return fig, ax

def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"  ✓ {name}")

def rounded_box(ax, x, y, w, h, color, text, fontsize=16,
                text_color="white", radius=0.03, alpha=1.0, bold=False, zorder=3):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle=f"round,pad={radius}",
                         facecolor=color, edgecolor="none", alpha=alpha, zorder=zorder)
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize,
            color=text_color, weight="bold" if bold else "normal",
            zorder=zorder + 1, multialignment="center")

# ════════════════════════════════════════════════════════════════════════════
# Illustration 2 — Risk vs. Value Matrix
# ════════════════════════════════════════════════════════════════════════════
def make_risk_value_matrix():
    fig, ax = base_fig(12, 9.5)
    ax.set_xlim(-0.5, 12)
    ax.set_ylim(0, 9.5)

    # Title
    ax.text(5.75, 9.1, "Risk vs. Value Matrix", ha="center", va="center",
            fontsize=24, weight="bold", color=DARK)

    # Matrix origin and size
    ox, oy = 1.8, 2.3
    mw, mh = 9.0, 5.4

    # Quadrant definitions: richer, more distinct colors
    quadrants = [
        # (x, y, w, h, bg_color, badge_color, label, sublabel)
        (ox,        oy + mh/2, mw/2, mh/2, "#D6EAF8", BLUE,   "PLAN CAREFULLY", "High value — worth it,\nbut manage the risk"),
        (ox + mw/2, oy + mh/2, mw/2, mh/2, "#FADBD8", RED,    "AVOID",          "High risk,\nuncertain return"),
        (ox,        oy,        mw/2, mh/2, "#F2F3F4", GREY,   "DEPRIORITIZE",   "Low impact,\nnot urgent"),
        (ox + mw/2, oy,        mw/2, mh/2, "#D5F5E3", GREEN,  "DO IT NOW",      "Low risk,\nhigh reward"),
    ]

    for (qx, qy, qw, qh, bg, badge, qlabel, qsub) in quadrants:
        # Background
        rect = FancyBboxPatch((qx, qy), qw, qh,
                              boxstyle="square,pad=0",
                              facecolor=bg, edgecolor="#CCCCCC", linewidth=1.5, zorder=1)
        ax.add_patch(rect)

        # Colored badge strip at top of quadrant
        badge_h = 0.38
        badge_rect = FancyBboxPatch((qx, qy + qh - badge_h), qw, badge_h,
                                    boxstyle="square,pad=0",
                                    facecolor=badge, edgecolor="none", alpha=0.85, zorder=2)
        ax.add_patch(badge_rect)
        ax.text(qx + qw/2, qy + qh - badge_h/2, qlabel,
                ha="center", va="center", fontsize=13, weight="bold",
                color="white", zorder=3)

        # Sublabel below badge
        ax.text(qx + qw/2, qy + qh - badge_h - 0.15, qsub,
                ha="center", va="top", fontsize=11.5,
                color="#444444", zorder=2, multialignment="center",
                linespacing=1.5)

    # Dividing lines between quadrants (cross)
    ax.plot([ox + mw/2, ox + mw/2], [oy, oy + mh], color="#AAAAAA", lw=1.5, zorder=2)
    ax.plot([ox, ox + mw], [oy + mh/2, oy + mh/2], color="#AAAAAA", lw=1.5, zorder=2)

    # Axis arrows
    ax.annotate("", xy=(ox + mw + 0.35, oy - 0.28), xytext=(ox, oy - 0.28),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.8))
    ax.text(ox + mw/2, oy - 0.62, "VALUE  ➜  low to high", ha="center", va="center",
            fontsize=12, color="#555555")

    ax.annotate("", xy=(ox - 0.6, oy + mh + 0.25), xytext=(ox - 0.6, oy),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.8))
    ax.text(ox - 1.15, oy + mh/2, "RISK  ➜  low to high", ha="center", va="center",
            fontsize=12, color="#555555", rotation=90)

    # Example dots — placed in bottom-center of each quadrant, away from text
    examples = [
        (0.72, 0.18, GREEN,  "Small isolated cleanup"),
        (0.78, 0.65, RED,    "Arch overhaul mid-release"),
        (0.28, 0.65, ORANGE, "Shared module restructure"),
        (0.22, 0.18, BLUE,   "Rename in unused util"),
    ]
    for (xf, yf, col, _) in examples:
        cx = ox + xf * mw
        cy = oy + yf * mh
        shadow = plt.Circle((cx + 0.07, cy - 0.07), 0.26, color="#CCCCCC", zorder=4)
        ax.add_patch(shadow)
        circle = plt.Circle((cx, cy), 0.26, color=col, zorder=5)
        ax.add_patch(circle)

    # Separator line above legend

    # Legend — 2 columns × 2 rows, well separated
    legend_items = [
        (GREEN,  "Small isolated cleanup"),
        (RED,    "Arch overhaul mid-release"),
        (ORANGE, "Shared module restructure"),
        (BLUE,   "Rename in unused util"),
    ]
    col_xs = [1.0, 6.5]   # left x of each column
    row_ys = [1.05, 0.62]  # y of each row
    for i, (col, lbl) in enumerate(legend_items):
        lx = col_xs[i % 2]
        ly = row_ys[i // 2]
        circle = plt.Circle((lx, ly), 0.13, color=col, zorder=5)
        ax.add_patch(circle)
        ax.text(lx + 0.28, ly, lbl, ha="left", va="center",
                fontsize=11, color="#333333", zorder=6)

    save(fig, "07_risk_value_matrix.png")


# ════════════════════════════════════════════════════════════════════════════
# Illustration 3 — Strangler Fig Pattern
# ════════════════════════════════════════════════════════════════════════════
def make_strangler_fig():
    fig, axes = plt.subplots(1, 3, figsize=(15, 6))
    fig.patch.set_facecolor(BG)

    phases = [
        {
            "title": "Phase 1\nCoexistence",
            "subtitle": "New code added alongside old",
            "callers": 7, "migrated": 0,
        },
        {
            "title": "Phase 2\nMigration",
            "subtitle": "Callers switching one by one",
            "callers": 7, "migrated": 4,
        },
        {
            "title": "Phase 3\nCleanup",
            "subtitle": "Old code safely removed",
            "callers": 7, "migrated": 7,
        },
    ]

    for i, (ax, phase) in enumerate(zip(axes, phases)):
        ax.set_facecolor(BG)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")

        n = phase["callers"]
        migrated = phase["migrated"]
        show_old = (i < 2)   # Phase 3: old box gone

        # ── Caller dots ──
        caller_ys = np.linspace(7.5, 2.0, n)
        caller_x = 1.5
        for j, cy in enumerate(caller_ys):
            color = GREEN if j < migrated else GREY
            circle = plt.Circle((caller_x, cy), 0.28, color=color, zorder=3)
            ax.add_patch(circle)
            ax.text(caller_x, cy, f"C{j+1}", ha="center", va="center",
                    fontsize=9, color="white", weight="bold", zorder=4)

        # ── New function box ──
        new_y = 5.8
        new_x = 7.0
        new_color = TEAL
        new_box = FancyBboxPatch((new_x - 2.2, new_y - 0.5), 4.4, 1.0,
                                 boxstyle="round,pad=0.08",
                                 facecolor=new_color, edgecolor="none", zorder=3)
        ax.add_patch(new_box)
        ax.text(new_x, new_y, "new_processor()", ha="center", va="center",
                fontsize=11, color="white", weight="bold", zorder=4)

        # ── Old function box ──
        if show_old:
            old_y = 3.0
            old_x = 7.0
            old_alpha = 0.35 if i == 1 else 1.0
            old_box = FancyBboxPatch((old_x - 2.2, old_y - 0.5), 4.4, 1.0,
                                     boxstyle="round,pad=0.08",
                                     facecolor=ORANGE, edgecolor="none",
                                     alpha=old_alpha, zorder=3)
            ax.add_patch(old_box)
            ax.text(old_x, old_y, "old_processor()", ha="center", va="center",
                    fontsize=11, color="white", weight="bold",
                    alpha=min(old_alpha + 0.3, 1.0), zorder=4)
        else:
            # Strikethrough ghost
            old_y = 3.0
            old_x = 7.0
            ax.text(old_x, old_y, "old_processor()", ha="center", va="center",
                    fontsize=11, color=GREY, zorder=4,
                    multialignment="center")
            ax.plot([old_x - 1.8, old_x + 1.8], [old_y, old_y],
                    color=RED, lw=2.5, zorder=5)
            ax.text(old_x, old_y - 0.7, "removed ✓", ha="center", va="center",
                    fontsize=10, color=RED, zorder=5)

        # ── Arrows from callers to functions ──
        # All arrows converge on a single junction point left of each box,
        # marked with a filled circle. One final arrow goes from junction → box.
        new_junction_x = new_x - 2.2 - 0.5
        old_junction_x = 7.0 - 2.2 - 0.5

        for j, cy in enumerate(caller_ys):
            if j < migrated:
                jx, jy, col = new_junction_x, new_y, GREEN
            else:
                jx = old_junction_x if show_old else new_junction_x
                jy = 3.0 if show_old else new_y
                col = GREY if show_old else GREEN
            # Line from caller to junction (no arrowhead)
            ax.plot([caller_x, jx], [cy, jy],
                    color=col, lw=1.2, zorder=2)

        # Junction circles + final arrows
        for (jx, jy, box_x, col) in [
            (new_junction_x, new_y, new_x - 2.2, GREEN),
            *( [(old_junction_x, 3.0, 7.0 - 2.2, GREY)] if show_old else [] ),
        ]:
            circle = plt.Circle((jx, jy), 0.15, color=col, zorder=4)
            ax.add_patch(circle)
            ax.annotate("", xy=(box_x, jy), xytext=(jx + 0.15, jy),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8),
                        zorder=3)

        # ── Progress bar (phase 2 only) ──
        if i == 1:
            bar_y = 1.2
            bar_x0, bar_w = 2.0, 6.0
            ax.add_patch(FancyBboxPatch((bar_x0, bar_y - 0.2), bar_w, 0.4,
                                        boxstyle="round,pad=0.05",
                                        facecolor=LGREY, edgecolor=GREY, zorder=2))
            filled = bar_w * migrated / n
            ax.add_patch(FancyBboxPatch((bar_x0, bar_y - 0.2), filled, 0.4,
                                        boxstyle="round,pad=0.05",
                                        facecolor=GREEN, edgecolor="none", zorder=3))
            ax.text(bar_x0 + bar_w / 2, bar_y - 0.65,
                    f"{migrated} of {n} callers migrated",
                    ha="center", va="center", fontsize=12, color=DARK)

        # ── Phase title ──
        ax.text(5.0, 9.6, phase["title"], ha="center", va="center",
                fontsize=14, weight="bold", color=DARK, multialignment="center")
        ax.text(5.0, 9.0, phase["subtitle"], ha="center", va="center",
                fontsize=11, color="#555555", multialignment="center")

        # ── Divider between phases (drawn after layout, using axis bbox) ──
        # Deferred to after savefig — handled below via subplots_adjust

    fig.suptitle("Strangler Fig Pattern: Progressive Replacement",
                 fontsize=20, weight="bold", color=DARK, y=1.01)

    # Draw separators exactly between adjacent axes using their bboxes
    fig.canvas.draw()
    for i in range(2):
        x_right = axes[i].get_position().x1
        x_left  = axes[i + 1].get_position().x0
        x_mid   = (x_right + x_left) / 2
        fig.add_artist(plt.Line2D(
            [x_mid, x_mid], [0.04, 0.96],
            transform=fig.transFigure,
            color=GREY, lw=1.5, linestyle="--", zorder=10
        ))

    save(fig, "09_strangler_fig.png")


if __name__ == "__main__":
    print("Generating illustrations...")
    make_risk_value_matrix()
    make_strangler_fig()
    print("Done.")
