favourite_chais=[
    "masala chai","green tea","masala chai",""
    "lemon tea","green tea","elaichi chai"
]

unique_chai={chai for chai in favourite_chais if len(chai)>10}

print(unique_chai)

recipes={
    "masala chai":["ginger","cardamom","clove"],
    "elaichi chai":["milk","cardamom"],
    "spicy chai":["ginger","black pepper","clove"]

}

unique_spices={spice for ingredient in recipes.values() for spice in ingredient}

print(unique_spices)