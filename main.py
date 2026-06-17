# This program demonstrates the use of various mathematical functions from the math module in Python.
import math
f = math.floor(23.56)
c = math.ceil(23.56)
print("the floor and ceil of the numbers 23 and 56 are: ",f,c)
x = -45
y = 90
print("the copy sign of the numbers -45 and 90 is: ",math.copysign(x,y))
n = -96
print("the absolute value of the number -96 is: ",math.fabs(n))
a,b = eval("5,6")
gcd = math.gcd(a,b)
print("the greatest common divisor of the numbers 5 and 6 is: ",gcd)


