p1_price=int(input("Enter the price of product 1: "))
p1_quantity=int(input("Enter the quantity of product 1: "))
p2_price=int(input("Enter the price of product 2: "))
p2_quantity=int(input("Enter the quantity of product 2: "))
p3_price=int(input("Enter the price of product 3: "))
p3_quantity=int(input("Enter the quantity of product 3: "))
discount=int(input("Enter the discount percentage: "))
gst=int(input("Enter the GST percentage: "))
print("Product 1 total :",p1_price*p1_quantity)
print("Product 2 total :",p2_price*p2_quantity)
print("Product 3 total :",p3_price*p3_quantity)
sub_total=(p1_price*p1_quantity)+(p2_price*p2_quantity)+(p3_price*p3_quantity)
print("Sub total :",sub_total)
discount_amount=(sub_total*discount)/100
print("Discount amount :",discount_amount)
total_amount=sub_total-discount_amount
print("Total amount :",total_amount)
gst_amount=(total_amount*gst)/100
print("GST amount :",gst_amount)
final_amount=total_amount+gst_amount
print("Final payable amount :",final_amount)
