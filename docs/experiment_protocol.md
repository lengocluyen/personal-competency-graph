# Experiment Protocol

## Experiment 1 — Mention is not mastery

Compare keyword, embedding, LLM, and EG-PCG methods on evidence-level classification.

Metrics:

- Macro-F1
- Per-label F1
- Overclaiming rate
- Unsupported claim rate

## Experiment 2 — Traditional PCG vs EG-PCG

Compare unconditional `hasSkill` profiles with evidence-grounded claims.

Metrics:

- Evidence coverage
- Overclaiming rate
- Unsupported claim rate
- Graph validity

## Experiment 3 — SHACL validation

Compare EG-PCG before and after SHACL validation.

Metrics:

- SHACL violation rate
- Overclaiming reduction
- Invalid claim reduction

## Experiment 4 — Skill-gap analysis

Compare skill-gap analysis using traditional PCG and EG-PCG.

Metrics:

- Gap precision
- Gap recall
- False acquired competency rate
