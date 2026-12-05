# self keyword is mandatory for calling variable names into method
# instance and class variables have whole different purpose
# constructor name should be __init__
# new keyword is not required when create class obj

class Calculator:
    numb = 100
    # def __new__(cls, *args, **kwargs):
    #     print("Executing __new__ function")
    #     return super().__new__(cls)

    def __init__(self, a, b):     # default constructor
        self.firstNum = a
        self.secondNum = b
        print("Executing constructor function")

    def getData(self):
        print("Executing 'getData' method in class")

    def methodWithVariable(self):
        print("Executing 'methodWithVariable' method in class")
        return self.firstNum + self.secondNum + Calculator.numb # self.numb also works


# to create objects in python
# classObj = Calculator(2, 5)  # and in the same time constructor will be called
#
# classObj.getData()
# print(classObj.numb)
# print(classObj.methodWithVariable())
# 只有直接运行这个文件时才执行，被 import 时不执行
if __name__ == "__main__":
    classObj = Calculator(2, 5)
    classObj.getData()
    print(classObj.numb)
    print(classObj.methodWithVariable())