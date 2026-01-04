import pytest


@pytest.fixture(scope="class")
def initial():
    print("should be executed first")
    yield
    print("it should be executed last")


@pytest.fixture()
def loadData():
    return ["Mohith","Nani","website"]


@pytest.fixture(params=[("Chrome","TestData1"),("Edge","TestData2"),("Explorer","TestData3")])
def crossBrowser(request):
    return request.param
