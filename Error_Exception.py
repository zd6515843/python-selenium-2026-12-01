num = 0

# expect num to be 1

# if num != 1:
#     raise Exception("Product count not match")

# assert num == 1 # AssertionError

try:
    assert num == 1
except AssertionError:
    print("Test failed -> AssertionError")

try:
    with open('test123.txt') as f:
        f.readline()
except Exception as e:
    print(e)
finally:
    print("Run this anyway!")

print(f"Error: {e} - Tuples are immutable.")
print("Error: {} - Tuples are immutable.".format(e))