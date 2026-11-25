# Tables used in the manuscript

Each CSV holds one table exactly as printed in the manuscript. Files are named by their table number. The values were checked against the analysis outputs listed below.

| File | Manuscript table | Source of the values |
|---|---|---|
| `Table01_variables.csv` | Table 1. TALIS 2024 teacher variables used in the study | Variable selection (`code/variables.py`, `data/codebook.csv`) |
| `Table02_missingness_by_form.csv` | Table 2. Missingness by questionnaire form (%) | Reproduced by `code/01_verify_descriptives.py` |
| `Table03_descriptives_weighted.csv` | Table 3. Unweighted versus TCHWGT-weighted descriptive statistics | Reproduced by `code/01_verify_descriptives.py` |
| `Table04_domain_reliability.csv` | Table 4. Domain reliability and descriptive statistics of domain scores | Reproduced by `code/01_verify_descriptives.py` |
| `Table05_hyperparameters.csv` | Table 5. Selected hyperparameters (randomised search, 10 iterations) | Analysis notebook output (hyperparameter table) |
| `Table06_domain_spearman.csv` | Table 6. Domain-level Spearman correlations | Reproduced by `code/01_verify_descriptives.py` |
| `Table07_cluster_quality.csv` | Table 7. Cluster quality and bootstrap stability, k = 2 to 8 | Indices: `code/01_verify_descriptives.py`; bootstrap ARI: analysis notebook output |
| `Table08_kruskal_wallis.csv` | Table 8. Kruskal–Wallis tests of profile differences (selected) | Analysis output `14_profile_difference_tests_kruskal.xlsx` |
| `Table09_background_associations.csv` | Table 9. Associations between profile membership and background variables | Analysis output `15_profile_demographic_chi_square_tests.xlsx` |
| `Table10_holdout_performance.csv` | Table 10. Hold-out performance at the F1-optimal threshold | Analysis notebook output (classical models and MLP) |
| `Table11_shap_importance.csv` | Table 11. Global SHAP importance, top 15 features | Analysis output `20_shap_global_importance.xlsx` |

`outputs/verification_report.md` gives the full value-by-value comparison for Tables 2, 3, 4, 6 and 7.

Notes:

- Table 7: bootstrap ARI was computed for k = 2 to 6 only, so k = 7 and 8 are marked `N/A`, as in the manuscript.
- Table 8: all tests are significant at p < .001 with df = 3.
- Table 9: p-values are kept as text (for example `<.001`), exactly as printed.
