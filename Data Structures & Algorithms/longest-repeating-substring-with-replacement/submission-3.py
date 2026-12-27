class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import Counter
        if len(s) == 1: return 1

        best, left = 0, 0
        counter = {}

        for right in range(len(s)):
            char = s[right]
            counter[char] = 1 + counter.get(char, 0)

            while (right - left + 1) - max(counter.values()) > k:
                counter[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)
        
        return best
            


