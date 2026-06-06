from eg_pcg.evaluation.metrics import overclaiming_rate, underclaiming_rate


def test_overclaiming_rate():
    assert overclaiming_rate([1, 2, 3], [2, 2, 4]) == 2 / 3


def test_underclaiming_rate():
    assert underclaiming_rate([1, 2, 3], [0, 2, 2]) == 2 / 3
