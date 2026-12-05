from practice_class import TestClass

class childClass(TestClass):
    num2 = 20

    def __init__(self, a, b):
        super().__init__(a, b)
        print("Executing child constructor")

    def sumChild(self):
        print("this is sumChild() method")
        return self.num2 + self.num + self.sum()

objChild = childClass(1, 2)
print(objChild.sumChild())