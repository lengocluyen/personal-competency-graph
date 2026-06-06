import pandas as pd
from pathlib import Path
from eg_pcg.graph.pcg_builder import build_claim_graph

LABEL_TO_STRENGTH = {
    0: "NoEvidence",
    1: "Mention",
    2: "Exposure",
    3: "Practice",
    4: "Demonstration",
    5: "StrongEvidence",
}

LABEL_TO_STATUS = {
    0: "Unsupported",
    1: "Mentioned",
    2: "Exposed",
    3: "Practiced",
    4: "Demonstrated",
    5: "StronglySupported",
}

df = pd.read_csv("data/processed/sample_artifact_competency_pairs.csv")

merged = None
for _, row in df.iterrows():
    label = int(row["evidence_label"])
    g = build_claim_graph(
        learner_id=row["learner_id"],
        claim_id=f"claim_{row['example_id']}",
        competency_id=row["candidate_competency_id"],
        competency_label=row["candidate_competency_label"],
        evidence_id=f"evidence_{row['example_id']}",
        artifact_id=row["artifact_id"],
        evidence_text=row["evidence_span"],
        evidence_strength=LABEL_TO_STRENGTH[label],
        status=LABEL_TO_STATUS[label],
        confidence=0.70,
    )
    merged = g if merged is None else merged + g

out = Path("data/processed/sample_pcg.ttl")
merged.serialize(destination=str(out), format="turtle")
print(f"Wrote {out}")
