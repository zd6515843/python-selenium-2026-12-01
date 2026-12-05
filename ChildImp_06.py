# from file name import class name
from Classes_06 import Calculator


class ChildImp(Calculator):
    numb2 = 200

    # if parent has constructor method need to create constructor here
    def __init__(self, a, b):
        super().__init__(a, b)
        print("Executing child constructor function")

    def getCompleteData(self):
        return self.numb2 + self.numb + self.methodWithVariable()


obj = ChildImp(1, 2)
print(obj.getCompleteData())
