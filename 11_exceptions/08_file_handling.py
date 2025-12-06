# file=open("order.txt","w")
# try:
#     file.write("masala chai -2 cups")
# finally:
#     file.open()    

with open("order.txt","w") as file:
    file.write("ginger tea -4 cups") # file.__enter__(), file.__exit__()