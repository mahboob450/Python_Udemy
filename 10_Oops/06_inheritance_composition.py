class basechai:
    # type=None
    def __init__(self,type_):
        self.type=type_


    def prepare(self):
        print(f"preparing {self.type} chai....")

class masalachai(basechai):
    def add_spices(self):
        print("Adding cardamom,ginger,cloves")

class chaishop:
    chai_cls=basechai # gets a refrence to everything in basechai

    def __init__(self):
        self.chai=self.chai_cls("regular")
    def serve(self):
        print(f"serving {self.chai.type} chai in the shop")
        self.chai.prepare()    

class fancychaishop(chaishop):
    chai_cls=masalachai

shop=chaishop()
fancy=fancychaishop()
shop.serve()   
fancy.serve()
fancy.chai.add_spices()

