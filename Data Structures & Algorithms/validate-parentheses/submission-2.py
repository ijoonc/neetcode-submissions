class Solution:
    def isValid(self, s: str) -> bool:
        pMap = { ')' : '(', '}' : '{', ']' : '[' }
        tmpS = ''

        for c in s:
            if c in '{([':
                tmpS += c
            else:
                if len(tmpS) == 0: return False
                if tmpS[-1] != pMap[c]: return False
                tmpS = tmpS[:len(tmpS) - 1]
        
        return True if len(tmpS) == 0 else False



