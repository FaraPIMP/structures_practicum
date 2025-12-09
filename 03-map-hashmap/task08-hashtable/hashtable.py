class HashTableChaining:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):
        hash_value = 0
        for char in str(key):
            hash_value = (hash_value * 31 + ord(char)) % self.capacity
        return hash_value

    def put(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))
        self.size += 1
        
        if self.size / self.capacity > 0.75:
            self._resize()

    def get(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        raise KeyError(f"Ключ '{key}' не найден")

    def remove(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return v
        
        raise KeyError(f"Ключ '{key}' не найден")

    def _resize(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def __contains__(self, key):
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def __len__(self):
        return self.size

    def visualize(self):
        print(f"\nХеш-таблица (размер={self.size}, ёмкость={self.capacity}):")
        print("=" * 50)
        for i, bucket in enumerate(self.buckets):
            if bucket:
                items = ", ".join([f"({k}: {v})" for k, v in bucket])
                print(f"[{i:2d}] -> {items}")
        print("=" * 50)


class HashTableOpenAddressing:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.size = 0
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self.deleted = object()

    def _hash(self, key):
        hash_value = 0
        for char in str(key):
            hash_value = (hash_value * 31 + ord(char)) % self.capacity
        return hash_value

    def _probe(self, index, i):
        return (index + i) % self.capacity

    def put(self, key, value):
        if self.size / self.capacity > 0.7:
            self._resize()
        
        index = self._hash(key)
        i = 0
        
        while i < self.capacity:
            probe_index = self._probe(index, i)
            
            if self.keys[probe_index] is None or self.keys[probe_index] is self.deleted:
                self.keys[probe_index] = key
                self.values[probe_index] = value
                self.size += 1
                return
            elif self.keys[probe_index] == key:
                self.values[probe_index] = value
                return
            
            i += 1
        
        raise OverflowError("Хеш-таблица полна")

    def get(self, key):
        index = self._hash(key)
        i = 0
        
        while i < self.capacity:
            probe_index = self._probe(index, i)
            
            if self.keys[probe_index] is None:
                break
            elif self.keys[probe_index] == key:
                return self.values[probe_index]
            
            i += 1
        
        raise KeyError(f"Ключ '{key}' не найден")

    def remove(self, key):
        index = self._hash(key)
        i = 0
        
        while i < self.capacity:
            probe_index = self._probe(index, i)
            
            if self.keys[probe_index] is None:
                break
            elif self.keys[probe_index] == key:
                value = self.values[probe_index]
                self.keys[probe_index] = self.deleted
                self.values[probe_index] = None
                self.size -= 1
                return value
            
            i += 1
        
        raise KeyError(f"Ключ '{key}' не найден")

    def _resize(self):
        old_keys = self.keys
        old_values = self.values
        old_capacity = self.capacity
        
        self.capacity *= 2
        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        
        for i in range(old_capacity):
            if old_keys[i] is not None and old_keys[i] is not self.deleted:
                self.put(old_keys[i], old_values[i])

    def visualize(self):
        print(f"\nХеш-таблица (размер={self.size}, ёмкость={self.capacity}):")
        print("=" * 50)
        for i in range(self.capacity):
            if self.keys[i] is not None and self.keys[i] is not self.deleted:
                print(f"[{i:2d}] -> {self.keys[i]}: {self.values[i]}")
        print("=" * 50)


if __name__ == "__main__":
    print("=== Хеш-таблица с цепочками ===")
    ht1 = HashTableChaining(8)
    
    items = [("apple", 5), ("banana", 3), ("orange", 7), 
             ("grape", 2), ("melon", 4), ("kiwi", 6)]
    
    for key, value in items:
        ht1.put(key, value)
    
    ht1.visualize()
    
    print(f"\nПолучить 'banana': {ht1.get('banana')}")
    print(f"'apple' в таблице: {'apple' in ht1}")
    
    ht1.remove('banana')
    print("\nПосле удаления 'banana':")
    ht1.visualize()
    
    print("\n=== Хеш-таблица с открытой адресацией ===")
    ht2 = HashTableOpenAddressing(8)
    
    for key, value in items:
        ht2.put(key, value)
    
    ht2.visualize()
    
    print(f"\nПолучить 'grape': {ht2.get('grape')}")
    
    ht2.remove('grape')
    print("\nПосле удаления 'grape':")
    ht2.visualize()
