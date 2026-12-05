dic_list = [
    {"name": "Bob", "age": 28},
    {"name": "Alice", "age": 40},
]

print(f"Targe name is: {dic_list[1]["name"]}")

list_num = [1, "a", 2, 3, 4, 5, "z", 6]
print(type(reversed(list_num)))
print(list(reversed(list_num)))

list_num2 = [6, 7, 2, 1]
print(type(sorted(list_num2)))
print(sorted(list_num2))
print(sorted(list_num2, reverse=True))
