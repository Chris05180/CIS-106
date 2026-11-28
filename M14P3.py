# Christopher Hernandez  M14P3.py  11/26/26

# Process: Creates a class for students that contains first name, last name, district code, and credit amount
class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

# Process: Creates a function that determines tuition owed
def get_tuition(self):

# Process: Creates dictionary with district code as keys and tuition rate as values
    tuition_rates = {'O': 500, 'I': 250, 'X': 800, 'G': 250}

# Process: Multiplies credit amount by value of O if O is typed as district code
    if self.district == 'O':
        tuition_owed = tuition_rates['O']
        return tuition_owed * self.credits

# Process: Multiplies credit amount by value of I if I is typed as district code
    elif self.district == 'I':
        tuition_owed = tuition_rates['I']
        return tuition_owed * self.credits

# Process: Multiplies credit amount by value of X if X is typed as district code
    elif self.district == 'X':
        tuition_owed = tuition_rates['X']
        return tuition_owed * self.credits

# Process: Multiplies credit amount by value of G if G is typed as district code
    elif self.district == 'G':
        tuition_owed = tuition_rates['G']
        return tuition_owed * self.credits

# Process: Instance of students that contains first name, last name, district code, and credit amount
student_1 = Student('Ben', 'Smith', str(input('Type District: ')), int(input('Type Credits: ')))

# Process: Instance of student 2 that contains first name, last name, district code, and credit amount
student_2 = Student('Jimmy', 'McFarlane', str(input('Type District: ')), int(input('Type Credits: ')))

# Process: Instance of student 2 that contains first name, last name, district code, and credit amount
student_3 = Student('Sherry', 'Davidson', str(input('Type District: ')), int(input('Type Credits: ')))

# Process: Instance of student 2 that contains first name, last name, district code, and credit amount
student_4 = Student('Alice', 'Morgan', str(input('Type District: ')), int(input('Type Credits: ')))

# Output: Displays student 1's name and tuition owed
print(student_1.first,'owes $',get_tuition(student_1))

# Output: Displays student 2's name and tuition owed
print(student_2.first,'owes $',get_tuition(student_2))

# Output: Displays student 3's name and tuition owed
print(student_3.first,'owes $',get_tuition(student_3))

# Output: Displays student 4's name and tuition owed
print(student_4.first,'owes $',get_tuition(student_4))