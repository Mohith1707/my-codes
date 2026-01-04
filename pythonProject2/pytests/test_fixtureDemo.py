import pytest

@pytest.mark.usefixtures("setup")
class TestFixture:

    def test_fixtureDemo(self):
        print("It should be executed second")

    def test_fixtureDemo1(self):
        print("It should be executed third")

    def test_fixtureDemo2(self):
        print("It should be executed fourth")

    def test_fixtureDemo3(self):
        print("It should be executed fifth")
