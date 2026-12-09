class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preProc = 1
        zeroCount = 0
        for i in nums:
            if i == 0 : 
                zeroCount += 1
                if zeroCount > 1: return [0] * len(nums)
                continue
            preProc *= i

        result = []      
        if not zeroCount:
            for i in nums:
                result.append(preProc//i)
        elif zeroCount:
            for i in nums:
                if i == 0: result.append(preProc)
                else: result.append(0)

        
        return result