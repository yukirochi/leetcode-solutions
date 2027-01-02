class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        res = 0
        right = len(height) - 1
        left = 0
        while left < right:   
            cont = min(height[left], height[right]) * (right - left)
            if res < cont:
                res = cont
            if  height[right] > height[left]:
                left += 1
            else :
                right -= 1

        return res



# Start with two pointers at the widest possible container (0 and end).
# At each step, calculate the area using the shorter wall and current width,
# then move the shorter wall inward since keeping it can never yield a larger area.
# Repeat until the pointers meet.
