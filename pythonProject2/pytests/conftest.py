import pytest


@pytest.fixture(scope="class")
def setup():
    print("This should be executed first")
    yield
    print("It should be executed last")


@pytest.fixture()
def dataload():
    print("profile is being created")
    return ["Mohith", "Nani"]

@pytest.fixture(params=[("Chrome","Mohith"),("Edge","Nani"),("Firefox","MN")])
def crossbrowser(request):
    return request.param

