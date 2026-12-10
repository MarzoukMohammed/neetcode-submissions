class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        vals = set([i for i in range(1,len(nums)+1)])
        nums = set(nums)
        return list(nums ^ vals)