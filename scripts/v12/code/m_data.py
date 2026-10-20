import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# Wrangling: join, clean, engineer features
customers = pd.DataFrame({"id": [1, 2, 3, 4], "plan": ["pro", "free", None, "pro"], "age": [34, np.nan, 51, 29]})
orders = pd.DataFrame({"customer_id": [1, 1, 2, 4, 4, 4], "amount": [120, 80, 15, 60, 70, 65]})
agg = orders.groupby("customer_id")["amount"].agg(n_orders="count", avg_amount="mean").reset_index()
df = customers.merge(agg, left_on="id", right_on="customer_id", how="left").drop(columns="customer_id")
df["n_orders"] = df["n_orders"].fillna(0)            # no orders is information, not missing
df["plan"] = df["plan"].fillna("unknown")
print(df)

# Pipelines: every learned transform is fitted inside the training fold only
pre = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), ["age", "n_orders", "avg_amount"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["plan"]),
])
print("encoded shape:", pre.fit_transform(df).shape)

# Leakage demo: 2,000 pure-noise features, random labels. Honest accuracy should be ~0.5.
rng = np.random.default_rng(0)
X, y = rng.normal(size=(100, 2000)), rng.integers(0, 2, 100)
X_leaky = SelectKBest(f_classif, k=20).fit_transform(X, y)          # selection saw ALL labels
leaky = cross_val_score(LogisticRegression(max_iter=1000), X_leaky, y, cv=5).mean()
honest = cross_val_score(Pipeline([("select", SelectKBest(f_classif, k=20)),
                                   ("clf", LogisticRegression(max_iter=1000))]), X, y, cv=5).mean()
print(f"leaky CV accuracy={leaky:.2f}  honest CV accuracy={honest:.2f}")
