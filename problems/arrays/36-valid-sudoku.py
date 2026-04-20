# LeetCode 36 - Valid Sudoku
# https://leetcode.com/problems/valid-sudoku/
#
# Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be validated.
#
# A Sudoku board is valid if:
#   1. Each row contains the digits 1-9 without repetition.
#   2. Each column contains the digits 1-9 without repetition.
#   3. Each of the nine 3x3 sub-boxes contains the digits 1-9 without repetition.
#
# Note: '.' indicates an empty cell.
#
# Example 1:
#   Input: board =
#     [["5","3",".",".","7",".",".",".","."]
#     ,["6",".",".","1","9","5",".",".","."]
#     ,[".","9","8",".",".",".",".","6","."]
#     ,["8",".",".",".","6",".",".",".","3"]
#     ,["4",".",".","8",".","3",".",".","1"]
#     ,["7",".",".",".","2",".",".",".","6"]
#     ,[".","6",".",".",".",".","2","8","."]
#     ,[".",".",".","4","1","9",".",".","5"]
#     ,[".",".",".",".","8",".",".","7","9"]]
#   Output: true
#
# Example 2:
#   Input: board =
#     [["8","3",".",".","7",".",".",".","."]
#     ,["6",".",".","1","9","5",".",".","."]
#     ,[".","9","8",".",".",".",".","6","."]
#     ,["8",".",".",".","6",".",".",".","3"]
#     ,["4",".",".","8",".","3",".",".","1"]
#     ,["7",".",".",".","2",".",".",".","6"]
#     ,[".","6",".",".",".",".","2","8","."]
#     ,[".",".",".","4","1","9",".",".","5"]
#     ,[".",".",".",".","8",".",".","7","9"]]
#   Output: false (8 appears twice in the first column)
#
# Constraints:
#   board.length == 9
#   board[i].length == 9
#   board[i][j] is a digit 1-9 or '.'

from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 最佳解 O(81) = O(1)
        from collections import defaultdict
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                box_key = (r // 3, c // 3)
                if val in rows[r] or val in cols[c] or val in boxes[box_key]:
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_key].add(val)

        return True

    # def isValidSudoku_brute(self, board: List[List[str]]) -> bool:
        # 暴力解
        # for r in range(9):
        #     row_nums = []
        #     for c in range(9):
        #         val = board[r][c]
        #         if val != ".":
        #             row_nums.append(val)
        #     if len(row_nums) != len(set(row_nums)):  # ← 這裡
        #         return False
    
        # for c in range(9):
        #     col_nums = []
        #     for r in range(9):
        #         val = board[r][c]
        #         if val != ".":
        #             col_nums.append(val)
        #     if len(col_nums) != len(set(col_nums)):  # ← 這裡
        #         return False
            
        # for box_r in range(0, 9, 3):
        #     for box_c in range(0, 9, 3):
        #         box_nums = []
        #         for r in range(box_r, box_r+3):   # r 對應 box_r
        #             for c in range(box_c, box_c+3): # c 對應 box_c
        #                 val = board[r][c]
        #                 if val != ".":
        #                     box_nums.append(val)
        #         if len(box_nums) != len(set(box_nums)):
        #             return False
        # return True;
# Tests
if __name__ == "__main__":
    s = Solution()
    board1 = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    board2 = [
        ["8","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    assert s.isValidSudoku(board1) == True
    assert s.isValidSudoku(board2) == False
    print("All tests passed!")
