"""
Illustration 04 — Authentication at scale: multi-tenant identity gap.
Shows many users sharing one MCP client identity, leaving the MCP server
unable to distinguish individual end-users.

Includes credential-storage bar chart at bottom (Astrix Security 2025 data).

Run: python 04-auth-gap.py  →  saves 04-auth-gap.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

BLUE   = "#2563eb"
RED    = "#dc2626"
AMBER  = "#d97706"
SLATE  = "#64748b"
DARK   = "#1e293b"
BG     = "#ffffff"
LBLUE  = "#eff6ff"
LRED   = "#fef2f2"
LAMBER = "#fffbeb"
LSLATE = "#f8fafc"

fig = plt.figure(figsize=(13, 9))
fig.patch.set_facecolor(BG)

# Top 2/3 = flow diagram, bottom 1/3 = bar chart (gap added to prevent title overlap)
ax_flow = fig.add_axes([0.0, 0.38, 1.0, 0.58])
ax_bar  = fig.add_axes([0.08, 0.08, 0.84, 0.26])

# ─── Flow diagram ─────────────────────────────────────────────────────────
ax_flow.set_facecolor(BG)
ax_flow.set_xlim(0, 13)
ax_flow.set_ylim(0, 6)
ax_flow.axis("off")

def rbox(ax, x, y, w, h, label, sublabel=None,
         fc=LBLUE, ec=BLUE, lw=2, fs=11, tc=DARK):
    r = mpatches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.1", linewidth=lw,
        edgecolor=ec, facecolor=fc, zorder=3,
    )
    ax.add_patch(r)
    ty = y + h / 2 + (0.18 if sublabel else 0)
    ax.text(x + w / 2, ty, label, ha="center", va="center",
            fontsize=fs, fontweight="bold", color=tc, zorder=4)
    if sublabel:
        ax.text(x + w / 2, y + h / 2 - 0.22, sublabel, ha="center", va="center",
                fontsize=9, color=SLATE, zorder=4)

def arr(ax, x1, y1, x2, y2, label="", color=SLATE, lw=1.8, dy=0.22):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw), zorder=2)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + dy, label, ha="center", va="center",
                fontsize=9, color=color, style="italic")

# Users — User B vertically centered with MCP Client (center y=3.65)
# MCP Client: y=2.9, h=1.5 → center=3.65; User box h=0.75 → User B y=3.275
# Spacing=1.0 keeps boxes clear of surrounding elements (gap between boxes=0.25)
user_ys = [4.275, 3.275, 2.275]
user_labels = ["User A", "User B", "User C"]
for uy, ul in zip(user_ys, user_labels):
    rbox(ax_flow, 0.4, uy, 1.8, 0.75, ul, fc=LSLATE, ec=SLATE, lw=1.5, fs=10)

# Arrows: each user connects to a distinct point on MCP Client left edge
# MCP Client left edge x=4.2; connection points at 3/4, 1/2, 1/4 of height (top→bottom)
mcp_connect_ys = [2.9 + 0.75 * 1.5, 2.9 + 0.5 * 1.5, 2.9 + 0.25 * 1.5]  # 4.025, 3.65, 3.275
for uy, cy in zip(user_ys, mcp_connect_ys):
    ax_flow.annotate("", xy=(4.2, cy), xytext=(2.2, uy + 0.375),
                     arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.4), zorder=2)

# "many users" label — placed above User A with enough clearance
ax_flow.text(3.1, 5.65, "many users\none client identity",
             ha="center", va="center", fontsize=9, color=SLATE, style="italic")

# MCP Client
rbox(ax_flow, 4.2, 2.9, 3.2, 1.5, "MCP Client",
     sublabel="authenticates as\none identity", fc=LBLUE, ec=BLUE)

# Arrow: client → server
ax_flow.annotate("", xy=(9.5, 3.65), xytext=(7.4, 3.65),
                 arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2), zorder=2)
ax_flow.text(8.45, 3.95, "tool call", ha="center", va="center",
             fontsize=9.5, color=BLUE, style="italic")

# MCP Server with question mark
rbox(ax_flow, 9.5, 2.9, 3.1, 1.5, "MCP Server", fc=LRED, ec=RED, lw=2.5, tc=RED)
ax_flow.text(11.05, 3.4, "Who is calling?\n(unknown)", ha="center", va="center",
             fontsize=10.5, color=RED, fontweight="bold", zorder=4)

# "spec authenticates client" note
ax_flow.text(5.8, 2.45,
             "The spec authenticates the client — not the individual end-user.",
             ha="center", va="center", fontsize=10, color=DARK,
             bbox=dict(boxstyle="round,pad=0.4", fc=LRED, ec=RED, lw=1.3))

# Workarounds callout
call = mpatches.FancyBboxPatch((0.3, 0.3), 5.5, 1.6,
                                boxstyle="round,pad=0.12", linewidth=1.5,
                                edgecolor=SLATE, facecolor=LSLATE, zorder=3)
ax_flow.add_patch(call)
ax_flow.text(3.05, 1.72, "Current workarounds (not standardized):",
             ha="center", va="center", fontsize=9.5, fontweight="bold", color=DARK, zorder=4)
for i, txt in enumerate([
    "• Per-request authentication headers",
    "• Identity-aware proxy layers",
    "• Client-held token patterns  →  not interoperable",
]):
    ax_flow.text(3.05, 1.35 - i * 0.33, txt, ha="center", va="center",
                 fontsize=9, color=SLATE, zorder=4)

# Spec note
spec = mpatches.FancyBboxPatch((6.8, 0.3), 5.9, 1.6,
                                boxstyle="round,pad=0.12", linewidth=1.5,
                                edgecolor=AMBER, facecolor=LAMBER, zorder=3)
ax_flow.add_patch(spec)
ax_flow.text(9.75, 1.72, "MCP spec auth evolution:",
             ha="center", va="center", fontsize=9.5, fontweight="bold", color=AMBER, zorder=4)
for i, txt in enumerate([
    "Nov 2024 — MCP launched (no auth spec)",
    "Jun 2025 — OAuth 2.1 formally required",
    "Nov 2025 — PKCE mandated, client reg. standardized",
]):
    ax_flow.text(9.75, 1.35 - i * 0.33, txt, ha="center", va="center",
                 fontsize=9, color=DARK, zorder=4)

ax_flow.set_title(
    "Authentication at Scale — The Multi-Tenant Identity Gap",
    fontsize=14, fontweight="bold", color=DARK, pad=14,
)

# ─── Bar chart: credential storage in the wild ────────────────────────────
ax_bar.set_facecolor(BG)

labels  = ["Static API keys\n(53%)", "Environment variables\n(79%)", "OAuth\n(8.5%)"]
values  = [53, 79, 8.5]
colors  = [RED, AMBER, BLUE]
y_pos   = np.arange(len(labels))

bars = ax_bar.barh(y_pos, values, color=colors, height=0.5,
                   edgecolor=BG, linewidth=0, zorder=3)
for bar, v, c in zip(bars, values, colors):
    ax_bar.text(v + 1, bar.get_y() + bar.get_height() / 2, f"{v}%",
                va="center", fontsize=12, fontweight="bold", color=c)

ax_bar.set_yticks(y_pos)
ax_bar.set_yticklabels(labels, fontsize=10.5)
ax_bar.set_xlim(0, 100)
ax_bar.set_xlabel("% of 5,000+ OSS MCP servers (categories not mutually exclusive)", fontsize=9.5)
ax_bar.set_title("Credential Storage in the Wild", fontsize=12, fontweight="bold",
                 color=DARK, pad=8)
ax_bar.grid(axis="x", color="#e2e8f0", linewidth=0.8, zorder=0)
ax_bar.spines[["top", "right"]].set_visible(False)

# Spec vs reality annotation
ax_bar.axvline(8.5, color=BLUE, linestyle="--", linewidth=1.5, zorder=2)
ax_bar.text(10, 2.55, "Spec requires\nOAuth 2.1", ha="left", va="center",
            fontsize=8.5, color=BLUE,
            bbox=dict(boxstyle="round,pad=0.3", fc=LBLUE, ec=BLUE, lw=1))

fig.text(0.01, 0.02,
         "Sources: Astrix Security 2025 · MCP spec changelog · GitHub discussions #193, #234",
         ha="left", va="bottom", fontsize=9, color=SLATE)

plt.savefig("04-auth-gap.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("Saved: 04-auth-gap.png")
