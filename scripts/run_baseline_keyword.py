import pandas as pd
from pathlib import Path

path = Path("data/processed/sample_artifact_competency_pairs.csv")
df = pd.read_csv(path)


def keyword_predict(row):
    text = str(row["artifact_text"]).lower()
    label = str(row["candidate_competency_label"]).lower()
    tokens = [t for t in label.split() if len(t) > 3]
    return 1 if any(t in text for t in tokens) else 0


df["keyword_pred_label"] = df.apply(keyword_predict, axis=1)
out = Path("data/processed/sample_keyword_predictions.csv")
df.to_csv(out, index=False)
print(f"Wrote {out}")
