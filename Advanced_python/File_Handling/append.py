with open("append.txt", "a+", encoding="utf-8") as file:
    file.seek(0)
    print("Before appending:")
    print(file.read())

    name = input("Enter your name please: ")
    file.write(name + "\n")

    file.seek(0)
    print("After appending:")
    print(file.read())
