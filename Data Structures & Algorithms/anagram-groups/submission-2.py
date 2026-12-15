class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # result = []
        # sortedStrings = {}

        # for s in strs:
        #     sortedS = ''.join(sorted(s))
        #     if sortedS in sortedStrings:
        #         sortedStrings[sortedS].append(s)
        #     else:
        #         sortedStrings[sortedS] = [s]
        
        # for l in sortedStrings.values():
        #     result.append(l)
        
        # return result

        from collections import defaultdict
        
        resultsMap = defaultdict(list)
        for s in strs:
            sortedS = ''.join(sorted(s))
            resultsMap[sortedS].append(s)
        
        result = []
        for l in resultsMap.values():
            result.append(l)
        
        return result





