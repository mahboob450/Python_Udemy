from functools import wraps # whole job of wraps to preserve the meta data

def my_decorator(func):
    @wraps(func)
    def wrapper():
        
        print("Before function runs")
        func()
        print("After function runs")

    return wrapper

@my_decorator
def greet():
    print("Hellow from decorator class from chaicode")

greet()
# print(greet.__name__)    
#  
#  Explanation of each lines of above code
# from functools import wraps  # whole job of wraps to preserve the meta data
# Python me jab aap decorator banate ho, to asli function ka metadata (jaise function ka naam, docstring, module, etc.) overwrite ho jaata hai.

# wraps ka kaam hai original function ka metadata preserve karna.

# Matlab agar aap greet.__name__ print karoge to "greet" hi dikhe, "wrapper" nahi.

# python
# Copy code
# def my_decorator(func):
# Ye ek decorator function hai.

# Ye ek aur function (func) ko input me lega (jo decorate hona hai).

# python
# Copy code
#     @wraps(func)
#     def wrapper():
# Yahan wrapper() ek inner function hai jo func() ke behavior ko modify karega.

# @wraps(func) ensure karega ki wrapper ke andar bhi function ka asli metadata bana rahe.

# python
# Copy code
#         print("Before function runs")
# Jab bhi greet() call hoga, sabse pehle ye line run hogi.

# Yani function ke chalne se pehle ka code yahan likh sakte ho.

# python
# Copy code
#         func()
# Ye asli function (greet) ko call karega.

# Matlab jo original kaam greet() karta tha (print("Hellow from decorator class from chaicode")), vo ab bhi hoga.

# python
# Copy code
#         print("After function runs")
# Asli function ke baad ye line chalegi.

# Matlab decorator se aap before aur after ka code inject kar sakte ho.

# python
# Copy code
#     return wrapper
# my_decorator function wrapper ko return kar deta hai.

# Iska matlab hai ab asli function ki jagah wrapper() run hoga.

# python
# Copy code
# @my_decorator
# def greet():
#     print("Hellow from decorator class from chaicode")
# Ye line syntactic sugar hai.

# Iska matlab hai:

# python
# Copy code
# greet = my_decorator(greet)
# Yani greet ab wrapper ban gaya hai jo func() ko call karega.

# python
# Copy code
# greet()
# Jab greet() call karte ho → actually wrapper() execute hota hai.

# Execution flow:

# "Before function runs"

# "Hellow from decorator class from chaicode"

# "After function runs"

# Output:

# pgsql
# Copy code
# Before function runs
# Hellow from decorator class from chaicode
# After function runs
# python
# Copy code
# # print(greet.__name__)
# Agar aap ye line uncomment karoge → output "greet".
# Agar @wraps(func) use nahi karte, to output hota "wrapper" (kyunki decorator asli naam overwrite kar deta).
# ⚡ Summary in simple words:
# @my_decorator → greet function ko wrap kar deta hai ek extra function (wrapper) me.
# Wrapper → greet ke run hone se pehle aur baad me extra code inject karta hai.
# @wraps → ensure karta hai ki greet ka asli naam & metadata safe rahe.
        