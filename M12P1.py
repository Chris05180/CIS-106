# Christopher Hernandez  M12P1.py  11/11/26

# Process: Creates a function that displays last names
def display_last_name(last_names):

# Process: Repeats the code 10 times
    for i in range (0, 10):

# Output: Displays names in order
        print(last_names[i])

# Process: Creates a function that displays last names in reverse
def display_last_name_reverse(last_names):

# Process: Repeats the code 10 times
    for i in range (0, 10):

# Output: Displays names in reverse order
        print(reverse_names[i])

# Process: Creates an array that contains a list of last names
last_names = ["Wayne", "Cavil", "Allen", "Moore", "Clark",
             "Stark", "Ross", "Banner", "Miller", "Summers"]

# Process: Creates a variable that reverses the array
reverse_names = last_names[::-1]

# Process: Calls the function that displays names in order
display_last_name(last_names)

# Process: Calls the function that displays names in reverse order
display_last_name_reverse(last_names)
