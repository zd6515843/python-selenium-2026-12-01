str = "RahulShettyAcademy.com"
str1 = "Consulting firm"
str2 = "Rahul"

print(str[1])  # a
print(str[0:5])  # Rahul
print(str + str1) # concatenation

print(str2 in str) # substring check
print(str2 in str1)

namelist = str.split(".")
print(namelist[0])
print(namelist[1])

str3 = " test3 and learn "
print(str3)
print(str3.strip()) # remove space from both side
print(str3.lstrip())# remove space from left side
print(str3.rstrip())# remove space from right side

tstStr = " abcd "
# print(tstStr[1])
# print(tstStr[0:3])
print(tstStr.lstrip())
print(tstStr.rstrip())
print(tstStr.strip())