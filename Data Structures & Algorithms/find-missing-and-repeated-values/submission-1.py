class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        ngrid = [ cell for line in grid for cell in line]

        xor_set_grid = 0
        xor_vals = 0
        xor_grid = 0

        for i in set(ngrid):
            xor_set_grid = xor_set_grid ^ i
        for i in range(1, n*n+1):
            xor_vals = xor_vals ^ i
        for i in ngrid:
            xor_grid = xor_grid ^ i
        
        return [xor_grid ^ xor_set_grid, xor_set_grid ^ xor_vals]
