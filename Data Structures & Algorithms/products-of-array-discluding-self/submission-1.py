class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preProc = 1
        zeroCount = 0
        for i in nums:
            if i == 0 : 
                zeroCount += 1
                if zeroCount > 1: break
                continue
            preProc *= i
        print(zeroCount)
        result = []      
        if zeroCount == 0:
            for i in nums:
                result.append(preProc//i)
        elif zeroCount == 1:
            for i in nums:
                if i == 0: result.append(preProc)
                else: result.append(0)
        else:
            return [0] * len(nums)

        
        return result