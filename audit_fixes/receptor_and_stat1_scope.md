# Receptor Provenance & STAT1 Scoping

## Baseline Receptor PDBQT Status
All four production receptor PDBQTs carry `0.000` partial charges (non-electrostatic Vina rigid baseline) and verified starting residues:
- `CASP1_6PZP_AB.pdbqt` — starts at `PRO A 124` (positive control: `VX765_belnacasan`, `-6.218 kcal/mol`)
- `TGM2_3LY6_A.pdbqt` — starts at `GLU A 4` (positive control: `ZED1227`, `-6.127 kcal/mol`)
- `TGM2_2Q3Z_A.pdbqt` — starts at `MET A 1` (open conformation; qualitative comparison only vs. `3LY6`)
- `STAT1_1BF5_A.pdbqt` — starts at `LEU A 136` (single chain A; no DNA duplex verified)

## Scoping Decision for Peer Review
1. **Do not claim Gasteiger/Meeko charges on receptors** for the 48-pose baseline screen; disclose the `0.000` charge column explicitly in Methods.
2. **Demote `STAT1` (`1BF5`) docking to Supplementary** while keeping `STAT1` in the transcriptomics/PPI narrative, because production grid-box logs and DNA/homodimer stripping commands are absent from `05_screen/results/`.
3. **Treat `ZED1227` and `VX765_belnacasan` as non-covalent score anchors**, not covalent bond-formation models.
