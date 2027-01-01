class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        lowest = float("inf")
        mid = float("inf")
        res = []
        for i in range(len(nums)):
            if nums[i] <= lowest:
               lowest = nums[i]
            elif nums[i] <= mid:
                mid = nums[i]
            else:
                return True
        return False 
        
# Track the smallest (lowest) and second-smallest (mid) values seen so far.
# Iterating through nums:
#   - Update `lowest` if the current number is smaller or equal.
#   - Otherwise, update `mid` if the current number is smaller or equal.
#   - Otherwise, we found a number greater than both `lowest` and `mid`,
#     meaning a valid increasing triplet exists—return True.
# If the loop finishes without finding one, return False.
