"""Two Sum — LeetCode 1.

Given an array of integers ``nums`` and an integer ``target``, return the
indices of the two numbers that add up to ``target``.

Time: O(n), Space: O(n) — one pass with a hash map.
"""


def two_sum(nums, target):
    """Return [i, j] such that nums[i] + nums[j] == target."""
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    raise ValueError("No two numbers add up to the target")


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("two_sum: all tests passed")


if __name__ == "__main__":
    test_two_sum()
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 2, 4], 6))       # [1, 2]
