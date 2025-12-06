class chai:
    origin="India" #properties origin belongs to the class (shared by all objects unless overridden)

print(chai.origin) # Accessing origin directly from the class

chai.is_hot=True
print(chai.is_hot)

masala=chai()
print(f"masala {masala.origin}")
print(f"masala {masala.is_hot}")
masala.is_hot=False    #Here you’re not changing the class attribute.
# You’re creating a new instance attribute is_hot only for masala.
# Now masala.is_hot shadows chai.is_hot.
print("class:",chai.is_hot)
print(f"masala {masala.is_hot}")