# Christopher Hernandez  M13P3.py  11/19/26

# Process: Creates a function that reads the file
def print_dict_contents():

# Process: Opens the text file and gives reading privileges
    with open("Textfile.txt", "r") as f:

# Process: Runs code for every line
        for line in f:

# Process: Defines line 2 as the next line
            line2 = next(f)

# Output: Displays first line and line while adding space
            print(line,line2, sep="              ")

# Output: Displays Player Name and Batting Average as headers
print("Player Name   Batting Average")

# Process: Calls the function
print_dict_contents()
