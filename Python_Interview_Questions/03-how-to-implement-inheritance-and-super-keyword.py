class Parent:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b


class Child(Parent):
    num_child = 100

    def __init__(self, a, b):
        super().__init__(a, b)

    def childCalculate(self):
        return self.add() + self.num_child

    def childCalculate2(self):
        return super().add() + self.num_child

    def add(self):
        return self.num_child

childObj = Child(1, 2)
print(childObj.childCalculate()) # 103
print(childObj.childCalculate2()) # 103
print(childObj.add()) # 100