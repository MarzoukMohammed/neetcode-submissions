class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        uniques = []
        for i in arr:  
            if i not in uniques:
                uniques.append(i)
        trueUnique = []
        for u in uniques:
            if arr.count(u) == 1:
                trueUnique.append(u)

        return trueUnique[k-1] if k <= len(trueUnique) else ""