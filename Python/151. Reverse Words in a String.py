class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.split()[::-1]
        
        return " ".join(s)

# 1. s.split() breaks the string into a list of words,
#    automatically removing extra, leading, and trailing spaces.
# 2. [::-1] reverses the order of that list of words.
# 3. " ".join(s) glues the reversed words back into a single string
#    separated by exactly one space.
