# EG-PCG Project Specifications

## Project title

**Mention Is Not Mastery: Evidence-Grounded Personal Competency Graphs for Competency-Based Learning Analytics**

Short name:

```text
EG-PCG
```

---

## 1. Research positioning

Many systems build learner competency profiles by extracting skills from educational artifacts such as course descriptions, learning objectives, LMS pages, and open learning resources.

The problem is that **mention is not mastery**.

Example:

```text
"This course introduces machine learning concepts."
```

This is evidence of exposure, not evidence that the learner has demonstrated machine learning competency.

The project proposes:

> A personal competency graph should not store competencies as unconditional facts. It should store competency claims with evidence, evidence strength, confidence, source, and validation status.

---

## 2. Scientific objective

The objective is to transform educational artifacts into an evidence-grounded Personal Competency Graph.

Input:

```text
course descriptions
learning objectives
LMS activity descriptions
open learning resources
assessment descriptions
syllabus fragments
```

Output:

```text
Learner → hasCompetencyClaim → Claim
Claim → claimsCompetency → Competency
Claim → supportedBy → Evidence
Evidence → extractedFrom → Artifact
Claim → hasEvidenceStrength → Mention / Exposure / Practice / Demonstration / StrongEvidence
Claim → hasConfidence → score
Claim → hasValidationStatus → valid / overclaimed / unsupported
```

---

## 3. Research questions

### RQ1 — Mention vs mastery confusion

Do standard skill extraction methods overclaim competencies when educational artifacts only mention or introduce a competency?

### RQ2 — Evidence-grounded inference

Can an evidence-grounded PCG distinguish different levels of evidence?

```text
No evidence
Mention
Exposure
Practice
Demonstration
Strong evidence
```

### RQ3 — Graph validation

Do ontology and SHACL constraints reduce unsupported or overclaimed competency claims?

### RQ4 — Skill-gap analysis

Does an evidence-grounded PCG produce more realistic skill-gap analysis than a traditional skill profile?

---

## 4. Repository structure

```text
eg-pcg/
│
├── README.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── .gitignore
│
├── data/
│   ├── raw/
│   │   ├── course_descriptions/
│   │   ├── learning_objectives/
│   │   ├── lms_course_pages/
│   │   ├── open_learning_resources/
│   │   ├── syllabus_fragments/
│   │   ├── assessment_descriptions/
│   │   └── activity_descriptions/
│   ├── interim/
│   ├── processed/
│   └── splits/
│
├── docs/
│   ├── project_specifications.md
│   ├── paper_outline.md
│   ├── dataset_construction_protocol.md
│   ├── evidence_taxonomy.md
│   ├── experiment_protocol.md
│   ├── annotation_guidelines.md
│   ├── github_issues.md
│   └── reproducibility_checklist.md
│
├── ontology/
│   ├── eg_pcg_ontology.ttl
│   ├── shacl_shapes.ttl
│   ├── competency_framework_mapping.ttl
│   └── examples/
│       ├── example_pcg.ttl
│       └── example_claim_validation.ttl
│
├── prompts/
│   ├── llm_skill_extraction.md
│   ├── llm_strict_evidence_prompt.md
│   ├── llm_claim_verification.md
│   └── llm_error_analysis.md
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_weak_labeling_analysis.ipynb
│   ├── 03_baseline_results.ipynb
│   ├── 04_pcg_visualization.ipynb
│   └── 05_error_analysis.ipynb
│
├── scripts/
│   ├── collect_public_courses.py
│   ├── preprocess_artifacts.py
│   ├── build_competency_vocabulary.py
│   ├── generate_candidate_pairs.py
│   ├── weak_label_evidence.py
│   ├── create_synthetic_learners.py
│   ├── build_pcg.py
│   ├── validate_pcg_shacl.py
│   ├── run_baselines.py
│   ├── evaluate_evidence_classification.py
│   ├── evaluate_overclaiming.py
│   ├── evaluate_gap_analysis.py
│   └── run_all_experiments.py
│
├── src/
│   └── eg_pcg/
│       ├── data/
│       ├── competencies/
│       ├── models/
│       ├── graph/
│       ├── evaluation/
│       └── visualization/
│
├── tests/
└── outputs/
```

---

## 5. Dataset specification

### 5.1 Artifact table

File:

```text
data/processed/artifacts.csv
```

| Column | Description |
|---|---|
| `artifact_id` | Unique artifact identifier |
| `artifact_type` | course_description, learning_objective, LMS_activity, assessment_description |
| `artifact_text` | Text content |
| `source` | Source platform or dataset |
| `domain` | learning domain |
| `language` | language |
| `course_id` | optional course or module ID |
| `created_at` | optional timestamp |

Example:

```csv
artifact_id,artifact_type,artifact_text,source,domain,language
art001,learning_objective,"By the end of this module, learners will be able to write SQL queries using JOIN and GROUP BY.",open_course,data_literacy,en
```

### 5.2 Competency table

File:

```text
data/processed/competencies.csv
```

| Column | Description |
|---|---|
| `competency_id` | Unique competency identifier |
| `label` | Canonical label |
| `description` | Definition |
| `framework` | ESCO, O*NET, DigComp, CEFR, local |
| `domain` | domain |
| `broader_id` | optional broader competency |
| `level` | optional proficiency level |

### 5.3 Artifact-competency pair table

File:

```text
data/processed/artifact_competency_pairs.csv
```

| Column | Description |
|---|---|
| `example_id` | Unique pair identifier |
| `artifact_id` | Link to artifact |
| `candidate_competency_id` | Candidate competency |
| `candidate_competency_label` | Human-readable label |
| `evidence_label` | L0-L5 |
| `evidence_span` | Supporting text span |
| `pedagogical_action` | cover, introduce, practice, apply, assess, demonstrate |
| `label_source` | rule, LLM-audit, taxonomy-derived, author-check |
| `domain` | domain |

---

## 6. Evidence taxonomy

### L0 — No evidence

The artifact does not support the competency.

### L1 — Mention

The competency is mentioned as a topic, keyword, or course content.

### L2 — Exposure

The learner is introduced to the competency.

### L3 — Practice

The learner practices the competency through exercises or activities.

### L4 — Demonstration

The learner applies the competency in a concrete task or assessment.

### L5 — Strong evidence

Multiple assessed actions support the competency.

---

## 7. Weak supervision rules

### Mention rules

```text
covers
topics include
module on
lesson on
overview of
introduction to
```

### Exposure rules

```text
learn about
be introduced to
understand the basics of
gain awareness of
identify
describe
explain
```

### Practice rules

```text
practice
exercise
lab
activity
worksheet
solve
complete tasks
guided activity
```

### Demonstration rules

```text
submit
produce
create
design
build
write
implement
present
analyze
evaluate
apply
demonstrate
```

### Strong evidence rules

```text
practice + assessment
project + rubric
design + implement + evaluate
create + present + justify
multiple activities for the same competency
```

---

## 8. PCG graph specification

### Core nodes

```text
Learner
Artifact
Evidence
CompetencyClaim
Competency
CompetencyFramework
ProficiencyLevel
LearningGoal
Occupation
LearningResource
```

### Core relations

```text
hasCompetencyClaim(Learner, Claim)
claimsCompetency(Claim, Competency)
supportedBy(Claim, Evidence)
extractedFrom(Evidence, Artifact)
hasEvidenceStrength(Claim, EvidenceStrength)
hasClaimStatus(Claim, ClaimStatus)
hasConfidence(Claim, Score)
belongsToFramework(Competency, Framework)
targetsGoal(Learner, Goal)
requiresCompetency(Goal, Competency)
hasGap(Learner, Competency)
```

### Claim status mapping

| Evidence label | Claim status |
|---|---|
| L0 | Unsupported |
| L1 | Mentioned |
| L2 | Exposed |
| L3 | Practiced |
| L4 | Demonstrated |
| L5 | StronglySupported |

---

## 9. SHACL validation rules

1. Every competency claim must have evidence.
2. Mention cannot support demonstration.
3. Strong evidence requires concrete action.
4. A competency must belong to a known framework.
5. Evidence must come from an artifact.

---

## 10. Baselines

1. Keyword competency extraction.
2. BM25 or embedding retrieval.
3. Cross-encoder classifier.
4. LLM zero-shot extraction.
5. LLM strict evidence prompt.
6. Traditional PCG without evidence layer.

---

## 11. Metrics

### Evidence classification

```text
Accuracy
Macro-F1
Per-label F1
Confusion matrix
```

### Overclaiming

```text
Overclaiming Rate =
claims predicted stronger than gold evidence / total claims
```

### Underclaiming

```text
Underclaiming Rate =
claims predicted weaker than gold evidence / total claims
```

### Unsupported claim rate

```text
Unsupported Claim Rate =
predicted competencies with gold label L0 / total predicted competencies
```

### Evidence coverage

```text
Evidence Coverage =
claims with explicit evidence span / total claims
```

### Graph validity

```text
SHACL Validity Rate =
valid claims / total claims
```

### Skill-gap metrics

```text
gap precision
gap recall
false acquired competency rate
```

---

## 12. Main experiments

### Experiment 1 — Mention is not mastery

Show that standard baselines confuse mention/exposure with demonstrated competency.

### Experiment 2 — Traditional PCG vs evidence-grounded PCG

Show that evidence-grounded PCG produces more trustworthy profiles.

### Experiment 3 — SHACL validation

Show that ontology constraints reduce invalid or overclaimed claims.

### Experiment 4 — Skill-gap analysis

Show that evidence-grounding improves gap analysis.

---

## 13. Ablation study

| Variant | Removed component |
|---|---|
| EG-PCG full | none |
| EG-PCG no evidence span | remove span extraction |
| EG-PCG no action type | remove pedagogical action |
| EG-PCG no taxonomy | remove competency framework descriptions |
| EG-PCG no SHACL | remove graph validation |
| EG-PCG no confidence | remove confidence scoring |

---

## 14. Minimum viable version

```text
3,000–5,000 artifact-competency pairs
3 artifact types:
  - course descriptions
  - learning objectives
  - assessment/activity descriptions

3 domains:
  - digital skills
  - project management
  - language learning

5 labels:
  - no evidence
  - mention
  - exposure
  - practice
  - demonstration/strong evidence
```

---

## 15. Strong journal version

```text
10,000–30,000 artifact-competency pairs
5 artifact types
5 domains
multiple frameworks:
  - ESCO
  - O*NET
  - DigComp
  - CEFR
  - local competency ontology

synthetic learner profiles
full PCG construction
SHACL validation
skill-gap analysis
ablation study
error analysis
released dataset and code
```

---

## 16. Main novelty statement

> Existing competency extraction methods often populate learner profiles from skill mentions. We argue that competency inference requires an evidence-grounded representation that distinguishes mention, exposure, practice, demonstration, and strong evidence. We introduce Evidence-Grounded Personal Competency Graphs, where each competency assertion is represented as a claim linked to educational artifacts, evidence spans, evidence strength, confidence, and validation constraints.
