from stack import Stack

# Create a stack instance
actual_stack = Stack()


# Menu function to interact with the stack
def menu():
    print("Menu open.")

    # Controls whether the menu keeps running
    choice_exit = False

    while not choice_exit:
        # Display menu options and get user input
        choice = input(
            "\nType 1 to add an element to the top of the stack\n"
            "Type 2 to remove the top element from the stack\n"
            "Type 3 to report whether the stack is empty\n"
            "Type 4 to view the entire contents of the stack\n"
            "Type 5 to view the head of the stack\n"
            "Type 6 to exit the program\n"
            "> "
        )

        # Add element to stack
        if choice == "1":
            data = input("What data would you like to add to the stack?\n> ")
            actual_stack.enqueue(data)

        # Remove element from stack
        elif choice == "2":
            actual_stack.dequeue()

        # Check if stack is empty
        elif choice == "3":
            if actual_stack.isempty():
                print("The stack is empty.")
            else:
                print("The stack is not empty.")

        # View all elements
        elif choice == "4":
            actual_stack.viewstack()

        # View top element
        elif choice == "5":
            actual_stack.stackhead()

        # Exit program
        elif choice == "6":
            print("You have chosen to exit. Goodbye.")
            choice_exit = True

        # Invalid input handling
        else:
            print("You have not selected a number between 1 and 6. Returning to the menu.")


# Run the program
menu()