#  built in function
def chai_flavor(flavor="masala"):
    """Return the flavor of chai"""
    chai="ginger"
    return flavor

print(chai_flavor.__doc__)
print(chai_flavor.__name__)

def generate_bill(chai=0,samosa=0):
    """"
    calcualte the total bill for chai and samosha
    :param chai:number of chai cups (10 rupess each)
    :param samosa:number of samosha (15 rupees each)
    :return:(total amount,thank you message as string) 
    """
    total=chai*10 + samosa*15
    return total,"thank you for vissiting chaicode.com"
