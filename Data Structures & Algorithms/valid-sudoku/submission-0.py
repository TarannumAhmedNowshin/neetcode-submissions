class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            a=set()
            for num in board[i]:
                if num ==".":
                    continue
                else:
                    if num in a:
                        return False
                    a.add(num)
        for i in range(len(board)):
            a=set()
            for j in range(len(board)):
                num=board[j][i]
                if num ==".":
                    continue
                else:
                    if num in a:
                        return False
                    a.add(num)
        for i in range(0,9,3):
            for j in range(0,9,3):
                a=set()
                for row in range(3):
                    for col in range(3):
                        num=board[i+row][j+col]
                        if num ==".":
                            continue
                        else:
                            if num in a:
                                return False
                            a.add(num)
        return True


    
        

        