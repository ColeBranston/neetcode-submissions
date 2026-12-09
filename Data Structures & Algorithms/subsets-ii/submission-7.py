class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        nums.sort()

        for num in nums:
            temp = []
            for array in res:
                temp.append(array + [num])
            res += temp

        res = set([tuple(array) for array in res])
        return [list(array) for array in res]

            