# https://leetcode.com/problems/reverse-degree-of-a-string
# 3498. Reverse Degree of a String


class Solution:
    def reverseDegree(self, s: str) -> int:
        a=1
        output=0
        for i in s:
            output=a*(123-ord(i))+output
            a=a+1
        return output


        
