"""
list support append, pop,sort 可以改变的方法
"""
my_list = [1, 3, 6, 2, 5]
my_tuple = (1, 3, 6, 2, 5)
my_list.sort()
print(my_list)

my_list.append("a")
print(my_list)
my_list.pop(-1)
print(my_list)
