import sys, pandas as pd
from scipy import stats

if len(sys.argv) < 3:
    print("Usage: python3 audit_fixes/run_fdr_and_de_audit.py <expr_matrix.tsv> <sample_groups.csv>")
    print("Expected sample_groups.csv columns: sample_id,group (Control, FDR, CeD)")
    sys.exit(1)

expr = pd.read_csv(sys.argv[1], sep="\t", index_col=0)
meta = pd.read_csv(sys.argv[2])
groups = ["Control", "FDR", "CeD"]
genes = [g for g in ["TGM2", "CASP1", "STAT1", "CXCL10", "GBP1", "UBD", "CDK1"] if g in expr.index]

rows = []
for g in genes:
    vecs = [expr.loc[g, meta.loc[meta["group"] == grp, "sample_id"]].dropna().astype(float).values for grp in groups]
    kw_stat, kw_p = stats.kruskal(*vecs)
    f_stat, anova_p = stats.f_oneway(*vecs)
    rows.append({
        "gene": g,
        "mean_Control": vecs[0].mean(), "mean_FDR": vecs[1].mean(), "mean_CeD": vecs[2].mean(),
        "kw_p": kw_p, "anova_p": anova_p
    })
pd.DataFrame(rows).to_csv("audit_fixes/gse112102_fdr_stats.csv", index=False)
print("Wrote audit_fixes/gse112102_fdr_stats.csv")
