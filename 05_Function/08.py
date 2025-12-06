chai_type="plain"

def front_desk():

    def kitchen():
        global chai_type #global Python ka keyword hai jo function ke andar kisi variable ko global scope me modify karne ke liye use hota hai.
        chai_type="Irani"

    kitchen()

front_desk()
print("final global chai:", chai_type)        