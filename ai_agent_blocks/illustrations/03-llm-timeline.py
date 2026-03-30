"""
Illustration 03 — LLM/MCP milestone timeline.
Horizontal bar timeline, matplotlib — full color control, white background.

Run: python 03-llm-timeline.py  →  saves 03-llm-timeline.png
"""
import matplotlib.pyplot as plt

events = [
    # (dot_x, label_x, label_line1, label_line2, color, above)
    (2020.4, 2020.4, "GPT-3 (OpenAI)",           "175 B params, API access",            "#2563eb", True),
    (2022.9, 2022.7, "ChatGPT launches",          "Conversational interface mainstream",  "#7c3aed", False),
    (2023.2, 2023.2, "GPT-4",                     "Multi-modal, stronger reasoning",      "#2563eb", True),
    (2023.45, 2023.75,"Function Calling API",      "Structured tool use in chat",          "#0891b2", False),
    (2024.18, 2024.1, "Claude 3 family",           "Anthropic",                            "#dc2626", True),
    (2024.8, 2024.7, "Model Context Protocol",    "Open standard for tool integration",   "#ca8a04", False),
    (2025.2, 2025.2, "MCP adopted industry-wide", "OpenAI, Google, Microsoft support",   "#16a34a", True),
]

fig, ax = plt.subplots(figsize=(14, 5))
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")

ax.axhline(0.5, color="#94a3b8", linewidth=2, zorder=1)
ax.set_xlim(2019.5, 2026.0)
ax.set_ylim(0, 1)

for dot_x, lbl_x, line1, line2, color, above in events:
    y_line_end = 0.62 if above else 0.38
    y_text     = 0.74 if above else 0.26
    va         = "bottom" if above else "top"

    # Tick line from dot to label anchor (slight lean if label_x differs)
    ax.plot([dot_x, lbl_x], [0.5, y_line_end], color=color, linewidth=1.5, zorder=2)
    # Dot
    ax.plot(dot_x, 0.5, "o", color=color, markersize=9, zorder=3,
            markeredgecolor="#ffffff", markeredgewidth=1.5)

    ax.text(lbl_x, y_text, line1, ha="center", va=va,
            fontsize=10, fontweight="bold", color=color)
    y_sub = y_text + 0.075 if above else y_text - 0.075
    ax.text(lbl_x, y_sub, line2, ha="center", va=va,
            fontsize=8.5, color="#475569")

# Year labels on spine
for yr in [2020, 2021, 2022, 2023, 2024, 2025]:
    ax.text(yr, 0.475, str(yr), ha="center", va="top",
            fontsize=9, color="#b0bec5")

ax.set_title("Key Milestones — Raw LLMs to MCP",
             fontsize=14, fontweight="bold", color="#1e293b", pad=10)
ax.axis("off")

plt.tight_layout()
plt.savefig("03-llm-timeline.png", dpi=150, bbox_inches="tight", facecolor="#ffffff")
print("Saved: 03-llm-timeline.png")
