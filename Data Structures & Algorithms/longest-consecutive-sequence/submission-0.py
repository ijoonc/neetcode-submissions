class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0

        dedupe = set(nums)
        maxN = max(dedupe)

        result = 0
        for n in nums:
            if n - 1 in dedupe: continue
            
            count = 0
            for i in range(n, maxN + 1):
                if i in dedupe: 
                    count += 1
                
                else: break
            
            if count > result: 
                result = count
        
        return result