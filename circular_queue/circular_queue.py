# CircularQueue class using a fixed-size list
# The queue uses front and rear pointers to track elements
class CircularQueue:
    def __init__(self, size):
        # Maximum number of elements the queue can hold
        self.size = size
        # Create a fixed-size list to store queue items
        self.queue = [None] * size
        # Front points to the first item in the queue
        self.front = -1
        # Rear points to the last item in the queue
        self.rear = -1

    # Check if the queue is empty
    def is_empty(self):
        return self.front == -1

    # Check if the queue is full
    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    # Add a new item to the rear of the queue
    def enqueue(self, data):
        if self.is_full():
            print("Queue is full")
            return

        # First item added to the queue
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            # Move rear forward using wrap-around
            self.rear = (self.rear + 1) % self.size

        self.queue[self.rear] = data
        print(f"Added: {data}")

    # Remove the item at the front of the queue
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None

        removed = self.queue[self.front]

        # If only one item was in the queue, reset it
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            # Move front forward using wrap-around
            self.front = (self.front + 1) % self.size

        print(f"Removed: {removed}")
        return removed

    # View the item at the front of the queue
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print(f"Front item: {self.queue[self.front]}")

    # Display all items currently in the queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return

        print("Queue contents:")
        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()