class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1: return strs[0]

        result = strs[0]

        for i in range(1, len(strs)):
            subS = strs[i]
            temp = ""

            for j in range(min(len(subS), len(result))):
                if subS[j] == result[j]: 
                    temp += subS[j]
                
                else:
                    break
            
            result = temp if len(temp) < len(result) else result
        
        return result
            
