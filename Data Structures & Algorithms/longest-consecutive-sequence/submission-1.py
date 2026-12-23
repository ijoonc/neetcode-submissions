class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Base Case: [] --> 0, [1] --> 1
        # Common Cases: [4, 2, 3, 9] --> 3
        #               [-1, 1, 0, 5] --> 3
        # Edge Case: [5, 5, 5] --> 1
        #            [1, 2, 4, 5] --> 2

        # deduplicate all the values in nums.
        # keep track of all the starting values for each sequence
        # if the next value is +1 of the previous, we iterate the count
        # we keep track of the longest sequence count before reset

        seen = set(nums)
        starts = []

        best = 0

        # store all the start numbers of each sequence
        for x in seen:
            if x - 1 not in seen:
                starts.append(x)

        for x in starts:
            size = 1
            while x + size in seen:
                size += 1
            
            best = max(best, size)

        return best

        # Time: O(n)
        # Space: O(n)