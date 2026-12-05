import pytest

@pytest.mark.usefixtures("setup")
class TestDemo:
    def test_method1(self):
        print("print test_method1")

    def test_method2(self):
        print("print test_method2")

    @staticmethod
    def test_method3():
        print("print test_method3")
