class Solution:
    def maxArea(self, heights: List[int]) -> int:

        if len(heights) == 2: return heights[0] if heights[0] < heights[1] else heights[1]

        best = 0
        l, r = 0, len(heights) - 1

        while l < r:
            width = r - l

            if heights[r] < heights[l]:
                area = heights[r] * width
            else:
                area = heights[l] * width
            
            best = max(best, area)

            if heights[l] < heights[r]: l += 1
            else: r -= 1
            
        return best
