# import library
import math

# Ask user for coordinates of the 2 points
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

# Calculate the distance
distance = math.sqrt(pow(x2 - x1, 2) + pow(y2 - y1, 2))

# Display the calculated distance
print("The distance between the two points is: ", (f"{distance:.2f}"))

# Reflection and Evaluation:
# The library helped simplified the calculation by making the text version of the distance fomula into really simple functions in code.
# Without the library the calculation would have probably been longer and messier but thanks to the library it is shorter and easier