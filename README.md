# Library Book Indexing and Search Engine

## Project Overview

This project implements a **Library Book Management System** that demonstrates practical application of fundamental data structures and Object-Oriented Programming (OOP) principles. The system provides an efficient and user-friendly console-based interface for managing a library collection with fast search and retrieval capabilities.

## Project Objective

The primary objective is to build a library management system that:
- Efficiently stores and organizes books using dual data structures
- Provides multiple search methods (by ISBN, title, and author)
- Maintains sorted listings by title
- Demonstrates the complementary strengths of different data structures
- Implements proper error handling and edge case management
- Follows solid OOP design principles with modular, maintainable code

## Topics Covered

### Data Structures
1. **Binary Search Tree (BST)** with AVL self-balancing
   - Stores books sorted by title
   - Enables O(log n) title-based searches
   - Provides O(n) inorder traversal for sorted listings
   - Automatically balances itself for consistent performance

2. **Hash Table** with separate chaining collision resolution
   - Indexed by ISBN for O(1) average-case lookup
   - Implements chaining using linked lists for collision handling
   - Provides O(1) average-case insertion and deletion
   - Includes load factor and statistics tracking

### Object-Oriented Programming
- **Encapsulation**: Book class encapsulates data with property getters/setters
- **Inheritance**: Custom exception classes extend built-in Exception
- **Single Responsibility**: Each class has a clear, focused purpose
- **Modularity**: Code split into logical, reusable modules

### Algorithms
- AVL tree balancing (rotations, height management)
- Hash function design for ISBN-based distribution
- Collision resolution via separate chaining
- Inorder tree traversal for sorted output

## Project Structure

```
Library Book Indexing and Search Engine/
├── book.py              # Book class and custom exceptions
├── bst.py               # Binary Search Tree implementation
├── hash_table.py        # Hash Table with chaining
├── library.py           # LibrarySystem controller
├── main.py              # Console menu interface
├── sample_data.py       # Sample books for demonstration
├── test_cases.py        # Unit and integration tests
├── README.md            # Project documentation (this file)
└── report.md            # Technical design report
```

### File Descriptions

| File | Purpose |
|------|---------|
| `book.py` | Defines `Book` class with encapsulation and custom exceptions (`BookNotFoundException`, `DuplicateISBNException`) |
| `bst.py` | Implements AVL-balanced Binary Search Tree for sorted title-based storage and retrieval |
| `hash_table.py` | Implements Hash Table with separate chaining for fast ISBN-based lookups |
| `library.py` | Main `LibrarySystem` controller integrating BST and HashTable for unified operations |
| `main.py` | Interactive console interface with menu-driven user interaction |
| `sample_data.py` | Pre-built collection of 12 diverse sample books for testing |
| `test_cases.py` | Comprehensive unit tests and edge case validation |

## How to Run

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (pure Python implementation)

### Running the Application

1. **Navigate to the project directory:**
   ```bash
   cd "Library Book Indexing and Search Engine"
   ```

2. **Run the main program:**
   ```bash
   python main.py
   ```

3. **Follow the on-screen menu:**
   - Select options 1-9 to perform various operations
   - Load sample books (option 8) to quickly populate the library
   - Use search functions to find books by ISBN, title, or author
   - View statistics (option 7) to see data structure performance metrics

### Running Tests

1. **Execute the test suite:**
   ```bash
   python test_cases.py
   ```

2. **Test categories:**
   - BST operations (insert, search, traversal, balance)
   - Hash Table operations (insert, search, delete, collision handling)
   - Edge cases (empty library, duplicates, not found)
   - Integration tests (dual structure consistency)

## Usage Examples

### Adding a Book
```
Menu Option: 1 (Add a New Book)
Title: The Hobbit
Author: J.R.R. Tolkien
ISBN: 978-0547928227
Genre: Fantasy
Year: 1937
```

### Searching by ISBN
```
Menu Option: 2 (Search by ISBN)
ISBN: 978-0451524935
Result: Displays "1984" by George Orwell
```

### Searching by Title
```
Menu Option: 3 (Search by Title)
Title: Pride and Prejudice
Result: Displays Jane Austen's classic romance novel
```

### Viewing All Books
```
Menu Option: 5 (View All Books - Sorted by Title)
Result: Displays all books alphabetically sorted by title
```

## Key Features

### 1. Dual Data Structure Architecture
- **BST for Sorted Access**: Enables efficient alphabetical listing and title searches
- **Hash Table for Fast Lookup**: Provides constant-time ISBN searches
- **Consistency Assurance**: Both structures stay synchronized for data integrity

### 2. Comprehensive Search Capabilities
- **By ISBN**: O(1) average via Hash Table (fastest)
- **By Title**: O(log n) via BST binary search
- **By Author**: O(n) via BST traversal (requires checking all nodes)

### 3. Error Handling
- `BookNotFoundException`: Raised when a book is not found
- `DuplicateISBNException`: Raised when adding a book with existing ISBN
- Input validation for all user inputs
- Graceful error messages

### 4. Performance Metrics
- Load factor monitoring for Hash Table
- Chain length statistics for collision distribution
- Tree height tracking for BST balance
- Total size tracking for both structures

### 5. Interactive Console Interface
- User-friendly menu-driven navigation
- Clear formatting and output organization
- Comprehensive library statistics display
- Sample data preloading for quick testing

## Design Decisions

### Why Two Data Structures?

1. **BST (Title Index)**
   - Provides natural alphabetical ordering
   - Enables efficient sorted listing (O(n))
   - Self-balancing AVL prevents performance degradation
   - Ideal for range queries and ordered traversal

2. **Hash Table (ISBN Index)**
   - O(1) average-case lookup by ISBN
   - Primary search key (ISBNs are unique)
   - Fast insertion and deletion
   - Separate chaining handles collisions gracefully

### Collision Handling Strategy

**Separate Chaining via Linked Lists:**
- Simple to implement and understand
- No clustering issues like open addressing
- Supports dynamic resizing by bucket count
- Good cache locality for short chains

### AVL Balancing Rationale

- Maintains O(log n) operations even in worst case
- Automatic rotations keep tree height minimal
- Four rotation cases handle all imbalance scenarios
- Negligible overhead compared to unbalanced tree degradation

## Time Complexity Analysis

| Operation | BST | Hash Table |
|-----------|-----|-----------|
| Insert Book | O(log n) avg, O(n) worst | O(1) avg, O(n) worst* |
| Search by Title | O(log n) avg, O(n) worst | N/A |
| Search by ISBN | O(n) worst-case** | O(1) avg, O(n) worst* |
| Search by Author | O(n) | N/A |
| Sorted Listing | O(n) | N/A |
| Delete | O(log n) avg, O(n) worst | O(1) avg, O(n) worst* |

*Worst case occurs during hash collisions when all items hash to same bucket  
**Must traverse entire tree as author is not indexed in BST

## Space Complexity

- **BST**: O(n) for storing n books
- **Hash Table**: O(n) for storing n books plus hash table array
- **Total**: O(n) additional space for dual indexing
- Trade-off: Extra space (2x nodes) for improved search performance

## Team Members

- **Project Lead**: [Student Name 1]
- **Data Structures**: [Student Name 2]
- **OOP Design**: [Student Name 3]
- **Testing & Documentation**: [Student Name 4]

*Note: Add actual team member names during course submission*

## Course Information

- **Course**: OOP-ADS (Object-Oriented Programming and Algorithms & Data Structures)
- **Semester**: [Current Semester]
- **Institution**: [Your Institution]
- **Submission Date**: March 25, 2026

## Grading Rubric

This project is evaluated on (200 total marks):

1. **Correct Data Structure Implementation** (50 marks)
   - BST insert, search, traversal correctness
   - Hash Table insert, search, delete functionality
   - Collision handling and chain management

2. **OOP Design & Modularity** (40 marks)
   - Proper encapsulation and property access
   - Clean class hierarchies and responsibilities
   - Code organization and reusability

3. **Functionality & Features** (50 marks)
   - All required operations working correctly
   - Edge case handling
   - Error management and user feedback

4. **Documentation & Testing** (30 marks)
   - Clear README with examples
   - Comprehensive test suite
   - Code comments and docstrings

5. **Performance & Efficiency** (30 marks)
   - Time complexity awareness
   - Appropriate data structure selection
   - Optimized implementations

## Additional Notes

- All data structures are implemented from scratch (no built-in trees or hash maps)
- The system is fully console-based with no GUI dependencies
- Comprehensive error handling ensures robust operation
- Code follows PEP 8 style guidelines for Python
- Extensive documentation helps future modifications

## Future Enhancements

Potential improvements for future versions:

1. **Red-Black Tree**: More efficient balancing than AVL
2. **Dynamic Hash Table Resizing**: Rehash when load factor exceeds threshold
3. **Database Integration**: Persist library data to a file or database
4. **GUI Interface**: Graphical user interface using tkinter or PyQt
5. **Advanced Queries**: Range searches, wildcard matching, metadata indexing
6. **Performance Benchmarking**: Built-in timing and profiling tools

## References

- Cormen, Leiserson, Rivest, Stein. "Introduction to Algorithms" (3rd Edition)
- Goodrich, Tamassia. "Data Structures and Algorithms in Python"
- Python Official Documentation: https://docs.python.org/3/

---

**Last Updated**: March 25, 2026  
**Version**: 1.0  
**Status**: Complete and tested
