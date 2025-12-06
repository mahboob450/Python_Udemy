# Mini story 5: Ternary operator for delivery fee calculation
order_amount= float(input("Enter the order amount: "))

delivery_fee=0 if order_amount > 500 else 50 
print(f"The delivery fee is: {delivery_fee} units.")    