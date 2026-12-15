class Solution:
    def isPalindrome(self, s: str) -> bool:
        # left, right = 0, len(s) - 1

        # while left < right:
        #     while s[left].isalnum() == False:
        #         left += 1
        #         if left >= len(s): return True
            
        #     while s[right].isalnum() == False:
        #         right -= 1 
        #         if right < 0: return True
            
        #     leftS, rightS = s[left].lower(), s[right].lower()
        #     if leftS != rightS: return False

        #     left += 1
        #     right -= 1
        
        # return True

        resultStr = ''
        for letter in s:
            if letter.isalnum(): resultStr += letter.lower()
        
        return resultStr == resultStr[::-1]



