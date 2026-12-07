annual_income=int(input("Enter your annual income: "))
print("Annual Income: ", annual_income)
slab1 = slab2 = slab3 = slab4 = slab5 = 0.0

 # Calculate tax progressively across slabs
if annual_income > 300000:
        if annual_income <= 600000:
            slab2 = (annual_income - 300000) * 0.05
        else:
            slab2 = 300000 * 0.05  # Max tax for 3L - 6L slab (15,000)

            if annual_income <= 900000:
                slab3 = (annual_income - 600000) * 0.10
            else:
                slab3 = 300000 * 0.10  # Max tax for 6L - 9L slab (30,000)

                if annual_income <= 1200000:
                    slab4 = (annual_income - 900000) * 0.15
                else:
                    slab4 = 300000 * 0.15  # Max tax for 9L - 12L slab (45,000)
                    slab5 = (annual_income - 1200000) * 0.20

total_tax = slab1 + slab2 + slab3 + slab4 + slab5
print(f"Tax on First Slab: {slab1:g}")
if annual_income > 300000:
    print(f"Tax on Second Slab: {slab2:g}")
if annual_income > 600000:
    print(f"Tax on Third Slab: {slab3:g}")
if annual_income > 900000:
    print(f"Tax on Fourth Slab: {slab4:g}")
if annual_income > 1200000:
    print(f"Tax on Fifth Slab: {slab5:g}")
print("Total Tax: ", total_tax)
income_after_tax = annual_income - total_tax
print("Income After Tax: ", income_after_tax)
effective_rate= (total_tax / annual_income) * 100 if annual_income > 0 else 0
print("Effective Tax Rate: ", effective_rate, "%")
