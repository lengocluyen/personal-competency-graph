import re
from eg_pcg.data.schema import EvidenceLabel

MENTION_PATTERNS = [
    r"\bcovers?\b", r"\btopics include\b", r"\bmodule on\b",
    r"\blesson on\b", r"\boverview of\b", r"\bintroduction to\b"
]

EXPOSURE_PATTERNS = [
    r"\blearn about\b", r"\bintroduced to\b", r"\bunderstand the basics of\b",
    r"\bgain awareness of\b", r"\bidentify\b", r"\bdescribe\b", r"\bexplain\b"
]

PRACTICE_PATTERNS = [
    r"\bpractice\b", r"\bexercise(?:s)?\b", r"\blab(?:s)?\b",
    r"\bactivity\b", r"\bworksheet\b", r"\bsolve\b", r"\bcomplete tasks\b"
]

DEMONSTRATION_PATTERNS = [
    r"\bsubmit\b", r"\bproduce\b", r"\bcreate\b", r"\bdesign\b",
    r"\bbuild\b", r"\bwrite\b", r"\bimplement\b", r"\bpresent\b",
    r"\banalyze\b", r"\bevaluate\b", r"\bapply\b", r"\bdemonstrate\b"
]


def _matches_any(text: str, patterns: list[str]) -> bool:
    text = text.lower()
    return any(re.search(pattern, text) for pattern in patterns)


def weak_label_artifact(text: str) -> EvidenceLabel:
    """Assign a weak evidence label using educational action patterns."""
    lower = text.lower()
    demonstration_count = sum(1 for p in DEMONSTRATION_PATTERNS if re.search(p, lower))
    practice_count = sum(1 for p in PRACTICE_PATTERNS if re.search(p, lower))

    if demonstration_count >= 2 or (demonstration_count >= 1 and practice_count >= 1):
        return EvidenceLabel.STRONG_EVIDENCE
    if demonstration_count >= 1:
        return EvidenceLabel.DEMONSTRATION
    if practice_count >= 1:
        return EvidenceLabel.PRACTICE
    if _matches_any(text, EXPOSURE_PATTERNS):
        return EvidenceLabel.EXPOSURE
    if _matches_any(text, MENTION_PATTERNS):
        return EvidenceLabel.MENTION
    return EvidenceLabel.NO_EVIDENCE
