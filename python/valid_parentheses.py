"""Valid Parentheses — LeetCode 20.

Given a string containing only '()[]{}', determine whether the brackets
are closed in the correct order. Use a stack: push opening brackets,
pop and check on closing brackets.

Time: O(n), Space: O(n).
"""


def is_valid(s):
    """Return True if every bracket is closed in the correct order."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def test_is_valid():
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[]}") is True
    assert is_valid("") is True
    print("valid_parentheses: all tests passed")


if __name__ == "__main__":
    test_is_valid()
    print(is_valid("()[]{}"))  # True
    print(is_valid("(]"))      # False
