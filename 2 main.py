
# Parent class
class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


# Child class 1
class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary + (self.basic_salary * 0.20)


# Child class 2
class Manager(Employee):
    def calculate_salary(self):
        return self.basic_salary + (self.basic_salary * 0.30)


# Child class 3
class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000


# Creating objects
emp1 = Developer("Arun", 30000)
emp2 = Manager("Kumar", 50000)
emp3 = Intern("Ravi", 15000)

# Polymorphism
employees = [emp1, emp2, emp3]

for emp in employees:
    print("Employee Name:", emp.name)
    print("Basic Salary:", emp.basic_salary)
    print("Final Salary:", emp.calculate_salary())
    print("----------------------")
