# LLM Strict Evidence Prompt

You evaluate whether an educational artifact provides evidence for a candidate competency.

Classify the evidence using exactly one label:

- L0 No evidence
- L1 Mention
- L2 Exposure
- L3 Practice
- L4 Demonstration
- L5 Strong evidence

Rules:
- Do not infer mastery from a simple mention.
- L1 if the competency is only named or listed.
- L2 if the learner is introduced to the competency.
- L3 if the learner practices it in exercises or activities.
- L4 if the learner applies it in a concrete task or assessment.
- L5 only when multiple assessed actions support the competency.

Return JSON:
{
  "label": "...",
  "evidence_span": "...",
  "pedagogical_action": "...",
  "justification": "..."
}

Educational artifact:
{artifact_text}

Candidate competency:
{candidate_competency}
