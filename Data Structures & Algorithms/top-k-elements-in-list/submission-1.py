class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict

        if len(nums) == 1: return nums
        resultsMap = defaultdict(int)    

        for n in nums:
            resultsMap[n] = resultsMap.get(n, 0) + 1
        
        temp = []
        for [value, count] in resultsMap.items():
            temp.append([count, value])
        
        sortedV = sorted(temp)
        result = []
        idx = len(sortedV) - 1

        for i in range(len(sortedV) - 1, -1, -1):
            result.append(sortedV[i][1])
            k -= 1
            
            if k == 0: break
        
        return result
        


    
        

        





