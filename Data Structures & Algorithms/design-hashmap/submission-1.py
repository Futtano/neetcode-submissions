class MyHashMap:
    def __init__(self):
        self._capacity = 8
        self._size = 0
        self._storage = [[] for _ in range(self._capacity)]
        self._hash_fn = lambda x : hash(x) % self._capacity
        self._load_factor = 2 / 3

    @property
    def _exceeds_lf(self) -> bool:
        return self._size / self._capacity > self._load_factor

    def _resize(self) -> None:
        new_capacity = 2 * self._capacity
        self._capacity = new_capacity
        new_storage = [[] for _ in range(new_capacity)]

        for bucket in self._storage:
            for k, v in bucket:
                idx = self._hash_fn(k)
                new_storage[idx].append((k, v))

        self._storage = new_storage

    def _search(self, key: int) -> tuple[int, int]:
        # Returns the bucket index i, and index position
        # in that bucket j, if that key exists in the HashMap
        # Otherwise returns i, -1

        i = self._hash_fn(key)

        for j, (k, _) in enumerate(self._storage[i]):
            if k == key: # key already exists, update the entry
                return i, j

        return i, -1

    def put(self, key: int, value: int) -> None:
        i, j = self._search(key)

        if j != -1: # key is already in the HashMap, update it's value
            self._storage[i][j] = (key, value)
            return 

        # The key does not exist in the bucket, we can simply append it
        # and update the self._size
        self._storage[i].append((key, value))
        self._size += 1
        
        # Resize if the current load factor exceeds the threshold
        if self._exceeds_lf:
            self._resize()

    def get(self, key: int) -> int:
        i, j = self._search(key)

        return self._storage[i][j][1] if j != -1 else j

    def remove(self, key: int) -> None:
        i, j = self._search(key)

        if j != -1:
            self._storage[i].remove(self._storage[i][j])
            self._size -= 1


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)