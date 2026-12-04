"""Reverse a Singly Linked List — LeetCode 206.

Iterative solution: keep three pointers (prev, current, next) and flip
each link as you walk the list.

Time: O(n), Space: O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


def reverse_list(head):
    """Return the head of the reversed list."""
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def to_list(head):
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def from_list(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def test_reverse_list():
    assert to_list(reverse_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(from_list([1, 2]))) == [2, 1]
    assert reverse_list(None) is None
    assert to_list(reverse_list(from_list([1]))) == [1]
    print("reverse_linked_list: all tests passed")


if __name__ == "__main__":
    test_reverse_list()
    head = from_list([1, 2, 3, 4, 5])
    print(to_list(head))                  # [1, 2, 3, 4, 5]
    print(to_list(reverse_list(head)))    # [5, 4, 3, 2, 1]
