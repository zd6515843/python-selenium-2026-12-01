import pytest


def test_method1():
    print("test_method1: print")

@pytest.mark.smoke
def test_method2():
    print("test_method2: print2")

def test_method3():
    print("test_method3: print3")
    # assert 1 == 2, "1 not equals to 2"