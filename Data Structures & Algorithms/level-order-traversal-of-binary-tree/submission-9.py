# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        q.append(root)

        res = []

        while q:
            node = q.popleft()
            length = len(q)
            if node:
                temp = [node.val]
                q.append(node.left)
                q.append(node.right)

                for _ in range(length):
                    nei = q.popleft()
                    if nei:
                        temp.append(nei.val)

                        q.append(nei.left)
                        q.append(nei.right)

                res.append(temp)

        return res