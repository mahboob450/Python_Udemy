class chai:
    def __init__(self,type_,strength):
        self.type=type_
        self.strength=strength


# class gingerchai(chai):
#     def __init__(self,type_,strength,spice_level):
#         self.type=type_      #code duplication
#         self.strength=strength
#         self.spice_level=spice_level    

# class gingerchai(chai):
#     def __init__(self,type_,strength,spice_level):
#         chai.__init__(self,type_,strength)  // Explicit call
#         self.spice_level=spice_level

class gingerchai(chai):
    def __init__(self,type_,strength,spice_level):
        super().__init__(self,type_,strength) # super()->super() is used to call a method from the parent (base) class inside a child
        self.spice_level=spice_level

