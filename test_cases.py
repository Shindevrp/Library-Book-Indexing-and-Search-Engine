"""
test_cases.py - Comprehensive unit and integration tests

Tests all components: Book, BST, HashTable, and LibrarySystem.
Covers normal operations, edge cases, and error conditions.
"""

import sys
from io import StringIO
from book import Book, BookNotFoundException, DuplicateISBNException
from bst import BST
from hash_table import HashTable
from library import LibrarySystem


class TestRunner:
    """Simple test runner to execute and report test results."""
    
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []
    
    def run_test(self, test_name, test_func):
        """
        Run a single test and track results.
        
        Args:
            test_name (str): Name of the test
            test_func: Test function to execute
        """
        self.total_tests += 1
        try:
            test_func()
            self.passed_tests += 1
            self.test_results.append((test_name, "✓ PASSED"))
            print(f"✓ {test_name}")
        except AssertionError as e:
            self.failed_tests += 1
            self.test_results.append((test_name, f"✗ FAILED: {e}"))
            print(f"✗ {test_name}: {e}")
        except Exception as e:
            self.failed_tests += 1
            self.test_results.append((test_name, f"✗ ERROR: {e}"))
            print(f"✗ {test_name}: ERROR: {e}")
    
    def print_summary(self):
        """Print test summary statistics."""
        print("\n" + "="*70)
        print("TEST SUMMARY")
        print("="*70)
        print(f"Total Tests: {self.total_tests}")
        print(f"Passed: {self.passed_tests} ✓")
        print(f"Failed: {self.failed_tests} ✗")
        print(f"Pass Rate: {(self.passed_tests/self.total_tests)*100:.1f}%")
        print("="*70 + "\n")


# ============================================================================
# BOOK CLASS TESTS
# ============================================================================

def test_book_creation():
    """Test Book object creation with valid data."""
    book = Book("The Hobbit", "J.R.R. Tolkien", "978-0547928227", "Fantasy", 1937)
    assert book.title == "The Hobbit"
    assert book.author == "J.R.R. Tolkien"
    assert book.isbn == "978-0547928227"
    assert book.genre == "Fantasy"
    assert book.year == 1937


def test_book_invalid_title():
    """Test Book creation with invalid title."""
    try:
        Book("", "Author", "ISBN", "Genre", 2000)
        assert False, "Should raise ValueError for empty title"
    except ValueError:
        pass


def test_book_invalid_year_too_early():
    """Test Book creation with year before 1000."""
    try:
        Book("Title", "Author", "ISBN", "Genre", 999)
        assert False, "Should raise ValueError for year < 1000"
    except ValueError:
        pass


def test_book_invalid_year_too_late():
    """Test Book creation with year after 2100."""
    try:
        Book("Title", "Author", "ISBN", "Genre", 2101)
        assert False, "Should raise ValueError for year > 2100"
    except ValueError:
        pass


def test_book_property_setter():
    """Test Book property setters."""
    book = Book("Title", "Author", "ISBN", "Genre", 2000)
    book.title = "New Title"
    assert book.title == "New Title"
    
    book.year = 2020
    assert book.year == 2020


def test_book_comparison():
    """Test Book comparison operators."""
    book1 = Book("Apple", "Author", "ISBN1", "Genre", 2000)
    book2 = Book("Zebra", "Author", "ISBN2", "Genre", 2000)
    
    assert book1 < book2
    assert book2 > book1
    assert book1 <= book2
    assert book2 >= book1


def test_book_equality():
    """Test Book equality based on ISBN."""
    book1 = Book("Title1", "Author", "ISBN-123", "Genre", 2000)
    book2 = Book("Title2", "Author", "ISBN-123", "Genre", 2001)
    
    assert book1 == book2  # Same ISBN


def test_book_string_representation():
    """Test Book string representations."""
    book = Book("1984", "George Orwell", "978-0451524935", "Dystopian", 1949)
    str_repr = str(book)
    assert "1984" in str_repr
    assert "George Orwell" in str_repr
    assert "978-0451524935" in str_repr


# ============================================================================
# BINARY SEARCH TREE TESTS
# ============================================================================

def test_bst_insert_single():
    """Test BST insertion of a single book."""
    bst = BST()
    book = Book("The Hobbit", "Tolkien", "ISBN1", "Fantasy", 1937)
    success = bst.insert(book)
    
    assert success
    assert bst.root is not None
    assert bst.root.book == book


def test_bst_insert_multiple():
    """Test BST insertion of multiple books in order."""
    bst = BST()
    books = [
        Book("Charlie", "Author", "ISBN1", "Genre", 2000),
        Book("Apple", "Author", "ISBN2", "Genre", 2000),
        Book("Zebra", "Author", "ISBN3", "Genre", 2000),
    ]
    
    for book in books:
        bst.insert(book)
    
    assert bst.size() == 3


def test_bst_search_found():
    """Test BST search for existing book."""
    bst = BST()
    book = Book("1984", "Orwell", "ISBN1", "Dystopian", 1949)
    bst.insert(book)
    
    found = bst.search("1984")
    assert found is not None
    assert found.author == "Orwell"


def test_bst_search_not_found():
    """Test BST search for non-existent book."""
    bst = BST()
    book = Book("Title", "Author", "ISBN", "Genre", 2000)
    bst.insert(book)
    
    found = bst.search("Nonexistent")
    assert found is None


def test_bst_search_case_insensitive():
    """Test BST search is case-insensitive."""
    bst = BST()
    book = Book("The Hobbit", "Tolkien", "ISBN", "Fantasy", 1937)
    bst.insert(book)
    
    found1 = bst.search("the hobbit")
    found2 = bst.search("THE HOBBIT")
    
    assert found1 is not None
    assert found2 is not None


def test_bst_inorder_traversal():
    """Test BST inorder traversal returns sorted books."""
    bst = BST()
    books = [
        Book("Charlie", "Author", "ISBN1", "Genre", 2000),
        Book("Apple", "Author", "ISBN2", "Genre", 2000),
        Book("Zebra", "Author", "ISBN3", "Genre", 2000),
    ]
    
    for book in books:
        bst.insert(book)
    
    sorted_books = bst.inorder_traversal()
    assert len(sorted_books) == 3
    assert sorted_books[0].title == "Apple"
    assert sorted_books[1].title == "Charlie"
    assert sorted_books[2].title == "Zebra"


def test_bst_search_by_author():
    """Test BST search for books by author."""
    bst = BST()
    books = [
        Book("Book1", "Tolkien", "ISBN1", "Fantasy", 1937),
        Book("Book2", "Tolkien", "ISBN2", "Fantasy", 1954),
        Book("Book3", "Orwell", "ISBN3", "Dystopian", 1949),
    ]
    
    for book in books:
        bst.insert(book)
    
    tolkien_books = bst.search_by_author("Tolkien")
    assert len(tolkien_books) == 2


def test_bst_delete_leaf():
    """Test BST deletion of leaf node."""
    bst = BST()
    book1 = Book("A", "Author", "ISBN1", "Genre", 2000)
    book2 = Book("B", "Author", "ISBN2", "Genre", 2000)
    
    bst.insert(book1)
    bst.insert(book2)
    
    success = bst.delete("B")
    assert success
    assert bst.size() == 1


def test_bst_delete_not_found():
    """Test BST deletion of non-existent book."""
    bst = BST()
    book = Book("A", "Author", "ISBN", "Genre", 2000)
    bst.insert(book)
    
    success = bst.delete("Nonexistent")
    assert not success
    assert bst.size() == 1


def test_bst_empty():
    """Test BST empty state."""
    bst = BST()
    assert bst.is_empty()
    assert bst.size() == 0


def test_bst_balance():
    """Test BST maintains balance after insertions."""
    bst = BST()
    # Insert in ascending order to stress balancing
    for i in range(10):
        book = Book(f"Book{i:02d}", "Author", f"ISBN{i}", "Genre", 2000)
        bst.insert(book)
    
    # Height should be balanced (log n)
    height = bst.root.height
    assert height <= 5  # log₂(10) ≈ 3.3, with some tolerance


# ============================================================================
# HASH TABLE TESTS
# ============================================================================

def test_hashtable_insert_new():
    """Test inserting new book into hash table."""
    ht = HashTable()
    book = Book("Title", "Author", "ISBN-123", "Genre", 2000)
    
    result = ht.insert("ISBN-123", book)
    assert result  # Should return True for new insertion


def test_hashtable_insert_update():
    """Test updating existing ISBN in hash table."""
    ht = HashTable()
    book1 = Book("Title1", "Author1", "ISBN-123", "Genre", 2000)
    book2 = Book("Title2", "Author2", "ISBN-123", "Genre", 2001)
    
    ht.insert("ISBN-123", book1)
    result = ht.insert("ISBN-123", book2)
    
    assert not result  # Should return False for update
    assert len(ht) == 1  # Should still be 1 book


def test_hashtable_search_found():
    """Test searching for existing book in hash table."""
    ht = HashTable()
    book = Book("1984", "Orwell", "ISBN-456", "Dystopian", 1949)
    ht.insert("ISBN-456", book)
    
    found = ht.search("ISBN-456")
    assert found is not None
    assert found.title == "1984"


def test_hashtable_search_not_found():
    """Test searching for non-existent book in hash table."""
    ht = HashTable()
    found = ht.search("NONEXISTENT-ISBN")
    assert found is None


def test_hashtable_delete_found():
    """Test deleting existing book from hash table."""
    ht = HashTable()
    book = Book("Title", "Author", "ISBN-789", "Genre", 2000)
    ht.insert("ISBN-789", book)
    
    result = ht.delete("ISBN-789")
    assert result
    assert len(ht) == 0


def test_hashtable_delete_not_found():
    """Test deleting non-existent book from hash table."""
    ht = HashTable()
    result = ht.delete("NONEXISTENT")
    assert not result


def test_hashtable_contains():
    """Test hash table contains check."""
    ht = HashTable()
    book = Book("Title", "Author", "ISBN-111", "Genre", 2000)
    ht.insert("ISBN-111", book)
    
    assert ht.contains("ISBN-111")
    assert not ht.contains("NONEXISTENT")


def test_hashtable_collision_handling():
    """Test hash table handles collisions with chaining."""
    ht = HashTable(size=5)  # Small size to force collisions
    
    # Insert multiple books
    for i in range(10):
        book = Book(f"Book{i}", "Author", f"ISBN-{i}", "Genre", 2000)
        ht.insert(f"ISBN-{i}", book)
    
    # All should be retrievable despite collisions
    for i in range(10):
        assert ht.search(f"ISBN-{i}") is not None


def test_hashtable_get_all_books():
    """Test retrieving all books from hash table."""
    ht = HashTable()
    books = [
        Book("Title1", "Author", "ISBN-1", "Genre", 2000),
        Book("Title2", "Author", "ISBN-2", "Genre", 2000),
        Book("Title3", "Author", "ISBN-3", "Genre", 2000),
    ]
    
    for book in books:
        ht.insert(book.isbn, book)
    
    all_books = ht.get_all_books()
    assert len(all_books) == 3


def test_hashtable_statistics():
    """Test hash table statistics calculation."""
    ht = HashTable(size=101)
    
    for i in range(10):
        book = Book(f"Book{i}", "Author", f"ISBN-{i}", "Genre", 2000)
        ht.insert(f"ISBN-{i}", book)
    
    stats = ht.get_statistics()
    assert stats['total_books'] == 10
    assert stats['table_size'] == 101
    assert stats['load_factor'] == 10/101


def test_hashtable_empty():
    """Test empty hash table."""
    ht = HashTable()
    assert ht.is_empty()
    assert len(ht) == 0


def test_hashtable_clear():
    """Test clearing hash table."""
    ht = HashTable()
    book = Book("Title", "Author", "ISBN", "Genre", 2000)
    ht.insert("ISBN", book)
    
    ht.clear()
    assert ht.is_empty()
    assert len(ht) == 0


# ============================================================================
# LIBRARY SYSTEM TESTS
# ============================================================================

def test_library_add_book():
    """Test adding a book to the library."""
    lib = LibrarySystem()
    book = lib.add_book("Title", "Author", "ISBN-123", "Genre", 2000)
    
    assert book is not None
    assert lib.get_library_size() == 1


def test_library_duplicate_isbn_exception():
    """Test that duplicate ISBN raises exception."""
    lib = LibrarySystem()
    lib.add_book("Book1", "Author1", "ISBN-DUP", "Genre", 2000)
    
    try:
        lib.add_book("Book2", "Author2", "ISBN-DUP", "Genre", 2001)
        assert False, "Should raise DuplicateISBNException"
    except DuplicateISBNException:
        pass


def test_library_search_by_isbn():
    """Test searching library by ISBN."""
    lib = LibrarySystem()
    lib.add_book("1984", "Orwell", "ISBN-984", "Dystopian", 1949)
    
    book = lib.search_by_isbn("ISBN-984")
    assert book.title == "1984"


def test_library_search_by_isbn_not_found():
    """Test ISBN search when book not found."""
    lib = LibrarySystem()
    
    try:
        lib.search_by_isbn("NONEXISTENT")
        assert False, "Should raise BookNotFoundException"
    except BookNotFoundException:
        pass


def test_library_search_by_title():
    """Test searching library by title."""
    lib = LibrarySystem()
    lib.add_book("Pride and Prejudice", "Jane Austen", "ISBN-PPP", "Romance", 1813)
    
    book = lib.search_by_title("Pride and Prejudice")
    assert book.author == "Jane Austen"


def test_library_search_by_title_not_found():
    """Test title search when book not found."""
    lib = LibrarySystem()
    
    try:
        lib.search_by_title("Nonexistent Title")
        assert False, "Should raise BookNotFoundException"
    except BookNotFoundException:
        pass


def test_library_search_by_author():
    """Test searching library by author."""
    lib = LibrarySystem()
    lib.add_book("Dune", "Frank Herbert", "ISBN-DUNE", "Science Fiction", 1965)
    lib.add_book("Foundation", "Isaac Asimov", "ISBN-FOUND", "Science Fiction", 1951)
    
    books = lib.search_by_author("Frank Herbert")
    assert len(books) == 1
    assert books[0].title == "Dune"


def test_library_search_by_author_not_found():
    """Test author search when no books found."""
    lib = LibrarySystem()
    
    # Should return empty list instead of raising exception
    results = lib.search_by_author("Unknown Author")
    assert results == [], "Should return empty list for unknown author"


def test_library_get_all_books_sorted():
    """Test getting all books sorted by title."""
    lib = LibrarySystem()
    books_to_add = [
        ("Zebra", "Author", "ISBN-Z", "Genre", 2000),
        ("Apple", "Author", "ISBN-A", "Genre", 2000),
        ("Mango", "Author", "ISBN-M", "Genre", 2000),
    ]
    
    for title, author, isbn, genre, year in books_to_add:
        lib.add_book(title, author, isbn, genre, year)
    
    sorted_books = lib.get_all_books_sorted()
    assert len(sorted_books) == 3
    assert sorted_books[0].title == "Apple"
    assert sorted_books[1].title == "Mango"
    assert sorted_books[2].title == "Zebra"


def test_library_remove_book():
    """Test removing a book from the library."""
    lib = LibrarySystem()
    lib.add_book("Title", "Author", "ISBN-REMOVE", "Genre", 2000)
    
    removed = lib.remove_book("ISBN-REMOVE")
    assert removed is not None
    assert lib.get_library_size() == 0


def test_library_remove_book_not_found():
    """Test removing non-existent book raises exception."""
    lib = LibrarySystem()
    
    try:
        lib.remove_book("NONEXISTENT")
        assert False, "Should raise BookNotFoundException"
    except BookNotFoundException:
        pass


def test_library_empty_check():
    """Test checking if library is empty."""
    lib = LibrarySystem()
    assert lib.is_empty()
    
    lib.add_book("Title", "Author", "ISBN", "Genre", 2000)
    assert not lib.is_empty()


def test_library_size():
    """Test getting library size."""
    lib = LibrarySystem()
    assert lib.get_library_size() == 0
    
    for i in range(5):
        lib.add_book(f"Book{i}", "Author", f"ISBN-{i}", "Genre", 2000)
    
    assert lib.get_library_size() == 5


def test_library_clear():
    """Test clearing entire library."""
    lib = LibrarySystem()
    
    for i in range(3):
        lib.add_book(f"Book{i}", "Author", f"ISBN-{i}", "Genre", 2000)
    
    lib.clear_library()
    assert lib.is_empty()
    assert lib.get_library_size() == 0


def test_library_statistics():
    """Test getting library statistics."""
    lib = LibrarySystem()
    
    for i in range(5):
        lib.add_book(f"Book{i}", "Author", f"ISBN-{i}", "Genre", 2000)
    
    stats = lib.get_statistics()
    assert stats['total_books'] == 5
    assert not stats['empty_library']


# ============================================================================
# EDGE CASE TESTS
# ============================================================================

def test_edge_case_single_book():
    """Test library with exactly one book."""
    lib = LibrarySystem()
    lib.add_book("Only Book", "Only Author", "ISBN-1", "Genre", 2000)
    
    assert lib.get_library_size() == 1
    assert lib.search_by_title("Only Book") is not None
    assert not lib.is_empty()


def test_edge_case_duplicate_titles():
    """Test library can have duplicate titles with different ISBNs."""
    lib = LibrarySystem()
    lib.add_book("Same Title", "Author1", "ISBN-1", "Genre", 2000)
    lib.add_book("Same Title", "Author2", "ISBN-2", "Genre", 2001)
    
    # Should be allowed (different ISBNs)
    assert lib.get_library_size() == 2


def test_edge_case_invalid_input_empty_string():
    """Test that empty string inputs are rejected."""
    lib = LibrarySystem()
    
    try:
        lib.add_book("", "Author", "ISBN", "Genre", 2000)
        assert False, "Should raise ValueError"
    except ValueError:
        pass


def test_edge_case_very_long_title():
    """Test library can handle very long book titles."""
    lib = LibrarySystem()
    long_title = "A" * 500
    lib.add_book(long_title, "Author", "ISBN-LONG", "Genre", 2000)
    
    found = lib.search_by_title(long_title)
    assert found is not None


def test_edge_case_special_characters_in_isbn():
    """Test ISBN with special characters."""
    lib = LibrarySystem()
    lib.add_book("Title", "Author", "ISBN-978-0-451-52493-5", "Genre", 2000)
    
    found = lib.search_by_isbn("ISBN-978-0-451-52493-5")
    assert found is not None


def test_edge_case_year_boundaries():
    """Test year validation boundaries."""
    lib = LibrarySystem()
    
    # Valid boundaries
    lib.add_book("Ancient", "Author", "ISBN-1000", "History", 1000)
    lib.add_book("Future", "Author", "ISBN-2100", "SciFi", 2100)
    
    assert lib.get_library_size() == 2


def test_edge_case_case_insensitive_search():
    """Test search operations are case-insensitive where appropriate."""
    lib = LibrarySystem()
    lib.add_book("The Hobbit", "J.R.R. Tolkien", "ISBN-HOBBIT", "Fantasy", 1937)
    
    # Title search should be case-insensitive
    found1 = lib.search_by_title("the hobbit")
    found2 = lib.search_by_title("THE HOBBIT")
    
    assert found1 is not None
    assert found2 is not None


# ============================================================================
# MAIN TEST EXECUTION
# ============================================================================

def main():
    """Run all tests and display results."""
    runner = TestRunner()
    
    # Print header
    print("\n" + "="*70)
    print("LIBRARY SYSTEM - COMPREHENSIVE TEST SUITE")
    print("="*70 + "\n")
    
    # Book Tests
    print("-"*70)
    print("BOOK CLASS TESTS")
    print("-"*70)
    runner.run_test("test_book_creation", test_book_creation)
    runner.run_test("test_book_invalid_title", test_book_invalid_title)
    runner.run_test("test_book_invalid_year_too_early", test_book_invalid_year_too_early)
    runner.run_test("test_book_invalid_year_too_late", test_book_invalid_year_too_late)
    runner.run_test("test_book_property_setter", test_book_property_setter)
    runner.run_test("test_book_comparison", test_book_comparison)
    runner.run_test("test_book_equality", test_book_equality)
    runner.run_test("test_book_string_representation", test_book_string_representation)
    
    # BST Tests
    print("\n" + "-"*70)
    print("BINARY SEARCH TREE TESTS")
    print("-"*70)
    runner.run_test("test_bst_insert_single", test_bst_insert_single)
    runner.run_test("test_bst_insert_multiple", test_bst_insert_multiple)
    runner.run_test("test_bst_search_found", test_bst_search_found)
    runner.run_test("test_bst_search_not_found", test_bst_search_not_found)
    runner.run_test("test_bst_search_case_insensitive", test_bst_search_case_insensitive)
    runner.run_test("test_bst_inorder_traversal", test_bst_inorder_traversal)
    runner.run_test("test_bst_search_by_author", test_bst_search_by_author)
    runner.run_test("test_bst_delete_leaf", test_bst_delete_leaf)
    runner.run_test("test_bst_delete_not_found", test_bst_delete_not_found)
    runner.run_test("test_bst_empty", test_bst_empty)
    runner.run_test("test_bst_balance", test_bst_balance)
    
    # Hash Table Tests
    print("\n" + "-"*70)
    print("HASH TABLE TESTS")
    print("-"*70)
    runner.run_test("test_hashtable_insert_new", test_hashtable_insert_new)
    runner.run_test("test_hashtable_insert_update", test_hashtable_insert_update)
    runner.run_test("test_hashtable_search_found", test_hashtable_search_found)
    runner.run_test("test_hashtable_search_not_found", test_hashtable_search_not_found)
    runner.run_test("test_hashtable_delete_found", test_hashtable_delete_found)
    runner.run_test("test_hashtable_delete_not_found", test_hashtable_delete_not_found)
    runner.run_test("test_hashtable_contains", test_hashtable_contains)
    runner.run_test("test_hashtable_collision_handling", test_hashtable_collision_handling)
    runner.run_test("test_hashtable_get_all_books", test_hashtable_get_all_books)
    runner.run_test("test_hashtable_statistics", test_hashtable_statistics)
    runner.run_test("test_hashtable_empty", test_hashtable_empty)
    runner.run_test("test_hashtable_clear", test_hashtable_clear)
    
    # Library System Tests
    print("\n" + "-"*70)
    print("LIBRARY SYSTEM TESTS")
    print("-"*70)
    runner.run_test("test_library_add_book", test_library_add_book)
    runner.run_test("test_library_duplicate_isbn_exception", test_library_duplicate_isbn_exception)
    runner.run_test("test_library_search_by_isbn", test_library_search_by_isbn)
    runner.run_test("test_library_search_by_isbn_not_found", test_library_search_by_isbn_not_found)
    runner.run_test("test_library_search_by_title", test_library_search_by_title)
    runner.run_test("test_library_search_by_title_not_found", test_library_search_by_title_not_found)
    runner.run_test("test_library_search_by_author", test_library_search_by_author)
    runner.run_test("test_library_search_by_author_not_found", test_library_search_by_author_not_found)
    runner.run_test("test_library_get_all_books_sorted", test_library_get_all_books_sorted)
    runner.run_test("test_library_remove_book", test_library_remove_book)
    runner.run_test("test_library_remove_book_not_found", test_library_remove_book_not_found)
    runner.run_test("test_library_empty_check", test_library_empty_check)
    runner.run_test("test_library_size", test_library_size)
    runner.run_test("test_library_clear", test_library_clear)
    runner.run_test("test_library_statistics", test_library_statistics)
    
    # Edge Case Tests
    print("\n" + "-"*70)
    print("EDGE CASE TESTS")
    print("-"*70)
    runner.run_test("test_edge_case_single_book", test_edge_case_single_book)
    runner.run_test("test_edge_case_duplicate_titles", test_edge_case_duplicate_titles)
    runner.run_test("test_edge_case_invalid_input_empty_string", test_edge_case_invalid_input_empty_string)
    runner.run_test("test_edge_case_very_long_title", test_edge_case_very_long_title)
    runner.run_test("test_edge_case_special_characters_in_isbn", test_edge_case_special_characters_in_isbn)
    runner.run_test("test_edge_case_year_boundaries", test_edge_case_year_boundaries)
    runner.run_test("test_edge_case_case_insensitive_search", test_edge_case_case_insensitive_search)
    
    # Print summary
    runner.print_summary()
    
    # Exit with appropriate code
    sys.exit(0 if runner.failed_tests == 0 else 1)


if __name__ == "__main__":
    main()
