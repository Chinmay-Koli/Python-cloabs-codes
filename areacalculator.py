class AreaCalculator:
    def area(self, length, breadth=None):
        if breadth is None:
            # Calculate area of square when only one parameter is provided
            return length ** 2
        else:
            # Calculate area of rectangle when two parameters are provided
            return length * breadth

# Test the class
if __name__ == "__main__":
    calculator = AreaCalculator()

    # Calculate area of square
    side = float(input("Enter the side length of the square: "))
    square_area = calculator.area(side)
    print("Area of square:", square_area)

    # Calculate area of rectangle
    length = float(input("Enter the length of the rectangle: "))
    breadth = float(input("Enter the breadth of the rectangle: "))
    rectangle_area = calculator.area(length, breadth)
    print("Area of rectangle:", rectangle_area)
