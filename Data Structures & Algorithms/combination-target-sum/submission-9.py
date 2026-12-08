class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def dfs(i, curr):
            nonlocal res
            curr = curr.copy()
            if sum(curr) == target:
                res.append(curr)

            if i >= len(nums) or sum(curr) > target:
                return

            for index in range(i, len(nums)):
                if index and nums[index-1] == nums[index]:
                    continue
                curr.append(nums[index])
                dfs(index, curr)
                curr.pop()

        dfs(0, [])
        return res