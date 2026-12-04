# Sorting

## Q1. Explain quick sort and its worst case

Quick sort picks a pivot, partitions the array so smaller elements go left and larger ones go right, then recursively sorts each side. Average time is O(n log n) and it sorts in place, which is why it is the default in many languages.

The worst case is O(n²) and happens when the pivot is always the smallest or largest element — for example, an already-sorted array with the first element as pivot. Randomising the pivot (or picking the median of three) makes this very unlikely in practice.

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)
```

## Q2. When would you use merge sort instead of quick sort?

Use merge sort when you need a guaranteed O(n log n) worst case and a **stable** sort (equal elements keep their original order). It is also the natural choice for sorting linked lists and for external sorting of data that does not fit in memory, because it works well with sequential access.

The cost is O(n) extra space for the merge step, whereas quick sort is in place. So: need stability or a worst-case guarantee → merge sort; need speed and low memory on average → quick sort.

## Q3. What is the time complexity of sorting, and can you beat O(n log n)?

Comparison-based sorting has a lower bound of Ω(n log n) — you can prove it with a decision tree. You can only beat it with extra assumptions about the data:

- **Counting sort:** O(n + k) when values are integers in a small range k.
- **Radix sort:** O(d × n) for fixed-length keys, sorting digit by digit.
- **Bucket sort:** O(n) on average when data is uniformly distributed.

So always state the assumption before claiming a faster sort.
