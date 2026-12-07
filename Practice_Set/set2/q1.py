units=int(input("Enter electricity units :"))
if units<=100:
    base_bill=units*3
elif units<=200:
    base_bill=100*3+(units-100)*5
elif units<=400:
    base_bill=100*3+100*5+(units-200)*7
else:
    base_bill=100*3+100*5+200*7+(units-400)*10

surcharge=0.0
service_charge=0.0

if(base_bill>2000):
    surcharge=base_bill*0.05
elif(base_bill<500):
    service_charge=50
final_bill=base_bill+surcharge+service_charge
print("Units consumed:", units)
print("Base bill:", base_bill)
print("Surcharge:", surcharge)
print("Service charge:", service_charge)
print("Final electricity bill:", final_bill)
