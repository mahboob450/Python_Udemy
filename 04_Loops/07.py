# some chai flavours are out of stock
# you want to skip those and stop entirly if
# someone request a restricted flavour
# task
# skip if flavour is "out of stock"
#  break if flavour is "discontinued"

# flavours=["lemon","ginger","out of stock","discontinue"]

# for flavour in flavours:
#     if flavour=="out of stock":
#         continue
#     if flavour=="discontinue":
#         break
#     print(f"{flavour}  item found")

# print(f"out side of loop")    


staff=[("amit",16),("zara",17),("raj",15)]

for name,age in staff:
    if age>=18:
        print(f"{name} is eligible to manage staff")
        break
else:
    print(f"no one is eleigible to manage staff")