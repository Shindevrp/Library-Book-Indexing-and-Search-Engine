
from book import Book, BookNotFoundException, DuplicateISBNException
from bst import BST
from hash_table import HashTable


class LibrarySystem:
    
    def __init__(self, hash_table_size=101):
        self.bst = BST()
        self.hash_table = HashTable(hash_table_size)
    
    def add_book(self, title, author, isbn, genre, year):
       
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
        
        if self.hash_table.contains(isbn):
            raise DuplicateISBNException(f"A book with ISBN '{isbn}' already exists in the library")
        
        book = Book(title, author, isbn, genre, year)
    
        self.bst.insert(book)

        self.hash_table.insert(isbn, book)
        
        return book
    
    def search_by_isbn(self, isbn):

        book = self.hash_table.search(isbn)
        
        if book is None:
            raise BookNotFoundException(f"No book found with ISBN: {isbn}")
        
        return book
    
    def search_by_title(self, title):
        
        book = self.bst.search(title)
        
        if book is None:
            raise BookNotFoundException(f"No book found with title: {title}")
        
        return book
    
    def search_by_author(self, author):
        
        books = self.bst.search_by_author(author)
        return books if books else []
    
    def get_all_books_sorted(self):
    
        return self.bst.inorder_traversal()
    
    def get_all_books(self):
        
        return self.hash_table.get_all_books()
    
    def remove_book(self, isbn):
        
        book = self.hash_table.search(isbn)
        
        if book is None:
            raise BookNotFoundException(f"No book found with ISBN: {isbn}")
        
        # Remove from both structures
        self.hash_table.delete(isbn)
        self.bst.delete(book.title)
        
        return book
    
    def get_library_size(self):
        
        return len(self.hash_table)
    
    def is_empty(self):
        
        return self.hash_table.is_empty()
    
    def get_statistics(self):
        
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
        
        self.bst.clear()
        self.hash_table.clear()
