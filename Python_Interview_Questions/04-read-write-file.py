with open('file.txt', 'r') as reader:
    reader.read()

    reader.readlines()

    reader.readline()

with open('file.txt', 'w') as writer:
    writer.write("test 123")