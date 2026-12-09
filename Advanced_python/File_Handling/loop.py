# show how to print the lines of any file by loop
with open("loop.txt","r") as file:
    print("Print the lines one after another by the loop technique :- \n\n")
    for line in file:
        print(line)
