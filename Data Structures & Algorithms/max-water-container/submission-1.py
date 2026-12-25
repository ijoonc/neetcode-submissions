class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Base Case: [2, 5] --> 2
        # Common Cases: [4, 1, 3] --> 6
        # Edge Case: [0, 7, 0] --> 0
        #            [5, 5, 5, 5] --> 15

        # We have a var to store max area at a given time.
        # We iterate from l to r (each index is starting the left edge)
        # For each index, we iterate right to check best area.
        # We get width by finding difference between the r and l.
        # height is just min(l, r)
        # return the most area

        best = 0
        size = len(heights)

        # for l in range(size - 1):
        #     for r in range(l + 1, size):
        #         width = r - l
        #         height = min(heights[l], heights[r])
        #         area = width * height

        #         best = max(best, area)

        left, right = 0, size - 1
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = width * height
            best = max(best, area)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return best

        # O(n) Time
        # O(1) Space