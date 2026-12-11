# 3898. Find the Degree of Each Vertex
# https://leetcode.com/problems/find-the-degree-of-each-vertex

class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        nodes = len(matrix)
        degrees = [0 for _ in range(nodes)]
        a=0
        for i in matrix:
            degrees[a]=sum(i)
            a=a+1
        return degrees
        
