class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) : return False
        chars = set(s)
        chart = set(t)
        if chars.difference(chart):
            return False
        
        for char in chars:
            if s.count(char) != t.count(char):
                return False
        return True