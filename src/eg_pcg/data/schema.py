from dataclasses import dataclass
from enum import IntEnum


class EvidenceLabel(IntEnum):
    NO_EVIDENCE = 0
    MENTION = 1
    EXPOSURE = 2
    PRACTICE = 3
    DEMONSTRATION = 4
    STRONG_EVIDENCE = 5


@dataclass
class ArtifactCompetencyExample:
    example_id: str
    artifact_id: str
    learner_id: str
    artifact_type: str
    artifact_text: str
    candidate_competency_id: str
    candidate_competency_label: str
    candidate_competency_description: str
    evidence_label: EvidenceLabel
    evidence_span: str
    pedagogical_action: str
    source_dataset: str
    domain: str
