"""
bst.py - Binary Search Tree implementation for sorting books by title

Implements a self-balancing Binary Search Tree (AVL-like) to efficiently
store and retrieve books sorted by title with O(log n) average operations.
"""

from book import Book


class BSTNode:
    """
    Represents a node in the Binary Search Tree.
    
    Attributes:
        book (Book): The book object stored in this node
        left (BSTNode): Pointer to the left child node
        right (BSTNode): Pointer to the right child node
        height (int): Height of the node for AVL balancing
    """
    
    def __init__(self, book):
        """
        Initialize a BST node with a book.
        
        Args:
            book (Book): The book to store in this node
        """
        self.book = book
        self.left = None
        self.right = None
        self.height = 1  # Height for AVL balancing


class BST:
    """
    Binary Search Tree implementation for storing books sorted by title.
    
    Supports insert, search, inorder traversal (for sorted listing),
    and uses AVL self-balancing to maintain O(log n) operations.
    
    Operations:
        - Insert: O(log n) average, O(n) worst case (before balancing)
        - Search: O(log n) average
        - Inorder traversal: O(n) to get all books sorted by title
    """
    
    def __init__(self):
        """Initialize an empty BST."""
        self.root = None
    
    def insert(self, book):
        """
        Insert a book into the BST by title (alphabetically).
        Handles duplicate titles by allowing them in the right subtree.
        
        Args:
            book (Book): The book to insert
            
        Returns:
            bool: True if insertion was successful, False if duplicate
        """
        if self.root is None:
            self.root = BSTNode(book)
            return True
        
        success, self.root = self._insert_recursive(self.root, book)
        return success
    
    def _insert_recursive(self, node, book):
        """
        Recursively insert a book into the BST and rebalance if needed.
        
        Args:
            node (BSTNode): Current node in the traversal
            book (Book): The book to insert
            
        Returns:
            tuple: (success: bool, updated_node: BSTNode)
        """
        if node is None:
            return True, BSTNode(book)
        
        # Compare by title (case-insensitive)
        title_cmp = book.title.lower()
        node_title_cmp = node.book.title.lower()
        
        if title_cmp < node_title_cmp:
            success, node.left = self._insert_recursive(node.left, book)
        elif title_cmp > node_title_cmp:
            success, node.right = self._insert_recursive(node.right, book)
        else:
            # Exact title match - allow duplicates with different ISBNs
            success, node.right = self._insert_recursive(node.right, book)
        
        if not success:
            return False, node
        
        # Update height and balance the tree
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        node = self._balance_node(node)
        
        return True, node
    
    def search(self, title):
        """
        Search for a book by exact title match.
        
        Args:
            title (str): The title to search for
            
        Returns:
            Book: The book object if found, None otherwise
        """
        result = self._search_recursive(self.root, title)
        return result
    
    def _search_recursive(self, node, title):
        """
        Recursively search for a book by title.
        
        Args:
            node (BSTNode): Current node in the traversal
            title (str): The title to search for
            
        Returns:
            Book: The book if found, None otherwise
        """
        if node is None:
            return None
        
        title_cmp = title.lower()
        node_title_cmp = node.book.title.lower()
        
        if title_cmp == node_title_cmp:
            return node.book
        elif title_cmp < node_title_cmp:
            return self._search_recursive(node.left, title)
        else:
            return self._search_recursive(node.right, title)
    
    def search_by_author(self, author):
        """
        Search for all books by a specific author.
        Returns a list of all matching books.
        
        Args:
            author (str): The author name to search for
            
        Returns:
            list: List of Book objects by the given author
        """
        results = []
        self._search_author_recursive(self.root, author, results)
        return results
    
    def _search_author_recursive(self, node, author, results):
        """
        Recursively search for all books by an author using inorder traversal.
        
        Args:
            node (BSTNode): Current node in the traversal
            author (str): The author name to search for
            results (list): Accumulator for matching books
        """
        if node is None:
            return
        
        self._search_author_recursive(node.left, author, results)
        
        if node.book.author.lower() == author.lower():
            results.append(node.book)
        
        self._search_author_recursive(node.right, author, results)
    
    def inorder_traversal(self):
        """
        Perform an inorder traversal of the BST.
        Returns books sorted alphabetically by title.
        
        Returns:
            list: List of Book objects in sorted order by title
        """
        books = []
        self._inorder_recursive(self.root, books)
        return books
    
    def _inorder_recursive(self, node, books):
        """
        Recursively perform inorder traversal (Left, Root, Right).
        
        Args:
            node (BSTNode): Current node in the traversal
            books (list): Accumulator list for books
        """
        if node is not None:
            self._inorder_recursive(node.left, books)
            books.append(node.book)
            self._inorder_recursive(node.right, books)
    
    def delete(self, title):
        """
        Delete a book by title from the BST.
        
        Args:
            title (str): The title of the book to delete
            
        Returns:
            bool: True if deletion was successful, False if not found
        """
        success, self.root = self._delete_recursive(self.root, title)
        return success
    
    def _delete_recursive(self, node, title):
        """
        Recursively delete a book by title and rebalance the tree.
        
        Args:
            node (BSTNode): Current node in the traversal
            title (str): The title to delete
            
        Returns:
            tuple: (success: bool, updated_node: BSTNode)
        """
        if node is None:
            return False, None
        
        title_cmp = title.lower()
        node_title_cmp = node.book.title.lower()
        
        if title_cmp < node_title_cmp:
            success, node.left = self._delete_recursive(node.left, title)
        elif title_cmp > node_title_cmp:
            success, node.right = self._delete_recursive(node.right, title)
        else:
            # Found the node to delete
            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return True, None
            
            # Case 2: Only right child
            if node.left is None:
                return True, node.right
            
            # Case 3: Only left child
            if node.right is None:
                return True, node.left
            
            # Case 4: Both children exist
            # Find the inorder successor (smallest in right subtree)
            successor_node = self._find_min_node(node.right)
            node.book = successor_node.book
            success, node.right = self._delete_recursive(node.right, successor_node.book.title)
        
        if not success or node is None:
            return success, node
        
        # Update height and rebalance
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        node = self._balance_node(node)
        
        return True, node
    
    def _find_min_node(self, node):
        """
        Find the node with minimum value (leftmost node).
        
        Args:
            node (BSTNode): Root of the subtree to search
            
        Returns:
            BSTNode: The node with the smallest title
        """
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def _get_height(self, node):
        """
        Get the height of a node.
        
        Args:
            node (BSTNode): The node to check
            
        Returns:
            int: The height of the node (0 if None)
        """
        if node is None:
            return 0
        return node.height
    
    def _get_balance_factor(self, node):
        """
        Get the balance factor of a node (height difference).
        
        Args:
            node (BSTNode): The node to check
            
        Returns:
            int: The balance factor
        """
        if node is None:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)
    
    def _rotate_right(self, node):
        """
        Perform a right rotation to balance the tree.
        
        Args:
            node (BSTNode): The node to rotate
            
        Returns:
            BSTNode: The new root of the rotated subtree
        """
        left_child = node.left
        node.left = left_child.right
        left_child.right = node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        left_child.height = 1 + max(self._get_height(left_child.left), self._get_height(left_child.right))
        
        return left_child
    
    def _rotate_left(self, node):
        """
        Perform a left rotation to balance the tree.
        
        Args:
            node (BSTNode): The node to rotate
            
        Returns:
            BSTNode: The new root of the rotated subtree
        """
        right_child = node.right
        node.right = right_child.left
        right_child.left = node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        right_child.height = 1 + max(self._get_height(right_child.left), self._get_height(right_child.right))
        
        return right_child
    
    def _balance_node(self, node):
        """
        Balance a node using AVL rotations if needed.
        
        Args:
            node (BSTNode): The node to balance
            
        Returns:
            BSTNode: The balanced node
        """
        balance_factor = self._get_balance_factor(node)
        
        # Left heavy
        if balance_factor > 1:
            if self._get_balance_factor(node.left) < 0:
                # Left-Right case
                node.left = self._rotate_left(node.left)
            # Left-Left case
            node = self._rotate_right(node)
        
        # Right heavy
        elif balance_factor < -1:
            if self._get_balance_factor(node.right) > 0:
                # Right-Left case
                node.right = self._rotate_right(node.right)
            # Right-Right case
            node = self._rotate_left(node)
        
        return node
    
    def size(self):
        """
        Get the total number of nodes in the BST.
        
        Returns:
            int: The number of books in the tree
        """
        return self._count_nodes(self.root)
    
    def _count_nodes(self, node):
        """
        Recursively count the number of nodes.
        
        Args:
            node (BSTNode): Current node in the traversal
            
        Returns:
            int: The count of nodes in the subtree
        """
        if node is None:
            return 0
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)
    
    def is_empty(self):
        """
        Check if the BST is empty.
        
        Returns:
            bool: True if the tree has no nodes, False otherwise
        """
        return self.root is None
    
    def clear(self):
        """Clear all nodes from the BST."""
        self.root = None
