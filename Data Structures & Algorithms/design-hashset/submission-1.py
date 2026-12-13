class MyHashSet:
    # Let n = len(MyHashSet)
    def __init__(self):
        self._capacity = 8
        self._size = 0
        self._storage = [[] for _ in range(self._capacity)]
        self._load_factor = 3 / 5
        self._hash_fn = lambda x : hash(x) % self._capacity

    @property
    def _exceeds_load_factor(self) -> bool:
        cur_lf = self._size / self._capacity 
        return cur_lf > self._load_factor

    def _resize(self) -> None: # O(n) time
        new_capacity = 2 * self._capacity
        new_storage = [[] for _ in range(new_capacity)]
        self._capacity = new_capacity

        for bucket in self._storage:
            for x in bucket:
                idx = self._hash_fn(x)
                new_storage[idx].append(x)

        self._storage = new_storage
    
    def __len__(self) -> int:
        return self._size

    def add(self, key: int) -> None: # Amortized O(1) time

        idx = self._hash_fn(key)
        
        if key not in self._storage[idx]:

            self._storage[idx].append(key)
            self._size += 1
            if self._exceeds_load_factor:
                self._resize()
        

    def remove(self, key: int) -> None: # Amortized O(1) time
        idx = self._hash_fn(key)

        try:
            self._storage[idx].remove(key)
            self._size -= 1 
        except ValueError:
            pass

    def contains(self, key: int) -> bool:
        idx = self._hash_fn(key)

        return key in self._storage[idx]


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)