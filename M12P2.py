# Christopher Hernandez  M12P2.py  11/11/26

# Process: Creates a function that displays last names and exam scores
def display_names_scores(last_names, exam_scores):

# Process: Repeats code 10 times
    for i in range (0, 10):

# Output: Displays last names and exam score
        print(last_names[i], exam_scores[i])

# Process: Creates an array that contains a list of last names
last_names = ["Wayne", "Cavil", "Allen", "Moore", "Clark",
             "Stark", "Ross", "Banner", "Miller", "Summers"]

# Process: Creates an array that contains exam scores
exam_scores = [80, 90 , 76, 97, 86, 78, 65, 89, 93, 74]

# Process: Calls the function that displays last names and exam scores
display_names_scores(last_names, exam_scores)
