def make_chai():
    return "here is your masla chai"
return_value=make_chai()

print(return_value)

def idle_chaiwala():
    pass

print(idle_chaiwala()) # none

def sold_cups():
    return 120

total=sold_cups()
print(total)

def chai_status(cups_left):
    if cups_left==0:
        return "sorry , chai over"
    return "chai is ready"
print(chai_status(0))
print(chai_status(5))

def chai_report():
    return 100,20 # sold , remaining

sold , remaining=chai_report()
print("sold",sold)
print("remaining :",remaining)
