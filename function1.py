# we  decrease redundant of code using function definition
# by passing parameter taking input inside method
def calc_sum(a,b):
    sum = a+b
    print(sum)
    return sum
x = int(input())
y = int(input())
calc_sum(x,y)
# without passing parameter taking input outside 
def calc_sum():
    x = int(input())
    y = int(input())
    sum = x+y
    print(sum)
    return sum
calc_sum()

############################################################### Spescial Note:#######################UUUUUUUUUUUUUUUUU#333#######################
''' if we want to take input from user inside the  method or fuinction then there should be no parameter in funcn or you are  in class only use self parameter in that method '''
import math


def formula(): 
    radius = float(input())
    dia = 2 * radius
    cir = dia * math.pi
    sur = 4 * math.pi * radius**2
    volume = (4 / 3) * math.pi * radius**3
    return dia, cir, sur, volume


def display(dia, cir, sur, volume):
    print(f"Diameter: {dia:.2f}")
    print(f"Circumference: {cir:.2f}")
    print(f"Surface area: {sur:.2f}")
    print(f"Volume: {volume:.2f}")


dia, cir, sur, volume = formula()
display(dia, cir, sur, volume)
'''here we can see like i have taken user input outside the method or functon thats why i have taken user_input variable as parameter in the method or function '''
def formula(radius):
    dia = 2 * radius
    cir = dia * math.pi
    sur = 4 * math.pi * radius**2
    volume = (4 / 3) * math.pi * radius**3
    return dia, cir, sur, volume


def display(dia, cir, sur, volume):
    print(f"Diameter: {dia:.2f}")
    print(f"Circumference: {cir:.2f}")
    print(f"Surface area: {sur:.2f}")
    print(f"Volume: {volume:.2f}")


radius = float(input())
dia, cir, sur, volume = formula(radius)
display(dia, cir, sur, volume)
    

    
