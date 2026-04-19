# 🧠 HashMap (Refined)

```markdown
## Hash Map

A custom hash map implementation built from scratch using a fixed-size array and separate chaining for collision handling.

Unlike Python’s built-in dictionary, this implementation explicitly demonstrates how hash maps operate internally.

---

### Features
- Add key-value pairs
- Update existing keys
- Search for values by key
- Remove entries
- Display all contents
- Check if empty

---

### Concepts Demonstrated
- Hash function (`hash(key) % size`)
- Collision handling using **separate chaining**
- Buckets (array of lists storing key-value pairs)
- Average-case O(1) lookup, insertion, and deletion
- Handling collisions without overwriting data

---

### How It Works
- Keys are hashed to determine their index in the table
- Each index contains a **bucket** (a list)
- Multiple keys mapping to the same index are stored in the same bucket
- Searches only scan the relevant bucket, not the entire structure

---

### Example

"PY" → index 3 → [("PY", "Mu")]
"SQL" → index 3 → [("PY", "Mu"), ("SQL", "DB Browser")]

---

### Concepts in Practice
- Demonstrates how dictionaries work internally
- Shows explicit collision handling
- Reinforces understanding of constant-time operations