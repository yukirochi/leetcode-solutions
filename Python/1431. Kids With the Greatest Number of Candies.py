class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        greatest = max(candies)
        res = []
        for candy in candies:
            if candy + extraCandies >=  greatest:
                res.append(True)
            else:
                res.append(False)
        return res
