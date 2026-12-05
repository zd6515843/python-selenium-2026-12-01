greeting = "good morning"

if greeting == "morning":
    print("Good morning")
elif greeting == "abc":
    print("hi there")
else:
    print("Good afternoon")

if greeting == "abc":
    print("abc123")
else:
    print("else123")

# for loop
obj = [2, 3, 4, 5, 6]
for item in obj:
    print(item)
for item in obj[1:]:
    print(item)

# sum of first 5 natural numbers 1~5
print("# sum of first 5 natural numbers 1~5")
sumVal = 0
for i in range(1, 6):
    sumVal += i
print(sumVal)

print("# for k in range(1, 9, 2)")
for k in range(1, 9, 2):  # 从1开始最多到8 每次增加2 1，3，5，7，9
    print(k)
print("# for k in range(3)")
for k in range(3): # 0 1 2
    print(k)

# while loop
it = 4
print("while")
while it > 1:
    if it != 3:
        print(it)
    it -= 1
print("while break")

it = 4
while it > 1:
    if it == 3:
        break
    print(it)
    it -= 1

print("while continue")
it = 10
while it > 1:
    if it == 9:
        it -= 1
        continue
    print(it)
    it -= 1
print("********** while this **********")
this = 4
while this > 1:
    if this != 3:
       print(this)
    this -= 1

print("********** break **********")
y = 4
while y > 1:
    if y == 3:
        break
    print(y)
    y -= 1


print("********** if test **********")
i = 10
if i > 5 & i < 20:
    print("i > 5 & i < 20")

user = [10, 15]

for i in user:
    if 5 < i < 11:
        print("Good Morning")
        print("Greeting code has completed.")
    elif 12 < i < 17:
        print("Good Afternoon")
        print("Greeting code has completed.")
    elif 18 < i < 21:
        print("Good Evening")
        print("Greeting code has completed.")
    else:
        print("Good Night")
        print("Greeting code has completed.")
