# this show the spliting of the words of a file
with open("split.txt",) as file:
    for line in file:
        print(line.split())
