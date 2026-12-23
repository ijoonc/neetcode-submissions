class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Base Cases: [-3, 1, 2] --> [[-3, 1, 2]]
        #             [1, 2, 3] --> []
        # Common Case: [4, -3, 7, -1] --> [[-3, -1, 4]]
        # Edge case: [0, 0, 0, 0] --> [[0, 0, 0]]
        #            [-2, 1, 1, 1] --> [[-2, 1, 1]]

        # sort the input array, set for unique triplets
        # iterate through the sorted array
        # pointer 1 is the iterator, pointer 2 is left, pointer 3 is right
        # pointer 2 and 3 are to the right of pointer 1
        # add all three values. if > 0, move right pointer left. if <0, move left pointer right.
        # at 0, add the current triplet to our unique set.
        # return all triplets.

        nums.sort()
        n = len(nums)

        found = set()

        for i in range(n - 2):
            val1 = nums[i]                # pointer 1
            l = i + 1                  # pointer 2
            r = n - 1                  # pointer 3

            while l < r:
                val2, val3 = nums[l], nums[r]
                total = val1 + val2 + val3

                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    found.add((val1, val2, val3))
                    l += 1
                    r -= 1
        
        result = []
        for triplet in found:
            result.append(list(triplet))
        
        return result

        # Time: O(n^2)
        # Space: O(k)
