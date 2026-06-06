from rdflib import Graph, Namespace, RDF, Literal
from rdflib.namespace import XSD

PCG = Namespace("https://w3id.org/eg-pcg#")


def build_claim_graph(
    learner_id: str,
    claim_id: str,
    competency_id: str,
    competency_label: str,
    evidence_id: str,
    artifact_id: str,
    evidence_text: str,
    evidence_strength: str,
    status: str,
    confidence: float,
) -> Graph:
    g = Graph()
    g.bind("pcg", PCG)

    learner = PCG[learner_id]
    claim = PCG[claim_id]
    competency = PCG[competency_id]
    evidence = PCG[evidence_id]
    artifact = PCG[artifact_id]

    g.add((learner, RDF.type, PCG.Learner))
    g.add((competency, RDF.type, PCG.Competency))
    g.add((competency, PCG.label, Literal(competency_label)))
    g.add((claim, RDF.type, PCG.CompetencyClaim))
    g.add((evidence, RDF.type, PCG.Evidence))
    g.add((artifact, RDF.type, PCG.Artifact))

    g.add((learner, PCG.hasCompetencyClaim, claim))
    g.add((claim, PCG.claimsCompetency, competency))
    g.add((claim, PCG.supportedBy, evidence))
    g.add((claim, PCG.hasEvidenceStrength, PCG[evidence_strength]))
    g.add((claim, PCG.hasClaimStatus, PCG[status]))
    g.add((claim, PCG.hasConfidence, Literal(confidence, datatype=XSD.float)))
    g.add((evidence, PCG.extractedFrom, artifact))
    g.add((evidence, PCG.evidenceText, Literal(evidence_text)))

    return g
