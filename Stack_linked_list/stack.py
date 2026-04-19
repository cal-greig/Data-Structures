# Node class for the linked list
# Each node stores data and a reference to the next node
class LinkedListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Stack class implemented using a linked list
class Stack:
    def __init__(self):
        # Head points to the top of the stack
        self.head = None
        # Tracks number of elements in the stack
        self.queuesize = 0

    # Check if the stack is empty
    def isempty(self):
        return self.head is None

    # Add a new element to the top of the stack
    # (LIFO behaviour - last in, first out)
    def enqueue(self, data):
        new_item = LinkedListNode(data)
        # New item points to the current head
        new_item.next = self.head
        # Head is updated to the new item
        self.head = new_item
        self.queuesize += 1
        print(f"Added: {data}")

    # Remove the top element from the stack
    def dequeue(self):
        if self.isempty():
            print("The stack is empty, please add a value.")
            return None

        # Store the current head (top element)
        removed = self.head
        # Move head to the next node
        self.head = self.head.next
        self.queuesize -= 1

        print(f"Removed: {removed.data}")
        return removed.data

    # View the element at the top of the stack
    def stackhead(self):
        if self.isempty():
            print("The stack is empty.")
        else:
            print(f"Head of stack: {self.head.data}")

    # Display all elements in the stack
    def viewstack(self):
        current = self.head

        if self.isempty():
            print("The stack is empty.")
            return

        print("Stack contents:")
        # Traverse through linked list until reaching None
        while current is not None:
            print(f"{current.data} -> ", end="")
            current = current.next
        print("None")

    # Return the number of elements in the stack
    def size(self):
        return self.queuesize