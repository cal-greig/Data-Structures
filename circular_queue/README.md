## Circular Queue (Python)

### Overview
This project demonstrates the implementation of a circular queue using a fixed-size list in Python.

A circular queue improves upon a standard queue by reusing freed space through wrap-around indexing, avoiding the need to shift elements.

---

### Features
- Enqueue (add an item)
- Dequeue (remove the front item)
- Check if the queue is empty
- Check if the queue is full
- View the front item (peek)
- Display all elements

---

### How It Works
- The queue is backed by a fixed-size list.
- Two pointers are maintained:
  - `front` → index of the first element
  - `rear` → index of the last element
- When the end of the list is reached, indices wrap using modulo arithmetic.

---

### Key Concept — Circular Indexing

Wrap-around behaviour is handled using:

```python
(rear + 1) % size
(front + 1) % size
```
```
enqueue A → [A _ _]
enqueue B → [A B _]
enqueue C → [A B C] (full)

enqueue D → rejected (queue full)

dequeue → removes A
enqueue D → [D B C] (wrap-around)
```

## Structure
circular_queue.py — Core implementation
circular_demo.py — CLI interaction

## Concepts Demonstrated
Circular indexing
Fixed-size memory usage
O(1) enqueue/dequeue operations
Avoidance of array shifting

## Notes
This implementation does not overwrite data when full
Designed to demonstrate correctness and clarity over optimisation
