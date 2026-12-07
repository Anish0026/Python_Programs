age=int(input("Enter applicant age: "))
salary=int(input("Enter monthly salary: "))
emi=int(input("Enter existing EMI: "))
score=int(input("Enter credit score: "))
employment_type=input("Enter employment type (Salaried, Self-Employed): ")
if(age>60 or age<21):
    print("Loan not approved due to age criteria.")
else:
    if(score<600):
        print("Loan not approved due to low credit score.")
    else:
        if(employment_type.lower()=="salaried"):
            if(salary>=25000  and emi<(salary*0.4)):
                print("Loan Status: Eligible")
                print(f"EMI ratio: {emi/salary*100:.2f}%")
            else:
                print("Loan not approved for Salaried applicant due to salary/EMI criteria.")
        elif(employment_type.lower()=="self-employed"):
            if(salary>= 40000 and emi<(salary*0.4)):
                print("Loan Status: Eligible")
                print(f"EMI ratio: {emi/salary*100:.2f}%")
            else:
                print("Loan not approved for Self-Employed applicant due to salary/EMI criteria.")
        else:
            print("Invalid employment type entered.")
