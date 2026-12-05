class TestClass:
    num = 10

    def __init__(self, a, b):
        self.first = a
        self.second = b
        print("this is __init__")

    def sum(self):
        print("this is TestClass sum() method")
        return self.first + self.second + self.num


if __name__ == "__main__":
    objTest = TestClass(1, 2)
    print(objTest.sum())