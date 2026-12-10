class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not len(nums): return 0
        num_set = set(nums)
        print(num_set)
        longest = 0
        for i in num_set:
            if i - 1 not in num_set:
                curr = i
                curr_streak = 1
                while curr + 1 in num_set:
                    curr += 1
                    curr_streak += 1
                longest = max(longest, curr_streak)
        return longest