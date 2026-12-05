import pytest

@pytest.mark.xfail
def test_xx1():
    print("my_demo_test test_xx1")

@pytest.mark.smoke
@pytest.mark.skip
def test2():
    print("my_demo_test test2")