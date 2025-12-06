# self represents the instance of the class.
# It is used to access the variables (attributes) and methods that belong to that particular object.
# When you create an object of a class, Python automatically passes that object as the first argument to any method defined inside the class. By convention, we call that first parameter self.

class chaicup:
    size=150 #ml

    def describe(self):
        return f"A {self.size} ml cup chai"
    
cup=chaicup()
print(cup.describe())
# print(chaicup.describe())  

cup_two=chaicup()
cup_two.size=100
print(chaicup.describe(cup_two))  # while calling through the class itself you have to pass the context as the class does not have the context