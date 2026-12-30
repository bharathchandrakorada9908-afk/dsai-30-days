# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def check(node,low,high):
            if node is None:
                return True

            if node.val<=low or node.val>=high:
                return False

            if check(node.left,low,node.val)==True and check(node.right,node.val,high)==True:
                return True
            else:
                return False

        return check(root, float("-inf"), float("inf"))
