essential_spices={"cardamom","cinnamon","cloves","ginger","nutmeg"}

optional_spices={"saffron","star anise","fennel seeds","cloves","coriander"} 

all_spices=essential_spices.union(optional_spices)
print(f"All spices: {all_spices}")

common_spices=essential_spices.intersection(optional_spices)
print(f"Common spices: {common_spices}")

only_essential=essential_spices.difference(optional_spices)
print(f"Only essential spices: {only_essential}")

