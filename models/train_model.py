
"""Train and save the HealthTrack AI Naive Bayes model."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "symptoms_dataset.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "model.joblib"

# Load the updated dataset
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

data = pd.read_csv(DATA_PATH)

# Validate the dataset
required_columns = {"symptoms", "condition"}

if not required_columns.issubset(data.columns):
    raise ValueError("CSV must contain symptoms and condition columns.")

data = data.dropna(subset=["symptoms", "condition"])
data["symptoms"] = data["symptoms"].astype(str).str.strip()
data["condition"] = data["condition"].astype(str).str.strip()

data = data[
    (data["symptoms"] != "") &
    (data["condition"] != "")
]

if data["condition"].nunique() < 2:
    raise ValueError("At least two condition categories are required.")

print("Dataset loaded successfully!")
print("Records:", len(data))
print("Unique conditions:", data["condition"].nunique())

# Build the ML pipeline
model = make_pipeline(
    CountVectorizer(
        token_pattern=r"\S+",
        binary=True
    ),
    MultinomialNB()
)

# Evaluate using cross-validation
folds = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    model,
    data["symptoms"],
    data["condition"],
    cv=folds
)

print(f"Cross-validation accuracy: {scores.mean():.2%}")

# Train using the complete dataset
model.fit(data["symptoms"], data["condition"])

# Save the newly trained model
MODEL_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(model, MODEL_PATH)

print("Training completed!")
print("New model saved at:", MODEL_PATH)
