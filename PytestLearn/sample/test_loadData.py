import pytest

# Preferred way when we have multiple test cases.
# In this way, we can define fixture for class level and apply for all test cases


@pytest.mark.usefixtures("loadData")
class TestData:
    def test_dataRetrive(self, loadData):
        print(loadData)


# Preferred way when have only one test case.
# Eventually, we need to pass the created fixture as argument for our test case

# def test_dataRetrive(loadData):
#     print(loadData)