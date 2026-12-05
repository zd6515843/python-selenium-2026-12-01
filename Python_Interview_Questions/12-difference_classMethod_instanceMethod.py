class MyClass:



# class method can be accessed without object
# can access it directly using class name - MyClass.class_method()
    @classmethod
    def class_method(cls):
        return "class_method"

    def instance_method(self):
        return "instance_method"

obj = MyClass()

print(MyClass.class_method())
print(obj.instance_method())


class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, s):
        year, month, day = map(int, s.split("-"))
        return cls(year, month, day)

# print(type(Date.from_string("2025-01-02"))) #<class '__main__.Date'>
d = Date.from_string("2025-01-02")
print(d.year, d.month, d.day)