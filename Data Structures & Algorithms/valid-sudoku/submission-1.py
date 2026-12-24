class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == '.':
                    continue
                
                box_ids = (r // 3) * 3 + (c // 3)

                if any(val in s for s in (rows[r], cols[c], boxes[box_ids])):
                    return False

                rows[r].add(val)
                cols[c].add(val)
                boxes[box_ids].add(val)
        
        return True