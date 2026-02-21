a=int(input("Enter Value 1 :"))
b=int(input("Enter Value 2 :"))
print()
print("**** Arithmetic Operations ****")

print("a=",a)
print("b=",b)

c=b
print("c=b :",c)
h=a
h+=b
print("h+=b :",h)
h=a+b
print("a=a+b :",h)
h=a-b
print("a=a-b :",h)
h=a*b
print("a=a*b :",h)
h=a/b
print("a=a/b :",h)

print()
print("***** Comparison Operations *****")

print("a=",a)
print("b=",b)
if a==b:
    print("a==b TRUE")
else:
    print("a!=b FALSE")

if a!=b:
    print("a!=b TRUE")
else:
    print("a==b FALSE")

if a>b:
    print("a>b TRUE")
else:
    print("a<b FALSE")

if a<b:
    print("a<b TRUE")
else:
    print("a>b FALSE")

print()
print("*** Logivcal AND , OR , NOT  ***")

print("a=",a)
print("b=",b)
if a>0 and b>0:
    print("Both are Positive")
print(a or b)
if a>0 or b>0:
    print("any one or both are positive")

if not a<0:
    print("a is positive")

print()
print("**** Bitwise \"& , | , ^\" ****")
a=int(a)
b=int(b)
print("a=",a)
print("b=",b)
print("a & b =", a & b)   
print("a | b =", a | b)   
print("a ^ b =", a ^ b) 

print()
print("*** Membership IN , NOT IN ***")
l1=[1,2,3,4,5,6,7]
if 3 in l1:
    print("3 is in of list")

if 8 not in l1:
    print("8 is not in of list")

print()
print("*** Identity test  IS , IS NOT ***")

c=10
d=20
print("c=",c)
print("d=",d)
if c is d:
    print("both are same memory location")
else:
    print("both are different  memory location")

if c is not d:
    print("both are different memory location")
else:
    print("both are same  memory location")



