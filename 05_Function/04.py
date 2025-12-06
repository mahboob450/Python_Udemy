# you sell different chai sizes
# instead of writing formula everywhere create a function.
# task
# . write calculate_bill(cups,price_per_cup)
# .return total bill
# .use this function for multiple orders

def calculate_bill(cups,price_per_cup):
    return cups*price_per_cup

my_bill=calculate_bill(3,12)

print(my_bill)
