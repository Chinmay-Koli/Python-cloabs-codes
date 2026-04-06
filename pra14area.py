class AreaCalculator:
    def calculate_area(self, length, breadth=None):
        if breadth is None:
            # If breadth is not provided, assume it's a square
            return length ** 2
        else:
            # If both length and breadth are provided, assume it's a rectangle
            return length * breadth

# Main program
if __name__ == "__main__":
    calculator = AreaCalculator()
    
    # Calculate area of a square (side = 5)
    square_area = calculator.calculate_area(5)
    print("Area of square:", square_area)
    
    # Calculate area of a rectangle (length = 4, breadth = 6)
    rectangle_area = calculator.calculate_area(4, 6)
    print("Area of rectangle:", rectangle_area)
