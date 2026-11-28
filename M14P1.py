# Christopher Hernandez  M14P1.py  11/26/26

# Process: Creates a class for employees using first name, last name, pay, and bonus rate
class Employee:
    def __init__(self, first, last, pay, bonus_rate):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'
        self.bonus_rate = bonus_rate
        self.bonus = bonus_rate * pay

# Process: Creates a function that determines employee's full name
    def full_name(self):
        return '{} {}'.format(self.first, self.last)

# Process: Instance of employee 1 that includes first name, last name, pay, and bonus rate
employee_1 = Employee('Corey', 'Schafer', 50000, float(input('Enter bonus rate: ')))

# Process: Instance of employee 2 that includes first name, last name, pay, and bonus rate
employee_2 = Employee('Test', 'User', 60000, float(input('Enter bonus rate: ')))

# Output: Displays employee 1's bonus
print("Employee 1 bonus: $", employee_1.bonus)

# Output: Displays employee 2's bonus
print("Employee 2 bonus: $", employee_2.bonus)

