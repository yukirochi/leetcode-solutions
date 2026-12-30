class Solution(object):
    def mergeAlternately(self, word1, word2):
        res = ""
        val = max(len(word1), len(word2))
        for b in range(val):
            if b < len(word1):
                res += word1[b]
            if b < len(word2):
                res += word2[b]
        return res
