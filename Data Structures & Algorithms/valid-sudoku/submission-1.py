class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # store hash tables for each unit?
        # hash functions for each location?

        row_table : dict[int, set[int]] = {i:set() for i in range(9)}  # use "i"
        column_table : dict[int, set[int]] = {i:set() for i in range(9)}  # use "j"
        block_table : dict[int, set[int]] = {i:set() for i in range(9)}  # use j//3 * 3 + i//3

        for i in range(9):
            row = board[i]
            for j in range(9):
                elem = board[i][j]
                block = (j // 3) * 3 + i // 3
                # hashing
                if elem == ".":
                    continue
                if elem in row_table[i]:
                    return False
                row_table[i].add(elem)
                if elem in column_table[j]:
                    return False
                column_table[j].add(elem)
                if elem in block_table[block]:
                    return False
                block_table[block].add(elem)
        return True