class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def dfs(openn,closee,curr):
            nonlocal res
            if not openn and not closee:
                res.append(curr)

            if closee < openn:
                return

            if openn:
                dfs(openn-1, closee, curr + "(")
            
            if closee:
                dfs(openn, closee-1, curr + ")")

        dfs(n,n,"")
        return res  