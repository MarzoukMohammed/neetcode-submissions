class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # if len(nums) == 2: return [0, 1]
        for i, vali in enumerate(nums[:-1]):
            for j,valj in enumerate(nums[i+1:]):
                # print(f"({i} : {j})")
                if vali + valj == target : return [i, j+i+1]