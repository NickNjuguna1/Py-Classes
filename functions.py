def hello():
    print('Hello World')

hello()

# Create a function that calculates the area of a circle
def circle_area():
    radius = 31
    pi = 3.14
    area = pi*radius**2
    print(area)

circle_area()
# Making it re-usable
def circle_area(pi,radius):
    area = pi*radius**2
    print(area)

circle_area(3.14, 15)
circle_area(3.14, 31)

# Using return
def circle_area(pi,radius):
    area = pi*radius**2
    return(area)

circle1 = circle_area(3.14,31)