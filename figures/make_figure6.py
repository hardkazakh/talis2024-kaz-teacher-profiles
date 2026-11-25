"""
Figure 6 - Hold-out confusion matrices (n = 1,221) of logistic regression,
random forest, XGBoost and LightGBM at their F1-optimal thresholds.

Manuscript: "Person-Centred Modelling of Teacher Professional Competence with
Explainable Machine Learning" (submitted to Algorithms, MDPI).

The counts are the authors' own hold-out results (the same results summarised
in Table 10), produced by the analysis notebook reviewer_response_standalone.ipynb,
section R-E4, from the OECD TALIS 2024 public-use teacher file for Kazakhstan.
Rows = true label, columns = predicted label, label 1 = high PD need.

The figure uses the default scikit-learn / matplotlib style only.
No AI tool, image editing or third-party template is involved.
Requires: numpy, matplotlib, scikit-learn.  Run:  python make_figure6.py
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

# [[TN, FP], [FN, TP]] and F1-optimal threshold for each model
RESULTS = {
    "Logistic Regression": (0.35, [[186, 426], [62, 547]]),
    "Random Forest":       (0.32, [[117, 495], [39, 570]]),
    "XGBoost":             (0.24, [[150, 462], [47, 562]]),
    "LightGBM":            (0.06, [[132, 480], [39, 570]]),
}

# Check: recompute the Table 10 metrics from the matrices
print(f"{'Model':20s} {'n':>5s} {'Acc':>6s} {'Prec':>6s} {'Rec':>6s} {'F1':>6s}")
for name, (_, cm) in RESULTS.items():
    (tn, fp), (fn, tp) = cm
    n = tn + fp + fn + tp
    prec, rec = tp / (tp + fp), tp / (tp + fn)
    f1 = 2 * prec * rec / (prec + rec)
    print(f"{name:20s} {n:5d} {(tn + tp) / n:6.3f} {prec:6.3f} {rec:6.3f} {f1:6.3f}")

# Draw the figure with default settings
fig, axes = plt.subplots(1, len(RESULTS), figsize=(16, 3.4))
for ax, (name, (thr, cm)) in zip(axes, RESULTS.items()):
    ConfusionMatrixDisplay(np.array(cm)).plot(ax=ax, values_format="d", colorbar=False)
    ax.set_title(f"{name}\n(thr={thr:.2f})", fontsize=9)
plt.tight_layout()
plt.savefig("Figure6_confusion_matrices.pdf", bbox_inches="tight")            # vector
plt.savefig("Figure6_confusion_matrices.png", dpi=450, bbox_inches="tight")   # 450 dpi
print("Saved Figure6_confusion_matrices.pdf and .png")
