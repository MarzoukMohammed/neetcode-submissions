class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in board:
            print(i)
        newboard = [[cell for cell in line if cell != '.'] for line in board ]
        for line in newboard:
            if(len(line) != len(set(line))):
                return False
        
        newboard = []
        for i in range(3):
            for j in range(3):
                ligne = [line [j*3:j*3+3] for line in board[i*3:i*3+3]]
                ligne = [cell  for line in ligne for cell in line if cell != '.']
                if(len(ligne) != len(set(ligne))):
                    return False

        newboard = [[cell for cell in line if cell != '.'] for line in [[line[i] for line in board]  for i in range(9)]]
        print(newboard)
        for line in newboard:
            if(len(line) != len(set(line))):
                return False

        return True