import math

def cylinder_surface_area(radius, height):
    # Calculate the surface area of the cylinder
    area = 2 * math.pi * radius * (radius + height)
    return area

def cylinder_volume(radius, height):
    # Calculate the volume of the cylinder
    volume = math.pi * radius**2 * height
    return volume

# Test the functions
if __name__ == "__main__":
    radius = float(input("Enter the radius of the cylinder: "))
    height = float(input("Enter the height of the cylinder: "))

    surface_area = cylinder_surface_area(radius, height)
    volume = cylinder_volume(radius, height)

    print("Surface Area of the cylinder:", surface_area)
    print("Volume of the cylinder:", volume)
