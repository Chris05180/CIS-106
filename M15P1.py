# Christopher Hernandez  M15P1.py  12/3/26

# Process: Creates a class for employees that includes first name, last name, pay, and bonus rate
class Employee:
    def __init__(self, first, last, pay, bonus_rate):
        self.first = first
        self.last = last
        self.pay = pay
        self.bonus_rate = bonus_rate
        self.bonus = bonus_rate * pay

# Process: Creates a subclass for managers from the employee class
class Manager(Employee):
    def __init__(self, first, last, pay, bonus_rate):

# Process: Managers class inherits first name, last name, pay, and bonus rate from employee class
        super().__init__(first, last, pay, bonus_rate)

# Process: Instance of employee 1 includes first name, last name, pay, and bonus rate
employee_1 = Employee('Mary', 'Cooper', 44440, .10)

# Process: Instance of employee 2 includes first name, last name, pay, and bonus rate
employee_2 = Employee('John', 'Doe', 51250, .14)

# Process: Instance of manager 1 includes first name, last name, pay, and bonus rate
manager_1 = Manager('Phil', 'Anderson', 78920, .40)

# Process: Instance of manager 2 includes first name, last name, pay, and bonus rate
manager_2 = Manager('John', 'Doe', 61250, .40)

# Output: Displays employee 1's name and bonus
print(f'{employee_1.first}, your bonus is ${employee_1.bonus:.2f}')

# Output: Displays employee 2's name and bonus
print(f'{employee_1.first}, your bonus is ${employee_2.bonus:.2f}')

# Output: Displays manager 1's name and bonus
print(f'{manager_1.first}, your bonus is ${manager_1.bonus:.2f}')

# Output: Displays manager 2's name and bonus
print(f'{manager_2.first}, your bonus is ${manager_2.bonus:.2f}')