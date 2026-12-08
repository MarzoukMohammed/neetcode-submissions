class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = dict()
        for word in strs:
            preprocessedw = "".join(sorted(word))
            result[preprocessedw] = result.get(preprocessedw, []) + [word]
        
        
        return [val for _, val in result.items()]