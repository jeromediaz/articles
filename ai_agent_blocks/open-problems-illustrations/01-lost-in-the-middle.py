"""
Illustration 01 — Lost-in-the-middle performance curve.
Shows accuracy as a function of relevant-document position in context window.
U-shaped curve: edges remembered, middle forgotten.

Run: python 01-lost-in-the-middle.py  →  saves 01-lost-in-the-middle.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Parametric U-shape: position 0..1, accuracy peaks at edges
x = np.linspace(0, 1, 300)
# Smooth U: baseline ~42%, peaks ~82% at edges, trough ~42% in middle
accuracy = 42 + 40 * (1 - np.sin(np.pi * x)) ** 2.2

fig, ax = plt.subplots(figsize=(11, 6))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")

ax.plot(x * 100, accuracy, color="#2563eb", linewidth=3, zorder=3)
ax.fill_between(x * 100, accuracy, alpha=0.08, color="#2563eb", zorder=2)

# Mark trough region
trough_x = x[(accuracy == accuracy.min())]
trough_idx = np.argmin(accuracy)
ax.annotate(
    "−20% vs. edge positions\n(Liu et al., 2023)",
    xy=(x[trough_idx] * 100, accuracy[trough_idx]),
    xytext=(50, 28),
    ha="center",
    fontsize=11,
    color="#dc2626",
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.8),
    bbox=dict(boxstyle="round,pad=0.4", fc="#fef2f2", ec="#dc2626", lw=1.5),
)

# NoLiMa callout at right edge
ax.annotate(
    "NoLiMa (ICML 2025):\n11 of 13 models fall below\n50% of baseline at 32K tokens\n(some OSS models: < 2%)",
    xy=(92, accuracy[-5]),
    xytext=(66, 74),
    ha="left",
    fontsize=10,
    color="#dc2626",
    arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.5),
    bbox=dict(boxstyle="round,pad=0.4", fc="#fef2f2", ec="#dc2626", lw=1.3),
)

# Axis styling
ax.set_xlim(0, 100)
ax.set_ylim(10, 100)
ax.set_xlabel("Position of relevant content in context window", fontsize=12, labelpad=8)
ax.set_ylabel("Task accuracy (%)", fontsize=12)
ax.set_xticks([0, 50, 100])
ax.set_xticklabels(["Start\n(remembered)", "Middle\n(forgotten)", "End\n(remembered)"], fontsize=11)
ax.set_title(
    "The Context Window Problem — Lost in the Middle",
    fontsize=14, fontweight="bold", color="#1e293b", pad=14,
)
ax.grid(axis="y", color="#e2e8f0", linewidth=0.8, zorder=0)
ax.spines[["top", "right"]].set_visible(False)

fig.text(
    0.99, -0.02,
    "Sources: Liu et al. arXiv:2307.03172 · NoLiMa arXiv:2502.05167 (ICML 2025)",
    ha="right", va="bottom", fontsize=8, color="#94a3b8",
)

plt.tight_layout()
plt.savefig("01-lost-in-the-middle.png", dpi=150, bbox_inches="tight", facecolor="#ffffff")
print("Saved: 01-lost-in-the-middle.png")
