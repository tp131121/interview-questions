# Searching

## Q1. How does binary search work, and what must be true about the input?

Binary search only works on a **sorted** array. Compare the target with the middle element: if it matches, you are done; if the target is larger, discard the left half; if smaller, discard the right half. Repeat until the interval is empty.

See the runnable version in `../python/binary_search.py`. Time is O(log n) and space is O(1) iteratively. The classic bug is an off-by-one error in the loop condition — use `while left <= right` and update with `mid + 1` / `mid - 1`.

## Q2. BFS vs DFS — when do you use each?

- **BFS (breadth-first search)** uses a queue and explores level by level. Use it when you need the **shortest path** in an unweighted graph, or to find the nearest node with some property.
- **DFS (depth-first search)** uses a stack (or recursion) and goes deep first. Use it for connectivity, cycle detection, topological sorting, and exploring all paths.

```python
from collections import deque

def bfs(graph, start):
    visited, queue, order = {start}, deque([start]), []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited
```

Both are O(V + E) time. BFS needs O(V) queue space; DFS needs O(V) stack space in the worst case.
