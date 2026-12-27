class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import Counter
        if len(s) == 1: return 1

        best, left = 0, 0
        counter = {}
        peak = 0

        for right in range(len(s)):
            char = s[right]
            counter[char] = 1 + counter.get(char, 0)
            peak = max(peak, counter[char])

            while (right - left + 1) - peak > k:
                counter[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)
        
        return best
            


