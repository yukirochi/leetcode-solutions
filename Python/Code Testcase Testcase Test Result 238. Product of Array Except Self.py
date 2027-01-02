class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        current_l = 1
        left =[]
        for i in range(len(nums)):
            if i == 0:
                left.append(nums[i])
            else:
                left.append(current_l)
                
            current_l *= nums[i]
                
        current = 1
        right = []
        
        for i in range(len(nums) - 1, 0, -1):
            
            if i == len(nums) - 1:
                right.append(nums[i])
            else:
                right.append(current)
            

            current *= nums[i]
            if i == 1:
                left[i - 1] = current
            else:
                left[i - 1] = left[i - 1] * current

        return left
# Goal: Return an array where each index holds the product of all elements except itself,
# without using division and in O(n) time.

# Pass 1 (Left-to-Right): Build the prefix (left) product for every index.
# Initialize running product `current_l` to 1 and an empty `left` list.
# For each index `i`:
# - At index 0, store `nums[0]` as the starting value.
# - For every other index, store `current_l` (the product of everything strictly to the left).
# - Update `current_l` by multiplying it with the current element `nums[i]` for the next index.

# Pass 2 (Right-to-Left): Multiply in the suffix (right) product for every index.
# Initialize running product `current` to 1 and an unused `right` list.
# Walk backward from the last index down to index 1 (stopping before 0 to avoid negative indexing).
# - Update `current` by multiplying it with `nums[i]` (tracking the product of everything to the right of `i - 1`).
# - At `i == 1` (updating index 0), overwrite `left[0]` with `current` since there are no elements to the left of index 0.
# - For all other indices, multiply the existing left product at `left[i - 1]` by the right product `current`.

# Return `left`, which now holds (left product * right product) for every index.

        
                
