class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        j = 0
        previous_i = nums[0]
        sums = [previous_i]
        for i in nums[1:]:
            if i > previous_i:
                sums[j] += i
            else :
                sums.append(i)
                j += 1
            previous_i = i
        return max(sums)
        