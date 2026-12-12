# https://leetcode.com/problems/weighted-word-mapping
# 3838. Weighted Word Mapping


class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        s=0
        output=""
        for word in words:
            s=0
            for i in word:
               s=weights[ord(i)-97]+s
            s=abs(s%26)
            output=output+chr(122-s)
        return output


        
