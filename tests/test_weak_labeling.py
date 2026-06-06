from eg_pcg.data.weak_labeling import weak_label_artifact
from eg_pcg.data.schema import EvidenceLabel


def test_exposure_label():
    label = weak_label_artifact("Learners will understand the basics of project management.")
    assert label == EvidenceLabel.EXPOSURE


def test_demonstration_label():
    label = weak_label_artifact("Learners submit a project plan with a backlog.")
    assert label >= EvidenceLabel.DEMONSTRATION
