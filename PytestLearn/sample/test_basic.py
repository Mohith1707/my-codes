import pytest


def test_comeon():
    print("Hey, be funny")


def test_learn():
    print("be the quick learner")


@pytest.mark.smoke
@pytest.mark.skip
def test_check():
    print("this is a basic check making as smoke")