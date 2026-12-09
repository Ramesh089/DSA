'''
Given a string s, return the longest palindromic substring in s.

 

Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"
 

'''
# Brute force approch solution 
# Time complexity is O(n 2)

def subString(s):
    longest = ""
    for i in range(len(s)):
        for j in range(i,len(s)):

            subString = s[i:j+1]

            if subString == subString[::-1]:
                if len(subString) > len(longest):
                    longest = subString

    return longest

s = "babad"

print(subString(s))
