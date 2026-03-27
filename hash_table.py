from book import Book


class HashTableEntry:
    
    def __init__(self, isbn, book):
      
        self.isbn = isbn
        self.book = book
        self.next = None


class HashTable:
   
    
    def __init__(self, size=101):
       
        self.size = size
        self.table = [None] * size
        self.count = 0
    
    def _hash(self, isbn):
       
        hash_value = 0
        for char in isbn:
            
            hash_value += ord(char)
    
        return hash_value % self.size
    
    def insert(self, isbn, book):
    
        if not isinstance(book, Book):
            raise TypeError("book must be an instance of Book class")
        
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        
       
        while entry is not None:
            if entry.isbn == isbn:
            
                entry.book = book
                return False
            entry = entry.next
        
        
        new_entry = HashTableEntry(isbn, book)
        new_entry.next = self.table[bucket_index]
        self.table[bucket_index] = new_entry
        self.count += 1
        
        return True
    
    def search(self, isbn):
        
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        
        while entry is not None:
            if entry.isbn == isbn:
                return entry.book
            entry = entry.next
        
        return None
    
    def delete(self, isbn):
       
        bucket_index = self._hash(isbn)
        entry = self.table[bucket_index]
        prev_entry = None
        
       
        while entry is not None:
            if entry.isbn == isbn:
                
                if prev_entry is None:
                 
                    self.table[bucket_index] = entry.next
                else:
                    
                    prev_entry.next = entry.next
                
                self.count -= 1
                return True
            
            prev_entry = entry
            entry = entry.next
        
        return False
    
    def get_all_books(self):
        
        books = []
        
        for bucket in self.table:
            entry = bucket
            while entry is not None:
                books.append(entry.book)
                entry = entry.next
        
        return books
    
    def get_all_isbns(self):
        
        isbns = []
        
        for bucket in self.table:
            entry = bucket
            while entry is not None:
                isbns.append(entry.isbn)
                entry = entry.next
        
        return isbns
    
    def contains(self, isbn):
        
        return self.search(isbn) is not None
    
    def __len__(self):
        
        return self.count
    
    def is_empty(self):
        
        return self.count == 0
    
    def clear(self):
       
        self.table = [None] * self.size
        self.count = 0
    
    def get_load_factor(self):
        
        return self.count / self.size if self.size > 0 else 0
    
    def get_statistics(self):
        
        empty_buckets = 0
        max_chain_length = 0
        total_chain_length = 0
        non_empty_buckets = 0
        
        for bucket in self.table:
            if bucket is None:
                empty_buckets += 1
            else:
                non_empty_buckets += 1
                chain_length = 0
                entry = bucket
                while entry is not None:
                    chain_length += 1
                    entry = entry.next
                
                total_chain_length += chain_length
                max_chain_length = max(max_chain_length, chain_length)
        
        average_chain_length = total_chain_length / non_empty_buckets if non_empty_buckets > 0 else 0
        
        return {
            'total_books': self.count,
            'table_size': self.size,
            'empty_buckets': empty_buckets,
            'non_empty_buckets': non_empty_buckets,
            'max_chain_length': max_chain_length,
            'average_chain_length': average_chain_length,
            'load_factor': self.get_load_factor()
        }
