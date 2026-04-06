class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary
    
    def read_info(self):
        self.name = input("Enter employee name: ")
        self.department = input("Enter department: ")
        self.salary = float(input("Enter salary: "))
    
    def display_info(self):
        print("Employee Information:")
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


# Main program
if __name__ == "__main__":
    # Create an instance of Employee
    emp = Employee("", "", 0.0)
    
    # Read employee information
    emp.read_info()
    
    # Display employee information
    emp.display_info()
