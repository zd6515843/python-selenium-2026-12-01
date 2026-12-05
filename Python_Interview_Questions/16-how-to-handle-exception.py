try:
    with open('test123.txt', "r") as reader:
        print(reader.read())
except FileNotFoundError as e:
    print(e)
finally:
    print("always run")