class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = set()
        
        def dfs(i, curr):
            curr = curr.copy()

            if i == len(nums):
                res.add(tuple(curr))
                return

            for index in range(i, len(curr)):
                print(curr)
                curr[i], curr[index] = curr[index], curr[i]
                dfs(i+1, curr)
                curr[i], curr[index] = curr[index], curr[i]

        dfs(0,nums)
        return [list(array) for array in res]