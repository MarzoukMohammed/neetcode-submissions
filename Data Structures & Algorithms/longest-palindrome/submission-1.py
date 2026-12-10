class Solution:
    def longestPalindrome(self, s: str) -> int:
        occ = dict()
        for char in s:
            occ[char] = occ.get(char, 0) + 1
        
        counter = 0
        foundOdd = False
        foundMiddle = False
        for key, val in occ.items():
            if val == 1 and not foundMiddle:
                foundMiddle = True
                counter += 1
            else:
                counter += val - (val%2)
                if val % 2: foundOdd = True
        
        return counter if counter % 2 else counter + foundOdd
            