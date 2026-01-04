import pytest


@pytest.mark.usefixtures("initial")
class TestExample:
    def test_fixDemo(self):
        print("zero example")

    def test_example1(self):
        print("first example")

    def test_example2(self):
        print("second example")

    def test_example3(self):
        print("third example")
