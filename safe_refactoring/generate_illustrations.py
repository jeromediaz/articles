"""
Generate all illustrations for "The Golden Rules of Refactoring" article.
Outputs PNG files to ./illustrations/
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Arc
import matplotlib.patheffects as pe
import numpy as np
import os

OUT = os.path.join(os.path.dirname(__file__), "illustrations")
os.makedirs(OUT, exist_ok=True)

# ── Global font defaults — ensures readability at 700px Medium display width
plt.rcParams.update({
    "font.size": 18,
    "axes.titlesize": 22,
    "axes.labelsize": 20,
    "xtick.labelsize": 16,
    "ytick.labelsize": 16,
    "legend.fontsize": 18,
})

# ── Shared style ────────────────────────────────────────────────────────────
BG      = "#FAFAF8"
DARK    = "#1A1A2E"
GREEN   = "#2ECC71"
RED     = "#E74C3C"
BLUE    = "#3498DB"
ORANGE  = "#E67E22"
PURPLE  = "#9B59B6"
GREY    = "#BDC3C7"
LGREY   = "#ECF0F1"
TEAL    = "#1ABC9C"

def base_fig(w=10, h=6):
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

def rounded_box(ax, x, y, w, h, color, text, fontsize=18, text_color="white", radius=0.05, alpha=1.0, bold=False):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle=f"round,pad={radius}",
                         facecolor=color, edgecolor="none", alpha=alpha, zorder=3)
    ax.add_patch(box)
    weight = "bold" if bold else "normal"
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize,
            color=text_color, weight=weight, zorder=4, wrap=True,
            multialignment="center")

def arrow(ax, x1, y1, x2, y2, color=DARK, lw=1.5, style="-|>"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw))

# ════════════════════════════════════════════════════════════════════════════
# 1. Safety Net Metaphor
# ════════════════════════════════════════════════════════════════════════════
def make_01_safety_net():
    fig, ax = base_fig(12, 6)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)

    # Title
    ax.text(6, 5.6, "Build Your Safety Net Before You Climb", ha="center", va="center",
            fontsize=24, weight="bold", color=DARK)

    # ── Left panel: climber ──
    ax.text(3, 5.1, "Rock Climbing", ha="center", fontsize=19, color=DARK, style="italic")

    # Rock face
    rock = patches.Polygon([[0.5,0.3],[5.5,0.3],[5.5,4.7],[0.5,4.7]], closed=True,
                            facecolor="#D5D8DC", edgecolor="#AAB7B8", lw=1.5)
    ax.add_patch(rock)

    # Rope lines (safety net)
    for y in [1.0, 1.8, 2.6, 3.4]:
        ax.plot([1.0, 5.0], [y, y], color=ORANGE, lw=4, alpha=0.85, zorder=3)
    ax.plot([3.0, 3.0], [0.3, 4.5], color=ORANGE, lw=4, alpha=0.85, zorder=3)
    ax.text(3.0, 0.05, "Safety ropes in place", ha="center", fontsize=21,
            color=ORANGE, weight="bold")

    # Climber figure (stick)
    cx, cy = 3.0, 3.8
    ax.plot(cx, cy+0.35, 'o', ms=14, color=BLUE, zorder=5)        # head
    ax.plot([cx, cx], [cy-0.3, cy+0.2], color=BLUE, lw=3, zorder=5)  # body
    ax.plot([cx-0.3, cx+0.3], [cy, cy], color=BLUE, lw=3, zorder=5)  # arms
    ax.plot([cx, cx-0.25], [cy-0.3, cy-0.7], color=BLUE, lw=3, zorder=5)
    ax.plot([cx, cx+0.25], [cy-0.3, cy-0.7], color=BLUE, lw=3, zorder=5)

    # Green check
    ax.text(4.8, 4.5, "✓", fontsize=33, color=GREEN, weight="bold", zorder=6)

    # ── Divider ──
    ax.plot([6, 6], [0.3, 5.3], color=GREY, lw=1.5, ls="--")

    # ── Right panel: developer ──
    ax.text(9, 5.1, "Software Refactoring", ha="center", fontsize=19, color=DARK, style="italic")

    # Code editor background
    editor = FancyBboxPatch((6.5, 0.4), 5.0, 4.3, boxstyle="round,pad=0.1",
                            facecolor="#2C3E50", edgecolor="#1A252F", lw=1.5)
    ax.add_patch(editor)

    # Editor title bar
    ax.add_patch(FancyBboxPatch((6.5, 4.2), 5.0, 0.5, boxstyle="square,pad=0",
                                facecolor="#1A252F", edgecolor="none"))
    for cx2, col in [(7.0, RED), (7.4, ORANGE), (7.8, GREEN)]:
        ax.plot(cx2, 4.45, 'o', ms=6, color=col, zorder=5)
    ax.text(9.0, 4.45, "test_payment.py", ha="center", fontsize=19,
            color="#95A5A6", zorder=5)

    # Test lines (green = passing) — larger font for legibility
    test_lines = [
        ("def test_charge_returns_receipt():", GREEN),
        ("  result = processor.charge(card, 100)", "#ECF0F1"),
        ("  assert result.status == 'success'  ✓", GREEN),
        ("  assert result.receipt_id is not None  ✓", GREEN),
        ("def test_invalid_card_raises_error():", GREEN),
        ("  # ✓  PASSING", GREEN),
    ]
    for i, (line, col) in enumerate(test_lines):
        ax.text(6.7, 3.85 - i*0.52, line, fontsize=22, color=col,
                fontfamily="monospace", va="center", zorder=5)

    # Green check
    ax.text(10.8, 4.5, "✓", fontsize=33, color=GREEN, weight="bold", zorder=6)
    ax.text(9.0, 0.1, "Tests written before touching code", ha="center",
            fontsize=21, color=GREEN, weight="bold")

    save(fig, "01_safety_net.png")


# ════════════════════════════════════════════════════════════════════════════
# 2. Behavioral vs Implementation Tests
# ════════════════════════════════════════════════════════════════════════════
def make_02_behavioral_vs_impl():
    fig, ax = base_fig(11, 7)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)

    ax.text(5.5, 6.6, "Behavioral vs. Implementation Tests", ha="center",
            fontsize=24, weight="bold", color=DARK)

    # ── Left: implementation-coupled ──
    ax.text(2.2, 6.1, "[X]  Implementation-coupled test", ha="center",
            fontsize=18, color=RED, weight="bold")

    # Test box
    rounded_box(ax, 2.2, 5.2, 4.0, 0.8, RED, "test_payment_calls_stripe_client()",
                fontsize=18, radius=0.03)

    # Three internal implementations (v1, v2, v3) — arrows point to test
    impl_colors = ["#E8DAEF", "#D5E8D4", "#DAE8FC"]
    impl_labels = ["Impl v1", "Impl v2", "Impl v3"]
    for i, (col, lbl) in enumerate(zip(impl_colors, impl_labels)):
        ix = 1.0 + i * 1.5
        rounded_box(ax, ix, 3.5, 1.2, 0.9, col, lbl, fontsize=18, text_color=DARK, radius=0.04)
        arrow(ax, ix, 4.0, 2.5 - (ix-2.5)*0.3, 4.8, color=RED, lw=1.5)

    # Red X badges
    for i in range(3):
        ix = 1.0 + i * 1.5
        ax.text(ix + 0.45, 4.1, "✗", fontsize=21, color=RED, weight="bold", zorder=6)

    ax.text(2.2, 2.2, "Each internal change\nbreaks the test →\nnoise, not signal",
            ha="center", fontsize=18, color=RED, style="italic",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#FADBD8", edgecolor=RED, alpha=0.6))

    # ── Divider ──
    ax.plot([5.5, 5.5], [0.4, 6.4], color=GREY, lw=2, ls="--")
    ax.text(5.5, 0.15, "vs", ha="center", fontsize=19, color=GREY, weight="bold")

    # ── Right: behavioral ──
    ax.text(8.8, 6.1, "[OK]  Behavioral test", ha="center",
            fontsize=18, color=GREEN, weight="bold")

    # Test box (stable, green)
    rounded_box(ax, 8.8, 5.2, 4.0, 0.8, GREEN, "test_valid_payment_returns_receipt()",
                fontsize=18, radius=0.03)

    # Three internal implementations — all pass
    impl_labels2 = ["Impl v1", "Impl v2", "Impl v3"]
    for i, (col, lbl) in enumerate(zip(impl_colors, impl_labels2)):
        ix = 8.5 + i * 1.5
        rounded_box(ax, ix, 3.5, 1.2, 0.9, col, lbl, fontsize=18, text_color=DARK, radius=0.04)
        arrow(ax, ix, 4.0, 8.8 - (ix-8.8)*0.25, 4.8, color=GREEN, lw=1.5)
        ax.text(ix + 0.45, 4.1, "✓", fontsize=21, color=GREEN, weight="bold", zorder=6)

    ax.text(8.8, 2.2, "Internals change freely.\nTest stays green →\nreal regressions surface",
            ha="center", fontsize=18, color="#1E8449", style="italic",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#D5F5E3", edgecolor=GREEN, alpha=0.6))

    # Observable output arrow (right panel)
    ax.text(8.8, 1.6, "Output: status='success', receipt_id != None",
            ha="center", fontsize=18, color=DARK, fontfamily="monospace",
            bbox=dict(boxstyle="round,pad=0.2", facecolor=LGREY, edgecolor=GREY))

    save(fig, "02_behavioral_vs_impl.png")


# ════════════════════════════════════════════════════════════════════════════
# 3. Code Archaeology
# ════════════════════════════════════════════════════════════════════════════
def make_03_code_archaeology():
    fig, ax = base_fig(11, 7.5)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7.5)

    ax.text(5.5, 7.1, "Code Archaeology: What Hides in the Layers", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    strata = [
        ("#2C3E50", "white",   "CURRENT CODE",                  "git log -p",            6.0, 5.7),
        ("#5D6D7E", "white",   "[bug]  Production incident fix", "commit: 3 months ago",  5.3, 4.85),
        ("#7F8C8D", "white",   "[law]  Compliance requirement",  "commit: 8 months ago",  4.6, 4.05),
        ("#95A5A6", DARK,      "[perf] Performance trade-off",   "commit: 14 months ago", 3.9, 3.25),
        ("#BDC3C7", DARK,      "[???]  Undocumented edge case",  "commit: 2 years ago",   3.2, 2.45),
        ("#D5D8DC", DARK,      "[arch] Original architecture",   "commit: initial",       2.5, 1.65),
    ]

    layer_h = 0.72
    for bg, fg, label, commit, y, _ in strata:
        left = 1.0
        width = 9.0
        rect = patches.Rectangle((left, y - layer_h/2), width, layer_h,
                                  facecolor=bg, edgecolor="#1A1A2E", lw=0.8, zorder=3)
        ax.add_patch(rect)
        ax.text(left + 0.3, y, label, va="center", fontsize=19, color=fg,
                weight="bold", zorder=4)
        ax.text(left + width - 0.2, y, commit, va="center", ha="right",
                fontsize=18, color=fg, style="italic", zorder=4)

    # Developer figure at top with shovel
    cx, cy = 2.0, 6.4
    ax.plot(cx, cy+0.22, 'o', ms=12, color=BLUE, zorder=6)
    ax.plot([cx, cx], [cy-0.2, cy+0.14], color=BLUE, lw=2.5, zorder=6)
    ax.plot([cx-0.22, cx+0.22], [cy, cy], color=BLUE, lw=2.5, zorder=6)
    ax.plot([cx, cx-0.18], [cy-0.2, cy-0.5], color=BLUE, lw=2.5, zorder=6)
    ax.plot([cx, cx+0.18], [cy-0.2, cy-0.5], color=BLUE, lw=2.5, zorder=6)
    # shovel
    ax.plot([cx+0.22, cx+0.55], [cy+0.05, cy-0.35], color="#7F8C8D", lw=2, zorder=6)
    ax.add_patch(patches.Ellipse((cx+0.6, cy-0.38), 0.18, 0.12, angle=35,
                                  facecolor="#7F8C8D", zorder=6))

    ax.text(cx + 0.8, cy + 0.1, "git log -p", fontsize=22, color=ORANGE,
            fontfamily="monospace", weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#FEF9E7", edgecolor=ORANGE))

    # Down arrow
    ax.annotate("", xy=(5.5, 1.2), xytext=(5.5, 0.7),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=2))
    ax.text(5.5, 0.45, "Understand why before you change anything",
            ha="center", fontsize=19.5, color=DARK, style="italic", weight="bold")

    save(fig, "03_code_archaeology.png")


# ════════════════════════════════════════════════════════════════════════════
# 3b. Cost of skipping Rule 2
# ════════════════════════════════════════════════════════════════════════════
def make_03b_production_incident():
    fig, ax = base_fig(12, 5.5)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.5)

    ax.text(6, 5.15, "What Happens When You Skip Rule 2", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    # ── Panel 1 ──
    ax.add_patch(FancyBboxPatch((0.3, 0.4), 4.8, 4.4, boxstyle="round,pad=0.15",
                                facecolor=LGREY, edgecolor=GREY, lw=1.5))
    ax.text(2.7, 4.5, "Developer refactors quickly", ha="center", fontsize=19,
            color=DARK, weight="bold")
    ax.text(2.7, 3.9, '"This looks messy, I\'ll clean it up"', ha="center",
            fontsize=18, color="#555", style="italic")

    # Dev at laptop
    ax.add_patch(FancyBboxPatch((1.3, 1.5), 2.8, 1.8, boxstyle="round,pad=0.1",
                                facecolor="#2C3E50", edgecolor="#1A252F", lw=1.5))
    ax.text(2.7, 3.1, "payment_processor.py", ha="center", fontsize=22,
            color="#95A5A6", fontfamily="monospace")
    code_lines = [
        ("# removed: old tax rounding logic", RED),
        ("# 'looked wrong' -- deleted", RED),
        ("return total * (1 + tax_rate)", "#ECF0F1"),
    ]
    for i, (line, col) in enumerate(code_lines):
        ax.text(1.5, 2.75 - i * 0.48, line, fontsize=22, color=col,
                fontfamily="monospace", va="center", zorder=5)

    ax.text(2.7, 1.4, "✓  Tests passing  ✓  Shipped", ha="center",
            fontsize=18, color=GREEN, weight="bold")

    # ── Arrow ──
    ax.annotate("", xy=(6.9, 2.6), xytext=(5.4, 2.6),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.5))
    ax.text(6.15, 2.95, "in\nprod", ha="center", fontsize=19, color=RED, weight="bold")

    # ── Panel 2 ──
    ax.add_patch(FancyBboxPatch((7.0, 0.4), 4.7, 4.4, boxstyle="round,pad=0.15",
                                facecolor="#FADBD8", edgecolor=RED, lw=2))
    ax.text(9.35, 4.5, "!! Production alert", ha="center", fontsize=19,
            color=RED, weight="bold")
    ax.text(9.35, 3.9, "Customer invoices are wrong", ha="center",
            fontsize=18, color=RED, style="italic")

    ax.add_patch(FancyBboxPatch((7.6, 1.5), 3.5, 2.1, boxstyle="round,pad=0.1",
                                facecolor="white", edgecolor=RED, lw=1.5))
    incident_lines = [
        ("ERROR: Invoice total mismatch", RED),
        ("Expected: $107.35  (with rounding)", "#E74C3C"),
        ("Got:      $107.40  (without)", "#E74C3C"),
        ("Affected: 12,400 customers", DARK),
    ]
    for i, (line, col) in enumerate(incident_lines):
        ax.text(7.8, 3.35 - i * 0.5, line, fontsize=22, color=col,
                fontfamily="monospace", va="center")

    ax.text(9.35, 1.15, "The code looked wrong. It wasn't.", ha="center",
            fontsize=19.5, color=DARK, weight="bold", style="italic")

    save(fig, "03b_production_incident.png")


# ════════════════════════════════════════════════════════════════════════════
# 4. Focus Filter Funnel
# ════════════════════════════════════════════════════════════════════════════
def make_04_focus_filter():
    fig, ax = base_fig(10, 6.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)

    ax.text(5, 6.1, "Define One Clear Objective", ha="center",
            fontsize=22.5, weight="bold", color=DARK)
    ax.text(5, 5.65, "Pick one. The rest will wait.", ha="center",
            fontsize=18, color="#555", style="italic")

    # Input objectives
    inputs = [
        (1.2, 4.5, BLUE,   "Readability"),
        (3.2, 4.5, PURPLE, "Decoupling"),
        (6.8, 4.5, ORANGE, "Performance"),
        (8.8, 4.5, TEAL,   "Testability"),
    ]
    for x, y, col, lbl in inputs:
        rounded_box(ax, x, y, 1.7, 0.7, col, lbl, fontsize=18, radius=0.08)

    # Funnel shape
    funnel_x = [2.0, 8.0, 6.2, 5.8, 5.8, 4.2, 4.2, 2.0]
    funnel_y = [4.1, 4.1, 2.8, 2.8, 2.0, 2.0, 2.8, 2.8]
    ax.fill(funnel_x, funnel_y, color="#D5D8DC", alpha=0.5, zorder=2)
    ax.plot(funnel_x + [funnel_x[0]], funnel_y + [funnel_y[0]],
            color=GREY, lw=2, zorder=3)

    # Arrows going into funnel
    for x, y, col, _ in inputs:
        ax.annotate("", xy=(5.0, 2.85), xytext=(x, 4.1),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=2.5,
                                   connectionstyle="arc3,rad=0.0"))

    # Selected output
    rounded_box(ax, 5.0, 1.35, 2.2, 0.8, PURPLE, "Decoupling\n← selected", fontsize=18,
                radius=0.08, bold=True)
    arrow(ax, 5.0, 2.0, 5.0, 1.75, color=PURPLE, lw=2.5)

    # Greyed-out others
    ax.text(2.0, 1.8, "Readability\n→ later", ha="center", fontsize=19,
            color=GREY, style="italic")
    ax.text(8.0, 1.8, "Performance\n→ later", ha="center", fontsize=19,
            color=GREY, style="italic")

    # Bottom note
    ax.text(5.0, 0.55, "One objective = one PR = one reviewable, reversible change",
            ha="center", fontsize=18, color=DARK,
            bbox=dict(boxstyle="round,pad=0.3", facecolor=LGREY, edgecolor=GREY))

    save(fig, "04_focus_filter.png")


# ════════════════════════════════════════════════════════════════════════════
# 5. Green Baseline Timeline
# ════════════════════════════════════════════════════════════════════════════
def make_05_green_baseline():
    fig, ax = base_fig(12, 5)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)

    ax.text(6, 4.6, "Establish Your Green Baseline Before Refactoring", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    phases = [
        (1.5, RED,   "(1) Failing\ntests",      "Unacceptable.\nFix them first.",      "✗"),
        (5.0, GREEN, "(2) All green\n(baseline)", "Your contract is set.\nStart refactoring.", "✓"),
        (9.5, BLUE,  "(3) Refactoring\nin progress", "If red appears →\nyou caused it.", "→"),
    ]

    bar_y = 2.5
    bar_h = 1.0

    # Draw timeline line
    ax.plot([0.5, 11.5], [bar_y, bar_y], color=GREY, lw=3, zorder=1)

    for x, col, title, desc, icon in phases:
        # Circle on timeline
        ax.plot(x, bar_y, 'o', ms=22, color=col, zorder=4)
        ax.text(x, bar_y, icon, ha="center", va="center", fontsize=19,
                color="white", weight="bold", zorder=5)
        # Title above
        ax.text(x, bar_y + 1.1, title, ha="center", va="bottom", fontsize=19,
                color=col, weight="bold", multialignment="center")
        # Desc below
        ax.text(x, bar_y - 1.0, desc, ha="center", va="top", fontsize=19,
                color=DARK, multialignment="center", style="italic")

    # "Your contract" callout on green
    ax.annotate("Your contract", xy=(5.0, bar_y + 0.5), xytext=(5.0, 4.2),
                ha="center", fontsize=18, color=GREEN, weight="bold",
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.5))

    # Refactoring zone shading
    ax.add_patch(patches.Rectangle((7.0, bar_y - 0.5), 4.5, 1.0,
                                   facecolor=BLUE, alpha=0.08, zorder=2))
    ax.text(11.2, bar_y, "⚠", fontsize=21, color=RED, va="center", zorder=5)

    save(fig, "05_green_baseline.png")


# ════════════════════════════════════════════════════════════════════════════
# 6. Commit Message Comparison
# ════════════════════════════════════════════════════════════════════════════
def make_06_commit_message():
    fig, ax = base_fig(12, 7.5)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.5)

    ax.text(6.0, 7.1, "Document the Intent, Not Just the What", ha="center",
            fontsize=24, weight="bold", color=DARK)

    # ── Left: bad commit — light background for legibility ──
    ax.text(2.8, 6.6, "[X]  What  (not helpful)", ha="center", fontsize=19.5,
            color=RED, weight="bold")
    ax.add_patch(FancyBboxPatch((0.3, 0.6), 5.2, 5.7, boxstyle="round,pad=0.2",
                                facecolor="#F9EBEA", edgecolor=RED, lw=2.5))
    bad_lines = [
        ("$ git log --oneline", "#7F8C8D"),
        ("a3f91c2  refactor: rename variables", "#922B21"),
        ("         and extract methods", "#922B21"),
        ("Changed files:", "#5D6D7E"),
        ("  billing_service.py  (+47 -31)", "#5D6D7E"),
        ("  user_account.py     (+12 -8)", "#5D6D7E"),
    ]
    for i, (line, col) in enumerate(bad_lines):
        ax.text(0.55, 5.7 - i * 0.66, line, fontsize=22, color=col,
                fontfamily="monospace", va="center", zorder=5)

    ax.text(2.8, 0.25, "The diff already shows this.\nWhy was it done?",
            ha="center", fontsize=18, color=RED, style="italic")

    # ── Divider ──
    ax.plot([6.2, 6.2], [0.4, 6.9], color=GREY, lw=2, ls="--")

    # ── Right: good commit — light background for legibility ──
    ax.text(9.4, 6.6, "[OK]  Why  (useful)", ha="center", fontsize=19.5,
            color=GREEN, weight="bold")
    ax.add_patch(FancyBboxPatch((6.5, 0.6), 5.2, 5.7, boxstyle="round,pad=0.2",
                                facecolor="#EAFAF1", edgecolor=GREEN, lw=2.5))
    good_lines = [
        ("$ git log --oneline", "#7F8C8D"),
        ("a3f91c2  refactor(billing): decouple", "#1A5276"),
        ("  charge logic from session state", "#1A5276"),
        ("Billing was reading from user session,", DARK),
        ("making async processing impossible.", DARK),
        ("Enables: async jobs + easier tests.", "#1A8A50"),
    ]
    for i, (line, col) in enumerate(good_lines):
        ax.text(6.65, 5.7 - i * 0.66, line, fontsize=22, color=col,
                fontfamily="monospace", va="center", zorder=5)

    ax.text(9.4, 0.25, "Problem solved. Constraint removed. Future unlocked.",
            ha="center", fontsize=18, color=GREEN, style="italic")

    save(fig, "06_commit_message.png")


# ════════════════════════════════════════════════════════════════════════════
# 6b. Early Communication vs Late Merge Conflict
# ════════════════════════════════════════════════════════════════════════════
def make_06b_communication():
    fig, ax = base_fig(12, 5.5)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.5)

    ax.text(6, 5.15, "Communicate Early — Avoid the Merge Collision", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    def draw_venn(ax, cx, cy, r, col_a, col_b, col_overlap, label_a, label_b,
                  overlap_label, overlap_color, title, title_color):
        # Circle A
        ca = plt.Circle((cx - r*0.6, cy), r, facecolor=col_a, alpha=0.45,
                         edgecolor="none", zorder=2)
        # Circle B
        cb = plt.Circle((cx + r*0.6, cy), r, facecolor=col_b, alpha=0.45,
                         edgecolor="none", zorder=2)
        ax.add_patch(ca)
        ax.add_patch(cb)
        ax.text(cx - r * 1.1, cy, label_a, ha="center", va="center", fontsize=19,
                color=DARK, weight="bold", zorder=4)
        ax.text(cx + r * 1.1, cy, label_b, ha="center", va="center", fontsize=19,
                color=DARK, weight="bold", zorder=4)
        ax.text(cx, cy, overlap_label, ha="center", va="center", fontsize=19,
                color=overlap_color, weight="bold", zorder=5)
        ax.text(cx, cy + r + 0.45, title, ha="center", fontsize=19,
                color=title_color, weight="bold")

    draw_venn(ax, cx=2.8, cy=2.4, r=1.2,
              col_a=BLUE, col_b=TEAL,
              col_overlap=LGREY,
              label_a="Team A\nchanges", label_b="Team B\nchanges",
              overlap_label="overlap\ndetected\nearly [OK]",
              overlap_color=GREEN,
              title="[OK]  Shared draft PR opened early",
              title_color=GREEN)
    ax.text(2.8, 0.75, "Overlap caught in review.\nNo wasted work.",
            ha="center", fontsize=18, color=GREEN, style="italic")

    # Divider
    ax.plot([6, 6], [0.4, 5.0], color=GREY, lw=1.5, ls="--")

    draw_venn(ax, cx=9.2, cy=2.4, r=1.2,
              col_a=BLUE, col_b=TEAL,
              col_overlap=LGREY,
              label_a="Team A\nchanges", label_b="Team B\nchanges",
              overlap_label="!! CONFLICT",
              overlap_color=RED,
              title="[X]  Discovered at merge time",
              title_color=RED)
    ax.text(9.2, 0.72, "Work duplicated. Trust eroded.\nSomeone's PR gets scrapped.",
            ha="center", fontsize=18, color=RED, style="italic")

    save(fig, "06b_communication.png")


# ════════════════════════════════════════════════════════════════════════════
# 7. Risk vs Value Matrix
# ════════════════════════════════════════════════════════════════════════════
def make_07_risk_value_matrix():
    fig, ax = base_fig(10, 8)
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-0.5, 8.5)

    ax.text(5, 8.1, "Weigh Risk Against Value", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    # Axes
    ax.annotate("", xy=(10.3, 0.5), xytext=(0.5, 0.5),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=2))
    ax.annotate("", xy=(0.5, 7.8), xytext=(0.5, 0.5),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=2))
    ax.text(10.4, 0.5, "Value →", va="center", fontsize=19.5, color=DARK, weight="bold")
    ax.text(0.5, 7.9, "Risk →", ha="center", fontsize=19.5, color=DARK, weight="bold")

    # Grid lines
    for v in [5.5]: # midpoint x
        ax.plot([v, v], [0.5, 7.6], color=GREY, lw=1, ls="--", alpha=0.6)
    for v in [4.15]: # midpoint y
        ax.plot([0.5, 10.2], [v, v], color=GREY, lw=1, ls="--", alpha=0.6)

    quadrants = [
        # x_center, y_center, bg, label, sublabel
        (3.0, 2.3, "#D5F5E3", "Deprioritize",   "Low value, low risk."),
        (8.0, 2.3, "#D6EAF8", "Do it",          "High value, low risk."),
        (3.0, 6.0, "#FDEBD0", "Plan carefully", "Low value, high risk."),
        (8.0, 6.0, "#FADBD8", "Avoid",           "High risk, unclear value."),
    ]
    for x, y, col, lbl, sub in quadrants:
        ax.add_patch(patches.Rectangle((x - 2.3, y - 1.6), 4.6, 3.2,
                                       facecolor=col, alpha=0.55, zorder=1))
        ax.text(x, y, lbl, ha="center", fontsize=22, weight="bold",
                color=DARK, zorder=3)
        ax.text(x, y - 0.65, sub, ha="center", fontsize=18, color="#444",
                style="italic", multialignment="center", zorder=3)

    # Example data points
    examples = [
        (7.2, 1.2, BLUE,   "Small isolated\nmodule cleanup"),
        (8.8, 3.0, TEAL,   "Extract shared helper"),
        (2.0, 5.8, ORANGE, "Rename public API"),
        (7.0, 6.8, RED,    "Full arch overhaul\nmid-release"),
    ]
    for x, y, col, lbl in examples:
        ax.plot(x, y, 'o', ms=14, color=col, zorder=5)
        ax.text(x + 0.45, y, lbl, fontsize=19, va="center", color=col,
                weight="bold", zorder=6)

    ax.text(0.5, 0.1, "Low", ha="center", fontsize=19, color=GREY)
    ax.text(10.2, 0.1, "High", ha="center", fontsize=19, color=GREY)
    ax.text(0.1, 0.5, "Low", ha="center", fontsize=19, color=GREY, rotation=90)
    ax.text(0.1, 7.6, "High", ha="center", fontsize=19, color=GREY, rotation=90)

    save(fig, "07_risk_value_matrix.png")


# ════════════════════════════════════════════════════════════════════════════
# 8. Boy Scout Rule: Incremental vs Heroic
# ════════════════════════════════════════════════════════════════════════════
def make_08_boy_scout():
    fig, ax = base_fig(11, 6)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    ax.set_xlabel("Time →", fontsize=19.5, color=DARK, labelpad=8)
    ax.set_ylabel("Code Complexity / Debt", fontsize=19.5, color=DARK, labelpad=8)
    ax.set_title("The Boy Scout Rule: Small Improvements Compound", fontsize=22.5,
                 fontweight="bold", color=DARK, pad=12)

    t = np.linspace(0, 10, 200)

    # Heroic rewrite: flat then big drop then flat again
    heroic = np.where(t < 7, 8.0 + 0.05*t, np.where(t < 7.5, 8.35 - (t-7)*12, 2.3 + 0.02*(t-7.5)))
    # Add noise / risk spikes before the drop
    heroic_noisy = heroic.copy()
    heroic_noisy[100:140] += np.random.RandomState(42).uniform(-0.3, 0.8, 40)

    # Boy Scout: gradual decline with small steps
    boy_scout = 8.0 * np.exp(-0.18 * t) + 1.5
    boy_scout_noisy = boy_scout + np.random.RandomState(7).uniform(-0.15, 0.15, 200)

    ax.plot(t, heroic_noisy, color=RED, lw=2.5, label="Heroic big-bang rewrite", zorder=3)
    ax.plot(t, boy_scout_noisy, color=GREEN, lw=2.5, label="Boy Scout incremental cleanup", zorder=3)

    # Shade danger zone for heroic
    ax.axvspan(6.5, 8.0, alpha=0.08, color=RED, label="_nolegend_")
    ax.text(7.25, 7.5, "*** Risky\ncutover", ha="center", fontsize=19,
            color=RED, style="italic",
            bbox=dict(boxstyle="round,pad=0.2", facecolor=BG, edgecolor=RED, alpha=0.8))

    # Annotate endpoints
    ax.plot(9.9, heroic[-1], 'o', ms=8, color=RED, zorder=5)
    ax.plot(9.9, boy_scout[-1], 'o', ms=8, color=GREEN, zorder=5)
    ax.text(10.05, heroic[-1], f"{heroic[-1]:.1f}", fontsize=19, color=RED, va="center")
    ax.text(10.05, boy_scout[-1], f"{boy_scout[-1]:.1f}", fontsize=19, color=GREEN, va="center")

    ax.set_xlim(-0.3, 11.5)
    ax.set_ylim(0, 10)
    ax.tick_params(colors=DARK)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color(GREY)

    legend = ax.legend(fontsize=18, framealpha=0.8, loc="upper right")
    legend.get_frame().set_facecolor(BG)

    ax.text(1.5, 5.8, "Consistent small\nimprovements", fontsize=19,
            color=GREEN, style="italic", ha="center", weight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor=BG, edgecolor=GREEN, alpha=0.8))
    ax.text(4.5, 9.2, "Flat + risky wait\nbefore big drop", fontsize=19,
            color=RED, style="italic", ha="center", weight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor=BG, edgecolor=RED, alpha=0.8))

    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    save(fig, "08_boy_scout.png")


# ════════════════════════════════════════════════════════════════════════════
# 9. Strangler Fig Pattern
# ════════════════════════════════════════════════════════════════════════════
def make_09_strangler_fig():
    fig, ax = base_fig(12, 6.5)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.5)

    ax.text(6, 6.1, "The Strangler Fig Pattern: Progressive Replacement", ha="center",
            fontsize=22.5, weight="bold", color=DARK)

    phases = [
        (2.0,  "Phase 1", "Old + New\ncoexist",        ["old_processor()", "new_processor()"], [RED, GREEN]),
        (6.0,  "Phase 2", "Gradual migration\n3 of 7 moved", ["old_processor()", "new_processor()"], [RED, GREEN]),
        (10.0, "Phase 3", "Old code\nremoved",         ["new_processor()"], [GREEN]),
    ]

    for px, title, subtitle, fns, colors in phases:
        # Phase box
        ax.add_patch(FancyBboxPatch((px - 1.5, 1.0), 3.1, 4.3,
                                   boxstyle="round,pad=0.15",
                                   facecolor=LGREY, edgecolor=GREY, lw=1.5))
        ax.text(px, 5.55, title, ha="center", fontsize=21, weight="bold", color=DARK)
        ax.text(px, 4.65, subtitle, ha="center", fontsize=19, color="#444",
                style="italic", multialignment="center")

        # Function boxes
        for j, (fn, col) in enumerate(zip(fns, colors)):
            fy = 3.6 - j * 1.2
            rounded_box(ax, px, fy, 2.6, 0.75, col, fn, fontsize=18, radius=0.06,
                        alpha=0.85 if col != RED or len(fns) == 1 else 0.4)

        # Callers (Phase 2 only)
        if "3 of 7" in subtitle:
            # show progress bar
            bar_x, bar_y, bar_w = px - 1.1, 1.2, 2.2
            ax.add_patch(patches.Rectangle((bar_x, bar_y), bar_w, 0.35,
                                           facecolor=LGREY, edgecolor=GREY, lw=1))
            ax.add_patch(patches.Rectangle((bar_x, bar_y), bar_w * 3/7, 0.35,
                                           facecolor=GREEN, edgecolor="none"))
            ax.text(px, bar_y + 0.18, "3 / 7 callers migrated", ha="center",
                    fontsize=18, color=DARK, va="center", zorder=5, weight="bold")

        elif "Phase 1" in title:
            ax.text(px, 1.55, "All callers -> old_processor()", ha="center",
                    fontsize=18, color=RED, style="italic")

        elif "Phase 3" in title:
            ax.text(px, 1.55, "All callers -> new_processor() ✓", ha="center",
                    fontsize=18, color=GREEN, style="italic")

    # Arrows between phases
    for ax_from, ax_to in [(3.55, 4.45), (7.55, 8.45)]:
        ax.annotate("", xy=(ax_to, 3.0), xytext=(ax_from, 3.0),
                    arrowprops=dict(arrowstyle="-|>", color=DARK, lw=2))

    ax.text(4.0, 3.35, "Add new alongside old", ha="center", fontsize=19, color=DARK, weight="bold")
    ax.text(8.0, 3.35, "Migrate & verify", ha="center", fontsize=19, color=DARK, weight="bold")

    save(fig, "09_strangler_fig.png")


# ════════════════════════════════════════════════════════════════════════════
# 10. Interface Contract
# ════════════════════════════════════════════════════════════════════════════
def make_10_interface_contract():
    fig, axes = plt.subplots(1, 2, figsize=(11, 6))
    fig.patch.set_facecolor(BG)
    fig.suptitle("Don't Break the Interface Contract", fontsize=22.5,
                 fontweight="bold", color=DARK, y=0.97)

    consumers = [
        (-2.8,  1.2, "Mobile\nClient"),
        (-2.8, -1.2, "Other\nTeam's Code"),
        ( 2.8,  1.2, "Internal\nService A"),
        ( 2.8, -1.2, "CLI Tool"),
    ]

    for idx, (ax2, scenario) in enumerate(zip(axes, ["safe", "broken"])):
        ax2.set_facecolor(BG)
        ax2.set_xlim(-4.5, 4.5)
        ax2.set_ylim(-3.2, 3.2)
        ax2.axis("off")

        is_broken = scenario == "broken"
        center_col = RED if is_broken else GREEN
        edge_col   = RED if is_broken else GREEN
        title      = "[X]  Interface changed" if is_broken else "[OK]  Refactoring stays inside boundary"
        title_col  = RED if is_broken else GREEN

        ax2.set_title(title, fontsize=21, color=title_col, weight="bold", pad=10)

        # Central API box — larger for emphasis
        central = FancyBboxPatch((-1.3, -0.85), 2.6, 1.7, boxstyle="round,pad=0.15",
                                 facecolor=center_col, edgecolor="none", alpha=0.85, zorder=3)
        ax2.add_patch(central)
        ax2.text(0, 0.0, "Public API /\nInterface", ha="center", va="center",
                 fontsize=18, color="white", weight="bold", zorder=4)

        if not is_broken:
            # Inner box (refactoring happens inside)
            inner = FancyBboxPatch((-0.7, -0.45), 1.4, 0.9, boxstyle="round,pad=0.08",
                                   facecolor="#1A8A50", edgecolor="none", alpha=0.6, zorder=5)
            ax2.add_patch(inner)
            ax2.text(0, 0.0, "internals\nrefactored", ha="center", va="center",
                     fontsize=18, color="white", zorder=6)

        for cx, cy, lbl in consumers:
            rounded_box(ax2, cx, cy, 1.6, 0.7, BLUE, lbl, fontsize=18, radius=0.06)
            # Arrow direction
            dx = 0 - cx
            dy = 0 - cy
            length = np.sqrt(dx**2 + dy**2)
            dx_n, dy_n = dx/length, dy/length
            start_x = cx + dx_n * 0.85
            start_y = cy + dy_n * 0.35
            end_x   = 0 - dx_n * 1.15
            end_y   = 0 - dy_n * 0.75

            arrow_col = RED if is_broken else GREEN
            ax2.annotate("", xy=(end_x, end_y), xytext=(start_x, start_y),
                         arrowprops=dict(arrowstyle="-|>" if not is_broken else "->",
                                         color=arrow_col, lw=1.8 if not is_broken else 1.2,
                                         linestyle="-" if not is_broken else "--"))
            if is_broken:
                # Red X on arrows
                mid_x = (start_x + end_x) / 2
                mid_y = (start_y + end_y) / 2
                ax2.text(mid_x, mid_y, "✗", fontsize=18, color=RED, ha="center",
                         va="center", weight="bold", zorder=7)

        label = ("Interface boundary respected:\nconsumers unaware of any change",
                 "Signature changed:\nall consumers break")[is_broken]
        ax2.text(0, -2.9, label, ha="center", fontsize=19.5,
                 color=title_col, weight="bold", multialignment="center")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    save(fig, "10_interface_contract.png")


# ── Run all ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Generating illustrations...")
    make_01_safety_net()
    make_02_behavioral_vs_impl()
    make_03_code_archaeology()
    make_03b_production_incident()
    make_04_focus_filter()
    make_05_green_baseline()
    make_06_commit_message()
    make_06b_communication()
    make_07_risk_value_matrix()
    make_08_boy_scout()
    make_09_strangler_fig()
    make_10_interface_contract()
    print(f"\nDone. All illustrations saved to {OUT}/")
