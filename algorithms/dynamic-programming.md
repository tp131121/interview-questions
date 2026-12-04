# Dynamic Programming

## Q1. What is dynamic programming, and how do you recognise a DP problem?

Dynamic programming solves a problem by breaking it into overlapping subproblems and storing their results so each subproblem is solved once. Look for two signs: **optimal substructure** (the best solution is built from the best solutions of smaller inputs) and **overlapping subproblems** (the same subproblem is solved many times).

The recipe is: define the state, write the recurrence, pick the base cases, then decide between memoisation (top-down recursion + cache) and tabulation (bottom-up table).

## Q2. Solve the Fibonacci problem with memoisation

The naive recursive Fibonacci is O(2ⁿ) because it recomputes the same values. Memoisation stores each result after the first computation.

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50))  # 12586269025
```

With the cache this is O(n) time and O(n) space. The bottom-up version uses O(1) space by keeping only the last two values — mention that if the interviewer asks for an optimisation.

## Q3. What is the 0/1 knapsack problem?

Given items with weights and values and a knapsack of capacity W, pick a subset (each item at most once) that maximises total value without exceeding W.

Recurrence: for item `i` with weight `w` and value `v`, `dp[i][c] = max(dp[i-1][c], dp[i-1][c-w] + v)` if `w <= c`, otherwise `dp[i-1][c]`.

```python
def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]

print(knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))  # 9
```

Time O(n × W), space O(W) with the one-dimensional table. Note that this is pseudo-polynomial — it is fast only when W is small.
