# HashMap implementation using a fixed-size table and separate chaining
# Each table position stores a bucket (list of key-value pairs)


class HashMap:
    def __init__(self, size=10):
        # Size of the main table
        self.size = size
        # Create a table containing empty buckets
        self.table = [[] for _ in range(size)]

    # Internal hash function to convert a key into a table index
    def _hash(self, key):
        return hash(key) % self.size

    # Check if the hashmap is empty
    def isempty(self):
        return all(len(bucket) == 0 for bucket in self.table)

    # Search for a key and return its value if found
    def choosekey(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        for existing_key, value in bucket:
            if existing_key == key:
                return value

        return None

    # Add or update a key-value pair
    def addto(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]

        # Update existing key if found
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return f"Updated key '{key}' with value '{value}'"

        # Otherwise append a new key-value pair
        bucket.append((key, value))
        return f"Added key '{key}' with value '{value}'"

    # Display the full contents of the hashmap
    def view(self):
        if self.isempty():
            return "The hashmap is currently empty."

        lines = ["Current hashmap contents:"]
        for bucket in self.table:
            for key, value in bucket:
                lines.append(f"{key}: {value}")

        return "\n".join(lines)

    # Delete an entry using its key
    def delete(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                return f"Removed key '{key}' from the hashmap."

        return "Sorry, this does not match any keys. Please try again."

    # Fill the hashmap with some starting values
    def fillhashmap(self):
        self.table = [[] for _ in range(self.size)]
        self.addto("AIFF", "VLC Media Player")
        self.addto("PY", "Mu")
        self.addto("SQL", "DB Browser Lite")
        self.addto("VOB", "VLC Media Player")