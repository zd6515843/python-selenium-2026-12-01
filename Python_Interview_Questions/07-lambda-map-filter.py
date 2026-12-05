numbers = [1, 2, 3]

print(type(map(lambda x: x * 2, numbers)))  # <class 'map'>
print(list(map(lambda x: x * 2, numbers)))  # [2, 4, 6]

print(numbers)

print(list(filter(lambda x: x % 2 == 0, numbers)))  # [2]

add = lambda x, y: x + y
print(add(1, 2))  # 3