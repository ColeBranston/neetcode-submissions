# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 0

        def dfs(node):
            nonlocal counter
            if not node:
                return

            left = dfs(node.left)
            counter += 1
            if counter == k:
                return node
            right = dfs(node.right)

            return left if left else right

        return dfs(root).val