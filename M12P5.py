# Christopher Hernandez  M12P5.py  11/13/26

# Process: Creates function that displays player names and batting averages
def names_batting_average(player_names, batting_average):

# Process: Repeats the code 10 times
    for i in range (0, 10):

# Output: Displays player names and batting averages
        print(player_names[i], batting_average[i])

# Process: Creates function that finds player names and batting averages
def search_player_name(player_names, batting_average):

# Process: Pairs elements with the index
    for index, name in enumerate(player_names):

# Process: Runs code if typed in name is the same as name in the player name array
        if input_names == player_names:

# Output: Displays player name and batting average
            print(player_names, batting_average[index])

# Output: Displays "Name not found" if typed in name is not the same as name in the player array
    print("Name not found")

# Process: Creates array that contains baseball player's names
player_names = ["Cobb", "Robinson", "Ruth", "Bonds", "Aaron", "Williams",
                "Mays", "Lind", "Musial", "Judge"]

# Process: Creates array that contains list of batting averages
batting_average = [.240, .180, .270, .380, .330, .420, .110, .350,
                   .250, .180]

# Process: Calls the function that displays player names and batting averages
names_batting_average(player_names, batting_average)

# Process: Runs loop forever
while True:

# Input: Asks for player's name
    input_names = str(input("Enter player name: "))

# Process: Calls the function that searches for player name and batting average
    search_player_name(player_names, names_batting_average)

# Output: Displays the player name types
    print(input_names)
