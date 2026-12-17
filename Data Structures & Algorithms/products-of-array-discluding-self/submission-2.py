class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zCount = 0

        for i, n in enumerate(nums):
            if n == 0: 
                zCount += 1
                continue
            total *= n

        if zCount > 1: return [0] * len(nums)
        
        # total should now contain the product of all number

        result = [0] * len(nums)

        for i, n in enumerate(nums):
            if zCount:
                if n == 0:
                    result[i] = total
                else:
                    result[i] = 0
            else:
                total /= n
                result[i] = int(total)
                total *= n
        
        return result

