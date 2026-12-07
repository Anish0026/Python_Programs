num=int(input('Enter a five-digit number: '))
digit1=num%10;
digit2=(num//10)%10;
digit3=(num//100)%10;
digit4=(num//1000)%10;
digit5=num//10000;
print("First digit:",digit5)
print("Second digit:",digit4)
print("Third digit:",digit3)
print("Fourth digit:",digit2)
print("Fifth digit:",digit1)
print("Sum of digits:",digit1+digit2+digit3+digit4+digit5)
print("Product of digits:",digit1*digit2*digit3*digit4*digit5);
print("Reverse of the number:",digit1*10000+digit2*1000+digit3*100+digit4*10+digit5)
print("Difference:",num-(digit1*10000+digit2*1000+digit3*100+digit4*10+digit5))
print("Middle digit:",digit3)
