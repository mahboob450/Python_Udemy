masala_spices = ['cumin', 'coriander', 'turmeric', 'chili powder', 'garam masala']
print(masala_spices)

(first, second, *rest) = masala_spices

print(f"First spice: {first}, Second spice: {second}, Other spices: {rest} ")

a=4
b=3
a, b = b, a  # Swapping values of a and b
print(f"After swapping: a={a}, b={b}")

# membership operators in lists
print(f"Is 'cumin' in masala_spices? {'cumin' in masala_spices}")
print(f"Is 'salt' not in masala_spices? {'salt' not in masala_spices}")


