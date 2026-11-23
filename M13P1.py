# Christopher Hernandez  M13P1.py  11/16/26

# Process: Creates a dictionary with Name as key and Grade as value
name_grade = [
      {'Name':'John','Grade':80},
      {'Name':'Bill','Grade':75},
      {'Name':'Luke','Grade':75},
      {'Name':'Phil','Grade':93},
      {'Name':'Mary','Grade':85},
      {'Name':'Lucy','Grade':98}
]

# Output: Displays Name and Grade as headers
print(f"Name     Grade")

# Process: Creates a loop based on items in dictionary
for item in name_grade:

# Process: Stores the name from the dictionary
      student_name = item["Name"]

# Process: Stores the grade from the dictionary
      student_grade = item["Grade"]

# Output: Displays the name and grade while adding space in between
      print(student_name, student_grade, sep = "     ")

# Process: Sums up all grades and divides them by the amount of grades to get class average
average_score = sum(item['Grade'] for item in name_grade) / len(name_grade)

# Output: Displays the class average
print(f"Class Average: {average_score:.2f}")
