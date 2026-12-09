
dict ={0:90,1:54,2:15,3:67,4:19}
# sorting a dicitonary on the basis of the values
sorted_dict = {}
for key in sorted(dict, key=dict.get):
    sorted_dict[key] =dict[key]

print(sorted_dict)

