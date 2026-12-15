class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        holdingMap = {}             # value : idx
        for i in range(len(nums)):
            if target - nums[i] in holdingMap:
                return [holdingMap[target - nums[i]], i]
            
            holdingMap[nums[i]] = i
        



        