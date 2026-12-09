class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        parity = nums[0] % 2

        for i in nums:
            if i % 2 == parity:
                parity = (parity + 1) % 2
            else : return False

        return True