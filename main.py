"""
main.py - Console-based menu-driven interface for the Library System

Provides an interactive command-line interface for users to interact with
the LibrarySystem. Handles user input, displays results, and manages the
overall flow of the application.
"""

from library import LibrarySystem
from book import BookNotFoundException, DuplicateISBNException
from sample_data import get_sample_books


def clear_screen():
    """Clear the console screen."""
    import os
    os.system('clear' if os.name == 'posix' else 'cls')


def print_header():
    """Print the application header."""
    print("\n" + "="*70)
    print(" "*15 + "LIBRARY BOOK INDEXING AND SEARCH ENGINE")
    print("="*70 + "\n")


def print_menu():
    """Print the main menu options."""
    print("\n" + "-"*70)
    print("MAIN MENU")
    print("-"*70)
    print("1. Add a New Book")
    print("2. Search by ISBN")
    print("3. Search by Title")
    print("4. Search by Author")
    print("5. View All Books (Sorted by Title)")
    print("6. Remove a Book")
    print("7. Library Statistics & Info")
    print("8. Load Sample Books")
    print("9. Clear Library")
    print("0. Exit")
    print("-"*70)


def get_input_with_validation(prompt, input_type=str):
    """
    Get user input with type validation.
    
    Args:
        prompt (str): The input prompt to display
        input_type (type): The expected type for validation
        
    Returns:
        The validated input converted to the specified type
    """
    while True:
        try:
            user_input = input(prompt).strip()
            
            if not user_input:
                print("Input cannot be empty. Please try again.")
                continue
            
            if input_type == int:
                return int(user_input)
            elif input_type == str:
                return user_input
            else:
                return user_input
        
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}.")


def add_book_menu(library):
    """
    Handle adding a new book to the library.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("ADD NEW BOOK")
    print("+"*70)
    
    try:
        title = get_input_with_validation("Enter book title: ", str)
        author = get_input_with_validation("Enter author name: ", str)
        isbn = get_input_with_validation("Enter ISBN: ", str)
        genre = get_input_with_validation("Enter genre: ", str)
        year = get_input_with_validation("Enter publication year: ", int)
        
        book = library.add_book(title, author, isbn, genre, year)
        print("\n✓ Book successfully added to the library!")
        print(f"  {book}")
    
    except DuplicateISBNException as e:
        print(f"\n✗ Error: {e}")
    except ValueError as e:
        print(f"\n✗ Input Error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def search_by_isbn_menu(library):
    """
    Handle searching for a book by ISBN.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("SEARCH BY ISBN")
    print("+"*70)
    
    try:
        isbn = get_input_with_validation("Enter ISBN to search: ", str)
        book = library.search_by_isbn(isbn)
        
        print("\n✓ Book found:")
        print(f"  {book}")
    
    except BookNotFoundException as e:
        print(f"\n✗ {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def search_by_title_menu(library):
    """
    Handle searching for a book by title.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("SEARCH BY TITLE")
    print("+"*70)
    
    try:
        title = get_input_with_validation("Enter book title to search: ", str)
        book = library.search_by_title(title)
        
        print("\n✓ Book found:")
        print(f"  {book}")
    
    except BookNotFoundException as e:
        print(f"\n✗ {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def search_by_author_menu(library):
    """
    Handle searching for books by author.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("SEARCH BY AUTHOR")
    print("+"*70)
    
    try:
        author = get_input_with_validation("Enter author name to search: ", str)
        books = library.search_by_author(author)
        
        print(f"\n✓ Found {len(books)} book(s) by '{author}':")
        for i, book in enumerate(books, 1):
            print(f"  {i}. {book}")
    
    except BookNotFoundException as e:
        print(f"\n✗ {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def view_all_books_menu(library):
    """
    Handle viewing all books sorted by title.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("ALL BOOKS (SORTED BY TITLE)")
    print("+"*70)
    
    try:
        # Get sample books directly from sample_data
        sample_books = get_sample_books()
        
        if not sample_books:
            print("\n✗ No books available to display.")
            return
        
        # Sort books by title (case-insensitive)
        sorted_books = sorted(sample_books, key=lambda x: x['title'].lower())
        
        print(f"\n✓ Total books available: {len(sorted_books)}\n")
        print(f"{'#':<3} {'Title':<30} {'Author':<25} {'ISBN':<15} {'Genre':<15} {'Year':<6}")
        print("-"*95)
        
        for i, book in enumerate(sorted_books, 1):
            title = book['title'][:28] if len(book['title']) > 28 else book['title']
            author = book['author'][:23] if len(book['author']) > 23 else book['author']
            isbn = book['isbn'][:13] if len(book['isbn']) > 13 else book['isbn']
            genre = book['genre'][:13] if len(book['genre']) > 13 else book['genre']
            
            print(f"{i:<3} {title:<30} {author:<25} {isbn:<15} {genre:<15} {book['year']:<6}")
    
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def remove_book_menu(library):
    """
    Handle removing a book from the library by ISBN.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("REMOVE A BOOK")
    print("+"*70)
    
    try:
        isbn = get_input_with_validation("Enter ISBN of book to remove: ", str)
        book = library.remove_book(isbn)
        
        print("\n✓ Book successfully removed from the library!")
        print(f"  Removed: {book}")
    
    except BookNotFoundException as e:
        print(f"\n✗ {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


def library_stats_menu(library):
    """
    Display library statistics and system information.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print(library.display_library_info())


def load_sample_books_menu(library):
    """
    Load sample books into the library for demonstration.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("LOADING SAMPLE BOOKS")
    print("+"*70)
    
    try:
        sample_books = get_sample_books()
        count = 0
        
        for book_data in sample_books:
            try:
                library.add_book(
                    title=book_data['title'],
                    author=book_data['author'],
                    isbn=book_data['isbn'],
                    genre=book_data['genre'],
                    year=book_data['year']
                )
                count += 1
            except DuplicateISBNException:
                print(f"  ⚠ Skipped duplicate ISBN: {book_data['isbn']}")
        
        print(f"\n✓ Successfully loaded {count} sample books!")
    
    except Exception as e:
        print(f"\n✗ Error loading sample books: {e}")


def clear_library_menu(library):
    """
    Clear all books from the library.
    
    Args:
        library (LibrarySystem): The library system instance
    """
    print("\n" + "+"*70)
    print("CLEAR LIBRARY")
    print("+"*70)
    
    confirm = input("\n⚠ Are you sure you want to clear all books? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        library.clear_library()
        print("\n✓ Library cleared successfully!")
    else:
        print("\n✗ Operation cancelled.")


def main():
    """Main function to run the Library System application."""
    
    clear_screen()
    print_header()
    
    # Create the library system
    library = LibrarySystem()
    
    print("Welcome to the Library Book Indexing and Search Engine!")
    print("This system uses Binary Search Tree and Hash Table for efficient operations.")
    
    # Main loop
    while True:
        print_menu()
        choice = input("Enter your choice (0-9): ").strip()
        
        if choice == '1':
            add_book_menu(library)
        
        elif choice == '2':
            search_by_isbn_menu(library)
        
        elif choice == '3':
            search_by_title_menu(library)
        
        elif choice == '4':
            search_by_author_menu(library)
        
        elif choice == '5':
            view_all_books_menu(library)
        
        elif choice == '6':
            remove_book_menu(library)
        
        elif choice == '7':
            library_stats_menu(library)
        
        elif choice == '8':
            load_sample_books_menu(library)
        
        elif choice == '9':
            clear_library_menu(library)
        
        elif choice == '0':
            print("\n" + "="*70)
            print("Thank you for using the Library System! Goodbye!")
            print("="*70 + "\n")
            break
        
        else:
            print("\n✗ Invalid choice. Please enter a number between 0 and 9.")


if __name__ == "__main__":
    main()
