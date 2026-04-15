class HashTable:
    def __init__(self):
        # Initialize the collection as an empty dictionary
        self.collection = {}

    def hash(self, key_string):
        # Sum the Unicode values of each character in the string
        return sum(ord(char) for char in key_string)

    def add(self, key, value):
        hash_key = self.hash(key)
        # If the hash doesn't exist, create a nested dictionary
        if hash_key not in self.collection:
            self.collection[hash_key] = {}
        
        # Store the key-value pair under the hashed index
        self.collection[hash_key][key] = value

    def remove(self, key):
        hash_key = self.hash(key)
        # Check if the hash and the specific key exist before deleting
        if hash_key in self.collection and key in self.collection[hash_key]:
            del self.collection[hash_key][key]
            
            # Optional: Clean up empty hash buckets
            if not self.collection[hash_key]:
                del self.collection[hash_key]

    def lookup(self, key):
        hash_key = self.hash(key)
        # Traverse the nested dictionary to find the specific key
        if hash_key in self.collection:
            return self.collection[hash_key].get(key)
        return None
