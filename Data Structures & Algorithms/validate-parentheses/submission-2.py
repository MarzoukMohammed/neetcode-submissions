class Solution:
    def isValid(self, s: str) -> bool:
        vals = []
        bra = {
            '(' : ')',
            '[' : ']',
            '{' : '}'
        }
        for c in s:
            if c in bra.keys(): vals.append(c)
            else :
                if len(vals) == 0: return False
                if  c != bra[vals.pop()]:
                    return False

        return len(vals) == 0