# System Design: Caching

## Q1. What is an LRU cache, and how do you implement one?

An LRU (least recently used) cache evicts the item that hasn't been used for the longest when it is full. The standard implementation pairs a hash map (O(1) lookup) with a doubly linked list (O(1) move-to-front and eviction): the map points to list nodes, recently used items go to the front, eviction removes from the back.

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
```

Both `get` and `put` are O(1).

## Q2. How do you handle cache invalidation?

There are three common patterns:

- **Cache-aside (lazy loading):** the app checks the cache, falls back to the database on a miss, then fills the cache. Simple, but the first request after a change can be stale until the entry expires.
- **Write-through:** every write goes to the cache and the database together. Reads are always fresh, but writes are slower.
- **Write-behind:** writes go to the cache first and are flushed to the database asynchronously. Fast writes, but data can be lost if the cache crashes before flushing.

In practice, set a TTL (time to live) on every entry so stale data expires on its own, and invalidate explicitly on writes to data that changes rarely but must be correct (e.g. a user's profile). Also watch for the **cache stampede**: when a popular key expires, many requests hit the database at once — mitigate it with request coalescing or a short "lock" while one request rebuilds the entry.
