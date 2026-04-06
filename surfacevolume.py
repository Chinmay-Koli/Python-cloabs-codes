import math

# Get input from the user
radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))

# Calculate the surface area, volume, and lateral surface area
surface_area = 2 * math.pi * radius * (radius + height)
volume = math.pi * radius ** 2 * height
lateral_surface_area = 2 * math.pi * radius * height

# Display the results
print("Surface Area of the Cylinder:", surface_area)
print("Volume of the Cylinder:", volume)
print("Lateral Surface Area of the Cylinder:", lateral_surface_area)
