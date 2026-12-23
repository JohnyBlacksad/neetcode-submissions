class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = dict()
        backet = [[] for _ in range(len(nums) + 1)]
        result = []

        for i in nums:
            seen[i] = seen.get(i, 0) + 1
        
        for value, index in seen.items():
            backet[index].append(value)

        for i in range(len(backet) - 1, 0, -1):
            for j in backet[i]:
                result.append(j)
                if len(result) == k:
                    return result