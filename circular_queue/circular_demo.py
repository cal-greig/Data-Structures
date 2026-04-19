from circular_queue import CircularQueue

# Create a circular queue instance with a capacity of 5
actual_queue = CircularQueue(5)


# Menu function to interact with the circular queue
def menu():
    print("Menu open.")

    # Controls whether the menu keeps running
    choice_exit = False

    while not choice_exit:
        # Display menu options and get user input
        choice = input(
            "\nType 1 to add an element to the queue\n"
            "Type 2 to remove the front element from the queue\n"
            "Type 3 to report whether the queue is empty\n"
            "Type 4 to report whether the queue is full\n"
            "Type 5 to view the entire contents of the queue\n"
            "Type 6 to view the front element of the queue\n"
            "Type 7 to exit the program\n"
            "> "
        )

        # Add element to queue
        if choice == "1":
            data = input("What data would you like to add to the queue?\n> ")
            actual_queue.enqueue(data)

        # Remove element from queue
        elif choice == "2":
            actual_queue.dequeue()

        # Check if queue is empty
        elif choice == "3":
            if actual_queue.is_empty():
                print("The queue is empty.")
            else:
                print("The queue is not empty.")

        # Check if queue is full
        elif choice == "4":
            if actual_queue.is_full():
                print("The queue is full.")
            else:
                print("The queue is not full.")

        # View all elements
        elif choice == "5":
            actual_queue.display()

        # View front element
        elif choice == "6":
            actual_queue.peek()

        # Exit program
        elif choice == "7":
            print("You have chosen to exit. Goodbye.")
            choice_exit = True

        # Invalid input handling
        else:
            print("You have not selected a valid number. Returning to the menu.")


# Run the program
menu()