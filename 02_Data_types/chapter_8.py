ingredient = ["flour", "sugar", "eggs", "milk", "butter"]
ingredient.append("baking powder")
print(f"Ingredient: {ingredient}")

ingredient.remove("sugar")
print(f"Ingredient after removing sugar: {ingredient}")
ingredient.insert(1, "honey")
print(f"Ingredient after inserting honey: {ingredient}")    

spice_options=["cinnamon", "nutmeg", "cloves", "cardamom"]

chai_ingredients=["water","milk"]
chai_ingredients.extend(spice_options)
print(f"Chai ingredients: {chai_ingredients}")
chai_ingredients.sort()

last_added=chai_ingredients.pop()
print(f"Last added spice: {last_added}")

sugar_levels=[5,3,8,6,2,7,4,1]
sugar_levels.sort()
print(f"maximum sugar level: {max(sugar_levels)}")
print(f"minimum sugar level: {min(sugar_levels)}")

base_liquid=["water","milk"]
extra_flavor=["vanilla","chocolate","strawberry"]
all_ingredients=base_liquid+extra_flavor #list concatenation ->operator overloading
print(f"All ingredients: {all_ingredients}") 

strong_brew=["tea leaves","water","spices"]*2
print(f"Strong brew ingredients: {strong_brew}")

raw_spice_data=bytearray(b"CINNAMON")
raw_spice_data=raw_spice_data.replace(b"C",b"K")
print(f"Raw spice data: {raw_spice_data}")  