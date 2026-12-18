from Module.sla import classify
import pytest

@pytest.mark.parametrize(("hours", "expected"), [(0,"ok"),(8,"ok"),(8.5,"breached")])
def test_sla(hours: float, expected: str) -> None:
    assert classify(hours) == expected

def test_negative_sla() -> None :
    with pytest.raises(ValueError, match="tollu"):
        classify(-1)


def newnum(x) -> int:
    return x+1

def testnum():
    assert newnum(4) ==4





