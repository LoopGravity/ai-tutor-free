import numpy as np
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, mean_absolute_error, mean_squared_error

rng = np.random.default_rng(1)
n, prevalence = 10_000, 0.02                         # fraud-like: 2% positives
y = (rng.random(n) < prevalence).astype(int)
score = np.clip(rng.normal(0.25 + 0.35 * y, 0.15), 0, 1)   # a decent but imperfect model

def confusion(y, pred):
    tp = int(((pred == 1) & (y == 1)).sum()); fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())
    return tp, fp, fn, tn

print(f"always-'legit' baseline accuracy = {1 - y.mean():.3f}  (useless, catches 0 fraud)")
for t in (0.3, 0.5, 0.7):
    tp, fp, fn, tn = confusion(y, (score >= t).astype(int))
    p = tp / (tp + fp) if tp + fp else 0.0; r = tp / (tp + fn); f1 = 2 * p * r / (p + r) if p + r else 0.0
    print(f"t={t}: TP={tp:4d} FP={fp:5d} FN={fn:3d}  precision={p:.2f} recall={r:.2f} F1={f1:.2f}")

print(f"ROC-AUC={roc_auc_score(y, score):.3f}  PR-AUC={average_precision_score(y, score):.3f}  (PR-AUC baseline = prevalence {y.mean():.3f})")

# Calibration: do predicted probabilities match observed frequencies?
bins = np.linspace(0, 1, 6)
for lo, hi in zip(bins[:-1], bins[1:]):
    m = (score >= lo) & (score < hi)
    if m.sum(): print(f"  predicted {lo:.1f}-{hi:.1f}: mean score {score[m].mean():.2f} vs observed rate {y[m].mean():.3f} (n={m.sum()})")
print(f"Brier score={brier_score_loss(y, score):.3f}  -> these scores rank well but are NOT probabilities")

# Regression metrics: MAE vs RMSE react differently to one large miss
true = np.array([30, 35, 40, 45, 50.0]); pred = np.array([32, 34, 41, 44, 80.0])
print(f"MAE={mean_absolute_error(true, pred):.1f}  RMSE={mean_squared_error(true, pred) ** 0.5:.1f}")
