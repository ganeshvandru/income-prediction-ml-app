import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
from xgboost import XGBClassifier
import joblib
import os

# 1. Path to the data file
DATA_PATH = os.path.join("data", "adult.csv")

print(f"Loading data from: {DATA_PATH}")
df = pd.read_csv(DATA_PATH)

print("Columns in dataset:")
print(df.columns)

# 2. Target column name (adapt this if needed)
TARGET_COL = "income"  # sometimes it's "Income" or "class"

# 3. Replace '?' with NaN and drop missing
df = df.replace("?", pd.NA).dropna()

# 4. Features and target
X = df.drop(columns=[TARGET_COL])

# If labels look like '>50K' and '<=50K', this will work:
y = (df[TARGET_COL].astype(str).str.contains(">50K")).astype(int)

# 5. Separate categorical and numeric columns
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()
numeric_cols = X.select_dtypes(exclude=["object"]).columns.tolist()

print("\nCategorical columns:", categorical_cols)
print("Numeric columns:", numeric_cols)

# 6. Preprocessor: One-hot encode categorical, pass numeric as-is
categorical_transformer = OneHotEncoder(handle_unknown="ignore")

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", categorical_transformer, categorical_cols),
        ("num", "passthrough", numeric_cols),
    ]
)

# 7. XGBoost model
xgb_model = XGBClassifier(
    n_estimators=300,
    max_depth=5,
    learning_rate=0.1,
    subsample=0.9,
    colsample_bytree=0.9,
    objective="binary:logistic",
    eval_metric="logloss",
)

# 8. Build pipeline: preprocessing + model
clf = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model", xgb_model),
    ]
)

# 9. Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTraining model...")
clf.fit(X_train, y_train)

# 10. Evaluate
y_pred = clf.predict(X_test)
print("\nClassification report (0 = <=50K, 1 = >50K):")
print(classification_report(y_test, y_pred, digits=4))

# 11. Save model
MODEL_PATH = "model.xgb"
joblib.dump(clf, MODEL_PATH)
print(f"\nModel saved to {MODEL_PATH}")
