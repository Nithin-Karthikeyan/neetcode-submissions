class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Brute force
        # Loop thru each row and col, and check if duplicates are there. 
        # Then check each box one by one
        from collections import defaultdict as dd

        rows, cols, boxes = dd(set), dd(set), dd(set)
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                if val in rows[r] or val in cols[c] or val in boxes[(r//3,c//3)]:
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r//3,c//3)].add(val)
        return True
