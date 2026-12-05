with open('test.txt', 'r') as reader:
    content = reader.readlines() # list
    newContent = reversed(content)
    for line in newContent:
        print(line)
    print(content)
