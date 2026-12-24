class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        acc = 1
        left = []
        right = []

        for i in range(len(nums)):
            left.append(acc)
            acc *= nums[i]

        acc = 1

        for i in range(len(nums) -1, -1, -1):
            right.append(acc)
            acc *= nums[i]

        right.reverse()

        return [x * y for x, y in zip(left, right)]