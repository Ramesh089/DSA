# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
"""
Example 1:

Input: s = "()"

Output: true

Example 2:

Input: s = "()[]{}"

Output: true

"""

def isValid(s):

    stack = []

    for ch in s:
        if ch == "(":
            stack.append(")")
        elif ch == "{":
            stack.append("}")
        elif ch == "[":
            stack.append("]")
        elif not stack or stack.pop != ch:
            return True
    return False

s = "()[]{}"

print(isValid(s))