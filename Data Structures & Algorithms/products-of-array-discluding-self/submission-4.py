class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Base Case: [3, 5] --> [5, 3]                              l = [1, 3], r = [5, 1], o = [5, 3]
        # Common Cases: [2, 3, 4] --> [12, 8, 6]                    l = [1, 2, 6], r = [12, 4, 1], o = [12, 8, 6]
        #               [-2, 3, 4] --> [12, -8, -6]                 l = [1, -2, -6], r = [12, 4, 1], o =[12, -8, -6]
        # Edge Cases: [2, 0, 4] --> [0, 8, 0]                       l = [1, 2, 0], r = [0, 4, 1], o = [0, 8, 0]

        # left, right arrays
        # product holds the product at a given time (starting at 1)
        # store the product at each index -- left[i] will contain earlier products, right[i] contains after products
        # multiply left and right arrays together by index

        n = len(nums)

        left, right = [1] * n, [1] * n
        output = [1] * n

        # left case
        product = 1
        for i in range(len(nums)):
            # left has weird [0] case
            left[i] = product
            product *= nums[i]
        
        # right case
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            right[i] = product
            product *= nums[i]

        for i in range(len(nums)):
            output[i] = left[i] * right[i]
        
        return output

        # Time: O(n)
        # Space: O(n)


        