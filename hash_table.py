"""
hash_table.py - Hash Table implementation with chaining for fast ISBN lookup

Implements a hash table with separate chaining for collision handling.
Provides O(1) average-case lookup by ISBN.
"""

from book import Book


class HashTableEntry:
    """
    Represents an entry in the hash table bucket (linked list node).
    
    Attributes:
        isbn (str): The ISBN key
        book (Book): The book object
        next (HashTableEntry): Next entry in the chain
    """
    
    def __init__(self, isbn, book):
        """
        Initialize a hash table entry.
        
        Args:
            isbn (str): The ISBN key
            book (Book): The book object
        """
        self.isbn = isbn
        self.book = book
        self.next = None


class HashTable:
    """
    Hash Table implementation with separate chaining for collision handling.
    
    Uses ISBN as the hash key for O(1) average-case insert, search, and delete.
    Collisions are resolved using separate chaining (linked lists in buckets).
    
    Operations:
        - Insert: O(1) average case
        - Search: O(1) average case
        - Delete: O(1) average case
    """
    
    def __init__(self, size=101):
        """
        Initialize an empty hash table.
        
        Args:
            size (int): The size of the hash table (default 101, a prime number)
        """
        self.size = size
        self.table = [None] * size
        self.count = 0
    
    def _hash(self, isbn):
        """
        Hash function to compute the bucket index from ISBN.
        Uses a simple hash function based on character sum modulo table size.
        
        Args:
            isbn (str): The ISBN string
            
        Returns:
            int: The hash value (bucket index)
        """
        hash_value = 0
        for char in isbn:
            # Convert character to ASCII value and add
            hash_value += ord(char)
        
        # Use modulo to map to table size
        return hash_value % self.size
    
    def insert(self, isbn, book):
        """
        Insert a book into the hash table by ISBN.
        If ISBN already exists, updates the book.
        
        Args:
            isbn (str): The ISBN key
            book (Book): The book object to insert
            
        Returns:
            bool: True if new insertion, False if update
        """
        if not isinstance(book, Book):
            raise TypeError("book must be an instance of Book class")
        
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        
        # Check if ISBN already exists in the chain
        while entry is not None:
            if entry.isbn == isbn:
                # Update existing entry
                entry.book = book
                return False
            entry = entry.next
        
        # ISBN not found, create new entry at the beginning of the chain
        new_entry = HashTableEntry(isbn, book)
        new_entry.next = self.table[bucket_index]
        self.table[bucket_index] = new_entry
        self.count += 1
        
        return True
    
    def search(self, isbn):
        """
        Search for a book by ISBN.
        
        Args:
            isbn (str): The ISBN to search for
            
        Returns:
            Book: The book object if found, None otherwise
        """
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        
        # Traverse the chain in the bucket
        while entry is not None:
            if entry.isbn == isbn:
                return entry.book
            entry = entry.next
        
        return None
    
    def delete(self, isbn):
        """
        Delete a book from the hash table by ISBN.
        
        Args:
            isbn (str): The ISBN of the book to delete
            
        Returns:
            bool: True if deletion was successful, False if not found
        """
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        prev_entry = None
        
        # Search for the entry in the chain
        while entry is not None:
            if entry.isbn == isbn:
                # Found the entry, remove it
                if prev_entry is None:
                    # Entry is at the head of the chain
                    self.table[bucket_index] = entry.next
                else:
                    # Entry is in the middle or end of the chain
                    prev_entry.next = entry.next
                
                self.count -= 1
                return True
            
            prev_entry = entry
            entry = entry.next
        
        return False
    
    def get_all_books(self):
        """
        Retrieve all books from the hash table.
        
        Returns:
            list: List of all Book objects in the hash table
        """
        books = []
        
        for bucket in self.table:
            entry = bucket
            while entry is not None:
                books.append(entry.book)
                entry = entry.next
        
        return books
    
    def get_all_isbns(self):
        """
        Retrieve all ISBNs from the hash table.
        
        Returns:
            list: List of all ISBN strings in the hash table
        """
        isbns = []
        
        for bucket in self.table:
            entry = bucket
            while entry is not None:
                isbns.append(entry.isbn)
                entry = entry.next
        
        return isbns
    
    def contains(self, isbn):
        """
        Check if a book with the given ISBN exists in the hash table.
        
        Args:
            isbn (str): The ISBN to check
            
        Returns:
            bool: True if the ISBN exists, False otherwise
        """
        return self.search(isbn) is not None
    
    def __len__(self):
        """
        Get the number of books in the hash table.
        
        Returns:
            int: The count of books
        """
        return self.count
    
    def is_empty(self):
        """
        Check if the hash table is empty.
        
        Returns:
            bool: True if the hash table has no books, False otherwise
        """
        return self.count == 0
    
    def clear(self):
        """Clear all entries from the hash table."""
        self.table = [None] * self.size
        self.count = 0
    
    def get_load_factor(self):
        """
        Get the load factor of the hash table.
        Load factor = count / size
        
        Returns:
            float: The load factor
        """
        return self.count / self.size if self.size > 0 else 0
    
    def get_statistics(self):
        """
        Get statistics about the hash table distribution.
        
        Returns:
            dict: Dictionary containing statistics
        """
        empty_buckets = 0
        max_chain_length = 0
        total_chain_length = 0
        non_empty_buckets = 0
        
        for bucket in self.table:
            if bucket is None:
                empty_buckets += 1
            else:
                non_empty_buckets += 1
                chain_length = 0
                entry = bucket
                while entry is not None:
                    chain_length += 1
                    entry = entry.next
                
                total_chain_length += chain_length
                max_chain_length = max(max_chain_length, chain_length)
        
        average_chain_length = total_chain_length / non_empty_buckets if non_empty_buckets > 0 else 0
        
        return {
            'total_books': self.count,
            'table_size': self.size,
            'empty_buckets': empty_buckets,
            'non_empty_buckets': non_empty_buckets,
            'max_chain_length': max_chain_length,
            'average_chain_length': average_chain_length,
            'load_factor': self.get_load_factor()
        }
