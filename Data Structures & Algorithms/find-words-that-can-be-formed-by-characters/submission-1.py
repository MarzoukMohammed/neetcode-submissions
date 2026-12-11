class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        word_freqs = []
        for word in words:
            freq = dict()
            for char in word:
                freq[char] = freq.get(char, 0) + 1
            word_freqs.append(freq)

        freq = dict()
        for char in chars:
            freq[char] = freq.get(char, 0) + 1


        print(freq)
        print(word_freqs)

        result = 0
        for word in word_freqs:
            for char, count in word.items():
                print(char)
                if freq.get(char, 0) < count :
                    print("stoped -> ", char)
                    break
            else: 
                print("counted => ", word)
                result += sum(word.values())
                # result += len(word)

        return result