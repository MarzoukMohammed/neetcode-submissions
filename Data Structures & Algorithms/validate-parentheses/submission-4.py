class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bra = {
            '(' : ')',
            '[' : ']',
            '{' : '}'
        }
        for c in s:
            if c in bra.keys(): stack.append(c)
            else :
                if len(stack) == 0: return False
                if  c != bra[stack.pop()]:
                    return False

        return len(stack) == 0