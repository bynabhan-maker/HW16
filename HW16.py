import math

def find_circumference(radius):
    result = 2 * math.pi * radius
    return result

r = float(input("Enter the radius of the circle: "))

circumference = find_circumference(r)

print("The circumference is:", round(circumference, 2))