class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        acc = 1
        result = []
        
        for i in range(len(nums)):
            result.append(acc)
            acc *= nums[i]

        acc = 1

        for i in range(len(nums) -1, -1, -1):
            result[i] *= acc
            acc *= nums[i]

        return result