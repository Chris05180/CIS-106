# Christopher Hernandez  M12P3.py  11/11/26

# Process: Creates a function that displays a name with the highest exam score
def display_names_high_scores(last_names, exam_scores):

# Process: Sets high variable to 0
    high_var = 0

# Process: Sets high exam score index to -1
    high_index = -1

# Process: Pairs elements with index
    for i, scores in enumerate(exam_scores):

# Process: Runs code if scores are greater than the high variable
        if scores > high_var:

# Process: Sets high variable equal to scores
            high_var = scores

# Process: Sets high index to i
            high_index = i

# Process: Returns the last name with the high index and the high variable
    return last_names[high_index], high_var

# Process: Creates a function that displays a last name with the lowest score
def display_names_low_scores(last_names, exam_scores):

# Process: Sets low variable to 999
    low_var = 999

# Process: Sets low index to -1
    low_index = -1

# Process: Pairs elements with index
    for i, scores in enumerate(exam_scores):

# Process: Runs code if scores are less than the low variable
        if scores < low_var:

# Process: Sets low variable equal to scores
            low_var = scores

# Process: Sets low index equal to i
            low_index = i

# Process: Returns last name with low index and low variable
    return last_names[low_index], low_var

# Process: Creates an array that contains list of names
last_names = ["Wayne", "Cavil", "Allen", "Moore", "Clark",
             "Stark", "Ross", "Banner", "Miller", "Summers"]

# Process: Creates an array that contains list of exam scores
exam_scores = [80, 90 , 76, 97, 86, 78, 65, 89, 93, 74]

# Process: Both name and score of person who has highest score will be equal to the function that displays highest exam score
highest_name, highest_score = display_names_high_scores(last_names, exam_scores)

# Process: Both name and score of person who has lowest score will be equal to the function that displays lowest exam score
lowest_name, lowest_score = display_names_low_scores(last_names, exam_scores)

# Output: Displays name and score of person who has the highest exam score
print("Highest:", highest_name, highest_score)

# Output: Displays name and score of person who has lowest exam score
print("Lowest:", lowest_name, lowest_score)

