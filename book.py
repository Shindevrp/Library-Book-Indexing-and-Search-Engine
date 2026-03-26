"""
book.py - Book class and custom exception definitions

Defines the Book class to encapsulate library book data and custom exceptions
for error handling in the Library Management System.
"""


class BookNotFoundException(Exception):
    """Raised when a book is not found in the library."""
    pass


class DuplicateISBNException(Exception):
    """Raised when attempting to add a book with a duplicate ISBN."""
    pass


class Book:
    """
    Represents a book in the library with encapsulated data and properties.
    
    Attributes:
        title (str): The title of the book
        author (str): The author of the book
        isbn (str): The unique ISBN (International Standard Book Number)
        genre (str): The genre/category of the book
        year (int): The publication year
    """
    
    def __init__(self, title, author, isbn, genre, year):
        """
        Initialize a Book object with provided details.
        
        Args:
            title (str): The title of the book
            author (str): The author of the book
            isbn (str): The ISBN number (must be unique)
            genre (str): The book genre/category
            year (int): The publication year
            
        Raises:
            ValueError: If any input validation fails
        """
        # Validate all inputs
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
        
        self._title = title
        self._author = author
        self._isbn = isbn
        self._genre = genre
        self._year = year
    
    # Properties with getters and setters for encapsulation
    
    @property
    def title(self):
        """Get the book's title."""
        return self._title
    
    @title.setter
    def title(self, value):
        """Set the book's title."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Title must be a non-empty string")
        self._title = value
    
    @property
    def author(self):
        """Get the book's author."""
        return self._author
    
    @author.setter
    def author(self, value):
        """Set the book's author."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Author must be a non-empty string")
        self._author = value
    
    @property
    def isbn(self):
        """Get the book's ISBN."""
        return self._isbn
    
    @isbn.setter
    def isbn(self, value):
        """Set the book's ISBN."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ISBN must be a non-empty string")
        self._isbn = value
    
    @property
    def genre(self):
        """Get the book's genre."""
        return self._genre
    
    @genre.setter
    def genre(self, value):
        """Set the book's genre."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Genre must be a non-empty string")
        self._genre = value
    
    @property
    def year(self):
        """Get the book's publication year."""
        return self._year
    
    @year.setter
    def year(self, value):
        """Set the book's publication year."""
        if not isinstance(value, int) or value < 1000 or value > 2100:
            raise ValueError("Year must be an integer between 1000 and 2100")
        self._year = value
    
    def __str__(self):
        """Return a formatted string representation of the book."""
        return f"Title: {self._title} | Author: {self._author} | ISBN: {self._isbn} | Genre: {self._genre} | Year: {self._year}"
    
    def __repr__(self):
        """Return a detailed representation of the book."""
        return f"Book(title='{self._title}', author='{self._author}', isbn='{self._isbn}', genre='{self._genre}', year={self._year})"
    
    def __eq__(self, other):
        """Check equality based on ISBN (ISBN should be unique)."""
        if not isinstance(other, Book):
            return False
        return self._isbn == other._isbn
    
    def __lt__(self, other):
        """Less than comparison based on title (for sorting)."""
        if not isinstance(other, Book):
            return NotImplemented
        return self._title.lower() < other._title.lower()
    
    def __le__(self, other):
        """Less than or equal comparison based on title."""
        if not isinstance(other, Book):
            return NotImplemented
        return self._title.lower() <= other._title.lower()
    
    def __gt__(self, other):
        """Greater than comparison based on title."""
        if not isinstance(other, Book):
            return NotImplemented
        return self._title.lower() > other._title.lower()
    
    def __ge__(self, other):
        """Greater than or equal comparison based on title."""
        if not isinstance(other, Book):
            return NotImplemented
        return self._title.lower() >= other._title.lower()
