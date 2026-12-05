"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.

# Set the player's starting room.
current_room = "Great Hall"

# Create the gameplay loop.
while current_room != "exit":

    # Display the player's current room.
    print("\nYou are in the", current_room)

    # Ask the player for a movement command or exit.
    command = input("Enter your move (go North, go South, go East, go West) or exit:").lower()

    # Check if the player wants to exit.
    if command == "exit":
        current_room == "exit"
        print("Thanks for playing!")

    # Check if the player wants to move.
    elif command.startswith("go "):
    direction = command[3:]

        # Check if the direction is valid for the current room.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        Else:
            print("You cannot go that way!")
    # Handle commands that are not recognized.
    else:
        print("Invalid command. Please try again.")
