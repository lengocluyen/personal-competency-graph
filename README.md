# EG-PCG: Evidence-Grounded Personal Competency Graphs

Research project for:

> **Mention Is Not Mastery: Evidence-Grounded Personal Competency Graphs for Competency-Based Learning Analytics**

This repository provides a project scaffold for building and evaluating **Evidence-Grounded Personal Competency Graphs (EG-PCG)** from educational artifacts such as courses, learning objectives, LMS pages, open learning resources, assessment descriptions, and learning activities.

## Scope

The **Personal Competency Graph** model is **domain-general**. It can represent competencies in any domain: language learning, project management, digital skills, healthcare, maritime training, engineering, management, or professional education.

The first experimental setting focuses on educational artifacts:

```text
courses
learning objectives
LMS course pages
open learning resources
syllabus fragments
assessment descriptions
activity descriptions
```

It intentionally avoids GitHub/Kaggle artifacts in the first version to prevent a computer-science-only bias.

## Core idea

A course or LMS artifact may mention a competency without proving learner mastery.

```text
"This course introduces machine learning."
```

This should not become:

```text
Learner mastered machine learning.
```

Instead, EG-PCG represents:

```text
Learner
  → hasCompetencyClaim
  → Claim
  → claimsCompetency
  → Competency
  → supportedBy
  → Evidence
  → extractedFrom
  → EducationalArtifact
```

Each claim has:

```text
evidence strength
claim status
confidence
source
validation status
overclaiming risk
```

## Evidence levels

| Label | Name | Meaning |
|---|---|---|
| L0 | No evidence | Artifact does not support the competency |
| L1 | Mention | Competency appears as a topic or keyword |
| L2 | Exposure | Learner is introduced to the competency |
| L3 | Practice | Learner practices the competency |
| L4 | Demonstration | Learner applies it in a concrete task/assessment |
| L5 | Strong evidence | Multiple assessed actions support the competency |

## Research questions

1. Do standard skill extraction methods overclaim competencies from educational artifacts?
2. Can EG-PCG distinguish mention, exposure, practice, demonstration, and strong evidence?
3. Do ontology and SHACL constraints reduce unsupported or overclaimed competency claims?
4. Does EG-PCG improve skill-gap analysis compared with traditional skill profiles?

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
# .venv\Scripts\activate  # Windows

pip install -r requirements.txt
pip install -e .

python scripts/build_sample_dataset.py
python scripts/run_baseline_keyword.py
python scripts/build_sample_pcg.py
python scripts/evaluate_overclaiming.py
```

## Main folders

```text
data/       raw, interim, processed, and split datasets
docs/       project specifications and paper protocol
ontology/   EG-PCG ontology and SHACL constraints
prompts/    LLM baseline prompts
scripts/    runnable scripts
src/        Python package
tests/      unit tests
outputs/    generated tables, figures, predictions, reports
```

## Suggested title

**Mention Is Not Mastery: Evidence-Grounded Personal Competency Graphs for Competency-Based Learning Analytics**
