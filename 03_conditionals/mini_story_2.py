# A local cafe wants a program that suggests a snack .if a customer asks for cookies or samosha,
# it confirm the order. otherwise it says it is not available.

# Task
# .take snack input
# .if it is "cookies" or "samosha" confirm the order
# else show unavailability message

snack=input("Welcome to the cafe! What snack would you like to order? ")    
if snack.lower() == "cookies" or snack.lower() == "samosha":
    print(f"Great choice! Your order for {snack} has been confirmed.")
else:
    print(f"Sorry, we do not have {snack} available at the moment. Please choose something else.")