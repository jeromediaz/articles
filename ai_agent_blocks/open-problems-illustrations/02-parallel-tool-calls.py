"""
Illustration 02 — Sequential vs. parallel tool calls waterfall.
Shows wall-clock latency reduction from parallel execution (LLMCompiler).

Run: python 02-parallel-tool-calls.py  →  saves 02-parallel-tool-calls.png
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

BLUE   = "#2563eb"
GREEN  = "#16a34a"
SLATE  = "#64748b"
RED    = "#dc2626"
BG     = "#ffffff"
LBLUE  = "#eff6ff"
LGREEN = "#f0fdf4"
LSLATE = "#f8fafc"
DARK   = "#1e293b"

fig, ax = plt.subplots(figsize=(16, 10))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis("off")

BH = 0.80  # box height

# ── Column geometry ──────────────────────────────────────────────────────────
# Both columns span the same vertical range: boxes top at 9.0, bottom at 2.6
# Titles sit at y=9.9, well above the boxes
COL_TITLE_Y = 9.9

SEQ_X, SEQ_W = 0.8, 4.4
SEQ_CX = SEQ_X + SEQ_W / 2

PAR_X,  PAR_W  = 8.2, 7.0   # wide (full-width LLM rows)
PAR_CX  = PAR_X + PAR_W / 2
TA_X,   TA_W   = 8.2,  3.0  # Tool A
TB_X,   TB_W   = 12.2, 3.0  # Tool B
TA_CX   = TA_X + TA_W / 2
TB_CX   = TB_X + TB_W / 2

# ── Y positions: both columns top=8.2, bottom=2.6 (box bottoms) ─────────────
S_Y = [8.2, 6.8, 5.4, 4.0, 2.6]   # seq: LLM1, ToolA, LLM2, ToolB, LLM3

P_LLM1_Y  = 8.2   # parallel plan LLM
P_TOOLS_Y = 6.2   # Tool A & B (concurrent row)
P_LLM2_Y  = 2.6   # parallel combine LLM  (same bottom as seq)

BRACE_BOT = 2.6
BRACE_TOP = 8.2 + BH   # = 9.0

# ── Helpers ──────────────────────────────────────────────────────────────────
def box(x, y, w, label, sublabel=None, fc=LBLUE, ec=BLUE, lw=1.8, fs=10.5):
    r = mpatches.FancyBboxPatch(
        (x, y), w, BH,
        boxstyle="round,pad=0.08", linewidth=lw,
        edgecolor=ec, facecolor=fc, zorder=3,
    )
    ax.add_patch(r)
    cy = y + BH / 2
    ty = cy + (0.17 if sublabel else 0)
    ax.text(x + w / 2, ty, label, ha="center", va="center",
            fontsize=fs, fontweight="bold", color=DARK, zorder=4)
    if sublabel:
        ax.text(x + w / 2, cy - 0.20, sublabel, ha="center", va="center",
                fontsize=8.5, color=SLATE, zorder=4)

def varrow(cx, y_top, y_bot, color=SLATE, lw=1.5):
    ax.annotate("", xy=(cx, y_bot), xytext=(cx, y_top),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw), zorder=2)

def brace(x, y_bot, y_top, label, color, side="left"):
    ax.annotate("", xy=(x, y_bot), xytext=(x, y_top),
                arrowprops=dict(arrowstyle="<->", color=color, lw=2.2), zorder=2)
    dx = -0.55 if side == "left" else 0.55
    ax.text(x + dx, (y_bot + y_top) / 2, label,
            ha="center", va="center", fontsize=12,
            fontweight="bold", color=color, rotation=90)

# ═══════════════════════════════════════════════════════════════
# SEQUENTIAL COLUMN
# ═══════════════════════════════════════════════════════════════
ax.text(SEQ_CX, COL_TITLE_Y, "Sequential",
        ha="center", va="center", fontsize=13, fontweight="bold", color=DARK)

box(SEQ_X, S_Y[0], SEQ_W, "LLM",    "decide: call Tool A", fc=LBLUE,  ec=BLUE)
varrow(SEQ_CX, S_Y[0], S_Y[1] + BH)
box(SEQ_X, S_Y[1], SEQ_W, "Tool A", "300 ms",               fc=LSLATE, ec=SLATE)
varrow(SEQ_CX, S_Y[1], S_Y[2] + BH)
box(SEQ_X, S_Y[2], SEQ_W, "LLM",    "decide: call Tool B", fc=LBLUE,  ec=BLUE)
varrow(SEQ_CX, S_Y[2], S_Y[3] + BH)
box(SEQ_X, S_Y[3], SEQ_W, "Tool B", "300 ms",               fc=LSLATE, ec=SLATE)
varrow(SEQ_CX, S_Y[3], S_Y[4] + BH)
box(SEQ_X, S_Y[4], SEQ_W, "LLM",    "combine & answer",    fc=LBLUE,  ec=BLUE)

brace(SEQ_X - 0.5, BRACE_BOT, BRACE_TOP, "~900 ms", RED, side="left")

# ═══════════════════════════════════════════════════════════════
# PARALLEL COLUMN
# ═══════════════════════════════════════════════════════════════
ax.text(PAR_CX, COL_TITLE_Y, "Parallel (LLMCompiler)",
        ha="center", va="center", fontsize=13, fontweight="bold", color=DARK)

# LLM plan
box(PAR_X, P_LLM1_Y, PAR_W, "LLM", "plan Tool A + Tool B simultaneously",
    fc=LBLUE, ec=BLUE)

# Fork arrows
varrow(TA_CX, P_LLM1_Y, P_TOOLS_Y + BH, color=BLUE)
varrow(TB_CX, P_LLM1_Y, P_TOOLS_Y + BH, color=BLUE)

# Tool A & B (concurrent — same Y row)
box(TA_X, P_TOOLS_Y, TA_W, "Tool A", "300 ms", fc=LSLATE, ec=SLATE)
box(TB_X, P_TOOLS_Y, TB_W, "Tool B", "300 ms", fc=LSLATE, ec=SLATE)

# Join: down from both tools to a horizontal bar, then single arrow to LLM2
JOIN_Y = P_TOOLS_Y - 0.35
varrow(TA_CX, P_TOOLS_Y, JOIN_Y + 0.05, color=GREEN, lw=1.5)
varrow(TB_CX, P_TOOLS_Y, JOIN_Y + 0.05, color=GREEN, lw=1.5)
ax.plot([TA_CX, TB_CX], [JOIN_Y, JOIN_Y], color=GREEN, lw=1.8, zorder=2)
ax.plot([PAR_CX, PAR_CX], [JOIN_Y, P_LLM2_Y + BH + 0.05], color=GREEN, lw=1.8, zorder=2)
varrow(PAR_CX, P_LLM2_Y + BH + 0.05, P_LLM2_Y + BH, color=GREEN, lw=1.5)

# LLM combine
box(PAR_X, P_LLM2_Y, PAR_W, "LLM", "combine & answer", fc=LGREEN, ec=GREEN)

brace(PAR_X + PAR_W + 0.5, BRACE_BOT, BRACE_TOP, "~400 ms", GREEN, side="right")

# Speedup badge — centred in the gap between join and LLM combine
BADGE_CY = (JOIN_Y + P_LLM2_Y + BH) / 2   # vertical midpoint of the empty space
BADGE_H  = 1.30
BADGE_W  = 4.0
badge = mpatches.FancyBboxPatch(
    (PAR_CX - BADGE_W / 2, BADGE_CY - BADGE_H / 2), BADGE_W, BADGE_H,
    boxstyle="round,pad=0.12", linewidth=2,
    edgecolor=GREEN, facecolor=LGREEN, zorder=5,
)
ax.add_patch(badge)
ax.text(PAR_CX, BADGE_CY + 0.25, "Up to 3.7× faster",
        ha="center", va="center", fontsize=13, fontweight="bold", color=GREEN, zorder=6)
ax.text(PAR_CX, BADGE_CY - 0.25, "Up to 6.7× cost reduction",
        ha="center", va="center", fontsize=10.5, color=SLATE, zorder=6)

# ── Divider ───────────────────────────────────────────────────────────────────
ax.plot([7.2, 7.2], [1.8, 10.3], color="#e2e8f0", lw=1.5, linestyle="--", zorder=1)

# ── Title ─────────────────────────────────────────────────────────────────────
ax.set_title("Latency Compounding — Sequential vs. Parallel Tool Calls",
             fontsize=15, fontweight="bold", color=DARK, pad=16)

# ── Caveat & footnote ──────────────────────────────────────────────────────────
fig.text(
    0.5, 0.01,
    "Parallel execution only applies to independent calls.  "
    "Sequential reasoning chains cannot be parallelized — "
    "and 53.7% of agent latency comes from environment wait, not inference.",
    ha="center", va="bottom", fontsize=9.5, color=SLATE,
    bbox=dict(boxstyle="round,pad=0.45", fc="#f8fafc", ec="#e2e8f0", lw=1),
)
fig.text(
    0.99, -0.03,
    "Sources: LLMCompiler (ICML 2024) github.com/SqueezeAILab/LLMCompiler · arXiv:2510.16276",
    ha="right", va="bottom", fontsize=8, color="#94a3b8",
)

plt.tight_layout(rect=[0, 0.06, 1, 1])
plt.savefig("02-parallel-tool-calls.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("Saved: 02-parallel-tool-calls.png")
