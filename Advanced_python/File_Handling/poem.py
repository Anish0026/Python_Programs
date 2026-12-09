with open("poem.txt") as file:
    c=file.read()
    if "twinkle" in c:
        print("The twinkle word is present at the file ")
    else:
        print("The twinkle word is not present at the file ")