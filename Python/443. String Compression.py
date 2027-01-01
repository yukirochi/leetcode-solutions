class Solution:
    def compress(self, chars: list[str]) -> int:
        left = 0
        right = left + 1
        res = []

        if len(chars) == 1:
                return 1
        
        while left <= len(chars) and right <= len(chars) and left < right:
            i = 1

            while left < len(chars) and right < len(chars) and chars[left] == chars[right]:
                i += 1
                right += 1
            
            res.append(chars[left])

            if i > 1:
                for n in str(i):
                    res.append(n)
                i = 1
            left = right
            right += 1
        chars[:] = res
        return len(chars)
            
# 1. Handle the single-character edge case early by returning 1.
# 2. Use two pointers: left marks the start of the current group, right scans ahead.
# 3. Count consecutive matching characters with the inner while loop.
# 4. Append the character to res; if the count > 1, append each digit of str(i) separately.
# 5. Jump left to right (start of the next group) and advance right by 1 to continue.
# 6. Copy res back into chars in-place (chars[:] = res) and return the new length.
