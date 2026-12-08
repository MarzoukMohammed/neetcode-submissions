class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        chars = dict()
        multi = {
            'b' : 1,
            'a' : 1,
            'l' : 2,
            'o' : 2,
            'n' : 1
        }
        balloon = "balon"
        for c in text:
            chars[c] = chars.get(c, 0) + 1
        print(chars)
        results = []
        for char in multi.keys():
            print(f"{chars.get(char, 0)} % {multi[char]}")
            results.append(
                chars.get(char, 0) // multi[char]
            )
        print(results)
        return min(results)
