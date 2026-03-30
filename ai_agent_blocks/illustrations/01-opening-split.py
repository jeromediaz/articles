"""
Illustration 01 — Opening split: LLM vs World.
Python/matplotlib — white text on colored boxes, full readability.

Run: python 01-opening-split.py  →  saves 01-opening-split.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

llm_items   = ["Language &\nreasoning", "World knowledge\n(training cutoff)",
               "Code generation", "Summarisation &\ntranslation"]
world_items = ["Live data\n& APIs", "Your files &\ndatabases",
               "Running\nprocesses", "External\nservices"]

fig, ax = plt.subplots(figsize=(16, 5))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")
ax.axis("off")

# Work in data coordinates matching figsize pixels is easier with a fixed coord system
ax.set_xlim(0, 16)
ax.set_ylim(0, 5)

def draw_panel(ax, x_left, panel_w, title, items, border_color, bg_color, item_color):
    panel_h = 3.4
    panel_y = 0.6
    # Outer panel
    rect = mpatches.FancyBboxPatch(
        (x_left, panel_y), panel_w, panel_h,
        boxstyle="round,pad=0.05", linewidth=2,
        edgecolor=border_color, facecolor=bg_color, zorder=1
    )
    ax.add_patch(rect)
    ax.text(x_left + panel_w / 2, panel_y + panel_h - 0.3, title,
            ha="center", va="center", fontsize=12, fontweight="bold",
            color=border_color, zorder=2)

    n = len(items)
    pad_outer = 0.22
    pad_inner = 0.15
    box_w = (panel_w - pad_outer * 2 - pad_inner * (n - 1)) / n
    box_y = panel_y + 0.25
    box_h = panel_h - 0.80
    for i, label in enumerate(items):
        bx = x_left + pad_outer + i * (box_w + pad_inner)
        r = mpatches.FancyBboxPatch(
            (bx, box_y), box_w, box_h,
            boxstyle="round,pad=0.05", linewidth=0,
            facecolor=item_color, zorder=2
        )
        ax.add_patch(r)
        ax.text(bx + box_w / 2, box_y + box_h / 2, label,
                ha="center", va="center", fontsize=10,
                color="#ffffff", fontweight="bold", zorder=3)

draw_panel(ax, 0.2,  6.8, "LLM — what it knows",
           llm_items, "#2563eb", "#eff6ff", "#2563eb")

draw_panel(ax, 9.0,  6.8, "World — what it cannot reach",
           world_items, "#dc2626", "#fef2f2", "#dc2626")

# "no bridge" connector
mid_y = 2.3
ax.annotate("", xy=(9.0, mid_y), xytext=(7.0, mid_y),
            arrowprops=dict(arrowstyle="-", color="#64748b", lw=2))
ax.plot(8.0, mid_y, "x", color="#dc2626", markersize=16, markeredgewidth=3, zorder=4)
ax.text(8.0, mid_y - 0.45, "no bridge", ha="center", va="top",
        fontsize=10, color="#dc2626", fontweight="bold")

ax.set_title("The Gap Between LLMs and the World",
             fontsize=14, fontweight="bold", color="#1e293b", pad=10)

plt.tight_layout()
plt.savefig("01-opening-split.png", dpi=150, bbox_inches="tight", facecolor="#ffffff")
print("Saved: 01-opening-split.png")
