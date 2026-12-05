import pytest


@pytest.fixture()
def setup():
    print("\n*** *** conftest - setup")

    yield
    print("\n*** *** conftest - after run")


@pytest.fixture(params=["chrome", "firefox", "IE"])
def browsers(request):
    return request.param
