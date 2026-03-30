"""
Illustration 11 — Function-calling round-trip sequence diagram.
Python/matplotlib — full color control, white background.

Run: python 11-function-calling-roundtrip.py  →  saves 11-function-calling-roundtrip.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch

# ---------- layout constants ----------
FIG_W, FIG_H = 11, 8
COLS = [0.15, 0.50, 0.85]        # x positions of the 3 participants (0-1 fraction)
COL_LABELS = ["Developer App", "LLM API", "LLM"]
COL_COLORS = ["#2563eb", "#2563eb", "#2563eb"]

TOP_Y   = 0.93   # top lifeline start
BOT_Y   = 0.05   # bottom lifeline end
BOX_H   = 0.055  # participant box height
BOX_W   = 0.20   # participant box half-width... actually full width fraction

# Steps: (from_col, to_col, label, dashed)
steps = [
    (0, 1, "1. Send messages + tool schemas", False),
    (1, 2, "2. Forward prompt",               False),
    (2, 1, "3. tool_call { name, args }",     True),
    (1, 0, "4. Return tool_call response",    True),
    (0, 0, "5. Execute tool locally",         False),  # self-arrow
    (0, 1, "6. Send tool result as message",  False),
    (1, 2, "7. Forward updated context",      False),
    (2, 1, "8. Final text answer",            True),
    (1, 0, "9. Return assistant message",     True),
]

N_STEPS = len(steps)
# Y positions for each step (evenly spaced between TOP_Y-BOX_H and BOT_Y+BOX_H)
y_top = TOP_Y - BOX_H - 0.06
y_bot = BOT_Y + BOX_H + 0.02
step_ys = [y_top - i * (y_top - y_bot) / (N_STEPS - 1) for i in range(N_STEPS)]

fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

# ---------- participant boxes (top & bottom) ----------
for y_box in [TOP_Y, BOT_Y]:
    for cx, label, color in zip(COLS, COL_LABELS, COL_COLORS):
        rect = mpatches.FancyBboxPatch(
            (cx - 0.09, y_box - BOX_H / 2), 0.18, BOX_H,
            boxstyle="round,pad=0.01", linewidth=1.5,
            edgecolor=color, facecolor=color, zorder=3
        )
        ax.add_patch(rect)
        ax.text(cx, y_box, label, ha="center", va="center",
                fontsize=10, fontweight="bold", color="#ffffff", zorder=4)

# ---------- lifelines ----------
for cx in COLS:
    ax.plot([cx, cx], [TOP_Y - BOX_H / 2, BOT_Y + BOX_H / 2],
            color="#94a3b8", linewidth=1, linestyle="--", zorder=1)

# ---------- arrows ----------
for i, (fc, tc, label, dashed) in enumerate(steps):
    y = step_ys[i]
    x_from = COLS[fc]
    x_to   = COLS[tc]
    style  = "dashed" if dashed else "solid"
    color  = "#2563eb" if not dashed else "#64748b"

    if fc == tc:
        # Self-arrow: small loop to the right
        lx = x_from + 0.07
        ax.annotate("", xy=(x_from, y - 0.025), xytext=(x_from, y + 0.025),
                    arrowprops=dict(
                        arrowstyle="->", color=color, lw=1.5,
                        connectionstyle="arc3,rad=-0.8"
                    ), zorder=2)
        ax.text(x_from + 0.10, y, label, ha="left", va="center",
                fontsize=9.5, color="#1e293b")
    else:
        direction = 1 if x_to > x_from else -1
        ax.annotate("", xy=(x_to + direction * -0.01, y),
                    xytext=(x_from + direction * 0.01, y),
                    arrowprops=dict(
                        arrowstyle="->", color=color, lw=1.5,
                        linestyle=style,
                        connectionstyle="arc3,rad=0"
                    ), zorder=2)
        # Label above the arrow, centered between the two columns
        mid_x = (x_from + x_to) / 2
        ax.text(mid_x, y + 0.018, label, ha="center", va="bottom",
                fontsize=9.5, color="#1e293b")

# ---------- title ----------
ax.set_title("Function-Calling Round Trip", fontsize=14,
             fontweight="bold", color="#1e293b", pad=10)

plt.tight_layout()
plt.savefig("11-function-calling-roundtrip.png", dpi=150,
            bbox_inches="tight", facecolor="#ffffff")
print("Saved: 11-function-calling-roundtrip.png")
