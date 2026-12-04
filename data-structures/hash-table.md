# Hash Tables

## Q1. How does a hash table work, and what happens on a collision?

A hash table stores key-value pairs in an array. A hash function maps each key to an index. On average, lookup, insert, and delete are O(1).

A **collision** happens when two different keys hash to the same index. Two common ways to handle it:

- **Chaining:** each bucket holds a linked list (or list) of entries that collided. Simple, and the table never fills up.
- **Open addressing:** probe for the next free slot (linear probing, quadratic probing, or double hashing). It uses less memory but degrades badly when the table is nearly full.

In practice, resize (rehash) the table when the load factor — entries divided by buckets — gets too high, typically above 0.7.

## Q2. How would you find the first non-repeating character in a string?

Count frequencies with a hash map in one pass, then scan the string a second time and return the first character whose count is 1.

```python
from collections import Counter

def first_unique(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1

print(first_unique("leetcode"))  # 0 ('l')
print(first_unique("aabb"))      # -1
```

Time O(n), space O(k) where k is the number of distinct characters. This pattern — count first, then scan — also solves "top K frequent elements" and anagram checks.
