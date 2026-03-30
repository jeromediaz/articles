"""
Illustration 10 — Reliability comparison: unconstrained LLM vs constrained generation.
Shows empirical schema coverage across real-world JSON schema collections of increasing complexity.

Values taken directly from JSONSchemaBench Table 4 (Guidance-AI/EPFL, 2025) arxiv:2501.10868:
  - "LM only" column  → unconstrained baseline
  - "Guidance" column → best open-source constrained decoding framework
  Datasets ordered by complexity (field count / schema depth).

Run: python 10-reliability-chart.py  →  saves 10-reliability-chart.png
"""
import matplotlib.pyplot as plt
import numpy as np

categories = [
    "GlaiveAI\n(simple calls)",
    "GitHub\nEasy",
    "Snowplow\n(event schemas)",
    "GitHub\nMedium",
    "GitHub\nHard",
]

prompt_only   = [90, 65, 46, 38, 13]   # "LM only"   — JSONSchemaBench Table 4
constrained   = [96, 86, 82, 69, 41]   # "Guidance"  — JSONSchemaBench Table 4

x = np.arange(len(categories))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")

bars1 = ax.bar(x - width / 2, prompt_only, width, label="Unconstrained LLM",
               color="#94a3b8", edgecolor="#ffffff", linewidth=0.8, zorder=3)
bars2 = ax.bar(x + width / 2, constrained, width, label="Constrained generation (Guidance)",
               color="#2563eb", edgecolor="#ffffff", linewidth=0.8, zorder=3)

# Value labels
for bar in bars1:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
            f"{bar.get_height()}%", ha="center", va="bottom", fontsize=10, color="#475569")
for bar in bars2:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
            f"{bar.get_height()}%", ha="center", va="bottom", fontsize=10,
            color="#2563eb", fontweight="bold")


ax.set_ylabel("Schema coverage (%)", fontsize=12)
ax.set_xlabel("Schema collection (increasing complexity →)", fontsize=12, labelpad=12)
ax.set_title("Structured Output Reliability: Unconstrained vs Constrained Generation\n(empirical schema coverage — JSONSchemaBench 2025)",
             fontsize=13, fontweight="bold", color="#1e293b", pad=14)
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=11)
ax.set_ylim(0, 115)
fig.text(0.99, -0.02,
         "Source: JSONSchemaBench (Guidance-AI/EPFL, 2025) — arxiv:2501.10868, Table 4",
         ha="right", va="bottom", fontsize=8, color="#94a3b8")
ax.grid(axis="y", color="#e2e8f0", linewidth=0.8, zorder=0)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(fontsize=11, frameon=True, loc="upper right")

plt.tight_layout()
plt.savefig("10-reliability-chart.png", dpi=150, bbox_inches="tight", facecolor="#ffffff")
print("Saved: 10-reliability-chart.png")
