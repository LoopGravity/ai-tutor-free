import json
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Synthetic "churn" table: 3,000 customers, 12 features, 15% churners
X, y = make_classification(n_samples=3000, n_features=12, n_informative=6, weights=[0.85], random_state=0)
models = {
    "logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "decision tree (depth 4)": DecisionTreeClassifier(max_depth=4, random_state=0),
    "random forest": RandomForestClassifier(n_estimators=200, random_state=0, n_jobs=-1),
    "gradient boosting": HistGradientBoostingClassifier(random_state=0),
}
for name, m in models.items():
    auc = cross_val_score(m, X, y, cv=5, scoring="roc_auc").mean()
    print(f"{name:24s} ROC-AUC={auc:.3f}")

# Unsupervised: k-means segments (no labels used)
seg = KMeans(n_clusters=3, n_init=10, random_state=0).fit(StandardScaler().fit_transform(X))
print("segment sizes:", [int((seg.labels_ == k).sum()) for k in range(3)])

# Classic model as a tool an agent can call: typed input, calibrated-ish score, model version
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=0)
gbm = HistGradientBoostingClassifier(random_state=0).fit(X_tr, y_tr)
def churn_risk_tool(features: list[float]) -> str:
    p = float(gbm.predict_proba([features])[0, 1])
    return json.dumps({"churn_probability": round(p, 3), "risk": "high" if p > 0.5 else "low", "model": "churn-gbm@v1"})
print(churn_risk_tool(list(X_te[0])))
