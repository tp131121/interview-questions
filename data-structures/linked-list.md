# Linked Lists

## Q1. How do you detect a cycle in a linked list?

Use Floyd's tortoise and hare algorithm: a slow pointer moves one step at a time and a fast pointer moves two steps. If there is a cycle, the fast pointer will eventually lap the slow pointer and they will meet. If the fast pointer reaches the end (`None`), there is no cycle.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

Time O(n), space O(1). A hash set also works but costs O(n) space, so interviewers expect the two-pointer answer.

## Q2. How do you find the middle of a linked list in one pass?

Use the same slow/fast pointer idea. Move `slow` one step and `fast` two steps per iteration. When `fast` reaches the end, `slow` is at the middle. For a list of length 5, `slow` ends at the 3rd node; for length 6, it ends at the 4th node (the second middle).

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

This is O(n) time and O(1) space, and it avoids counting the length first and then walking again.

## Q3. How do you reverse a linked list?

Iteratively, keep a `prev` pointer and walk the list, flipping each node's `next` pointer to point backwards before moving on. See the runnable version in `../python/reverse_linked_list.py`.

```python
def reverse_list(head):
    prev = None
    current = head
    while current:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev
```

Time O(n), space O(1). The recursive version is shorter but uses O(n) stack space, so mention the trade-off if you offer it.
