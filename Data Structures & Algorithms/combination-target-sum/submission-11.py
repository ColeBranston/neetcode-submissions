class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, array, total):
            nonlocal res
            array = array.copy()
            if total == target:
                res.append(array)

            if i >= len(nums) or total > target:
                return

            for index in range(i, len(nums)):
                if index and nums[index-1] == nums[index]:
                    continue
                array.append(nums[index])
                dfs(index, array, total + nums[index])
                array.pop()

        dfs(0, [], 0)
        return res