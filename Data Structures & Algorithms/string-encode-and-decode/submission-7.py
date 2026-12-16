class Solution:

    def encode(self, strs: List[str]) -> str:
        temp = ""
        if strs == []:
            temp = "none"
        if strs == [""]:
            temp = "empty"

        strs.append(temp)
        return '!@#$%^&*()_+{}|1234567890'.join(strs)

    def decode(self, s: str) -> List[str]:
        result = s.split('!@#$%^&*()_+{}|1234567890')
        signal = result[-1]

        if signal == "none": return []
        if signal == "empty": return [""]

        return result[:-1]

# strs = []