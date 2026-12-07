shopping_amount=int(input("Enter shopping amount: "))
customer_category=input("Enter customer category (Regular, Premium, VIP): ")
payment_method=input("Enter payment method (Cash, Card, UPI): ")
if(shopping_amount<500):
    customer_discount=0.0
else:
    if(customer_category.lower()=="regular"):
        customer_discount=5.0
    elif(customer_category.lower()=="premium"):
        customer_discount=10.0
    elif(customer_category.lower()=="vip"):
        customer_discount=15.0
    else:
        customer_discount=0.0

    if(payment_method.lower()=="cash"):
        payment_discount=0.0
    elif(payment_method.lower()=="card"):
        payment_discount=2.0
    elif(payment_method.lower()=="upi"):
        payment_discount=5.0
print(f"Original amount: {shopping_amount:g}")
print(f"customer discount: {customer_discount:g}%")
print(f"payment discount: {payment_discount:g}%")
total_discount=customer_discount+payment_discount
print(f"Total discount: {total_discount:g}%")
if(total_discount>20):
    total_discount=20.0
discounted_amount=shopping_amount*total_discount/100
print(f"Percentage discount amount: {discounted_amount:g}")
print(f"Flat discount: {500:g}")
if(shopping_amount>10000):
    print(f"Final payable amount: {shopping_amount-discounted_amount-500:g}")
else:
    print(f"Final payable amount: {shopping_amount-discounted_amount:g}")
