class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for i in strs:
            result += f"{len(i)}|{i}"
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        origin = 0

        while origin < len(s):
            runner = origin
            while s[runner] != "|":
                runner += 1
            
            length = int(s[origin:runner])
            start = runner + 1
            end = start + length
            result.append(s[start:end])
            origin = end

        return result