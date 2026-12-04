"""Binary Search — LeetCode 704.

Search for ``target`` in a sorted array. Halve the search interval on
every step.

Time: O(log n), Space: O(1) iterative.
"""


def binary_search(nums, target):
    """Return the index of target in nums, or -1 if it is not present."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def test_binary_search():
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([], 1) == -1
    assert binary_search([1, 2, 3, 4, 5], 1) == 0
    print("binary_search: all tests passed")


if __name__ == "__main__":
    test_binary_search()
    print(binary_search([-1, 0, 3, 5, 9, 12], 9))  # 4
    print(binary_search([-1, 0, 3, 5, 9, 12], 2))  # -1
