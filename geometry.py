import math

def circle_area(r):
    return math.pi*(r**2)
def rectangle_area(a,b):
    return a*b
def triangle_area(a,h):
    return 0.5 * a * h

if __name__ == "__main__":
    print("Area of circle with radius 5:", circle_area(5))
    print("Area of rectangle with sides 4 and 6:", rectangle_area(4, 6))
    print("Area of triangle with base 6 and height 4:", triangle_area(6, 4))