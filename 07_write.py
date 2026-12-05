# in this way with.. no need to close file

"""
read the file and store all lines in lst
revers lines
write the list back to the file
"""
with open('test.txt', 'r') as reader:
    content = reader.readlines() # list
    print(content)

    # content.reverse() 原地反转列表 返回值 None
    content.reverse()
    print(content)

    # reversed(content) 返回一个反向迭代器 不改变list本身

    with open('test.txt', 'w') as writer:
        for line in reversed(content):
            writer.write(line)