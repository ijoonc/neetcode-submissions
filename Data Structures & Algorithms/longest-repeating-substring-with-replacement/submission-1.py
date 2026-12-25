class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Base Case: "A" k = 0, result = 1
        #            "A" k = 1, result = 1
        # Common Case: "ABCD", k = 1, result = 2
        # Edge Case: "ABCD", k = 4, result = 4

        # a var counting length of longest possible substring
        # hashmap that char : count
        # right will iterate through s and count each letter
        # we keep track of the most common letter
        # the current window size - count of MCL represents how many letters to change
        # while that's more than k, then we move the left pointer right
        # return the var at the end

        best = 0
        left = 0
        counts = {}   # char : count
        peak = 0      # tracking the highest count in our sliding windows

        for right in range(len(s)):
            char = s[right]
            counts[char] = counts.get(char, 0) + 1

            size = right - left + 1
            peak = max(peak, counts[char])
            
            # find how many chars to switch using most common char
            # while size - max(counts.values()) > k:
            while size - peak > k:
                first = s[left]
                counts[first] -= 1
                left += 1
                size -= 1
            
            best = max(size, best)
        
        return best

        # Time: O(n)
        # Space: O(n) or O(1)