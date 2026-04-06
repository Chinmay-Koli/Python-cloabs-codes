class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def read_employee_info(self):
        self.name = input("Enter employee's name: ")
        self.department = input("Enter employee's department: ")
        self.salary = float(input("Enter employee's salary: "))

    def print_employee_info(self):
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)

# Creating an instance of the Employee class
employee1 = Employee("", "", 0)  # Initializing with empty values
print("Enter details for Employee 1:")
employee1.read_employee_info()
print("\nEmployee 1 Information:")
employee1.print_employee_info()

