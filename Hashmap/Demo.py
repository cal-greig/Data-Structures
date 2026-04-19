from hashmap import HashMap

# Create a hashmap instance
x = HashMap()


# Menu function to interact with the hashmap
def menu():
    print("Welcome to the hashmap menu.")

    # Fill hashmap with starter values
    x.fillhashmap()

    # Controls whether the menu continues running
    choiceexit = False

    while not choiceexit:
        # Display menu options and get user input
        choice = input(
            "\nThere are 5 options to choose from:\n"
            "1. Add to the hashmap\n"
            "2. Remove a chosen key from the hashmap\n"
            "3. View the full hashmap\n"
            "4. Find a value by entering a key\n"
            "5. Exit the program\n"
            "> "
        )

        # Add a new key-value pair
        if choice == "1":
            newkey = input("What would you like the new key ID to be?\n> ")
            newvalue = input("What would you like the value to be?\n> ")
            print(x.addto(newkey, newvalue))

        # Remove an existing key-value pair
        elif choice == "2":
            if x.isempty():
                print("The hashmap is empty, please add a value before trying to remove an element.")
            else:
                newkey = input("Enter the name of the key you would like to delete:\n> ")
                print(x.delete(newkey))

        # View full hashmap
        elif choice == "3":
            print(x.view())

        # Search for a key
        elif choice == "4":
            if x.isempty():
                print("The hashmap is empty, there are no keys or values to display.")
            else:
                newkey = input("Please enter a key you would like to search for:\n> ")
                value = x.choosekey(newkey)

                if value is not None:
                    print("There is a match for the key in the hashmap.")
                    print(f"The key is '{newkey}' and the value is '{value}'")
                else:
                    print("Sorry, that does not match any keys. Please try again.")

        # Exit the program
        elif choice == "5":
            print("You have chosen to exit. Goodbye.")
            choiceexit = True

        # Invalid input handling
        else:
            print("That is not a number between 1 and 5. Please try again.")


# Run the program
menu()