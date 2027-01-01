class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                check_left = (i == 0) or (flowerbed[i - 1] == 0)
                chech_right = (i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0)

                if check_left and chech_right:
                    flowerbed[i] = 1
                    n -= 1

                    if n == 0:
                        return True

        return False


# Check if we need to plant 0 flowers
# If so, return True immediately (edge case)

# Loop through each plot in the flowerbed from left to right
    # Only consider the current plot if it is empty (0)
        # Check if the left neighbor is empty
        # (It counts as empty if we are at index 0, OR if index i - 1 is 0)

        # Check if the right neighbor is empty
        # (It counts as empty if we are at the last index, OR if index i + 1 is 0)

        # If both sides are empty, we can safely plant here
            # Mark the current plot as planted (1) so the next plot sees it
            # Decrement the number of flowers we still need to plant

            # If we have planted all required flowers, return True early

# If we finish the loop and still have flowers left to plant, return False
