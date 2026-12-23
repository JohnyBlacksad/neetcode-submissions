class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = dict()
        for word in strs:
            key = "".join(sorted(word))
            if key not in seen:
                seen[key] = []
            seen[key].append(word)
        return [i for i in seen.values()]