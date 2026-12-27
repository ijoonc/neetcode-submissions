class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1: return 0 if target == nums[0] else -1

        left, right = 0, len(nums) - 1
        while left <= right:
            middle = (right + left) // 2
            value = nums[middle]

            if target == value: return middle

            if nums[left] <= value:
                if (nums[left] <= target < value):
                    right = middle - 1
                else:
                    left = middle + 1
            
            else:
                if (value < target <= nums[right]):
                    left = middle + 1
                else:
                    right = middle - 1
        
        return -1
