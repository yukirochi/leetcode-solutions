class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        left = 0
        right = len(s) - 1
        s = list(s)
        while left < right:
        
            if s[left] in vowels and s[right] not in vowels:
               right -= 1
            elif s[right] in vowels and s[left] not in vowels:
                left += 1
            elif s[left] not in vowels and s[right] not in vowels:
                right -= 1
                left += 1
            else:
                s[left], s[right] = s[right], s[left]
                right -= 1
                left += 1
        return  "".join(s)
# 1. Convert the string to a list so we can swap characters in-place in O(n) time.
# 2. Use two pointers starting at opposite ends (left = 0, right = len(s) - 1).
# 3. Move right inward if it's not a vowel, and left inward if it's not a vowel.
#    (Keep "and left < right" on each check so the pointers don't cross in the middle.)
# 4. Swap the two vowels, then move both pointers one step closer toward the center.
# 5. Join the list back into a single string and return it.
