class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def read_info(self):
        self.name = input("Enter name: ")
        self.age = int(input("Enter age: "))
    
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number
    
    def read_info(self):
        super().read_info()
        self.roll_number = input("Enter roll number: ")
    
    def display_info(self):
        super().display_info()
        print("Roll Number:", self.roll_number)


# Main program
if __name__ == "__main__":
    # Create an instance of Student
    student = Student("", 0, "")
    
    # Read student information
    student.read_info()
    
    # Display student information
    student.display_info()
