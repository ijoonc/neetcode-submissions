class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Base Case: "" --> 0, "a" --> 1
        # Common Cases: "abcd" --> 4, "a A!" --> 4
        # Edge Case: "abba" --> 2

        # a var keeps track of longest length substring
        # left pointer: starts at 0
        # a set for chars in my substring
        # iterate from left to right
        # if s[i] is in set, remove that char from the set and iterate left pointer
        # update our var with max of var and new length
        # after iteration, return var

        best, left = 0, 0
        seen = set()

        for right in range(len(s)):
            char = s[right]
            while char in seen:            
                seen.remove(s[left])        # remove char we've seen already
                left += 1                   # new substring start
            
            seen.add(char)
            size = right - left + 1
            best = max(best, size)
        
        return best
        
        # Time: O(n)
        # Space: O(n) or O(1)


