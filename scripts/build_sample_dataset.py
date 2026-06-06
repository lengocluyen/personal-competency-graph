import pandas as pd
from pathlib import Path
from eg_pcg.data.weak_labeling import weak_label_artifact

examples = [
    {
        "example_id": "ex001",
        "artifact_id": "art001",
        "learner_id": "learner001",
        "artifact_type": "learning_objective",
        "artifact_text": "By the end of this module, learners will be able to write SQL queries using JOIN and GROUP BY.",
        "candidate_competency_id": "SQLQueryWriting",
        "candidate_competency_label": "SQL query writing",
        "candidate_competency_description": "Writing SQL queries to retrieve, join, and aggregate relational data.",
        "evidence_span": "write SQL queries using JOIN and GROUP BY",
        "pedagogical_action": "demonstrate",
        "source_dataset": "synthetic_education_sample",
        "domain": "data_literacy",
    },
    {
        "example_id": "ex002",
        "artifact_id": "art002",
        "learner_id": "learner001",
        "artifact_type": "course_description",
        "artifact_text": "This course introduces machine learning concepts and covers common algorithms.",
        "candidate_competency_id": "MachineLearning",
        "candidate_competency_label": "Machine learning",
        "candidate_competency_description": "Understanding and applying machine learning concepts and algorithms.",
        "evidence_span": "introduces machine learning concepts",
        "pedagogical_action": "exposure",
        "source_dataset": "synthetic_education_sample",
        "domain": "data_literacy",
    },
    {
        "example_id": "ex003",
        "artifact_id": "art003",
        "learner_id": "learner002",
        "artifact_type": "assessment_description",
        "artifact_text": "Learners submit a project plan including a product backlog, sprint planning, risk analysis, and retrospective report.",
        "candidate_competency_id": "AgileProjectPlanning",
        "candidate_competency_label": "Agile project planning",
        "candidate_competency_description": "Planning and organizing work using agile project management practices.",
        "evidence_span": "submit a project plan including a product backlog, sprint planning, risk analysis, and retrospective report",
        "pedagogical_action": "assessment",
        "source_dataset": "synthetic_education_sample",
        "domain": "project_management",
    },
]

for row in examples:
    row["evidence_label"] = int(weak_label_artifact(row["artifact_text"]))

out = Path("data/processed/sample_artifact_competency_pairs.csv")
out.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(examples).to_csv(out, index=False)
print(f"Wrote {out}")
