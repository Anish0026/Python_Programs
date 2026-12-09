word="python"
with open("problem6.txt") as f:
    content=f.read()
if word in content:
    print(f"{word} is present in the file ")
else:
    print(f"{word} is not present in the file ")
