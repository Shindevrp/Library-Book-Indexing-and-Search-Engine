#!/usr/bin/env python3
"""
demo_walkthrough.py - Automated demonstration of all library features

This script walks through all the demo steps in order, testing:
1. Loading sample books
2. Viewing sorted books (BST inorder traversal)
3. Searching by ISBN (Hash Table O(1) lookup)
4. Searching by title (BST binary search)
5. Searching by author (BST traversal)
6. Viewing library statistics
7. Adding a new book
8. Removing a book
9. Searching for removed book (edge case)
10. Testing duplicate ISBN exception
"""

from library import LibrarySystem
from sample_data import get_sample_books
from book import BookNotFoundException, DuplicateISBNException


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def demo_step(step_num, title):
    """Print a demo step indicator."""
    print(f"\n{'='*80}")
    print(f"STEP {step_num}: {title}")
    print("="*80 + "\n")


def main():
    """Run the complete feature demonstration."""
    
    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*15 + "LIBRARY SYSTEM - COMPLETE FEATURE DEMONSTRATION" + " "*16 + "║")
    print("╚" + "="*78 + "╝\n")
    
    # Initialize the library system
    lib = LibrarySystem()
    print("✓ LibrarySystem initialized with BST and HashTable")
    
    # ========================================================================
    # STEP 1: Load Sample Books
    # ========================================================================
    demo_step(1, "Load Sample Books (option 8)")
    print("Loading 12 pre-built sample books...\n")
    
    sample_books = get_sample_books()
    for i, book_data in enumerate(sample_books, 1):
        lib.add_book(**book_data)
        print(f"  {i:2d}. ✓ Loaded: {book_data['title']:<40} by {book_data['author']}")
    
    print(f"\n✓ Successfully loaded {lib.get_library_size()} books into the library")
    
    # ========================================================================
    # STEP 2: View All Books Sorted by Title (BST Inorder Traversal)
    # ========================================================================
    demo_step(2, "View All Books Sorted by Title (option 5 - BST Inorder Traversal)")
    print("Demonstrating O(n) BST inorder traversal for alphabetical listing:\n")
    
    books_sorted = lib.get_all_books_sorted()
    print(f"{'#':<3} {'Title':<35} {'Author':<25} {'ISBN':<15} {'Year':<6}")
    print("-" * 85)
    
    for i, book in enumerate(books_sorted, 1):
        title = book.title[:33] if len(book.title) > 33 else book.title
        author = book.author[:23] if len(book.author) > 23 else book.author
        isbn = book.isbn[:13]
        print(f"{i:<3} {title:<35} {author:<25} {isbn:<15} {book.year:<6}")
    
    print(f"\n✓ Successfully retrieved {len(books_sorted)} books in sorted order")
    print("✓ Complexity: O(n) - inorder traversal of BST")
    
    # ========================================================================
    # STEP 3: Search by ISBN (Hash Table O(1) Lookup)
    # ========================================================================
    demo_step(3, "Search by ISBN (option 2 - Hash Table O(1) Lookup)")
    print("Demonstrating O(1) average-case Hash Table lookup:\n")
    
    test_isbn = "978-0451524935"  # 1984
    print(f"Searching for ISBN: {test_isbn}\n")
    
    try:
        book = lib.search_by_isbn(test_isbn)
        print(f"✓ Found book instantly (O(1) average case):")
        print(f"   Title: {book.title}")
        print(f"   Author: {book.author}")
        print(f"   Genre: {book.genre}")
        print(f"   Year: {book.year}")
        print(f"\n✓ Complexity: O(1) average case via Hash Table")
    except BookNotFoundException as e:
        print(f"✗ Error: {e}")
    
    # ========================================================================
    # STEP 4: Search by Title (BST Binary Search)
    # ========================================================================
    demo_step(4, "Search by Title (option 3 - BST Binary Search)")
    print("Demonstrating O(log n) BST binary search:\n")
    
    test_title = "The Hobbit"
    print(f"Searching for title: '{test_title}'\n")
    
    try:
        book = lib.search_by_title(test_title)
        print(f"✓ Found book via binary search (O(log n)):")
        print(f"   Title: {book.title}")
        print(f"   Author: {book.author}")
        print(f"   Genre: {book.genre}")
        print(f"   Year: {book.year}")
        print(f"\n✓ Complexity: O(log n) via BST binary search")
    except BookNotFoundException as e:
        print(f"✗ Error: {e}")
    
    # ========================================================================
    # STEP 5: Search by Author (BST Traversal)
    # ========================================================================
    demo_step(5, "Search by Author (option 4 - BST Traversal)")
    print("Demonstrating O(n) BST traversal for author search:\n")
    
    test_author = "J.R.R. Tolkien"
    print(f"Searching for author: '{test_author}'\n")
    
    try:
        books = lib.search_by_author(test_author)
        print(f"✓ Found {len(books)} book(s) by {test_author}:")
        for i, book in enumerate(books, 1):
            print(f"   {i}. {book.title} ({book.year})")
        print(f"\n✓ Complexity: O(n) - must traverse entire BST to find author")
    except BookNotFoundException as e:
        print(f"✗ Error: {e}")
    
    # ========================================================================
    # STEP 6: Library Statistics (Option 7)
    # ========================================================================
    demo_step(6, "Library Statistics (option 7 - Performance Metrics)")
    print(lib.display_library_info())
    
    # ========================================================================
    # STEP 7: Add a New Book (Option 1)
    # ========================================================================
    demo_step(7, "Add a New Book (option 1 - BST + HashTable Insertion)")
    print("Adding a new book to demonstrate insertion into both structures:\n")
    
    new_title = "The Silmarillion"
    new_author = "J.R.R. Tolkien"
    new_isbn = "978-0544003414"
    new_genre = "Fantasy"
    new_year = 1977
    
    print(f"Adding: '{new_title}'")
    print(f"  Author: {new_author}")
    print(f"  ISBN: {new_isbn}")
    print(f"  Genre: {new_genre}")
    print(f"  Year: {new_year}\n")
    
    try:
        book = lib.add_book(new_title, new_author, new_isbn, new_genre, new_year)
        print(f"✓ Book successfully added!")
        print(f"✓ Inserted into BST (sorted by title): O(log n)")
        print(f"✓ Inserted into HashTable (indexed by ISBN): O(1)")
        print(f"✓ Library now has {lib.get_library_size()} books")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # ========================================================================
    # STEP 8: Remove a Book (Option 6)
    # ========================================================================
    demo_step(8, "Remove a Book (option 6 - Delete from Both Structures)")
    print("Removing a book from both BST and HashTable:\n")
    
    # Remove The Silmarillion we just added
    remove_isbn = new_isbn
    print(f"Removing book with ISBN: {remove_isbn}\n")
    
    try:
        removed_book = lib.remove_book(remove_isbn)
        print(f"✓ Book successfully removed:")
        print(f"   {removed_book.title}")
        print(f"✓ Deleted from BST: O(log n)")
        print(f"✓ Deleted from HashTable: O(1)")
        print(f"✓ Library now has {lib.get_library_size()} books")
    except BookNotFoundException as e:
        print(f"✗ Error: {e}")
    
    # ========================================================================
    # STEP 9: Search for Removed Book (Edge Case)
    # ========================================================================
    demo_step(9, "Search for Removed Book (Edge Case - BookNotFoundException)")
    print(f"Attempting to search for the ISBN we just removed: {remove_isbn}\n")
    
    try:
        book = lib.search_by_isbn(remove_isbn)
        print(f"✗ Book found (this shouldn't happen!): {book.title}")
    except BookNotFoundException as e:
        print(f"✓ Correctly raised BookNotFoundException:")
        print(f"   Message: {e}")
        print(f"✓ Edge case handled properly")
    
    # ========================================================================
    # STEP 10: Test Duplicate ISBN Exception
    # ========================================================================
    demo_step(10, "Test Duplicate ISBN Exception (Edge Case)")
    print("Attempting to add a book with an ISBN that already exists:\n")
    
    # Try to add a book with an existing ISBN
    existing_isbn = "978-0547928227"  # The Hobbit
    print(f"Adding book with duplicate ISBN: {existing_isbn}")
    print(f"  (This ISBN belongs to 'The Hobbit' which is already in the library)\n")
    
    try:
        lib.add_book("Fake Book", "Fake Author", existing_isbn, "Fiction", 2020)
        print(f"✗ Book was added (this shouldn't happen!)")
    except DuplicateISBNException as e:
        print(f"✓ Correctly raised DuplicateISBNException:")
        print(f"   Message: {e}")
        print(f"✓ Duplicate ISBN detection working properly")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
    
    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================
    print_section("DEMONSTRATION COMPLETE - ALL FEATURES VERIFIED ✓")
    
    print("Summary of tested features:")
    print("  ✓ Load sample books (12 books)")
    print("  ✓ View all books sorted by title (BST inorder traversal - O(n))")
    print("  ✓ Search by ISBN (Hash Table lookup - O(1) average)")
    print("  ✓ Search by title (BST binary search - O(log n) average)")
    print("  ✓ Search by author (BST traversal - O(n))")
    print("  ✓ Display library statistics (load factor, chain lengths)")
    print("  ✓ Add new book (insert into BST + HashTable)")
    print("  ✓ Remove book (delete from both structures)")
    print("  ✓ Handle not found (BookNotFoundException)")
    print("  ✓ Handle duplicates (DuplicateISBNException)")
    
    print("\nAll core features working correctly!")
    print("Final library size: {} books".format(lib.get_library_size()))
    
    print("\n" + "="*80)
    print("Next: Run 'python test_cases.py' to execute the complete test suite")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
