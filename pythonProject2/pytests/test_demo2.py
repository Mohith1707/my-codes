import pytest


@pytest.mark.smoke
@pytest.mark.skip
def test_Checking():
    msg = "Hello"
    assert "Hellow" == msg, "Failed becuase strings are not matched"

@pytest.mark.xfail
def test_badGreet():
    print("Hope to get a bad day for you")

