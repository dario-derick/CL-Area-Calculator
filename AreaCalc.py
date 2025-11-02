
import math

print("================================")
print("     Area Calculator")
print("================================")

# program prompts
print("1) Triangle")
print("2) Rectangle")
print("3) Square")
print("4) Circle")
print("5) Quit")

#user inputs
option = int(input("Which shape do you want to calculate: "))
if option == 1:
    height = int(input("Enter the height: "))
    base = int(input("Enter the base: "))
    print("The area of Triangle is: ", height*base)
elif option == 2:
    length = int(input("Enter the length: "))
    width = int(input("Enter the width: "))
    print("The area of Rectangle is: ", length*width)
elif option == 3:
    length = int(input("Enter the length: "))
    print("The area of Square is: ", length**2)
elif option == 4:
    radius = int(input("Enter the radius of the circle: "))
    print("The area of Circle is: ", math.pi*radius**2)
else:
    print("Invalid option")


