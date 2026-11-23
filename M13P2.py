# Christopher Hernandez  M13P2.py  11/18/26

# Process: Creates a dictionary with Name as key and Grade 1,2, and 3 as values
name_grades = [
      {'Name':'Donald','Grade 1':78,'Grade 2':84,'Grade 3':74},
      {'Name':'Ronald','Grade 1':73,'Grade 2':86,'Grade 3':83},
      {'Name':'Marley','Grade 1':76,'Grade 2':94,'Grade 3':91},
]

# Process: Creates a function that determines student average
def get_student_average():

# Process: Creates a loop based on items in the dictionary
    for item in name_grades:

# Process: Stores the name from the dictionary
        student_name = item["Name"]

# Process: Stores the first grade from the dictionary
        grade_one = item["Grade 1"]

# Process: Stores the second grade from the dictionary
        grade_two = item["Grade 2"]

# Process: Stores the third grade from the dictionary
        grade_three = item["Grade 3"]

# Process: Sums up 3 grades and divides them by 3 for each student to get student average
        student_average = (item["Grade 1"] + item["Grade 2"] + item["Grade 3"]) / 3

# Output: Displays student name and average while creating space in between
        print(f"{student_name}", f"{student_average:.2f}", sep="      ")

# Process: Sums up 3 grades and divides them by 9 to get class average
class_average = sum(item["Grade 1"] + item["Grade 2"] + item["Grade 3"] for
                    item in name_grades) / 3 * len(name_grades)

# Output: Displays Name and Student Average as headers
print("Name        Student Average")

# Process: Calls the function
get_student_average()

# Output: Displays the class average
print(f"Class Average \n"
      f"{class_average:.2f}")

