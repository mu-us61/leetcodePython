# https://leetcode.com/problems/concatenate-array-with-reverse
# 3925. Concatenate Array With Reverse

class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        return nums + nums[::-1]
        
