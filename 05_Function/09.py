# chai="ginger chai"

# def prepare_chai(order):
#     print("preparing",order)
# prepare_chai(chai)
# print(chai)    

chai=[1,2,3]
def edit_chai(cup):
    cup[1]=42

edit_chai(chai) 
print(chai) 

def make_chai(tea,milk,suger):
    print(tea,milk,suger)

make_chai("dargelling","yes","low") # args
make_chai(tea="green",suger="medium",milk="no")  #*kargs  

def special_chai(*ingredients,**extras):
    print("Ingredients",ingredients)
    print("extras",extras)

special_chai("cinnamon","cardmom",sweetner="honey",foam="yes")  

# default 
# def chai_order(order=[]):
#     order.append("masala")
#     print(order)


def chai_order(order=None):
    if order is None:
        order=[]
    print(order)    

chai_order()
chai_order()    