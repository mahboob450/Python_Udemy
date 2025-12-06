# __init__ ->initiate , it is a constructor

class chaiorder:

    def __init__(self,type_,size):
        self.type=type_
        self.size=size
        
    def summary(self):
        return f"{self.size} ml of {self.type} chai"    

order=chaiorder("masala",200)    
print(order.summary())    