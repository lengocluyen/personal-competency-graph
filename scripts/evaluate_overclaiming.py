import pandas as pd
from eg_pcg.evaluation.metrics import classification_metrics, overclaiming_rate, underclaiming_rate, unsupported_claim_rate

df = pd.read_csv("data/processed/sample_keyword_predictions.csv")
y_true = df["evidence_label"].tolist()
y_pred = df["keyword_pred_label"].tolist()

print(classification_metrics(y_true, y_pred))
print("overclaiming_rate:", overclaiming_rate(y_true, y_pred))
print("underclaiming_rate:", underclaiming_rate(y_true, y_pred))
print("unsupported_claim_rate:", unsupported_claim_rate(y_true, y_pred))
