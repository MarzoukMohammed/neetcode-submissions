class Solution:
    def trap(self, height: List[int]) -> int:
        lastHight = 0
        tempResult = 0
        result = 0

        for i in height:
            if i >= lastHight:
                lastHight = i
                result += tempResult
                tempResult = 0
            else:
                tempResult += lastHight - i
        tempResult = 0
        newLastHeight = 0
        for i in height[::-1]:
            if i >= newLastHeight:
                if newLastHeight == lastHight: break
                newLastHeight = i
                result += tempResult
                tempResult = 0
            else:
                tempResult += newLastHeight - i
        
        return result