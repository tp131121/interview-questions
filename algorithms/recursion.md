# Recursion and Backtracking

## Q1. What are the two essential parts of a recursive function?

Every recursive function needs a **base case** that stops the recursion, and a **recursive case** that calls the function on a smaller input and moves towards the base case. Without a base case you get infinite recursion and a stack overflow; without progress towards it you get the same result.

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)  # recursive case, smaller input
```

Always state the base case first when explaining a recursive solution in an interview — it shows you have thought about termination.

## Q2. How does backtracking work? Give an example.

Backtracking explores choices one at a time and undoes a choice ("backtracks") when it leads to a dead end. The classic example is generating all subsets of a set:

```python
def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()  # undo the choice
    backtrack(0, [])
    return result

print(subsets([1, 2]))  # [[], [1], [1, 2], [2]]
```

Time is O(2ⁿ) because there are 2ⁿ subsets, and space is O(n) for the recursion depth. The same pattern solves permutations, combinations, and N-Queens — only the "is this choice valid?" check changes.
