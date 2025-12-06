# A tea stall offers different price based on the size of the cup.
# if the cup size is small, price is 50
# if the cup size is medium, price is 100
# if the cup size is large, price is 150
# otherwise, it shows invalid size message.

cup_size = input("Enter the cup size (small, medium, large): ").lower()
if cup_size.lower() == "small":
    price = 50
    print(f"The price for a small cup of tea is {price} units.")
elif cup_size == "medium":
    price = 100
    print(f"The price for a medium cup of tea is {price} units.")
elif cup_size == "large":
    price = 150
    print(f"The price for a large cup of tea is {price} units.")
else:
    print("Invalid cup size. Please choose small, medium, or large.")
# mini_story_3 --- IGNORE ---