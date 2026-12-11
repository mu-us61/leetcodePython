# 3945. Digit Frequency Score
# https://leetcode.com/problems/digit-frequency-score

class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        b=0
        for i in (str(n)):
            b=b+int(i)
        return b
                
