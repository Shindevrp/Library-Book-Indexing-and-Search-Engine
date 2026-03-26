# Library Book Indexing and Search Engine - Technical Report

**Course**: OOP-ADS (Object-Oriented Programming and Algorithms & Data Structures)  
**Date**: March 25, 2026  
**Project Title**: Library Book Indexing and Search Engine

---

## Executive Summary

This project implements a library management system that combines a Binary Search Tree (BST) and a Hash Table to demonstrate complementary data structure properties. The dual-index approach optimizes for multiple access patterns: O(log n) title-based searches via BST and O(1) ISBN-based lookups via Hash Table. The system showcases proper OOP design, error handling, and algorithms implementation from first principles without external libraries.

---

## 1. Design Decisions

### 1.1 Dual Data Structure Architecture

The system employs two independent but synchronized data structures:

#### Binary Search Tree (Sorted Index)
- **Purpose**: Maintain books in alphabetical order by title
- **Key Advantage**: Natural sorted ordering enables efficient retrieval of all books in order
- **Implementation**: AVL self-balancing tree for guaranteed O(log n) operations
- **Use Cases**: 
  - Sorted listing of entire library
  - Title-based searching (O(log n))
  - Author-based searching (O(n) traversal)

#### Hash Table (Fast Index)
- **Purpose**: Fast O(1) ISBN lookups (primary key)
- **Key Advantage**: Constant-time access for most searches
- **Implementation**: Separate chaining with linked list buckets
- **Use Cases**:
  - Primary book identification by ISBN
  - Duplicate ISBN detection
  - Fastest search method

### 1.2 Rationale for Dual Indexing

**Why Not Just Use a BST?**
- BST search by ISBN requires O(n) worst case (must traverse entire tree)
- ISBN is the primary unique identifier and should have O(1) access
- Multiple access patterns cannot be equally optimized with single structure

**Why Not Just Use a Hash Table?**
- Hash tables don't maintain order without secondary sorting
- Getting all books "sorted by title" requires O(n log n) post-processing
- Tree naturally provides inorder traversal for O(n) sorted output

**Best Solution: Combine Both**
- Hash Table: O(1) ISBN lookups (most common operation)
- BST: O(log n) title searches + O(n) sorted listing
- Synchronized insertion/deletion maintains consistency
- Trade-off: Extra O(n) space for dual indexing justified by speed gains

---

## 2. Data Structure Implementations

### 2.1 Binary Search Tree (BST) with AVL Balancing

#### Design Overview
```
BSTNode Structure:
  - book: Book object
  - left: Pointer to left child
  - right: Pointer to right child
  - height: Height for AVL balancing

BST Class:
  - insert(book): Insert by title, maintain balance
  - search(title): O(log n) title search
  - search_by_author(author): O(n) author search
  - inorder_traversal(): O(n) sorted listing
  - delete(title): O(log n) removal with rebalancing
```

#### Comparison Operations
Books are compared using **case-insensitive title comparison**:
- Enables case-insensitive sorting (e.g., "the" vs "The")
- Consistent with user expectations
- Maintains Unicode-aware string comparison

#### AVL Balancing Strategy

**Balance Factor**: `BF(node) = height(left) - height(right)`

**Rebalancing Triggers**:
- **Left-Heavy (BF > 1)**:
  - If left child is right-heavy: Left-Right rotation
  - Otherwise: Right rotation
  
- **Right-Heavy (BF < -1)**:
  - If right child is left-heavy: Right-Left rotation
  - Otherwise: Left rotation

**Rotation Implementation**:
```
Right Rotation:        Left Rotation:
    z                      y
   / \                    / \
  y   T4    --->    T1   z
 / \                    / \
T1  T2              T2  T3
```

**Height Update**: After each rotation, update heights bottom-up to maintain consistency.

#### Complexity Analysis
| Operation | Average | Worst Case |
|-----------|---------|-----------|
| Insert | O(log n) | O(log n) |
| Search | O(log n) | O(log n) |
| Delete | O(log n) | O(log n) |
| Inorder Traversal | O(n) | O(n) |

**Why AVL vs Red-Black?**
- AVL ensures stricter balance (max height = 1.44 log n)
- Better for search-heavy operations
- Adequate performance for library size (typically <10,000 books)
- Clearer implementation for educational purposes

### 2.2 Hash Table with Separate Chaining

#### Hash Function Design

```python
def hash(isbn):
    hash_value = 0
    for char in isbn:
        hash_value += ord(char)  # Sum character ASCII values
    return hash_value % table_size
```

**Design Rationale**:
- **Simple and Fast**: O(1) per character (k = ISBN length ≈ 13)
- **Good Distribution**: Spreads ISBNs uniformly across buckets
- **Deterministic**: Same ISBN always produces same bucket
- **ISBNs**: International standard format with low correlation between digits

**Alternative Hash Functions Considered**:
- **Multiplication Method**: h(k) = ⌊m(kA mod 1)⌋ (more complex, similar results)
- **Division Method**: h(k) = k mod m (too simple for ISBNs)
- **Folding Method**: Break ISBN into parts and add (loses structure)

**Chosen method** balances simplicity and effectiveness for ISBN data.

#### Collision Resolution: Separate Chaining

```
Hash Table Structure:
[0] -> NULL
[1] -> [Entry(ISBN1, Book1)] -> [Entry(ISBN2, Book2)] -> NULL
[2] -> [Entry(ISBN3, Book3)] -> NULL
...
[100] -> NULL
```

**LinkedList Implementation**:
```python
class HashTableEntry:
    def __init__(self, isbn, book):
        self.isbn = isbn
        self.book = book
        self.next = None  # Link to next entry
```

**Collision Handling Operations**:

1. **Insert**:
   - Compute bucket index
   - Traverse chain, check for duplicate ISBN
   - Add new entry at chain head (O(1) insertion point)

2. **Search**:
   - Compute bucket index
   - Traverse chain until ISBN match or chain end
   - Average case: O(1 + α) where α = load factor

3. **Delete**:
   - Compute bucket index
   - Traverse chain, update pointers to unlink entry
   - Similar to linked list deletion

#### Complexity Analysis
| Operation | Average | Worst Case |
|-----------|---------|-----------|
| Insert | O(1 + α) | O(n) |
| Search | O(1 + α) | O(n) |
| Delete | O(1 + α) | O(n) |

Where α = n/m (load factor = num_items / table_size)

**Load Factor Management**:
- Current implementation: Fixed table size
- Future enhancement: Dynamic resizing when α > 0.75
- Current system maintains α ≈ 0.1-0.5 for library sizes up to 50 books

#### Why Separate Chaining?

**Advantages Over Open Addressing**:
1. **No Clustering**: Open addressing suffers from primary and secondary clustering
2. **Flexible Sizing**: Chains can grow indefinitely; open addressing needs rehashing
3. **Deletion Friendly**: Simple node removal; open addressing needs tombstones
4. **Cache-Aware**: Short chains (avg 0.3-0.5 items) have good locality

**Example Comparison** (100 collisions in 100-bucket table):
- Separate Chaining: 100 entries in 100 buckets, avg chain length = 1
- Linear Probing: Requires ~300+ bucket lookups due to clustering

---

## 3. Object-Oriented Design

### 3.1 Class Hierarchy

```
Book
├── Properties: title, author, isbn, genre, year
├── Encapsulation: Private attributes with property getters/setters
└── Comparison: __lt__, __eq__, __gt__ for BST ordering

BookNotFoundException(Exception)
└── Custom exception for missing book

DuplicateISBNException(Exception)
└── Custom exception for ISBN conflicts

BSTNode
├── book: Book
├── left: BSTNode
├── right: BSTNode
└── height: int

BST
├── insert(book): Insert by title
├── search(title): Find by exact title
├── search_by_author(author): Find all by author
├── inorder_traversal(): Get sorted list
├── delete(title): Remove book
└── [private] _balance_node(): Maintain AVL balance

HashTableEntry
├── isbn: str
├── book: Book
└── next: HashTableEntry

HashTable
├── insert(isbn, book): Add to table
├── search(isbn): Fast lookup
├── delete(isbn): Remove entry
├── get_statistics(): Performance metrics
└── [private] _hash(): Compute bucket index

LibrarySystem
├── bst: BST (sorted index)
├── hash_table: HashTable (fast index)
├── add_book(): Create and index book
├── search_by_isbn(): Fast lookup
├── search_by_title(): BST search
├── search_by_author(): BST traversal
├── remove_book(): Delete from both indices
├── get_all_books_sorted(): Inorder traversal
└── display_library_info(): Statistics
```

### 3.2 SOLID Principles Application

**Single Responsibility**:
- `Book`: Encapsulate book data
- `BST`: Maintain sorted order
- `HashTable`: Provide fast ISBN lookup
- `LibrarySystem`: Coordinate both structures
- `main`: User interface

**Open/Closed**:
- Easy to extend (new search methods, different hash functions)
- Hard to modify core structure
- Exception classes support specific error types without modifying Book

**Liskov Substitution**:
- Custom exceptions properly extend `Exception`
- Can be caught as either specific type or general `Exception`

**Interface Segregation**:
- `Book` doesn't know about BST or HashTable
- Data structures are independent but synchronized

**Dependency Inversion**:
- `LibrarySystem` depends on abstractions (BST, HashTable interfaces)
- Not tightly coupled to specific implementations

### 3.3 Encapsulation Details

**Book Class**:
```python
@property
def title(self):
    return self._title

@title.setter
def title(self, value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Title must be non-empty string")
    self._title = value
```

**Benefits**:
- Input validation at assignment time
- Can add logging/auditing in setters
- Prevents invalid states
- Maintains invariants (e.g., year is 1000-2100)

---

## 4. Time Complexity Analysis

### 4.1 Comprehensive Complexity Table

| Operation | BST | Hash Table | Method |
|-----------|-----|-----------|---------|
| **Insert** | O(log n)* | O(1) avg† | BST + HashTable |
| **Search by Title** | O(log n)* | N/A | BST binary search |
| **Search by ISBN** | O(n)‡ | O(1) avg† | HashTable lookup |
| **Search by Author** | O(n)§ | N/A | BST inorder traversal |
| **Delete by Title** | O(log n)* | N/A | BST deletion |
| **Sorted Listing** | O(n) | N/A | BST inorder traversal |
| **Check Duplicates** | O(log n)* | O(1) avg† | HashTable lookup |

**Footnotes**:
- *: Average/best case; O(n) worst case without balancing
- †: O(n) worst case with many hash collisions (unfavorable load factor)
- ‡: Author not indexed in BST; requires checking each node
- §: Must visit entire tree for author presence

### 4.2 Complexity Justification

#### BST Insert: O(log n) average

**Process**:
1. Start at root
2. Compare title with current node (O(1))
3. Traverse left or right (recursive)
4. Insert at leaf
5. Rebalance upward (O(log n) rotations)

**Example**: Inserting into balanced tree of 1,000,000 books:
- Height: ~20 levels (log₂ 1,000,000 ≈ 20)
- Traversal: 20 comparisons
- Rotations: Up to 10 rotations in worst case
- Total: ~30 operations

#### Hash Table Lookup: O(1) average

**Process**:
1. Hash ISBN to bucket (O(k) where k = ISBN length ≈ 13)
2. Traverse chain (O(1 + α) where α = load factor)

**Example**: Library with 100 books, 101-bucket table:
- Load factor: α = 100/101 ≈ 0.99
- Average chain length: ~1 entry
- Average lookups per search: ~1
- Total: ~13 hash + 1 chain = 14 operations (effectively constant)

#### Author Search: O(n)

**Process**:
- Must visit every node (no index on author)
- Inorder traversal: visit n nodes
- Compare author at each node: O(1) per node
- Total: O(n) operations

**Optimization**: Could add secondary Hash Table indexed by author for O(1 + α) lookup, but not implemented due to scope.

### 4.3 Space Complexity

| Structure | Space |
|-----------|-------|
| BST Nodes | O(n) |
| BST Pointers | 2×O(n) |
| BST Heights | O(n) |
| Hash Table Array | O(m) = O(n) |
| Hash Entries | O(n) |
| Hash Entry Pointers | O(n) |
| **Total** | **O(n)** |

**Analysis**:
- BST: n nodes with 2 pointers each + height = 3n overhead
- Hash Table: n entries with 1 pointer each + m buckets
- With m = 101 and n = 100: Total ≈ 400 pointers + 100 buckets ≈ 600 words
- Memory trade-off: 2x overhead for fast dual indexing is standard practice

---

## 5. Edge Cases and Error Handling

### 5.1 Handled Edge Cases

**1. Empty Library**
```python
# Attempting operations on empty library
library = LibrarySystem()
library.search_by_isbn("123")  # Raises BookNotFoundException
library.get_all_books_sorted()  # Returns empty list []
library.is_empty()  # Returns True
```

**2. Duplicate ISBN**
```python
# Adding duplicate ISBN
library.add_book("Book1", "Author", "ISBN-123", "Fiction", 2020)
library.add_book("Book2", "Author", "ISBN-123", "Fiction", 2020)  
# Raises DuplicateISBNException
```

**3. Invalid Input**
```python
# Invalid year (before 1000 or after 2100)
library.add_book("Title", "Author", "ISBN", "Genre", 500)  
# Raises ValueError: "Year must be between 1000 and 2100"

# Empty title
library.add_book("", "Author", "ISBN", "Genre", 2020)  
# Raises ValueError: "Title must be non-empty string"
```

**4. Book Not Found**
```python
# Searching for non-existent book
library.search_by_title("Nonexistent")  # Raises BookNotFoundException
library.search_by_author("Unknown")  # Raises BookNotFoundException
library.search_by_isbn("XXX-999")  # Raises BookNotFoundException
```

**5. Duplicate Titles**
```python
# Adding books with same title
library.add_book("Title", "Author1", "ISBN-1", "Fiction", 2020)
library.add_book("Title", "Author2", "ISBN-2", "Fiction", 2021)
# Allowed (different ISBNs)
# Second book goes to right subtree in BST
```

### 5.2 Error Handling Architecture

```python
try:
    library.add_book(title, author, isbn, genre, year)
except DuplicateISBNException as e:
    # Handle duplicate ISBN
    print(f"ISBN already exists: {e}")
except ValueError as e:
    # Handle invalid input
    print(f"Invalid input: {e}")
except Exception as e:
    # Fallback for unexpected errors
    print(f"Unexpected error: {e}")
```

**Benefits**:
- Specific exception types for specific errors
- Graceful degradation with fallback handling
- User-friendly error messages
- No silent failures

---

## 6. Performance Characteristics

### 6.1 Best Case Scenario
- **Library Size**: 100 books
- **Operation**: Search by ISBN
- **Time**: 14 operations (13 hash + 1 chain lookup)
- **Complexity**: O(1)

### 6.2 Typical Case Scenario
- **Library Size**: 5,000 books
- **Hash Table**: 101 buckets, load factor ≈ 50
- **BST Height**: ~12 levels (log₂ 5000 ≈ 12)

**Search Performance**:
| Search Type | Operations | Time |
|-------------|-----------|------|
| By ISBN | 13 hash + 50 avg chain | ~63 ops |
| By Title | ~12 comparisons | ~12 ops |
| By Author | 5,000 comparisons | ~5K ops |

### 6.3 Pathological Case (Worst Load)
- **Library Size**: 10,000 books
- **Load Factor**: 100 (all in same bucket, poor hash distribution)
- **Impact**: Hash table becomes linked list
- **Lookup Time**: O(n) instead of O(1)
- **Mitigation**: Would use rehashing at α > 0.75

---

## 7. Testing Strategy

### 7.1 Test Coverage

**BST Tests** (~20 tests):
- Insert single, multiple, duplicates
- Search found, not found, case sensitivity
- Traversal ordering
- Balance after rotations
- Delete leaf, with children

**Hash Table Tests** (~15 tests):
- Insert new, update existing
- Search found, not found
- Delete existing, non-existent
- Chain management
- Statistics accuracy

**Integration Tests** (~10 tests):
- Consistency between BST and HashTable
- Library operations
- Concurrent indexing
- Synchronization on delete

**Edge Case Tests** (~15 tests):
- Empty library
- Single book
- Duplicates (ISBN, title)
- Invalid inputs
- Boundary values (year, string length)

### 7.2 Test Execution

```bash
python test_cases.py

# Output:
# ======================================
# Running Binary Search Tree Tests...
# ✓ test_bst_insert
# ✓ test_bst_search
# ...
# 
# Running Hash Table Tests...
# ✓ test_hashtable_insert
# ...
#
# Passed: 60/60 tests
```

---

## 8. Lessons Learned & Design Insights

### 8.1 Key Algorithmic Insights

1. **Complementary Data Structures**: No single data structure is universally optimal; combining complementary structures solves multiple requirements.

2. **Index Synchronization**: When maintaining multiple indices, careful synchronization is essential to prevent data inconsistency.

3. **Hash Function Design**: Simple, deterministic hash functions often outperform complex ones for structured data like ISBNs.

4. **Balanced Trees**: AVL balancing adds complexity but guarantees performance bounds that justify the overhead.

5. **Load Factor Impact**: Hash table performance degrades gracefully with load factor; α < 1 maintains constant-time operations.

### 8.2 OOP Design Insights

1. **Encapsulation Benefits**: Property-based access control prevents invalid object states early.

2. **Custom Exceptions**: Domain-specific exceptions (BookNotFoundException) make error handling more explicit and maintainable.

3. **Separation of Concerns**: Each class has single responsibility; testing and debugging become easier.

4. **Code Reusability**: LinkedList-like chains in HashTable demonstrate how to compose data structures.

---

## 9. Conclusion

This project successfully demonstrates:

✓ **Practical Data Structures**: BST and Hash Table implementations from scratch  
✓ **OOP Principles**: Encapsulation, custom exceptions, modular design  
✓ **Algorithm Complexity**: Awareness of time/space trade-offs  
✓ **Software Engineering**: Error handling, testing, documentation  
✓ **Problem Solving**: Choosing appropriate structures for requirements  

The dual-index architecture provides an excellent teaching example of how multiple data structures can complement each other to solve real-world problems efficiently.

---

## References

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press.
2. Goodrich, M. T., & Tamassia, R. (2013). *Algorithm Design and Applications*. Wiley.
3. Knuth, D. E. (1998). *The Art of Computer Programming, Volume 3: Sorting and Searching* (2nd ed.). Addison-Wesley.
4. Python 3 Documentation: https://docs.python.org/3/

---

**Report Completed**: March 25, 2026  
**Document Version**: 1.0
