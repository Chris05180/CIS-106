# Christopher Hernandez  M14P2.py  11/26/26

# Process: Creates a class for students that includes first name, last name, district code, and amount of credits
class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

# Process: Creates function that determines tuition owed
def get_tuition_owed(self):

# Process: Multiplies 250 by credit amount if district code is I
    if self.district == 'I':
        return self.credits * 250

# Process: Multiplies 500 by credit amount if district code is O
    elif self.district == 'O':
        return self.credits * 500

# Process: Instance of student 1 that includes first name, last name, district type, and credit amount
student_1 = Student('Ben', 'Smith', str(input('Type District: ')), int(input('Type Credits: ')))

# Process: Instance of student 2 that includes first name, last name, district type, and credit amount
student_2 = Student('Jimmy', 'McFarlane', str(input('Type District: ')), int(input('Type Credits: ')))

# Output: Displays student 1's name and tuition owed
print(student_1.first,'owes $',get_tuition_owed(student_1))

# Output: Displays student 2's name and tuition owed
print(student_2.first,'owes $',get_tuition_owed(student_2))