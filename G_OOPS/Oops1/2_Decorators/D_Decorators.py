#Demonstration of decorators. => we wrap a function with other. (Hacking a function)
#when we call the funtion which is hacked. It behaves as the decorator wants to. 

import inspect # for detecting what is wrapped on this function

# the hacker
def fun(f):# name of the decorator
    # brain of the hacker
    def inner(n): # the wrapper (this is going to take the input (arguments) of that innocent function)
        return f(n)*n 
    # telling to use this "inner" function
    return inner

@fun#now the cube is fun(cube) i.e inner (Hacker injected virus)
def cube(n):
    return n*n

print(cube(3))#27 # cube is confused "Yeh... kya hai???" filed a case

print(inspect.getsource(cube))# police found the plan of the hacker
    # def inner(n):
    #     return f(n)*n
