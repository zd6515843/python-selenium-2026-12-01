vals = [1, 2, "str", 4, 5]
# List is data type that allows multiple values with different data types
print(vals)
print(type(vals))
print(vals[0])  # 1
print(vals[-1])  # 5
print(vals[1:3])  # 2, str

vals.insert(1, "x")  # list.insert(index,"value")
print(vals)

vals.append("end")  # list.append
print(vals)
vals[0] = 0
print(vals)

del vals[1]  # delete value
print(vals)

val2 = (1, 2, "Andy")
# Tuple 和 List的区别：tuple不可改变，list是可变的 除此之外tuple和list相同
print(type(val2))
print(val2[2])

# Dictionary
dic = {"a": 2, 2: "bb", "c": "hello world"}
print(type(dic))
print(dic)
dic[2] = "bbb"
print(dic)

dic2 = {}
dic2["firstname"] = "andy"
dic2["lastname"] = "zhang"
print(dic2)
print(dic2["lastname"])

# for loop
obj = [2, 3, 4, 7, 9]
for i in obj:
    print(i * 2)

# sum of first Natural numbers 1+2+3+4+5 = 15
sum = 0
for i in range(1, 6):
    sum += i
print(sum)

print("@@@@@@@@")
for j in range(0, 5, 2):
    print(j)
print("@@@@@@@@")
for j in range(3):
    print(j)

testList = [1, 2, "x"]
print(testList)
testList.append("y")
print(testList)
testList.pop(1)
print(testList)