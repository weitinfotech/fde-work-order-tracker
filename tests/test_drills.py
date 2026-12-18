import pytest

from python_basics.day01_drills import(
    standardClassifier,
    build_sla_classifier_map,
    get_set_value
)

from python_basics.models import Incident


@pytest.mark.parametrize(
    ("elapsed_min","sla_lim_min", "exp_status"),
    [
        pytest.param(30,60,"within_sla",id="1"),
        pytest.param(60,60,"within_sla",id="2"),
        pytest.param(61,60,"breach",id="3"),
        pytest.param(120,60,"breached",id="4"),
    ],
)
def test_clssify_sla(
    elapsed_min: int,
    sla_lim_min: int,
    exp_status: str,
) -> None:
    inc = Incident(1,"P1",elapsed_min,sla_lim_min)
    classifier=standardClassifier()

    act_status= classifier.classify(inc)

    assert act_status==exp_status

