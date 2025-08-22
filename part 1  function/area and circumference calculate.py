#8.Write a function to compute the area and circumference of the circle and return the computed results.
def circle_calculation(radius):
    
    pi = 3.141
    area = pi * (radius ** 2)       #area formula
    circumference = 2 * pi * radius # circumference formula
    
    return area, circumference

#Example

r = float(input("enter radius of circle: "))
area, circumference = circle_calculation(r)

#funcion

print("Area of circle:", area)
print("circumference of circle:", circumference)
