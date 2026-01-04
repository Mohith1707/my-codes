import pytest


@pytest.mark.smoke
def test_firstProgram():
    print("Hello")


def test_goodGreet():
    print("Holaaaa!!!Good day!!")


def test_crossbrowser(crossbrowser):
    print(crossbrowser[1])
