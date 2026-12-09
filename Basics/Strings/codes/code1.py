# a program to print the pattern 
''' A
    AB
    ABC
    ABCD
    ABCDE
    ABCDEF '''

for i in range(1,7):
    ch="A"
    for j in range(1,i+1):
        print(ch,end="")
        ch=chr(ord(ch)+1)
    print()
