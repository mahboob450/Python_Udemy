chai_menu={"masala":30,"ginger":40}

# chai_menu["elachai"] #KeyError: 'elachai'

try:
    chai_menu["elachai"]
except KeyError:
    print("The key that you want to access does not exists")    