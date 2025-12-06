# walrus operator
#  value=23
# remainder=value%5

# if remainder:
# print(f"not divisible,remainder is {remainder}")

value=13

if(remainder :=value % 5):
    print(f"not divisible,remainder is {remainder}")

available_sizes=["small","medium","large"]
if(requested_size:=input("enter your chai cup size:")) in available_sizes:
    print(f"serving {requested_size}")
else:
    print(f"size is unavailable{requested_size}")


flavors=["masala","ginger","lemon","mint"]  
print("Available flavors:", flavors)

while(flavor := input("choose your flavor:")) not in flavors:
    print(f"sorry {flavor} is not available")

print(f"you choose {flavor} chai")    

