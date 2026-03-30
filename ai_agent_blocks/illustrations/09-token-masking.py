"""
Illustration 09 — Token probability distribution with constrained generation.
Shows valid tokens (green), invalid tokens (red/grey), and the selected token.

Run: python 09-token-masking.py  →  saves 09-token-masking.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Simulated next-token probabilities at a JSON value position
# Context: {"city": <cursor>  — only string values are valid
tokens = [
    '"Paris"', '"London"', '"Tokyo"', "42",     "true",
    '"Berlin"', '"Rome"',  "null",    "Paris",  "{",
]
probs = [0.28, 0.22, 0.16, 0.12, 0.08, 0.06, 0.04, 0.02, 0.015, 0.005]
valid = [True, True, True, False, False, True, True, False, False, False]

colors = ["#16a34a" if v else "#dc2626" for v in valid]
alpha  = [1.0      if v else 0.4       for v in valid]

fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")

bars = ax.bar(tokens, probs, color=colors, edgecolor="#ffffff", linewidth=0.8, zorder=3)
for bar, a in zip(bars, alpha):
    bar.set_alpha(a)

# Highlight selected token (highest valid prob)
bars[0].set_edgecolor("#1e293b")
bars[0].set_linewidth(2.5)
ax.annotate(
    "✓ selected",
    xy=(0, probs[0]),
    xytext=(0, probs[0] + 0.04),
    ha="center",
    fontsize=11,
    color="#16a34a",
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="#16a34a", lw=1.5),
)

# Mask annotation for invalid tokens (shaded spans at indices 3-4 and 7-9)
for span in [(2.5, 4.5), (6.5, 9.5)]:
    ax.axvspan(*span, color="#fef2f2", zorder=1, label="_nolegend_")
ax.text(8, 0.22, "✗  masked by grammar", ha="center", fontsize=11,
        color="#dc2626", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.4", fc="#fef2f2", ec="#dc2626", lw=1.5))

ax.set_ylabel("Probability", fontsize=12)
ax.set_xlabel("Next token candidates", fontsize=12)
ax.set_title("Constrained Generation — Token Masking at JSON String Position",
             fontsize=14, fontweight="bold", color="#1e293b", pad=14)
ax.set_ylim(0, 0.38)
ax.grid(axis="y", color="#e2e8f0", linewidth=0.8, zorder=0)
ax.spines[["top", "right"]].set_visible(False)

legend = [
    mpatches.Patch(color="#16a34a", label="Valid tokens (grammar allows)"),
    mpatches.Patch(color="#dc2626", alpha=0.4, label="Invalid tokens (masked out)"),
]
ax.legend(handles=legend, fontsize=11, frameon=True, loc="upper right")

plt.tight_layout()
plt.savefig("09-token-masking.png", dpi=150, bbox_inches="tight", facecolor="#ffffff")
print("Saved: 09-token-masking.png")
