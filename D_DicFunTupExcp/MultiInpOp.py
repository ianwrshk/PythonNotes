# taking multiple inputs and returning multiple outputs
def sumAndMul(a, b, *more):
    ansSum = a+b
    ansMul = a*b
    for i in more:#more is a tuple containing the extra elements
        ansSum += i
        ansMul *= i
    return ansSum, ansMul
print(sumAndMul(2, 3.4, 5, 5, 5, 5))
a,b = sumAndMul(2, 3.4)
print(a, b)
#Ouput:
"""
(25.4, 4250.0)
5.4 6.8
"""
