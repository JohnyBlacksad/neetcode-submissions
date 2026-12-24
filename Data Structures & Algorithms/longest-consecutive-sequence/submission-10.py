class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        seen = set(nums)
        
        if len(seen) == 1:
            return 1

        streak = 0

        for num in seen:
            if num - 1 in seen:
                continue

            current_streak = 1
            current_num = num

            while current_num + 1 in seen:
                current_streak += 1
                current_num += 1
            
            streak = max(streak, current_streak)
        
        return streak