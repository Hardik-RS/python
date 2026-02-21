import math
def sin(a):
    return math.sin(a)

def cos(a):
    return math.cos(a)

def log(value,base=math.e):
    return math.log(value,base)

def factorial(a):
    if a<=1:
        return 1
    return a*factorial(a-1) 

def power(a, b):
    if b == 0:
        return 1
    elif b < 0:
        return 1 / power(a, -b)
    else:
        return a * power(a, b - 1)

def sum(a,b=10):
    return a+b

def sub(a,b):
    return a-b

def mult(a,b,c):
    return a*b*c

def div(*args):
        a=args[0]
        b=args[1]
        return a/b


