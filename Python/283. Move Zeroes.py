class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right],nums[left]
                left += 1            

            
            
        return nums

# 'left' keeps track of where the next non-zero number should go.
# Everything before 'left' is already a non-zero number in the right order.

# 'right' scans through the entire list from start to finish.
# When 'right' finds a non-zero number, swap it with the value at 'left'
# (which pushes any 0s toward the right).
# Move 'left' forward so it's ready for the next non-zero number.
