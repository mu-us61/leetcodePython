# 104. Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:       
        def maxDepth(node):
            
            if node is None:
                return 0
            else:
                
                return 1 + max(maxDepth(node.left),maxDepth(node.right))

        return maxDepth(root)


# ALTERNATIVE SOLUTION

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
           
        if root is None:
            return 0
        else:
            max_depth=0
            stack=[(root,1)]
            while(stack):
                curr,depth=stack.pop()
                max_depth=max(depth,max_depth)
                if curr.left:
                    stack.append((curr.left,depth+1))
                if curr.right:
                    stack.append((curr.right,depth+1))

        return max_depth
