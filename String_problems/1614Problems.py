# 1614. Maximum Nesting Depth of the Parentheses

# Given a valid parentheses string s, return the nesting depth of s. The nesting depth is the maximum number of nested parentheses.
"""
Example 1:

Input: s = "(1+(2*3)+((8)/4))+1"

Output: 3

Explanation:

Digit 8 is inside of 3 nested parentheses in the string.

"""
def maxnested(s):


        count = 0
        maxCount = 0

        for ch in s:
            if ch == "(":
                count += 1
                maxCount = max(maxCount,count)
            elif ch == ")":
                count -= 1

        return maxCount

s = "(1+(2*3)+((8)/4))+1"
print(maxnested(s))