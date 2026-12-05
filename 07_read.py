file = open('test.txt')
# fileContent = file.read() read all the content of the file
# read n number of characters by passing  parameter
# print(file.read(2))

print(type(file.readlines()))

# line = file.readline()  # read one single line at a time
# while line != "":
#     print(line)
#     line = file.readline()

# for line in file.readlines():
#     print(line)

file.close()

print("***** ***** ***** ")
file = open('test.txt')
for line in file.readlines():
    print(1)
    print(line)

print("***** 2*****2 ***** ")
file = open('test.txt')
line = file.readline()
while line != "":
    print(line)
    line = file.readline()