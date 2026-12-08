class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for num in nums:
            temp = []
            for i in range(len(res)): # basically procedurally adding each number to each combo in res and readding the product
                temp.append(res[i] + [num])

            res += temp
        
        return res