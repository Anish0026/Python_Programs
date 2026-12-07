s1=int(input("Subject 1: "))
s2=int(input("Subject 2: "))
s3=int(input("Subject 3: "))
s4=int(input("Subject 4: "))
s5=int(input("Subject 5: "))
if(s1<0 or s1>100 or s2<0 or s2>100 or s3<0 or s3>100 or s4<0 or s4>100 or s5<0 or s5>100):
    print("Invalid marks entered. Please enter marks between 0 and 100.")
if(s1<35 or s2<35 or s3<35 or s4<35 or s5<35):
    print("Result: Fail")
total=s1+s2+s3+s4+s5
print("Total marks:", total)
avg=total/5
print("Percentage:",avg,"%")
if(avg>=90):
    print("Grade: A+")
elif(avg>=80):
    print("Grade: A")
elif(avg>=70):
    print("Grade: B")
elif(avg>=60):
    print("Grade: C")
elif(avg>=50):
    print("Grade: D")
else:
    print("Grade: F")
r=0
if(avg>50):
    r=1
    print("Result: Pass")
else:
    print("Result: Fail")

if(r==1 and avg>90):
    print("Outstanding performance")
