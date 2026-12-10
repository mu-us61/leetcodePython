# 118. Pascal's Triangle
# https://leetcode.com/problems/pascals-triangle

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        blist = []
        m = numRows
        for i in range(m):
            blist.append([])
            for j in range(i + 1):
                blist[i].append(1)
        # print(blist)

        for i in range(2, m):
            for j in range(i - 1):
                blist[i][j + 1] = blist[i - 1][j] + blist[i - 1][j + 1]
        # print(blist)
        return blist
