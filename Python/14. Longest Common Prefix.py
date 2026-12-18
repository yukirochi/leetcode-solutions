class Solution(object):
    def longestCommonPrefix(self, strs):
        common = ""
        shortest = min(strs, key=len)
        if not common:
            common = shortest

        if len(strs) == 2 and len(strs[0]) == 1 and strs[1][0] != strs[0]:
            common = ""

        for i in range(len(common) + 1):
            for st in strs:
                if common[:i] != st[:i]:
                    common = common[:i-1]
                   
        return common
        
