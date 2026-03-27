from book import Book


class BSTNode:
    
    def __init__(self, book):

        self.book = book
        self.left = None
        self.right = None
        self.height = 1  


class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, book):
        if self.root is None:
            self.root = BSTNode(book)
            return True
        
        success, self.root = self._insert_recursive(self.root, book)
        return success
    
    def _insert_recursive(self, node, book):
        if node is None:
            return True, BSTNode(book)
        
        title_cmp = book.title.lower()
        node_title_cmp = node.book.title.lower()
        
        if title_cmp < node_title_cmp:
            success, node.left = self._insert_recursive(node.left, book)
        elif title_cmp > node_title_cmp:
            success, node.right = self._insert_recursive(node.right, book)
        else:
            success, node.right = self._insert_recursive(node.right, book)
        
        if not success:
            return False, node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        node = self._balance_node(node)
        
        return True, node
    
    def search(self, title):
        result = self._search_recursive(self.root, title)
        return result
    
    def _search_recursive(self, node, title):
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
        results = []
        self._search_author_recursive(self.root, author, results)
        return results
    
    def _search_author_recursive(self, node, author, results):
        if node is None:
            return
        
        self._search_author_recursive(node.left, author, results)
        
        if node.book.author.lower() == author.lower():
            results.append(node.book)
        
        self._search_author_recursive(node.right, author, results)
    
    def inorder_traversal(self):
        books = []
        self._inorder_recursive(self.root, books)
        return books
    
    def _inorder_recursive(self, node, books):
        if node is not None:
            self._inorder_recursive(node.left, books)
            books.append(node.book)
            self._inorder_recursive(node.right, books)
    
    def delete(self, title):
        success, self.root = self._delete_recursive(self.root, title)
        return success
    
    def _delete_recursive(self, node, title):
        
        if node is None:
            return False, None
        
        title_cmp = title.lower()
        node_title_cmp = node.book.title.lower()
        
        if title_cmp < node_title_cmp:
            success, node.left = self._delete_recursive(node.left, title)
        elif title_cmp > node_title_cmp:
            success, node.right = self._delete_recursive(node.right, title)
        else:
          
            if node.left is None and node.right is None:
                return True, None
            
            
            if node.left is None:
                return True, node.right
            
            
            if node.right is None:
                return True, node.left
            
    
            successor_node = self._find_min_node(node.right)
            node.book = successor_node.book
            success, node.right = self._delete_recursive(node.right, successor_node.book.title)
        
        if not success or node is None:
            return success, node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        node = self._balance_node(node)
        
        return True, node
    
    def _find_min_node(self, node):
        
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def _get_height(self, node):
        
        if node is None:
            return 0
        return node.height
    
    def _get_balance_factor(self, node):
        
        if node is None:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)
    
    def _rotate_right(self, node):
        
        left_child = node.left
        node.left = left_child.right
        left_child.right = node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        left_child.height = 1 + max(self._get_height(left_child.left), self._get_height(left_child.right))
        
        return left_child
    
    def _rotate_left(self, node):
        
        right_child = node.right
        node.right = right_child.left
        right_child.left = node
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        right_child.height = 1 + max(self._get_height(right_child.left), self._get_height(right_child.right))
        
        return right_child
    
    def _balance_node(self, node):
        
        balance_factor = self._get_balance_factor(node)
        
        
        if balance_factor > 1:
            if self._get_balance_factor(node.left) < 0:
              
                node.left = self._rotate_left(node.left)
            
            node = self._rotate_right(node)
        
        
        elif balance_factor < -1:
            if self._get_balance_factor(node.right) > 0:
               
                node.right = self._rotate_right(node.right)
         
            node = self._rotate_left(node)
        
        return node
    
    def size(self):
        
        return self._count_nodes(self.root)
    
    def _count_nodes(self, node):
        
        if node is None:
            return 0
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)
    
    def is_empty(self):
        
        return self.root is None
    
    def clear(self):
        self.root = None
