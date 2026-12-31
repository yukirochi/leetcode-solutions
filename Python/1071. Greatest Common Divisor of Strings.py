import math
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        g = math.gcd(len(str1), len(str2))
        if str1 + str2 != str2 + str1:
            return ""
        return str1[:g]

# Think of numbers first:
# Suppose two lengths are 6 and 4.
# The biggest number that divides evenly into both is gcd(6, 4) = 2.
# (Same for 10 and 4 -> gcd(10, 4) = 2.)
#
# Now apply that to strings:
# 1. Letters check: if str1 + str2 != str2 + str1, they don't share the same
#    repeating pattern, so return "".
# 2. Length check: g = math.gcd(len(str1), len(str2)) gives the exact size
#    of the largest repeating chunk that fits evenly into both strings.
# 3. Return str1[:g] to grab that chunk.
