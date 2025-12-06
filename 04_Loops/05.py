# you are preparing an order summary with customer names and their total bill.
# task
# use two lists: one for names and one for bills
# print:[Name] paid [amount]

customer_name=["aman","ash","raj","recho"]
total_bill=[123,34,566,78]

for name,amount in zip(customer_name,total_bill):
    print(f"{customer_name} paid {total_bill}")
