# Everythings in python is an object!
class chai:
    pass
class chaitime:
    pass
print(type(chai)) #<class 'type'> -> Although this is a class but internally this is an object

ginger_tea=chai()
print(type(ginger_tea))
print(type(ginger_tea) is chai) # <class '__main__.chai'> -> object of class chai
print(type(ginger_tea) is chaitime)
