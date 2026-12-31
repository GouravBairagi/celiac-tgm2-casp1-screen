import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

OUT_DIR = "figures_v2"
os.makedirs(OUT_DIR, exist_ok=True)

# Global clean publication style
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

# ==============================================================================
# FIGURE 1: Reproducible Non-MD Pipeline & Audit Workflow Diagram
# ==============================================================================
def make_fig1():
    fig, ax = plt.subplots(figsize=(10.5, 4.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    boxes = [
        (0.2, 2.35, 2.0, 1.15, "#E8F1F8", "#1F4E79",
         "1. Transcriptomics\nGSE112102 (n=36)\nGSE164883 (n=48)"),
        (2.65, 2.35, 2.15, 1.15, "#E8F1F8", "#1F4E79",
         "2. STRING-db PPI Audit\n98 Query Genes\n94 Mapped | 4 Unmapped*"),
        (5.25, 2.35, 2.15, 1.15, "#EDF6EE", "#2E6B3A",
         "3. Receptor Preparation\nCASP1 (6PZP) | TGM2 (3LY6, 2Q3Z)\nCharges: 0.000 (Baseline)"),
        (7.85, 2.35, 1.95, 1.15, "#EDF6EE", "#2E6B3A",
         "4. AutoDock Vina v1.2.5\nBox: 22x22x22 A\nExh: 16 | Seed: 42"),
        (1.4, 0.55, 2.5, 1.15, "#FDF3E7", "#9C5A1A",
         "5. Redocking Diagnostics\nATP_3LY6: COM 3.76 A\nP7S_6PZP: COM 5.98 A"),
        (4.35, 0.55, 2.6, 1.15, "#FDF3E7", "#9C5A1A",
         "6. Positive-Control Anchors\nVX-765: -6.218 kcal/mol\nZED1227: -6.127 kcal/mol"),
        (7.4, 0.55, 2.4, 1.15, "#F9EBEB", "#8B2635",
         "7. ADMET / PAINS Triage\nCurcumin: PAINS/IMPS Flag\nSilybin: Isomer/Efflux Note"),
    ]

    for x, y, w, h, fc, ec, text in boxes:
        patch = FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.06,rounding_size=0.1",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(patch)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=8.5, color="#1A1A1A", linespacing=1.35)

    arrow_kw = dict(arrowstyle="-|>,head_width=0.25,head_length=0.4",
                    color="#475569", lw=1.4)
    ax.annotate("", xy=(2.62, 2.92), xytext=(2.23, 2.92), arrowprops=arrow_kw)
    ax.annotate("", xy=(5.22, 2.92), xytext=(4.83, 2.92), arrowprops=arrow_kw)
    ax.annotate("", xy=(7.82, 2.92), xytext=(7.43, 2.92), arrowprops=arrow_kw)
    ax.annotate("", xy=(8.82, 1.74), xytext=(8.82, 2.31), arrowprops=arrow_kw)
    ax.annotate("", xy=(6.98, 1.12), xytext=(7.37, 1.12), arrowprops=arrow_kw)
    ax.annotate("", xy=(3.94, 1.12), xytext=(4.32, 1.12), arrowprops=arrow_kw)

    ax.set_title("Figure 1. Reproducible Non-MD Transcriptomics and Audited Docking Workflow",
                 pad=10, loc="left")
    ax.text(0.2, 0.12,
            "*Unmapped STRING symbols: HLA-DRB4 (idx 6), HCP5 (idx 17), "
            "LOC100419583 (idx 43), LDHB (idx 85). "
            "STAT1_1BF5_A docking restricted to Supplementary Material.",
            fontsize=8, color="#475569", style="italic")

    fig.savefig(f"{OUT_DIR}/fig1_workflow_audit.png")
    fig.savefig(f"{OUT_DIR}/fig1_workflow_audit.pdf")
    plt.close(fig)

# ==============================================================================
# FIGURE 2: CASP1_6PZP_AB Mode-1 Scores vs. VX-765 Non-Covalent Anchor
# ==============================================================================
def make_fig2():
    ligands = [
        "Silybin*",
        "EGCG",
        "Luteolin",
        "Piperine",
        "Apigenin",
        "Berberine",
        "VX-765 (Anchor)",
    ]
    scores = [-6.918, -6.536, -6.480, -6.463, -6.382, -6.298, -6.218]
    colors = ["#2B6CB0", "#4A90E2", "#4A90E2", "#4A90E2", "#4A90E2", "#4A90E2", "#B83227"]

    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    y_pos = range(len(ligands))
    bars = ax.barh(y_pos, scores, color=colors, edgecolor="#1E293B", linewidth=0.7, height=0.62)

    ax.axvline(-6.218, color="#B83227", linestyle="--", linewidth=1.4,
               label="VX-765 non-covalent anchor (-6.218 kcal/mol)")

    ax.set_yticks(y_pos)
    ax.set_yticklabels(ligands, fontweight="bold")
    ax.invert_yaxis()
    ax.invert_xaxis()
    ax.set_xlim(-7.35, -5.85)
    ax.set_xlabel("AutoDock Vina v1.2.5 Mode-1 Score (kcal/mol; more negative = stronger predicted score)")
    ax.set_title("Figure 2. CASP1_6PZP_AB Screening Scores Relative to VX-765 Anchor", loc="left", pad=10)
    ax.grid(axis="x", linestyle=":", alpha=0.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    for bar, score in zip(bars, scores):
        ax.text(score - 0.03, bar.get_y() + bar.get_height() / 2,
                f"{score:.3f}", va="center", ha="right", fontsize=8.5, color="#0F172A")

    ax.legend(loc="lower right", frameon=True, fontsize=8.5)
    fig.text(0.01, -0.04,
             "Note: Receptor PDBQT carried 0.000 partial charges. *Silybin carries A/B diastereomer and "
             "MRP2/BCRP efflux caveats. Curcumin is excluded from primary ranking (PAINS/IMPS flag).",
             fontsize=7.8, color="#475569", style="italic")

    fig.savefig(f"{OUT_DIR}/fig2_casp1_score_benchmark.png")
    fig.savefig(f"{OUT_DIR}/fig2_casp1_score_benchmark.pdf")
    plt.close(fig)

# ==============================================================================
# FIGURE 3: Redocking Validation Diagnostics (COM Shift & nn_RMSD vs. 2.0 A)
# ==============================================================================
def make_fig3():
    systems = ["ATP_3LY6\n(TGM2_3LY6_A)", "P7S_6PZP\n(CASP1_6PZP_AB)"]
    com_shifts = [3.76, 5.98]
    nn_rmsds = [3.44, 3.43]

    x = [0, 1]
    width = 0.34

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    b1 = ax.bar([i - width/2 for i in x], com_shifts, width,
                label="COM Displacement (A)", color="#2B6CB0", edgecolor="#1E293B", linewidth=0.7)
    b2 = ax.bar([i + width/2 for i in x], nn_rmsds, width,
                label="nn_RMSD Lower Bound (A)", color="#DD6B20", edgecolor="#1E293B", linewidth=0.7)

    ax.axhline(2.0, color="#8B2635", linestyle="--", linewidth=1.4,
               label="Standard 2.0 A Rigid-Redocking Threshold")

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.12,
                    f"{h:.2f} A", ha="center", va="bottom", fontsize=9, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(systems, fontweight="bold")
    ax.set_ylabel("Distance / Displacement (A)")
    ax.set_ylim(0, 7.1)
    ax.set_title("Figure 3. Redocking Validation Diagnostics (04_redock/out_v2)", loc="left", pad=10)
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=True, fontsize=8.5)

    fig.savefig(f"{OUT_DIR}/fig3_redocking_diagnostics.png")
    fig.savefig(f"{OUT_DIR}/fig3_redocking_diagnostics.pdf")
    plt.close(fig)

if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"Generated 3 figures (PNG + PDF) inside {OUT_DIR}/")
