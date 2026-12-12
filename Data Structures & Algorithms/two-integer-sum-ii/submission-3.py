class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) -1

        while True:
            sums = numbers[i] + numbers[j]
            if sums == target:
                return [i +1, j +1]
            elif sums > target:
                j -= 1
            else:
                i += 1