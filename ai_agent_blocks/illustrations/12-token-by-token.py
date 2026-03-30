"""
Illustration 12 — Token-by-token generation.
Horizontal token sequence with per-token probability bar charts below.

Run: python 12-token-by-token.py  →  saves 12-token-by-token.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Token sequence ──────────────────────────────────────────────────────────
tokens = ["The", "capital", "of", "France", "is", "Paris"]

# For each token: list of (label, probability) — chosen token listed first
distributions = [
    [("The", 0.72), ("A", 0.14), ("One", 0.08), ("Its", 0.06)],
    [("capital", 0.81), ("city", 0.11), ("largest", 0.05), ("main", 0.03)],
    [("of", 0.91), ("in", 0.05), ("within", 0.03), ("for", 0.01)],
    [("France", 0.88), ("Spain", 0.06), ("Italy", 0.04), ("Germany", 0.02)],
    [("is", 0.85), ("was", 0.08), ("remains", 0.05), (":", 0.02)],
    [("Paris", 0.94), ("Lyon", 0.03), ("Nice", 0.02), ("Marseille", 0.01)],
]

ACCENT   = "#2563eb"   # chosen token / bar
DIM      = "#cbd5e1"   # unchosen bars
TEXT_FG  = "#1e293b"
TEXT_MID = "#64748b"
TEXT_DIM = "#94a3b8"
BG       = "#ffffff"

N = len(tokens)
TOKEN_W  = 1.0          # width per token column
BAR_W    = 0.22         # width of each mini bar
BAR_H_SCALE = 1.2       # max bar height in data units

fig_w = N * TOKEN_W * 1.8
fig, ax = plt.subplots(figsize=(fig_w, 5.4))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(-0.3, N * TOKEN_W + 0.1)
ax.set_ylim(-0.15, 4.2)
ax.axis("off")

for i, (tok, dist) in enumerate(zip(tokens, distributions)):
    cx = i * TOKEN_W + TOKEN_W * 0.5          # center x of this column

    # ── Token box ────────────────────────────────────────────────────────────
    box_y    = 3.1
    box_h    = 0.52
    box_w    = TOKEN_W * 0.72
    rect = mpatches.FancyBboxPatch(
        (cx - box_w / 2, box_y), box_w, box_h,
        boxstyle="round,pad=0.04",
        linewidth=1.8, edgecolor=ACCENT, facecolor="#eff6ff",
    )
    ax.add_patch(rect)
    ax.text(cx, box_y + box_h / 2, tok,
            ha="center", va="center",
            fontsize=13, fontweight="bold", color=ACCENT,
            fontfamily="monospace")

    # ── Arrow to next token ──────────────────────────────────────────────────
    if i < N - 1:
        arrow_x0 = cx + box_w / 2
        arrow_x1 = cx + TOKEN_W - box_w / 2
        ax.annotate(
            "", xy=(arrow_x1, box_y + box_h / 2),
            xytext=(arrow_x0, box_y + box_h / 2),
            arrowprops=dict(arrowstyle="-|>", color=TEXT_DIM, lw=1.4),
        )

    # ── Probability bar chart ─────────────────────────────────────────────────
    n_bars = len(dist)
    total_bar_w = n_bars * BAR_W + (n_bars - 1) * 0.04
    bar_x_start = cx - total_bar_w / 2

    for j, (label, prob) in enumerate(dist):
        bx = bar_x_start + j * (BAR_W + 0.04)
        bh = prob * BAR_H_SCALE
        color = ACCENT if j == 0 else DIM
        ax.bar(bx + BAR_W / 2, bh, width=BAR_W, bottom=0.6,
               color=color, zorder=3)
        ax.text(bx + BAR_W / 2, 0.6 + bh + 0.04, f"{prob:.0%}",
                ha="center", va="bottom",
                fontsize=6.5, color=color if j == 0 else TEXT_MID,
                fontweight="bold" if j == 0 else "normal")
        ax.text(bx + BAR_W / 2, 0.52, label,
                ha="center", va="top",
                fontsize=6, color=TEXT_MID,
                fontfamily="monospace")

    # ── Connector: box → bars ────────────────────────────────────────────────
    ax.plot([cx, cx], [box_y, 0.6 + dist[0][1] * BAR_H_SCALE + 0.02],
            color=TEXT_DIM, linewidth=0.8, linestyle=":", zorder=1)

# ── Caption ──────────────────────────────────────────────────────────────────
ax.text(
    (N * TOKEN_W) / 2, 3.95,
    "Token-by-Token Generation",
    ha="center", va="bottom",
    fontsize=14, fontweight="bold", color=TEXT_FG,
)
ax.text(
    (N * TOKEN_W) / 2, 3.70,
    "At each step the model samples one token from a probability distribution over its vocabulary.",
    ha="center", va="bottom",
    fontsize=9.5, color=TEXT_MID,
)
ax.text(
    (N * TOKEN_W) / 2, 0.12,
    "Blue bar = chosen token    |    Grey bars = unchosen alternatives",
    ha="center", va="bottom",
    fontsize=8.5, color=TEXT_DIM,
)

plt.tight_layout(pad=0.4)
plt.savefig("12-token-by-token.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("Saved: 12-token-by-token.png")
