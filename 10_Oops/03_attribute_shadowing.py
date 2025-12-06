class chai:
    temperature="hot"
    strength="strong"

cutting=chai()
print(cutting.temperature)    

# print(chai.strength)
cutting.temperature="mild"
cutting.cup="small"
print("After changing",cutting.temperature)
print("cup size is ",cutting.cup)
print("Direct look into the class",chai.temperature)

del cutting.temperature
# del cutting.cup
print(cutting.temperature) 
print(cutting.cup) #'chai' object has no attribute 'cup'
