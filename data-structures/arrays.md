# Arrays

## Q1. What is the difference between an array and a linked list?

An **array** stores elements in contiguous memory, so you can access any element in O(1) time by index. Inserting or deleting in the middle is O(n) because elements must be shifted. A **linked list** stores elements in nodes scattered in memory, each pointing to the next. Access by index is O(n), but insertion/deletion at a known node is O(1) because only pointers change.

Use an array when you need fast random access and the size is mostly fixed; use a linked list when you insert and delete frequently in the middle.

## Q2. How do you find the maximum subarray sum? (Kadane's algorithm)

Keep two variables: the best sum ending at the current position, and the best sum seen so far. At each element, either extend the previous subarray or start a new one at this element.

```python
def max_subarray(nums):
    best_ending_here = best_so_far = nums[0]
    for x in nums[1:]:
        best_ending_here = max(x, best_ending_here + x)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

Time O(n), space O(1). The key insight is that a negative running sum should be discarded — starting fresh is always better.

## Q3. Explain the two-pointer technique with an example

Two pointers walk an array from different positions (usually both ends, or a slow and a fast pointer) so you can solve a problem in one pass instead of nested loops. A classic example is checking whether a sorted array has two numbers that sum to a target:

```python
def has_pair_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False

print(has_pair_sorted([1, 2, 4, 7, 11], 9))  # True (2 + 7)
```

This is O(n) time and O(1) space. The same idea works for removing duplicates, reversing an array in place, and the sliding-window pattern.
