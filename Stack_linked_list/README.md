## Stack Implementation Using a Linked List (Python)

### Overview
This project implements a stack data structure using a singly linked list.

The stack follows **Last In, First Out (LIFO)** behaviour, where the most recently added element is removed first.

---

### Features
- Push elements onto the stack (implemented as `enqueue`)
- Pop elements from the stack (implemented as `dequeue`)
- Check if the stack is empty
- View the top element
- Display all elements
- Track the number of elements

---

### How It Works
- Each element is stored as a node in a linked list
- The `head` represents the top of the stack
- Push → insert at head
- Pop → remove from head

---

### Structure
- `stack.py` — Linked list + stack implementation
- `demo.py` — CLI interaction

---

### Concepts Demonstrated
- Linked list node structures
- Dynamic memory usage
- Pointer manipulation
- O(1) push and pop operations

---

### Notes
- Method names (`enqueue` / `dequeue`) follow assignment requirements
- Internally behaves as a standard stack (push/pop)
- Focused on clarity and correctness over optimisation