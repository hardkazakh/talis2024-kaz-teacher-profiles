# Figures used in the manuscript

All figures were created by the authors from the OECD TALIS 2024 public-use teacher file for Kazakhstan (`btgintt4.csv`, `CNTRY == "KAZ"`). Files are named by their figure number in the manuscript.

| File | Manuscript figure | Produced by |
|---|---|---|
| `Figure1_missingness.png` | Figure 1. Percentage of missing values for the selected scales | Main analysis notebook, section 10 |
| `Figure2_workflow.png` | Figure 2. Analytical workflow of the study | Authors' diagram, as printed in the manuscript |
| `Figure3_item_spearman_correlations.png` | Figure 3. Item-level Spearman correlation matrix | Main analysis notebook, section 14 |
| `Figure4_profile_standardised_means.png` | Figure 4. Standardised means of the competence indicators by profile | Main analysis notebook, section 15 |
| `Figure5_profile_pca_projection.png` | Figure 5. Teachers projected onto the first two principal components | Main analysis notebook, section 15 |
| `Figure6_confusion_matrices.png` / `.pdf` | Figure 6. Hold-out confusion matrices of the four classical models | `make_figure6.py` (this folder) |
| `Figure7_mlp_training_loss.png` | Figure 7. Training and validation loss of the MLP baseline | Main analysis notebook, section 19 |
| `Figure8_shap_beeswarm.png` | Figure 8. SHAP beeswarm summary | Main analysis notebook, section 20 |

Figures 1, 3, 4, 5, 7 and 8 are the original notebook exports. They are pixel-identical to the images in the submitted manuscript.

**Figure 6.** This version uses the default scikit-learn/matplotlib style and was generated without any AI tool. The counts are the authors' hold-out results, the same results summarised in Table 10. To regenerate it, run:

```bash
python make_figure6.py
```

This also recomputes accuracy, precision, recall and F1 from the matrices, so they can be checked against Table 10.
