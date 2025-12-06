# The next() function in Python is used to manually get the next item from an iterator or generator.

def chai_customer():
    print("welcome! what chai would you like?")
    order=yield # wait for order -> this function is expecting something is given by the yield to store in the order
    while True:
        print(f"Preparing:{order}")
        order=yield # here program wait for order

stall=chai_customer()
next(stall) # start the generator

stall.send("Masala chai")
stall.send("Lemon chai")