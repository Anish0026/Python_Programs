# Part A (Type Identification and Conversion)
val1 = input("Input 1: ")
val2 = input("Input 2: ")
val3 = input("Input 3: ")


print("\n--- Original Types ---")
print(f"Input 1: {val1!r} -> Type: {type(val1)}")
print(f"Input 2: {val2!r} -> Type: {type(val2)}")
print(f"Input 3: {val3!r} -> Type: {type(val3)}")


converted1 = int(val1)
converted2 = float(val2)
converted3 = str(val3)

print("\n--- Converted Values & Types ---")
print(f"Converted 1: {converted1} -> Type: {type(converted1)}")
print(f"Converted 2: {converted2} -> Type: {type(converted2)}")
print(f"Converted 3: {converted3!r} -> Type: {type(converted3)}")

#part B (Numerical Operations)
val3=int(converted3)
sum=converted1+converted2+val3
print(f"Sum of three values: {sum}")
avg= sum/3
print(f"Average of three values: {avg}")
maximum=max(converted1,converted2,val3)
print(f"Maximum of three values: {maximum}")
minimum=min(converted1,converted2,val3)
print(f"Minimum of three values: {minimum}")
square=converted1**2
print(f"Square of value 1: {square}")
cube=val3**3
print(f"Cube of value 3: {cube}")

#part C (Boolean Operations)
if(converted1 > converted2):
    print("first value is greater than second value ")
if(sum%5==0):
    print("sum is divisible by 5")
if(avg>=10 and avg<=100):
    print("average is between 10 and 100")
if(converted1 >0 and converted2>0 and val3>0):
    print("all values are positive")


