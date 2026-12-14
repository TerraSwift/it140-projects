"""Project Two starter for the student's text-based adventure game."""

# TODO: Terra Swift


def show_instructions():
    """Display the game objective and available commands."""
    print("Escape from Terra's Castle")
    print("Collect all six keys before entering the guard tower.")
    print("The Taskmaster is guarding the castle gates!")
    print("\nMovement commands: go north, go south, go east, go west")
    print("For the two northern exits from the kitchen use:")
    print("go north to Library")
    print("go north to the armory")
    print("to collect an item, type: get [item name]")
    print("Type exit to quit the game.")


def show_status(current_room, inventory, rooms):
    """Display the player's current game 
    print("\n------------------------------")
        print("You are currently in:", current_room)
        print("Inventory:", inventory)

        exits = [key for key in rooms[current_room] if key != "item"]
        print("Exits:", ", ".join(exits) if exitts else "None")

        if "item" in rooms[current_room]:
            print("You see:", rooms[current_room]["item"])
    else:
        print("There are no items in this room.")

    print("------------------------------")


def main():
    """Run the main gameplay loop."""
    rooms = {
        "The Dungeon": {
            "north": "Throne Room"
        },
        "Throne Room": {
            "south": "The Dungeon",
            "east": "Library",
            "item": "Ruby Key"
        },
        "Library": {
            "west": "Throne Room",
            "north": "Forbidden Tower",
            "east": "Armory",
            "south": "Kitchen",
            "item": "Sapphire Key"
        },
        "Forbidden Tower": {
            "south": "Library",
            "item": "Emerald Key"
        },
        "Armory": {
            "west": "Library",
            "south": "Kitchen",
            "item": "Amethyst Key"
        },
        "Kitchen": {
            "north to library": "Library",
            "north to armory": "Armory",
            "south": "Ballroom",
            "east": "Guard Tower",
            "item": "Diamond Key"
        },
        "Ballroom": {
            "north": "Kitchen",
            "item": "Opal Key"
        },
        "Guard Tower": {
            "west": "Kitchen"
        }
    }

    # Set the player's starting room.
    current_room = "The Dungeon"

    # Create the player's inventory.
    inventory = []

    # Display the game instructions.
    show_instructions()

    # Create the gameplay loop.
    while True:
        # Check whether the player entered the villain's room.
        if current_room == "Guard Tower":
            if len(inventory) == 6:
                print("\nYou use your six keys to unlock the gates!")
                print("You trap the Taskmaster!")
                print("Congratulations! You win!")
            else:
                print("\nThe Taskmaster catches you without all six keys!")
                print("GAME OVER!")

            print("Thanks for playing Escape from Terra's Castle.")
            break

        # Display the player's current status.
        show_status(current_room, inventory, rooms)

        # Get the player's next command.
        player_command = input("Enter your move: ").strip().lower()

        # Allow the player to exit the game.
        if player_command == "exit":
            print("Thanks for playing!")
            break

        # Handle movement commands.
        elif player_command.startswith("go "):
            direction = player_command[3:].strip()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("You moved to", current_room)
            else:
                print("You cannot go that way! A wall blocks your path.")

        # Handle get-item commands.
        elif player_command.startswith("get "):
            requested_item = player_command[4:].strip()
            elif "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]
                if requested_item == room_item.lower():
                    inventory.append(room_item)
                    del rooms[current_room]["item"]
                    print(room_item, "has been added to your inventory!")

                    if len(inventory) == 6:
                        print("You have found all six keys!")
                        print("Head to the Guard Tower!")
                else:
                    print("That item is not in this room.")
            else:
                print("There are no items left to collect in this room.")

        # Handle invalid commands.
        else:
            print("Invalid command.")
            print("Enter a movement command or get [item name].")


if __name__ == "__main__":
    main()
