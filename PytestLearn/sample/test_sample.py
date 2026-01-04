import pytest


@pytest.mark.xfail
def test_understanding():
    print("basic understanding")


@pytest.mark.smoke
def test_check():
    print("this is a sample check making as smoke")