"""
Example 1:

Input: s = "(()())(())"
Output: "()()()"
Explanation: 
The input string is "(()())(())", with primitive decomposition "(()())" + "(())".
After removing outer parentheses of each part, this is "()()" + "()" = "()()()".
"""

def outerparatheses(s):
    count = 0
    result = ""
    for ch in s:
        if ch == "(":
            count +=1
            if count > 1:
                result += ch
        else:
            count -= 1
            if count > 0:
                result += ch

    return result

s = "(()())(())"
print(outerparatheses(s))

