class MyHashSet:
    # Let n = len(MyHashSet)
    def __init__(self):
        self._capacity = 8 # CPython's standard
        self._size = 0
        self._storage = [[] for _ in range(self._capacity)]
        self._load_factor = 3 / 5 # CPython's standard
        self._hash_fn = lambda x : x % self._capacity

    @property
    def _exceeds_load_factor(self) -> bool:
        cur_lf = self._size / self._capacity 
        return cur_lf > self._load_factor

    def _resize(self) -> None: # O(n) time
        new_capacity = 2 * self._capacity
        new_storage = [[] for _ in range(new_capacity)]

        for bucket in self._storage:
            for x in bucket:
                idx = x % new_capacity
                new_storage[idx].append(x)

        self._storage = new_storage
        self._capacity = new_capacity
    
    def __len__(self) -> None:
        return self._size

    def add(self, key: int) -> None: # Amortized O(1) time
        if self._size >= self._capacity or self.contains(key):
            return

        idx = self._hash_fn(key)
        self._storage[idx].append(key)
        self._size += 1
        if self._exceeds_load_factor:
            self._resize()
        

    def remove(self, key: int) -> None: # Amortized O(1) time
        if not self.contains(key):
            return

        idx = self._hash_fn(key)
        self._storage[idx].remove(key)

    def contains(self, key: int) -> bool:
        idx = self._hash_fn(key)

        for el in self._storage[idx]:
            if el == key:
                return True

        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)