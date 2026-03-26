"""
library.py - LibrarySystem class that integrates BST and HashTable

Main controller class that manages the library using both a BST for sorting
and a HashTable for fast ISBN-based lookup. Provides a unified interface for
adding, searching, and listing books.
"""

from book import Book, BookNotFoundException, DuplicateISBNException
from bst import BST
from hash_table import HashTable


class LibrarySystem:
    """
    Integrated library management system using both BST and HashTable.
    
    - BST: Stores books sorted by title for efficient sorted listing (O(n) to traverse)
    - HashTable: Stores books indexed by ISBN for fast ISBN lookup (O(1) average)
    
    This dual structure allows:
        - Fast search by ISBN: O(1) via HashTable
        - Fast search by title: O(log n) via BST
        - Sorted listing by title: O(n) via BST inorder traversal
        - Fast search by author: O(n) via BST (needs traversal of all nodes)
    """
    
    def __init__(self, hash_table_size=101):
        """
        Initialize a new LibrarySystem with empty BST and HashTable.
        
        Args:
            hash_table_size (int): Size of the hash table (default 101)
        """
        self.bst = BST()
        self.hash_table = HashTable(hash_table_size)
    
    def add_book(self, title, author, isbn, genre, year):
        """
        Add a book to the library.
        
        Adds the book to both the BST (for sorted listing) and HashTable (for ISBN lookup).
        Handles duplicate ISBN detection and validation.
        
        Args:
            title (str): The book title
            author (str): The book author
            isbn (str): The book ISBN (must be unique)
            genre (str): The book genre
            year (int): The publication year
            
        Raises:
            DuplicateISBNException: If a book with this ISBN already exists
            ValueError: If any input validation fails
            
        Returns:
            Book: The created book object
        """
        # Validate inputs
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be a non-empty string")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Author must be a non-empty string")
        if not isinstance(isbn, str) or not isbn.strip():
            raise ValueError("ISBN must be a non-empty string")
        if not isinstance(genre, str) or not genre.strip():
            raise ValueError("Genre must be a non-empty string")
        if not isinstance(year, int) or year < 1000 or year > 2100:
            raise ValueError("Year must be an integer between 1000 and 2100")
        
        # Check for duplicate ISBN in HashTable
        if self.hash_table.contains(isbn):
            raise DuplicateISBNException(f"A book with ISBN '{isbn}' already exists in the library")
        
        # Create the book object
        book = Book(title, author, isbn, genre, year)
        
        # Add to BST (by title)
        self.bst.insert(book)
        
        # Add to HashTable (by ISBN)
        self.hash_table.insert(isbn, book)
        
        return book
    
    def search_by_isbn(self, isbn):
        """
        Search for a book by ISBN using the HashTable.
        
        Time Complexity: O(1) average case
        
        Args:
            isbn (str): The ISBN to search for
            
        Returns:
            Book: The book object if found
            
        Raises:
            BookNotFoundException: If no book with this ISBN exists
        """
        book = self.hash_table.search(isbn)
        
        if book is None:
            raise BookNotFoundException(f"No book found with ISBN: {isbn}")
        
        return book
    
    def search_by_title(self, title):
        """
        Search for a book by exact title match using the BST.
        
        Time Complexity: O(log n) average case
        
        Args:
            title (str): The title to search for
            
        Returns:
            Book: The book object if found
            
        Raises:
            BookNotFoundException: If no book with this title exists
        """
        book = self.bst.search(title)
        
        if book is None:
            raise BookNotFoundException(f"No book found with title: {title}")
        
        return book
    
    def search_by_author(self, author):
        """
        Search for all books by a specific author using the BST.
        
        Time Complexity: O(n) - must traverse entire tree
        
        Args:
            author (str): The author name to search for
            
        Returns:
            list: List of Book objects by this author (empty list if none found)
        """
        books = self.bst.search_by_author(author)
        return books if books else []
    
    def get_all_books_sorted(self):
        """
        Get all books in the library sorted by title.
        
        Uses inorder traversal of the BST for efficient sorted retrieval.
        Time Complexity: O(n)
        
        Returns:
            list: List of all Book objects sorted by title
        """
        return self.bst.inorder_traversal()
    
    def get_all_books(self):
        """
        Get all books in the library (order may vary).
        
        Time Complexity: O(n)
        
        Returns:
            list: List of all Book objects
        """
        return self.hash_table.get_all_books()
    
    def remove_book(self, isbn):
        """
        Remove a book from the library by ISBN.
        
        Removes the book from both the BST and HashTable.
        
        Args:
            isbn (str): The ISBN of the book to remove
            
        Raises:
            BookNotFoundException: If no book with this ISBN exists
            
        Returns:
            Book: The removed book object
        """
        # Find the book first
        book = self.hash_table.search(isbn)
        
        if book is None:
            raise BookNotFoundException(f"No book found with ISBN: {isbn}")
        
        # Remove from both structures
        self.hash_table.delete(isbn)
        self.bst.delete(book.title)
        
        return book
    
    def get_library_size(self):
        """
        Get the total number of books in the library.
        
        Returns:
            int: The number of books
        """
        return len(self.hash_table)
    
    def is_empty(self):
        """
        Check if the library is empty.
        
        Returns:
            bool: True if no books exist, False otherwise
        """
        return self.hash_table.is_empty()
    
    def get_statistics(self):
        """
        Get detailed statistics about the library structure.
        
        Returns:
            dict: Dictionary containing library statistics
        """
        bst_size = self.bst.size()
        hash_stats = self.hash_table.get_statistics()
        
        return {
            'total_books': len(self.hash_table),
            'bst': {
                'size': bst_size,
                'height': self.bst._get_height(self.bst.root) if self.bst.root else 0
            },
            'hash_table': hash_stats,
            'empty_library': self.is_empty()
        }
    
    def display_library_info(self):
        """
        Display comprehensive information about the library and its data structures.
        
        Returns:
            str: Formatted string with library information
        """
        stats = self.get_statistics()
        
        info = "\n" + "="*60 + "\n"
        info += "LIBRARY SYSTEM INFORMATION\n"
        info += "="*60 + "\n"
        info += f"Total Books in Library: {stats['total_books']}\n"
        info += f"BST Size (for sorted traversal): {stats['bst_size']}\n"
        info += f"Library Empty: {stats['empty_library']}\n"
        info += "\nHash Table Statistics:\n"
        info += f"  - Table Size: {stats['hash_table_stats']['table_size']}\n"
        info += f"  - Empty Buckets: {stats['hash_table_stats']['empty_buckets']}\n"
        info += f"  - Non-Empty Buckets: {stats['hash_table_stats']['non_empty_buckets']}\n"
        info += f"  - Max Chain Length: {stats['hash_table_stats']['max_chain_length']}\n"
        info += f"  - Avg Chain Length: {stats['hash_table_stats']['average_chain_length']:.2f}\n"
        info += f"  - Load Factor: {stats['hash_table_stats']['load_factor']:.2f}\n"
        info += "="*60 + "\n"
        
        return info
    
    def clear_library(self):
        """Clear all books from the library."""
        self.bst.clear()
        self.hash_table.clear()
