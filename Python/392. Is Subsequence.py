class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        
        if s == "":
            return True
        
        left = 0
        for i in range(len(t)):     
            if s[left] == t[i]:
                left += 1
            if left == len(s):
                return True
        return False

"""
Approach: Two Pointers (Iterative)
- Base case 1: If s is longer than t, it can never be a subsequence -> return False.
- Base case 2: An empty string is always a valid subsequence (delete all chars of t) -> return True.
- Identical strings (e.g., "aba" and "aba") are valid since deleting zero characters is allowed.
- Use `left` as a pointer for s, and iterate through t with `i` to match characters in the exact same relative order.
- Increment `left` on each match; return True immediately once all characters in s are found.
"""
