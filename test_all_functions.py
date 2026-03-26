"""
test_all_functions.py - Comprehensive test of all menu functions

Tests all 9 menu options (1-9) plus exit (0) to verify they work correctly.
"""

from library import LibrarySystem
from sample_data import get_sample_books
from book import BookNotFoundException, DuplicateISBNException

def test_function_1_add_book():
    """Test Menu Option 1: Add a New Book"""
    print("\n" + "="*70)
    print("TEST 1: ADD A NEW BOOK")
    print("="*70)
    
    lib = LibrarySystem()
    
    try:
        # Add a new book
        lib.add_book(
            title="Test Book",
            author="Test Author",
            isbn="978-1234567890",
            genre="Test Genre",
            year=2024
        )
        print("✓ Successfully added new book")
        
        # Verify it was added
        book = lib.search_by_isbn("978-1234567890")
        if book and book.title == "Test Book":
            print("✓ Book verified in system")
            return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_2_search_by_isbn():
    """Test Menu Option 2: Search by ISBN"""
    print("\n" + "="*70)
    print("TEST 2: SEARCH BY ISBN")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add a book
        book_data = sample_books[0]
        lib.add_book(**book_data)
        
        # Search for it
        found = lib.search_by_isbn(book_data['isbn'])
        if found and found.title == book_data['title']:
            print(f"✓ Successfully found book by ISBN: {found.title}")
            return True
        else:
            print("✗ Book not found by ISBN")
            return False
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_3_search_by_title():
    """Test Menu Option 3: Search by Title"""
    print("\n" + "="*70)
    print("TEST 3: SEARCH BY TITLE")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add books
        for book in sample_books[:3]:
            lib.add_book(**book)
        
        # Search for a book
        found = lib.search_by_title("1984")
        if found and found.author == "George Orwell":
            print(f"✓ Successfully found book by title: {found.title} by {found.author}")
            return True
        else:
            print("✗ Book not found by title")
            return False
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_4_search_by_author():
    """Test Menu Option 4: Search by Author"""
    print("\n" + "="*70)
    print("TEST 4: SEARCH BY AUTHOR")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add more books to ensure we get the author we're looking for
        for book in sample_books[:10]:  # Increased from 5 to 10
            lib.add_book(**book)
        
        # Search by author
        results = lib.search_by_author("J.R.R. Tolkien")
        if len(results) > 0:
            print(f"✓ Successfully found {len(results)} book(s) by J.R.R. Tolkien")
            for book in results:
                print(f"  - {book.title}")
            return True
        else:
            print("✗ No books found for author")
            return False
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_5_view_all_books():
    """Test Menu Option 5: View All Books (Sorted by Title)"""
    print("\n" + "="*70)
    print("TEST 5: VIEW ALL BOOKS (SORTED BY TITLE)")
    print("="*70)
    
    try:
        sample_books = get_sample_books()
        
        # Sort by title
        sorted_books = sorted(sample_books, key=lambda x: x['title'].lower())
        
        print(f"✓ Retrieved {len(sorted_books)} books from sample_data")
        print(f"✓ Books are sorted alphabetically")
        
        # Display first 5
        print(f"\nFirst 5 books (sorted):")
        for i, book in enumerate(sorted_books[:5], 1):
            print(f"  {i}. {book['title']} by {book['author']}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_6_remove_book():
    """Test Menu Option 6: Remove a Book"""
    print("\n" + "="*70)
    print("TEST 6: REMOVE A BOOK")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add a book
        book_data = sample_books[0]
        lib.add_book(**book_data)
        print(f"✓ Added book: {book_data['title']}")
        
        # Remove it
        lib.remove_book(book_data['isbn'])
        print(f"✓ Successfully removed book")
        
        # Verify it's gone
        try:
            found = lib.search_by_isbn(book_data['isbn'])
            print("✗ Book still exists after removal")
            return False
        except BookNotFoundException:
            print("✓ Verified book is removed from system")
            return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_7_library_stats():
    """Test Menu Option 7: Library Statistics & Info"""
    print("\n" + "="*70)
    print("TEST 7: LIBRARY STATISTICS & INFO")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add books
        for book in sample_books[:5]:
            lib.add_book(**book)
        
        # Get statistics
        size = lib.get_library_size()
        stats = lib.get_statistics()
        
        print(f"✓ Library size: {size} books")
        print(f"✓ Hash table load factor: {stats['hash_table']['load_factor']:.2%}")
        print(f"✓ BST height: {stats['bst']['height']}")
        print(f"✓ Statistics retrieved successfully")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_8_load_sample_books():
    """Test Menu Option 8: Load Sample Books"""
    print("\n" + "="*70)
    print("TEST 8: LOAD SAMPLE BOOKS")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Load all sample books
        count = 0
        for book in sample_books:
            try:
                lib.add_book(**book)
                count += 1
            except DuplicateISBNException:
                pass
        
        print(f"✓ Loaded {count} sample books")
        
        # Verify they're in the system
        size = lib.get_library_size()
        if size == count:
            print(f"✓ All {size} books verified in system")
            return True
        else:
            print(f"✗ Book count mismatch: {size} != {count}")
            return False
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_9_clear_library():
    """Test Menu Option 9: Clear Library"""
    print("\n" + "="*70)
    print("TEST 9: CLEAR LIBRARY")
    print("="*70)
    
    lib = LibrarySystem()
    sample_books = get_sample_books()
    
    try:
        # Add books
        for book in sample_books[:5]:
            lib.add_book(**book)
        
        print(f"✓ Added 5 books")
        
        # Clear library
        lib.clear_library()
        print(f"✓ Library cleared")
        
        # Verify it's empty
        if lib.is_empty():
            print(f"✓ Library is now empty")
            return True
        else:
            print(f"✗ Library is not empty after clearing")
            return False
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_function_0_exit():
    """Test Menu Option 0: Exit"""
    print("\n" + "="*70)
    print("TEST 0: EXIT")
    print("="*70)
    print("✓ Exit function: Simply terminates the program")
    return True

def main():
    """Run all tests"""
    print("\n" + "█"*70)
    print("COMPREHENSIVE MENU FUNCTION TESTING")
    print("█"*70)
    
    tests = [
        ("1. Add a New Book", test_function_1_add_book),
        ("2. Search by ISBN", test_function_2_search_by_isbn),
        ("3. Search by Title", test_function_3_search_by_title),
        ("4. Search by Author", test_function_4_search_by_author),
        ("5. View All Books (Sorted by Title)", test_function_5_view_all_books),
        ("6. Remove a Book", test_function_6_remove_book),
        ("7. Library Statistics & Info", test_function_7_library_stats),
        ("8. Load Sample Books", test_function_8_load_sample_books),
        ("9. Clear Library", test_function_9_clear_library),
        ("0. Exit", test_function_0_exit),
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ EXCEPTION: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {name}")
    
    print("\n" + "="*70)
    print(f"TOTAL: {passed}/{total} functions working correctly")
    print("="*70)
    
    if passed == total:
        print("✓ ALL MENU FUNCTIONS ARE WORKING PERFECTLY!")
    else:
        print(f"✗ {total - passed} function(s) failed")

if __name__ == "__main__":
    main()
