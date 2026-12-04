# Stacks and Queues

## Q1. How do you implement a queue using two stacks?

Use one stack for enqueue and one for dequeue. Push new elements onto the `in` stack. To dequeue, if the `out` stack is empty, pop everything from `in` and push it onto `out` (reversing the order), then pop from `out`. Each element moves between stacks at most once per dequeue cycle, so the amortised cost is O(1) per operation.

```python
class QueueWithStacks:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def enqueue(self, x):
        self.in_stack.append(x)

    def dequeue(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack.pop() if self.out_stack else None
```

## Q2. What is a monotonic stack, and when would you use it?

A monotonic stack keeps its elements in increasing (or decreasing) order. When a new element arrives, you pop from the top while the order would be broken. This gives an O(n) solution to "next greater element" problems that would otherwise need nested loops.

```python
def next_greater(nums):
    result = [-1] * len(nums)
    stack = []  # indices, values in decreasing order
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x
        stack.append(i)
    return result

print(next_greater([2, 1, 2, 4, 3]))  # [4, 2, 4, -1, -1]
```

## Q3. How do you check whether brackets are balanced?

Push opening brackets onto a stack. When you see a closing bracket, pop the top and check it matches. At the end the stack must be empty. See the runnable version in `../python/valid_parentheses.py`.

```python
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack
```

Time O(n), space O(n). This is the textbook stack problem — mention it first if an interviewer asks for a stack example.
