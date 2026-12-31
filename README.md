# celiac-tgm2-casp1-screen

Cross-cohort transcriptomics and structure-based virtual screening outputs for the celiac disease (CeD) `TGM2`–`CASP1` study (solo author: Gourav Bairagi, ORCID: `0009-0009-8461-3560`).

## Scope & Caveats
- **Cohorts:** `GSE112102` and `GSE164883` (98 concordantly upregulated core genes; `adj.P.Val < 0.05`, `logFC >= 0.58` in both).
- **Targets & Structures:** `TGM2` open (`2Q3Z`), `TGM2` closed/ATP-bound (`3LY6`), `CASP1` (`6PZP`), and `STAT1` (`1BF5`).
- **Docking & Filtering:** AutoDock Vina v1.2.5 screening matrix (`05_screen/celiac_vina_matrix.csv`) and RDKit Lipinski/PAINS table (`05_screen/celiac_admet_pains.csv`).
- **Limitations:** Static docking and ADMET/PAINS triage only (no explicit-solvent MD simulations or wet-lab assays). Docking scores are not experimental binding affinities.

## Top Audited Candidates
- **silybin:** `TGM2_2Q3Z_open` -8.506 kcal/mol, `TGM2_3LY6_ATP` -5.991 kcal/mol (ΔΔG -2.515), `CASP1_6PZP` -6.918 kcal/mol, Lipinski violations 0, PAINS `PASS`.
- **berberine:** `TGM2_2Q3Z_open` -7.291 kcal/mol, `TGM2_3LY6_ATP` -6.696 kcal/mol (ΔΔG -0.595), `CASP1_6PZP` -6.298 kcal/mol, Lipinski violations 0, PAINS `PASS`.
- **withanolide_A:** `TGM2_2Q3Z_open` -7.226 kcal/mol, `TGM2_3LY6_ATP` -4.630 kcal/mol (ΔΔG -2.596), `CASP1_6PZP` -5.673 kcal/mol, Lipinski violations 1, PAINS `PASS`.

## Directory Layout
- `02_pdbs/` — Receptor structures
- `03_ligands/` — Prepared ligands
- `04_redock/` — Reference-ligand redocking outputs
- `05_screen/` — Vina matrix, RDKit ADMET/PAINS CSV, poses, complexes, and `Fig5_docking_interactions.png`

## Preprint
Bairagi, G. (2026). *Integrative Transcriptomics and Audited Rigid-Receptor Virtual Screening of Natural-Product Candidates Targeting TGM2 and CASP1 in Celiac Disease* (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25826265
