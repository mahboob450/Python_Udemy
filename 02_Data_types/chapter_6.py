# chai_type="Ginger chai"
# customer_name="Alice"

# print(f"Hello {customer_name}, your {chai_type} is ready!   Enjoy your drink!")

# chai_description="milk and sugar"

# print(f"First word: {chai_description[0:8:2]}")

# print(f"Last word: {chai_description[::-1]}")

label_text="chai special"

encoded_label=label_text.encode("utf-8") #Python me .encode("utf-8") string ko bytes me convert karta hai, aur .decode("utf-8") bytes ko wapas string me convert karta hai

print(f"Encoded label: {encoded_label}")
decoded_label=encoded_label.decode("utf-8")
print(f"Decoded label: {decoded_label}")