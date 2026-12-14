# https://leetcode.com/problems/gcd-of-odd-and-even-sums/
# 3658. GCD of Odd and Even Sums

class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        odd=0
        even=0
        for i in range(1,2*n+1,2):
            odd=odd+i
        for i in range(2,2*n+2,2):
            even=even+i
        a=1
        a,b = max(odd,even),min(odd,even)
        while (b!=0):
            a, b = b, a % b
        return a

        
